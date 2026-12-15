import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# Constants (CGS)
G = 6.67430e-8
c = 2.99792458e10
M_sun = 1.98847e33
pc = 3.08567758e18
m_p = 1.6726219e-24
keV = 1.602176634e-9

# Calibrated Paper 7 parameters (blind prediction, zero refitting)
alpha_T0 = 553.0
alpha_T0_err = 108.0
lam_th = 0.01
mu_gas = 0.61

def sig_td(M_msun, R_pc, T_keV, lam, aT=alpha_T0):
    r_s = 2 * G * M_msun * M_sun / c**2
    R = R_pc * pc
    f_act = 1.0 - np.exp(-lam / lam_th)
    return np.sqrt(2.0 * aT * f_act * (T_keV * keV / (mu_gas * m_p)) * np.sqrt(r_s / R)) / 1e5

R_grid = np.logspace(-1.5, 3.0, 400) # 0.03 pc to 1000 pc

fig, axes = plt.subplots(1, 2, figsize=(12.8, 5.4), dpi=300)

# Panel (a): Blind Torsional Drag Prediction across circumnuclear scales
ax = axes[0]
s2_med = sig_td(1.0e7, R_grid, 0.5, 0.51, alpha_T0)
s2_low = sig_td(6.3e6, R_grid, 0.4, 0.51, alpha_T0 - alpha_T0_err)
s2_high = sig_td(2.5e7, R_grid, 0.8, 0.51, alpha_T0 + alpha_T0_err)

s1_med = sig_td(4.8e6, R_grid, 0.5, 0.04, alpha_T0)
s1_low = sig_td(4.8e6, R_grid, 0.4, 0.04, alpha_T0 - alpha_T0_err)
s1_high = sig_td(1.0e7, R_grid, 0.8, 0.50, alpha_T0 + alpha_T0_err)

ax.plot(R_grid, s2_med, color='#1f77b4', lw=2.2, label=r'Source 2 (A/B): $M_2 = 10^7\,M_\odot$, $\lambda_{\rm Edd}=0.51$')
ax.fill_between(R_grid, s2_low, s2_high, color='#1f77b4', alpha=0.18)

ax.plot(R_grid, s1_med, color='#d62728', lw=2.0, ls='--', label=r'Source 1 (C): $M_1 = 4.8\times 10^6\,M_\odot$, $\lambda_{\rm Edd}\geq 0.04$')
ax.fill_between(R_grid, s1_low, s1_high, color='#d62728', alpha=0.14)

ax.axhspan(599-18, 611+7, color='#9467bd', alpha=0.14)
ax.axhline(605, color='#9467bd', ls=':', lw=1.3, label=r'MUSE Broad C IV (A, B, C): $\sigma \approx 599$–$611\;\mathrm{km\,s^{-1}}$')

ax.axhspan(197-12, 253+14, color='#1f77b4', alpha=0.10)
ax.axhline(225, color='#1f77b4', ls='-.', lw=1.2, label=r'MUSE Narrow C IV (A/B): $\sigma \approx 197$–$253\;\mathrm{km\,s^{-1}}$')

ax.axhspan(74-16, 74+16, color='#d62728', alpha=0.10)
ax.axhline(74, color='#d62728', ls='-.', lw=1.2, label=r'MUSE Narrow C IV (C) & Ly$\alpha$: $\sigma \approx 62$–$82\;\mathrm{km\,s^{-1}}$')

ax.axvline(175.0, color='black', ls='-', lw=1.4)
ax.text(195.0, 480, 'Dual AGN\n$d_{\\rm proj} = 175\\;\\mathrm{pc}$', fontsize=8.5, fontweight='bold')

ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlim(0.03, 1000)
ax.set_ylim(30, 1200)
ax.set_xlabel(r'Circumnuclear Radius $R$ [pc]', fontsize=10.5)
ax.set_ylabel(r'Torsional Velocity Dispersion $\sigma_v(R)$ [km s$^{-1}$]', fontsize=10.5)
ax.set_title(r'(a) Blind Torsional Drag Prediction ($\alpha_{T,0}=553$, $R^{-1/4}$)', fontsize=11)
ax.grid(True, which='both', alpha=0.25)
ax.legend(loc='lower left', fontsize=7.5, framealpha=0.92)

# Panel (b): BEC Soliton Core Radius vs Boson Mass at z=3.273 vs Dual Separation 175 pc
ax2 = axes[1]
m_grid = np.logspace(-22.5, -19.0, 300)
m22_grid = m_grid / 1e-22

for Mh, col, ls, lbl in [
    (1e11, '#2ca02c', '--', r'$M_{\rm halo} = 10^{11}\,M_\odot$'),
    (5e11, '#ff7f0e', '-',  r'$M_{\rm halo} = 5\times 10^{11}\,M_\odot$'),
    (1e12, '#1f77b4', '-.', r'$M_{\rm halo} = 10^{12}\,M_\odot$'),
]:
    rc_pc = 1600.0 * (1.0 / m22_grid) * (Mh / 1e9)**(-1/3) * (1.0 + 3.273)**(-0.5)
    ax2.plot(m_grid, rc_pc, color=col, ls=ls, lw=2.0, label=lbl)

ax2.axhline(175.0, color='black', lw=1.5, ls='-')
ax2.text(3.8e-23, 215, r'$d_{\rm proj} = 175$ pc (MG B2016+112)', fontsize=8.5, fontweight='bold')

ax2.axvline(2.0e-20, color='#d62728', lw=1.6, ls='--')
ax2.axvspan(1e-23, 2.0e-20, color='#d62728', alpha=0.08, label=r'Ly$\alpha$ excluded for $f_{\rm BEC}=1$ ($m < 2\times 10^{-20}$ eV)')

ax2.set_xscale('log')
ax2.set_yscale('log')
ax2.set_xlim(3e-23, 1e-19)
ax2.set_ylim(0.1, 1000)
ax2.set_xlabel(r'BEC Boson Mass $m_{\rm BEC}$ [eV]', fontsize=10.5)
ax2.set_ylabel(r'Soliton Core Radius $r_c(z=3.273)$ [pc]', fontsize=10.5)
ax2.set_title(r'(b) Soliton Stalling Scale vs. $175\;\mathrm{pc}$ Dual Separation', fontsize=11)
ax2.grid(True, which='both', alpha=0.25)
ax2.legend(loc='lower left', fontsize=7.8, framealpha=0.92)

plt.tight_layout()
out1 = r'D:\research\RBIC_Overleaf_Uploads\Paper8_DualAGN_Torsion\fig1_mgb2016_torsion_bec.png'
out2 = r'D:\research\RBIC_Astrophysics_Lab_GitHub\papers\Paper8_DualAGN_Torsion\fig1_mgb2016_torsion_bec.png'
out3 = r'D:\research\RBIC_Astrophysics_Lab_GitHub\figures\fig_paper8_mgb2016_torsion_bec.png'
plt.savefig(out1)
plt.savefig(out2)
plt.savefig(out3)
print('Exported Paper 8 Figure 1 cleanly!')
