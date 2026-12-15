import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import camb
from camb.dark_energy import AxionEffectiveFluid

OUT_DIR = r"D:\research\RBIC_Overleaf_Uploads\Paper4_Hubble"
KIDS_JSON = r"D:\research\RBIC_Perturbations\chains\early_rbic_kids_forecasts.json"

with open(KIDS_JSON) as f:
    kd = json.load(f)

plt.rcParams.update({
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
})

# ─── FIGURE 1: Pantheon+SH0ES Real-Data Local Audit ──────────────────────────
zts = np.array([0.02, 0.03, 0.04, 0.05, 0.07, 0.10, 0.15, 0.20, 0.25])
dmbs = np.array([0.0397, -0.0057, 0.0163, 0.0063, 0.0041, 0.0057, 0.0055, -0.0022, -0.0074])
errs = np.array([0.0191, 0.0126, 0.0116, 0.0112, 0.0109, 0.0105, 0.0095, 0.0089, 0.0091])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))
ax1.errorbar(zts, dmbs, yerr=errs, fmt="o-", color="#1f77b4", capsize=3, label=r"Hubble-flow $M_B$ step ($z_{\rm HD}>0.01$)")
ax1.axhspan(0.19046 - 0.02975, 0.19046 + 0.02975, color="#d62728", alpha=0.22, label=r"Rung-2 Calibrator Offset ($+0.1905\pm0.0298$ mag, $6.40\sigma$)")
ax1.axhline(0.19046, color="#d62728", ls="--", lw=1.4)
ax1.axhline(0.0, color="gray", ls=":", lw=1.0)
ax1.set_xscale("log")
ax1.set_xlabel(r"Transition Redshift $z_t$")
ax1.set_ylabel(r"$\Delta M_B$ [mag]")
ax1.set_title(r"(a) Pantheon+SH0ES Step Scan (Full STAT+SYS Cov)")
ax1.set_ylim(-0.04, 0.25)
ax1.legend(loc="center right", frameon=True)
ax1.grid(alpha=0.25)

labels = ["All-Sky\nDipole\n(3 d.o.f.)", "Bulk-Flow\n1/z Dipole\n(3 d.o.f.)", "HF Step\n$z_t=0.02$\n(1 d.o.f.)", "Rung-2\nCalibrator\n(1 d.o.f.)"]
dchi2_vals = [-3.54, -10.45, -4.35, -40.99]
dbic_vals = [18.58, 11.67, 3.02, -33.58]
x = np.arange(len(labels))
w = 0.36
ax2.bar(x - w/2, dchi2_vals, width=w, color="#2ca02c", alpha=0.85, label=r"$\Delta\chi^2$")
ax2.bar(x + w/2, dbic_vals, width=w, color="#ff7f0e", alpha=0.85, label=r"$\Delta\mathrm{BIC}$")
ax2.axhline(0, color="black", lw=0.9)
ax2.set_xticks(x)
ax2.set_xticklabels(labels)
ax2.set_ylabel(r"Information Criterion vs.\ Baseline")
ax2.set_title(r"(b) Local Mechanisms vs.\ Rung-2 Offset")
ax2.legend(loc="lower left", frameon=True)
ax2.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}\\fig1_pantheon_dipole_mb_audit.png", dpi=300)
plt.close()

# ─── FIGURE 2: Early-RBIC H0 vs r_drag & Future CMB-S4 EE/TT Residuals ────────
EARLY = {"H0": 71.594089, "ombh2": 0.022817, "omch2": 0.129431, "tau": 0.057813, "As": np.exp(3.064166)*1e-10, "ns": 0.989135, "fde_zc": 0.063014, "zc": 4981.297376}
LCDM = {"H0": 68.160389, "ombh2": 0.022494, "omch2": 0.118194, "tau": 0.057662, "As": np.exp(3.047170)*1e-10, "ns": 0.969235}

