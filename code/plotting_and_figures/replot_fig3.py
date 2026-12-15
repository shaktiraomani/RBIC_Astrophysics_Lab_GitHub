import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

d = np.load(r"D:\research\RBIC_Perturbations\kids_mead2020_squared.npz")
invk_val = d["inv_k_grid"]
chi2_erbic = d["c_erbic"]
chi2_lcdm = d["c_lcdm"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=300)

# Panel a: Exact CAMB HMCode 2020 (mead2020) KiDS chi2 vs 1/k* with Eq (4.1) squared filter
ax1.plot(invk_val, chi2_erbic, "r-", lw=2.0, label=r"Early-RBIC ($\chi^2(k_*\!\to\!\infty)=1.75$, $\min=0.93$)")
ax1.plot(invk_val, chi2_lcdm, "k--", lw=1.6, label=r"$\Lambda$CDM ($\chi^2(k_*\!\to\!\infty)=1.04$, $\min=1.04$)")

# Indicative one-sided Delta chi2 = 2.71 thresholds (diagonal variance errors)
ax1.axvline(0.692, color="red", linestyle=":", lw=1.4, label=r"Early-RBIC ($\Delta\chi^2=2.71$): $k_* > 1.44$ $h$/Mpc (indicative)")
ax1.axvline(0.515, color="black", linestyle="-.", lw=1.2, alpha=0.75, label=r"$\Lambda$CDM ($\Delta\chi^2=2.71$): $k_* > 1.94$ $h$/Mpc (indicative)")
ax1.axhline(0.9252 + 2.71, color="gray", linestyle="--", lw=0.9, alpha=0.5)

ax1.set_xlabel(r"Jeans Cutoff Scale $k_*^{-1}$ [$h^{-1}$ Mpc]", fontsize=11)
ax1.set_ylabel(r"$\chi^2_{\mathrm{KiDS}}$ (HMCode 2020)", fontsize=11)
ax1.set_title(r"(a) KiDS-Legacy DR5 $\chi^2$ vs $k_*^{-1}$ (Eq. 4.1)", fontsize=11, fontweight="bold")
ax1.legend(fontsize=7.8, loc="upper left", framealpha=0.92)
ax1.grid(True, alpha=0.3)
ax1.set_xlim(0.0, 2.5)
ax1.set_ylim(0.0, 45.0)

# Panel b: Joint H0 - S8 Plane
ax2.axvspan(73.04 - 1.04, 73.04 + 1.04, color="green", alpha=0.15, label=r"SH0ES ($H_0 = 73.04 \pm 1.04$)")
# Asymmetric KiDS-Legacy band: 0.815 +0.016 / -0.021 -> [0.794, 0.831]
ax2.axhspan(0.815 - 0.021, 0.815 + 0.016, color="blue", alpha=0.15,
            label=r"KiDS-Legacy ($S_8 = 0.815^{+0.016}_{-0.021}$)")

ax2.scatter([67.36], [0.832], color="purple", marker="o", s=60, label=r"Planck 2018 $\Lambda$CDM")
ax2.errorbar([71.52], [0.8311], xerr=[0.80], yerr=[0.0111], fmt="r*", markersize=11, capsize=4,
             label=r"Early-RBIC MCMC ($1.0\sigma$ offset)")

ax2.set_xlim(65, 76)
ax2.set_ylim(0.76, 0.87)
ax2.set_xlabel(r"$H_0$ [$\mathrm{km\,s^{-1}\,Mpc^{-1}}$]", fontsize=11)
ax2.set_ylabel(r"$S_8 = \sigma_8 \sqrt{\Omega_m / 0.3}$", fontsize=11)
ax2.set_title(r"(b) Concordance in $H_0$ and $S_8$", fontsize=11, fontweight="bold")
ax2.legend(fontsize=8.2, loc="lower left", framealpha=0.92)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(r"D:\research\RBIC_Overleaf_Uploads\Paper4_Hubble\fig3_h0_s8_bridge_kids.png", dpi=300)
plt.close()
print("Saved exact squared calibrated fig3_h0_s8_bridge_kids.png")
