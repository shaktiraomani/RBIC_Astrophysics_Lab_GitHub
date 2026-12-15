import json
import numpy as np
import camb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

with open(r"D:\research\RBIC_Perturbations\chains\early_rbic_with_shoes_minimizer.json") as f:
    min_data = json.load(f)

p_lcdm = min_data["lcdm"]
p_erbic = min_data["early_rbic"]

def get_cls(params, is_erbic=False):
    pars = camb.CAMBparams()
    pars.set_cosmology(
        H0=params["H0"], ombh2=params["ombh2"], omch2=params["omch2"],
        tau=params["tau"], mnu=0.06, omk=0.0
    )
    pars.InitPower.set_params(As=params["As"], ns=params["ns"])
    if is_erbic:
        pars.DarkEnergy = camb.dark_energy.AxionEffectiveFluid(
            w_n=0.5, fde_zc=params["fde_zc"], zc=params["zc"], theta_i=2.8
        )
    pars.set_for_lmax(3000, lens_potential_accuracy=1)
    results = camb.get_results(pars)
    powers = results.get_cmb_power_spectra(pars, CMB_unit="muK")
    return powers["total"][:3001]

cls_lcdm = get_cls(p_lcdm, False)
cls_erbic = get_cls(p_erbic, True)

ell = np.arange(3001)
valid = ell >= 2

rTT = (cls_erbic[valid, 0] - cls_lcdm[valid, 0]) / cls_lcdm[valid, 0] * 100.0
rEE = (cls_erbic[valid, 1] - cls_lcdm[valid, 1]) / cls_lcdm[valid, 1] * 100.0

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=300)

h0_grid = np.linspace(67.0, 74.0, 100)
r_drag_lcdm = p_lcdm["rdrag"] * p_lcdm["H0"] / h0_grid
r_drag_erbic = p_erbic["rdrag"] * p_erbic["H0"] / h0_grid

ax1.plot(h0_grid, r_drag_lcdm, "k--", lw=1.5, label=r"$\Lambda$CDM ($H_0 \cdot r_{\mathrm{drag}} \approx \mathrm{const}$)")
ax1.plot(h0_grid, r_drag_erbic, "r-", lw=2.0, label=r"Early-RBIC Trajectory")

ax1.scatter([p_lcdm["H0"]], [p_lcdm["rdrag"]], color="blue", s=70, zorder=5,
            label=r"$\Lambda$CDM Best-fit ($H_0=68.51$, $r_{\mathrm{drag}}=147.59$ Mpc)")
ax1.scatter([p_erbic["H0"]], [p_erbic["rdrag"]], color="red", s=95, marker="*", zorder=5,
            label=r"Early-RBIC Best-fit ($H_0=71.59$, $r_{\mathrm{drag}}=141.31$ Mpc)")

ax1.axvspan(73.04 - 1.04, 73.04 + 1.04, color="green", alpha=0.15,
            label=r"SH0ES ($H_0 = 73.04 \pm 1.04$ $\mathrm{km\,s^{-1}\,Mpc^{-1}}$)")

ax1.set_xlabel(r"$H_0$ [$\mathrm{km\,s^{-1}\,Mpc^{-1}}$]", fontsize=11)
ax1.set_ylabel(r"$r_{\mathrm{drag}}$ [Mpc]", fontsize=11)
ax1.set_title(r"(a) Sound-Horizon Reduction Trajectory", fontsize=11, fontweight="bold")
ax1.set_ylim(138.0, 156.0)
ax1.legend(fontsize=8.2, loc="upper right", framealpha=0.92)
ax1.grid(True, alpha=0.3)

ax2.plot(ell[ell >= 30], (cls_erbic[ell >= 30, 0] - cls_lcdm[ell >= 30, 0]) / cls_lcdm[ell >= 30, 0] * 100.0, "b-", alpha=0.85, lw=1.4,
         label=r"$\Delta C_\ell^{TT}/C_\ell^{TT}$ ($\max 1.59\%$ for $\ell \geq 30$)")
ax2.plot(ell[ell >= 30], (cls_erbic[ell >= 30, 1] - cls_lcdm[ell >= 30, 1]) / cls_lcdm[ell >= 30, 1] * 100.0, "r-", alpha=0.85, lw=1.4,
         label=r"$\Delta C_\ell^{EE}/C_\ell^{EE}$ ($\max 3.19\%$ for $\ell \geq 30$)")
ax2.axhline(0.0, color="gray", linestyle="--", alpha=0.6)
ax2.set_xlim(30, 3000)
ax2.set_ylim(-3.8, 3.0)
ax2.set_xlabel(r"Multipole $\ell$", fontsize=11)
ax2.set_ylabel(r"Fractional Residual $\Delta C_\ell / C_\ell$ [%]", fontsize=11)
ax2.set_title(r"(b) CMB Fractional Residuals (Early-RBIC vs $\Lambda$CDM)", fontsize=11, fontweight="bold")
ax2.legend(fontsize=8.5, loc="upper right", framealpha=0.92)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(r"D:\research\RBIC_Overleaf_Uploads\Paper4_Hubble\fig2_early_rbic_h0_cmb_s4.png", dpi=300)
plt.close()
print("Saved clean fig2_early_rbic_h0_cmb_s4.png")
