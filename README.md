# Relativistic Bose Interval Cosmology (RBIC): MMT–BEC Unification & Astrophysics Repository

This open-science repository contains the canonical manuscripts, theoretical derivations, `CAMB` / `Cobaya` MCMC pipelines, data vectors, and reproducibility scripts for the **Modified Measure Theory – Bose–Einstein Condensate (MMT–BEC)** and **Relativistic Bose Interval Cosmology (RBIC)** research program.

> **Note on Terminology & Structure:** All active manuscripts use the unified **MMT–BEC / Pre-Recombination Sound-Horizon Reduction / Torsional Drag** formulation. Earlier exploratory drafts (`Paper1`–`Paper3`, `Paper6`, `Paper7_XRISM_Torsion`) have been moved to [`papers/_legacy_archive/`](papers/_legacy_archive/) to avoid confusion.

---

## 📂 Active Canonical Papers (`papers/`)

| Directory | Target Journal | Scope & Core Contribution |
| :--- | :--- | :--- |
| [`papers/RBIC_Foundations_PDU_R2/`](papers/RBIC_Foundations_PDU_R2/) | *Physics of the Dark Universe* (R2) | Core MMT–BEC unified action, Boltzmann damping $\exp[-\xi_{\rm RB}(E-1)]$, nonlinear `HMCode 2020` matter power spectrum, and KiDS-Legacy DR5 shear concordance. |
| [`papers/Paper4_Hubble_Tension_JCAP/`](papers/Paper4_Hubble_Tension_JCAP/) | *JCAP* | Pre-recombination sound-horizon reduction ($r_{\rm drag}$) and $H_0$–$S_8$ bridge with converged extended-$z_c$ (`z_c ∈ [1500, 15000]`) `Cobaya` MCMC posteriors and 2025–2026 distance-ladder benchmarks (`H0DN 2026`, `CCHP 2025`, `JWST SN H0pe`). |
| [`papers/Paper7_DarkUniverse_PDU_R1/`](papers/Paper7_DarkUniverse_PDU_R1/) | *Physics of the Dark Universe* (R1) | Ghost-free Poincaré Gauge Theory (PGT) Torsional Drag for ICM non-thermal turbulence in **H1821+643** (`XRISM` / `Hitomi` calibration: $\alpha_{T,0}=553^{+107}_{-108}$, $\lambda_{\rm thresh}=0.01$). |
| [`papers/Paper8_DualAGN_Torsion/`](papers/Paper8_DualAGN_Torsion/) | *Standalone Proof Paper* | Blind, zero-free-parameter test of Paper 7's Torsional Drag law and Paper 4's BEC soliton core bound on the $z=3.273$, $175\;\mathrm{pc}$ compact dual AGN lens **MG B2016+112** (`Chandra` 175 ks + VLT/`MUSE`). |
| [`papers/_legacy_archive/`](papers/_legacy_archive/) | *Historical Archive* | Superseded early drafts (`Paper1`–`Paper3`, `Paper6`, `Paper7_XRISM_Torsion`, `Compiled_Final_PDFs`). |

---

## 🗂️ Repository Layout

- **`papers/`** — Clean LaTeX source packages for the 4 active canonical papers (+ `_legacy_archive/`).
- **`code/`** — Reproducible `Cobaya` + `CAMB` (`AxionEffectiveFluid`, `HMCode 2020`) MCMC pipelines (`mcmc_pipelines/`), analysis & theory modules (`data_analysis/`, `theory_engine/`), and publication plotting scripts (`plotting_and_figures/`).
- **`data/`** — `Cobaya` MCMC chains & minimizer outputs (`chains_and_posteriors/`), KiDS-Legacy DR5 summary vector (`kids_legacy_summary.npz`), DESI DR2 BAO, Pantheon+ STAT+SYS, and validation tables (`observational_data/`, `validation_tables/`).
- **`figures/`** — High-resolution publication plots (`foundations_figures/`, `paper4_figures/`, `fig4_early_rbic_mcmc_triangle.png`, `fig_paper8_mgb2016_torsion_bec.png`).
- **`theory_framework/`** — Extended theoretical monograph drafts and book-generation scripts.
- **`interactive_lab_site_specs/`** — Complete prompt (`AI_STUDIO_WEBSITE_PROMPT.md`) for the interactive 3D RBIC Astrophysics Virtual Lab.

---

## 📊 Key Validated Results

### 1. Pre-Recombination Sound-Horizon Reduction & Shear Concordance (`Paper4_Hubble_Tension_JCAP`)
Extended-prior `Cobaya` MCMC (`z_c ∈ [1500, 15000]`, Planck 2018 + DESI DR2 BAO + Pantheon+ STAT+SYS):
- **With SH0ES ($16{,}626$ accepted steps):** $H_0 = 71.55 \pm 0.83\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $r_{\rm drag} = 141.51 \pm 1.56\;\mathrm{Mpc}$, $f_{\rm EDE}(z_c) = 0.0609 \pm 0.0153$, $z_c = 5662 \pm 896$ ($\log_{10} a_c = -3.748 \pm 0.067$), $S_{8,\rm lin} = 0.8308 \pm 0.0109$ ($1.0\sigma$ from KiDS-Legacy DR5).
- **Without SH0ES ($15{,}000$ accepted steps):** $H_0 = 69.55 \pm 0.91\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $r_{\rm drag} = 145.05 \pm 1.68\;\mathrm{Mpc}$, $f_{\rm EDE} < 0.0570$ ($95\%$ CL), $S_8 = 0.8192 \pm 0.0103$ (consistent with `H0DN 2026`, `CCHP 2025`, and `JWST SN H0pe 2025`).

### 2. Blind High-$z$ Dual AGN Torsional Drag Proof (`Paper8_DualAGN_Torsion`)
Testing the H1821+643-calibrated PGT Torsional Drag law ($\alpha_{T,0} = 553^{+107}_{-108}$, $\lambda_{\rm thresh} = 0.01$) with zero free parameters on the $z=3.273$, $175\;\mathrm{pc}$ dual AGN lens **MG B2016+112**:
- Accounts for the $3\times$ narrow $\mathrm{C\,\textsc{iv}}$ velocity dispersion drop between Source 2 (images A/B: $197\text{--}253\;\mathrm{km\,s^{-1}}$ at $R_{\rm eff} \approx 2\text{--}19\;\mathrm{pc}$) and caustic-magnified Source 1 (image C, $\mu_C \sim 350$: $74 \pm 16\;\mathrm{km\,s^{-1}}$ at $R_{\rm eff} \approx 111\;\mathrm{pc}$) alongside sub-parsec broad $\mathrm{C\,\textsc{iv}}$ kinematics ($\sim 600\;\mathrm{km\,s^{-1}}$ at $R \sim 0.05\;\mathrm{pc}$).
- Soliton core stalling ($r_c \ll 175\;\mathrm{pc}$ for $t_{\rm df} \approx 56.9\;\mathrm{Myr}$) enforces $m_{\rm BEC} \gtrsim 2 \times 10^{-20}\;\mathrm{eV}$ for pure BEC dark matter or $f_{\rm BEC} \lesssim 0.05$ for mixed condensates, agreeing independently with Lyman-$\alpha$ and Paper 4 shear bounds.
