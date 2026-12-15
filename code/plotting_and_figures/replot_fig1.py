import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Fix Fig 1 (remove 'vs.\' backslash)
OUT_DIR = r"D:\research\RBIC_Overleaf_Uploads\Paper4_Hubble"
zts = np.array([0.02, 0.03, 0.04, 0.05, 0.07, 0.10, 0.15, 0.20, 0.25])
dmbs = np.array([0.0397, -0.0057, 0.0163, 0.0063, 0.0041, 0.0057, 0.0055, -0.0022, -0.0074])
errs = np.array([0.0191, 0.0126, 0.0116, 0.0112, 0.0109, 0.0105, 0.0095, 0.0089, 0.0091])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
ax1.errorbar(zts, dmbs, yerr=errs, fmt="o-", color="#1f77b4", capsize=3, label=r"Hubble-flow $M_B$ step ($z_{\rm HD}>0.01$)")
ax1.axhspan(0.19046 - 0.02975, 0.19046 + 0.02975, color="#d62728", alpha=0.22, label=r"Rung-2 Calibrator Offset ($+0.1905\pm0.0298$ mag, $6.40\sigma$)")
ax1.axhline(0.19046, color="#d62728", ls="--", lw=1.4)
ax1.axhline(0.0, color="gray", ls=":", lw=1.0)
ax1.set_xscale("log")
ax1.set_xlabel(r"Transition Redshift $z_t$")
ax1.set_ylabel(r"$\Delta M_B$ [mag]")
ax1.set_title(r"(a) Pantheon+SH0ES Step Scan (Full STAT+SYS Cov)", fontweight="bold")
ax1.set_ylim(-0.04, 0.25)
ax1.legend(loc="center right", frameon=True, fontsize=8.5)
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
ax2.set_ylabel(r"Information Criterion vs. Baseline")
ax2.set_title(r"(b) Local Mechanisms vs. Rung-2 Offset", fontweight="bold")
ax2.legend(loc="lower left", frameon=True, fontsize=8.5)
ax2.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}\\fig1_pantheon_dipole_mb_audit.png", dpi=300)
plt.close()
print("Saved clean fig1_pantheon_dipole_mb_audit.png")