def get_cls(p, early=False):
    pars = camb.CAMBparams()
    pars.set_cosmology(H0=p["H0"], ombh2=p["ombh2"], omch2=p["omch2"], tau=p["tau"], mnu=0.06, omk=0.0)
    pars.InitPower.set_params(As=p["As"], ns=p["ns"])
    if early:
        pars.DarkEnergy = AxionEffectiveFluid(w_n=0.5, fde_zc=p["fde_zc"], zc=p["zc"], theta_i=2.8)
    pars.set_for_lmax(3000, lens_potential_accuracy=1)
    res = camb.get_results(pars)
    cls = res.get_cmb_power_spectra(pars, CMB_unit="muK", raw_cl=True)
    return cls["total"][:3001, 0], cls["total"][:3001, 2]

tt_l, ee_l = get_cls(LCDM, False)
tt_e, ee_e = get_cls(EARLY, True)
ells = np.arange(30, 3001)
dtt = (tt_e[30:3001] - tt_l[30:3001]) / tt_l[30:3001] * 100.0
dee = (ee_e[30:3001] - ee_l[30:3001]) / np.maximum(ee_l[30:3001], 1e-12) * 100.0

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))
ax1.axhspan(73.04 - 1.04, 73.04 + 1.04, color="#d62728", alpha=0.18, label=r"SH0ES 2022 ($73.04\pm1.04$)")
ax1.axhspan(68.3 - 0.5, 68.3 + 0.5, color="#1f77b4", alpha=0.16, label=r"One-Step Probes ($68.3\pm0.5$, Perivolaropoulos 2024)")
pts_rd = [147.44, 144.89, 141.31]
pts_h0 = [68.16, 69.59, 71.59]
ax1.plot(pts_rd, pts_h0, "o--", color="#2ca02c", lw=1.6, ms=7)
ax1.annotate(r"$\Lambda$CDM ($68.16$)", (147.44, 68.16), xytext=(-52, -14), textcoords="offset points", fontsize=8.5)
ax1.annotate(r"Early-RBIC (no SH0ES, $69.59$)", (144.89, 69.59), xytext=(-78, 8), textcoords="offset points", fontsize=8.5)
ax1.annotate(r"Early-RBIC (+SH0ES, $71.59$, $\Delta\mathrm{BIC}=-1.92$)", (141.31, 71.59), xytext=(6, -15), textcoords="offset points", fontsize=8.5, fontweight="bold", color="#1b5e20")
ax1.set_xlabel(r"Sound Horizon at Drag Epoch $r_{\rm drag}$ [Mpc]")
ax1.set_ylabel(r"$H_0$ [km\,s$^{-1}$\,Mpc$^{-1}$]")
ax1.set_title(r"(a) Sound-Horizon Reduction Trajectory (Cobaya bobyqa)")
ax1.set_xlim(140.0, 148.5)
ax1.set_ylim(66.5, 74.8)
ax1.legend(loc="lower left", frameon=True)
ax1.grid(alpha=0.25)

ax2.plot(ells, dtt, color="#1f77b4", lw=1.2, label=r"$\Delta C_\ell^{TT}/C_\ell^{TT}$ ($\max 1.93\%$)")
ax2.plot(ells, dee, color="#d62728", lw=1.2, alpha=0.85, label=r"$\Delta C_\ell^{EE}/C_\ell^{EE}$ ($\max 9.45\%$ at $\ell=3000$)")
ax2.axhline(0, color="black", lw=0.8, ls=":")
ax2.axvline(2000, color="gray", ls="--", lw=1.0, label=r"Planck $\ell_{\max}\sim 2000$ / CMB-S4 $\ell\to 3000$")
ax2.set_xlabel(r"Multipole $\ell$")
ax2.set_ylabel(r"Fractional Residual [\%]")
ax2.set_title(r"(b) Future CMB-S4 Signature (Early-RBIC vs.\ $\Lambda$CDM)")
ax2.legend(loc="upper left", frameon=True)
ax2.grid(alpha=0.25)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}\\fig2_early_rbic_h0_cmb_s4.png", dpi=300)
plt.close()

