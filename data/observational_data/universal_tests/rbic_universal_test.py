"""
RBIC Universal Formula Test
============================
Tests the RBIC velocity dispersion formula against ALL available
XRISM-observed clusters (not just H1821+643).

Formula (Eq. 11 of Mani 2026):
    sigma_v = alpha_T * sqrt(kT / (mu * m_p)) * sqrt(r_s / R)

Where:
    alpha_T = 408 (calibrated from H1821+643 ONLY - fixed for all tests)
    r_s     = 2 * G * M_BH / c^2  (Schwarzschild radius)
    kT      = ICM temperature in keV
    R       = measurement radius in kpc
    mu      = 0.6 (mean molecular weight for ionized plasma)

If RBIC is universal, alpha_T = 408 should predict sigma_v correctly
for ALL clusters without any re-fitting!
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ─── PHYSICAL CONSTANTS ──────────────────────────────────────────────────────
G        = 6.674e-8    # cm^3 g^-1 s^-2
c        = 2.998e10    # cm/s
m_p      = 1.673e-24   # g
mu       = 0.6         # mean molecular weight
keV2erg  = 1.602e-9    # 1 keV in erg
kpc2cm   = 3.086e21    # 1 kpc in cm
Msun2g   = 1.989e33    # 1 solar mass in g
km2cm    = 1.0e5       # 1 km in cm

# ─── CALIBRATED CONSTANT (FROM H1821+643 ONLY) ───────────────────────────────
alpha_T = 408.0

# ─── CLUSTER DATABASE (ALL FROM PUBLISHED XRISM PAPERS) ─────────────────────
clusters = [
    # ── CALIBRATION POINT ────────────────────────────────────────────────────
    {
        "name"     : "H1821+643",
        "M_BH"     : 3.0e9,    # Msun  | Yamada+2026
        "kT"       : 8.0,      # keV   | Russell+2024
        "R"        : 50.0,     # kpc   | Yamada+2026
        "sigma_obs": 281.0,    # km/s  | XRISM Yamada+2026
        "err_p"    : 26.0,
        "err_m"    : 29.0,
        "type"     : "calibration",
        "ref"      : "Yamada+2026"
    },
    # ── QUASAR-MODE CLUSTERS (RBIC should MATCH) ─────────────────────────────
    {
        "name"     : "Perseus",
        "M_BH"     : 8.0e8,    # Msun  | Scharwachter+2013
        "kT"       : 6.79,     # keV   | ACCEPT Catalog
        "R"        : 60.0,     # kpc   | XRISM 2025 obs region
        "sigma_obs": 200.0,    # km/s  | XRISM+2025 (center)
        "err_p"    : 30.0,
        "err_m"    : 30.0,
        "type"     : "measurement",
        "ref"      : "Scharw./ACCEPT"
    },
    {
        "name"     : "A2029",
        "M_BH"     : 4.0e10,   # Msun  | Dullo+2017 (IC 1101)
        "kT"       : 7.38,     # keV   | ACCEPT Catalog
        "R"        : 80.0,     # kpc   | Audard+2025
        "sigma_obs": 169.0,    # km/s  | XRISM Audard+2025
        "err_p"    : 10.0,
        "err_m"    : 10.0,
        "type"     : "measurement",
        "ref"      : "Dullo/ACCEPT"
    },
    {
        "name"     : "A1795",
        "M_BH"     : 1.0e9,    # Msun  | Standard Relation
        "kT"       : 7.80,     # keV   | ACCEPT Catalog
        "R"        : 60.0,     # kpc   | Sarkar+2026 core
        "sigma_obs": 114.0,    # km/s  | XRISM Sarkar+2026 core
        "err_p"    : 11.0,
        "err_m"    : 11.0,
        "type"     : "measurement",
        "ref"      : "ACCEPT"
    },
    {
        "name"     : "A2199",
        "M_BH"     : 28.4e9,   # Msun  | Dynamical (NGC 6166)
        "kT"       : 4.14,     # keV   | ACCEPT Catalog
        "R"        : 60.0,     # kpc   | Assumed XRISM core
        "sigma_obs": 100.0,    # km/s  | XRISM Suda+2026
        "err_p"    : 10.0,
        "err_m"    : 10.0,
        "type"     : "measurement",
        "ref"      : "Suda+2026"
    },
    # ── JET-MODE AGN (RBIC predicts MISMATCH — different physics) ────────────
    {
        "name"     : "M87 [jet]",
        "M_BH"     : 6.5e9,    # Msun  | EHT 2019
        "kT"       : 2.5,      # keV   | ACCEPT Catalog
        "R"        : 20.0,     # kpc   | Simionescu+2026
        "sigma_obs": 120.0,    # km/s  | XRISM Simionescu+2026
        "err_p"    : 30.0,
        "err_m"    : 30.0,
        "type"     : "jet_mode",
        "ref"      : "EHT/ACCEPT"
    },
]

# ─── RBIC PREDICTION FUNCTION ────────────────────────────────────────────────
def rbic_predict(M_BH_msun, kT_keV, R_kpc, alpha_T=408.0):
    """Predict ICM velocity dispersion from RBIC formula (Eq. 11 of Mani 2026):
    sigma_v = sqrt( 2 * alpha_T * (kT/(mu*m_p)) * sqrt(r_s/R) )
    """
    M_BH   = M_BH_msun * Msun2g
    r_s    = 2.0 * G * M_BH / c**2          # cm
    kT_erg = kT_keV * keV2erg               # erg
    R_cm   = R_kpc * kpc2cm                 # cm
    # CORRECT formula from paper (Section V, Eq.11):
    sigma_cgs = np.sqrt(2.0 * alpha_T * (kT_erg / (mu * m_p)) * np.sqrt(r_s / R_cm))
    return sigma_cgs / km2cm                # km/s


# ─── RUN TESTS ───────────────────────────────────────────────────────────────
print()
print("=" * 75)
print("  RBIC UNIVERSAL FORMULA TEST  (alpha_T = 408, fixed from H1821+643)")
print("=" * 75)
print(f"{'Cluster':<18} {'M_BH':>10} {'kT':>6} {'R':>7} "
      f"{'sigma_pred':>12} {'sigma_obs':>12} {'Residual':>10}  Status")
print("-" * 75)

results = []
for cl in clusters:
    pred = rbic_predict(cl["M_BH"], cl["kT"], cl["R"], alpha_T)
    obs  = cl["sigma_obs"]
    ref  = cl["ref"]

    if cl["type"] == "upper_limit":
        status = f"UL: pred < {cl['err_p']:.0f}? {'YES' if pred < cl['err_p'] else 'NO'}"
        residual = "-"
    elif cl["type"] == "calibration":
        resid = (pred - obs) / obs * 100
        status = "CALIBRATION POINT"
        residual = f"{resid:+.1f}%"
    else:
        resid = (pred - obs) / obs * 100
        within = abs(pred - obs) <= max(cl["err_p"], cl["err_m"]) * 2
        status = "MATCH" if within else "MISMATCH"
        residual = f"{resid:+.1f}%"

    print(f"{cl['name']:<18} {cl['M_BH']/1e9:>8.1f}e9 {cl['kT']:>5.1f} "
          f"{cl['R']:>6.0f} {pred:>10.1f}  {obs:>10.1f}   {str(residual):>8}  {status}")
    results.append({**cl, "predicted": pred})

print("=" * 75)

# ─── PLOT ────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 7))

colors = {"calibration": "#FFD700", "measurement": "#00C9FF", "upper_limit": "#FF6B6B", "jet_mode": "#FF9F43"}

for r in results:
    pred = r["predicted"]
    obs  = r["sigma_obs"]

    if r["type"] == "upper_limit":
        ax.annotate("", xy=(pred, r["err_p"]),
                    xytext=(pred, r["err_p"] * 1.5),
                    arrowprops=dict(arrowstyle="->", color="#FF6B6B", lw=2))
        ax.scatter(pred, r["err_p"], marker="v", s=150,
                   color="#FF6B6B", zorder=5, label=r["name"])
        ax.text(pred + 2, r["err_p"] * 1.05, f"UL\n{r['name']}", fontsize=8,
                color="#FF6B6B", ha="left")
    else:
        ax.errorbar(pred, obs,
                    yerr=[[r["err_m"]], [r["err_p"]]],
                    fmt="o", ms=12, color=colors[r["type"]],
                    ecolor="white", elinewidth=2, capsize=5,
                    zorder=5)
        ax.text(pred + 2, obs + 3, r["name"], fontsize=9,
                color="white", fontweight="bold")

# Perfect prediction line
lim = 400
ax.plot([0, lim], [0, lim], "--", color="white", alpha=0.4, lw=1.5,
        label="Perfect prediction")
ax.fill_between([0, lim], [0, lim * 0.7], [0, lim * 1.3],
                color="white", alpha=0.05, label="±30% band")

ax.set_xlim(0, lim)
ax.set_ylim(0, lim)
ax.set_xlabel(r"RBIC Predicted $\sigma_v$ (km s$^{-1}$)", fontsize=13, color="white")
ax.set_ylabel(r"XRISM Observed $\sigma_v$ (km s$^{-1}$)", fontsize=13, color="white")
ax.set_title(r"RBIC Universal Test: $\sigma_v = \alpha_T \sqrt{k_BT/\mu m_p}\,(r_s/R)^{1/4}$"
             "\n" + r"Single calibration: $\alpha_T = 408$ from H1821+643 only",
             fontsize=12, color="white", pad=12)

ax.set_facecolor("#0d1b2a")
fig.patch.set_facecolor("#0d1b2a")
ax.tick_params(colors="white")
ax.spines[["top", "right", "bottom", "left"]].set_edgecolor("#444")

legend_elements = [
    mpatches.Patch(color="#FFD700", label="Calibration (H1821+643)"),
    mpatches.Patch(color="#00C9FF", label="XRISM Measurement (blind test)"),
    mpatches.Patch(color="#FF6B6B", label="Upper Limit (dormant AGN)"),
]
ax.legend(handles=legend_elements, facecolor="#1a2a3a", labelcolor="white",
          fontsize=10, loc="upper left")

plt.tight_layout()
out_path = r"D:\research\RBIC_Universal_Tests\results\rbic_universal_test.png"
plt.savefig(out_path, dpi=150, bbox_inches="tight", facecolor="#0d1b2a")
plt.close()
print(f"\n  Plot saved: {out_path}")
print("\n  Add more clusters to the 'clusters' list as new XRISM data comes!")
print("=" * 75)