# ─── FIGURE 3: H0-S8 Bridge via KiDS-Legacy DR5 BEC Jeans Scale ───────────────
invk = np.array(kd["inv_k_grid"])
c2k = np.array(kd["chi2_kids_curve"])
s8b = np.array(kd["s8_bec_curve"])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))
ax1.plot(invk, c2k, color="#2ca02c", lw=2.0, label=r"Early-RBIC ($H_0=71.59$, $S_{8,\rm lin}=0.8311$)")
ax1.axhline(2.152, color="#1f77b4", ls=":", lw=1.4, label=r"$\Lambda$CDM (+SH0ES) CDM Limit ($\chi^2_{\rm KiDS}=2.15$)")
ax1.scatter([0.0], [kd["chi2_kids_cdm"]], color="#d62728", zorder=5, s=45, label=rf"Unsuppressed EDE ($\chi^2={kd['chi2_kids_cdm']:.2f}$)")
ax1.scatter([kd["best_inv_kstar"]], [kd["chi2_kids_best"]], color="#1b5e20", zorder=6, s=55, label=rf"BEC Jeans $k_\star={kd['best_kstar']:.2f}\;h/\mathrm{{Mpc}}$ ($\chi^2={kd['chi2_kids_best']:.2f}$)")
ax1.axvline(1.0 / kd["kstar_95CL_lower"], color="gray", ls="--", lw=1.1, label=rf"95\% CL $k_\star > {kd['kstar_95CL_lower']:.3f}\;h/\mathrm{{Mpc}}$")
ax1.set_xlabel(r"Inverse BEC Jeans Scale $k_\star^{-1}$ [$h^{-1}\mathrm{Mpc}$]")
ax1.set_ylabel(r"KiDS-Legacy DR5 4-bin $\chi^2_{\rm KiDS}$")
ax1.set_title(r"(a) Resolving the EDE $S_8$ Penalty with BEC Jeans Scale")
ax1.legend(loc="upper left", frameon=True, fontsize=8.0)
ax1.grid(alpha=0.25)

ax2.axvspan(73.04 - 1.04, 73.04 + 1.04, color="#d62728", alpha=0.15, label=r"SH0ES ($73.04\pm1.04$)")
ax2.axhspan(0.815 - 0.018, 0.815 + 0.018, color="#1f77b4", alpha=0.16, label=r"KiDS-Legacy DR5 ($0.815\pm0.018$)")
ax2.scatter([68.16], [0.8128], s=75, color="#1f77b4", marker="s", zorder=5, label=r"$\Lambda$CDM ($H_0=68.16, S_8=0.813$)")
ax2.scatter([71.59], [0.8311], s=75, color="#ff7f0e", marker="^", zorder=5, label=r"Pure EDE / Early-RBIC ($S_{8,\rm lin}=0.831$)")
ax2.scatter([71.59], [0.8037], s=95, color="#2ca02c", marker="*", zorder=6, label=r"Unified RBIC ($k_\star=0.80$: $H_0=71.59, S_8^{\rm BEC}=0.804$)")
ax2.annotate("", xy=(71.59, 0.8048), xytext=(71.59, 0.8300), arrowprops=dict(arrowstyle="->", color="#2ca02c", lw=1.8))
ax2.set_xlabel(r"$H_0$ [km\,s$^{-1}$\,Mpc$^{-1}$]")
ax2.set_ylabel(r"$S_8 \equiv \sigma_8\sqrt{\Omega_m/0.3}$")
ax2.set_title(r"(b) Joint $H_0$--$S_8$ Concordance Plane")
ax2.set_xlim(66.8, 74.5)
ax2.set_ylim(0.785, 0.845)
ax2.legend(loc="lower left", frameon=True, fontsize=7.8)
ax2.grid(alpha=0.25)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}\\fig3_h0_s8_bridge_kids.png", dpi=300)
plt.close()

print("Generated all 3 figures cleanly in", OUT_DIR)
