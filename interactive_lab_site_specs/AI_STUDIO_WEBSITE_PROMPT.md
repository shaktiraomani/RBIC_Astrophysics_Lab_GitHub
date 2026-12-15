# RBIC AI Studio Web Platform Architecture & Design Prompt

Use this document with **Google AI Studio** to generate a complete, interactive, publication-grade **"RBIC Astrophysics Virtual Lab & Universe Explorer"** website.

---

## 🎯 Website Purpose & Vision
The **Relativistic Bose Interval Cosmology (RBIC) Virtual Lab** is an interactive open-science platform presenting the full **Modified Measure Theory–Bose–Einstein Condensate (MMT–BEC)** paradigm, pre-recombination sound-horizon reduction ($r_{\rm drag}$), cosmic shear concordance ($S_8$), quantum-torsional dynamics, and real-data MCMC posteriors.

*(Note: Use the current MMT–BEC & Pre-Recombination Sound-Horizon Reduction terminology throughout the site—do NOT use legacy "Ramanujan" framing or title the project merely around "Hubble tension".)*

---

## 🏗️ Core Site Architecture (Pages & Components)

### 1. `Home / Landing Canvas (Hero Page)`
- **Hero Title:** *Relativistic Bose Interval Cosmology (RBIC): MMT–BEC Unification, Pre-Recombination Sound-Horizon Reduction & Cosmic Shear Concordance*
- **Interactive Background:** 3D WebGL particle/condensate simulation showing the transition from the pre-recombination BEC phase ($z_c \sim 5600$) to late-time Boltzmann-damped dynamical dark energy ($\exp[-\xi_{\rm RB}(E-1)]$).
- **Key Metrics Bar:**
  - **Pre-Recombination $r_{\rm drag}$:** $147.2\;\mathrm{Mpc} \rightarrow 141.51 \pm 1.56\;\mathrm{Mpc}$ ($H_0 = 71.55 \pm 0.83\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$ with SH0ES; $69.55 \pm 0.91\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$ without SH0ES, $f_{\rm EDE} < 0.0570$ at $95\%$ CL)
  - **Cosmic Shear Concordance:** $S_{8,\rm lin} = 0.8308 \pm 0.0109$ ($1.0\sigma$ from KiDS-Legacy DR5 $0.815^{+0.016}_{-0.021}$)
  - **High-$z$ Dual AGN Torsional Drag:** Blind $\alpha_{T,0}=553$, $R^{-1/4}$ prediction confirmed on $z=3.273$, $175\;\mathrm{pc}$ compact dual AGN **MG B2016+112** (`Paper8_DualAGN_Torsion`)
  - **Late-Time MMT–BEC Fit:** $\Delta\chi^2 = -10.40$ (Pantheon+), $-19.56$ (DES-SN5YR), $-15.08$ (Union3)

### 2. `The RBIC Astrophysics Lab (Interactive Calculators & Simulators)`
- **Widget A: Pre-Recombination Sound-Horizon Simulator**
  - Sliders for $f_{\rm EDE}(z_c) \in [0.0, 0.12]$ and $z_c \in [1500, 15000]$.
  - Live readout of $r_{\rm drag}$ (Mpc) and inferred $H_0$ ($\mathrm{km\,s^{-1}\,Mpc^{-1}}$) against Planck 2018, DESI DR2 BAO, and SH0ES.
- **Widget B: BEC Jeans Cutoff & Small-Scale Shear Viewer ($k_\star$, $f_{\rm BEC}$)**
  - Interactive plot of $P_{\rm mixed}(k) = P_{\rm CDM}(k)\left[1 - f_{\rm BEC} + \frac{f_{\rm BEC}}{1 + (k/k_\star)^2}\right]^2$.
  - Real-time comparison with KiDS-Legacy DR5 shear variance ($\theta \in [0.25^\circ, 2.0^\circ]$) and physical Lyman-$\alpha$ bounds ($k_\star \gg 10\;h\,\mathrm{Mpc}^{-1}$ for $f_{\rm BEC}=1$; $f_{\rm BEC} \lesssim 0.02\text{–}0.05$).
- **Widget C: CMB Power Spectrum Residual Viewer**
  - Interactive plot of TT and EE residuals ($|\Delta C_\ell^{TT}/C_\ell^{TT}| \le 1.59\%$, $|\Delta C_\ell^{EE}/C_\ell^{EE}| \le 3.19\%$ for $\ell \ge 30$).

### 3. `Theory Engine & Mathematical Formulation`
- **Unified MMT–BEC Action Explorer:**
  $$\mathcal{S} = \int \Phi \left[ \frac{R(g,\Gamma)}{2\kappa^2} + L_m \right] d^4x + \int \sqrt{-g} \left[ -g^{\mu\nu}(\partial_\mu \Psi_I^*)(\partial_\nu \Psi_I) - V(|\Psi_I|) - \frac{\lambda_I}{4}|\Psi_I|^4 \right] d^4x$$
  with $\chi \equiv \Phi/\sqrt{-g} = |\Psi_I|^2/\rho_0$.
- **Equation Breakdown Accordion:**
  1. *Modified Measure Theory & Weyl-Type Conformal Coupling* (`RBIC_Foundations_PDU_R2`)
  2. *Quantum-Torsional Raychaudhuri Identity & Bounce Scale $\ell_{\rm bounce}$* (`RBIC_Foundations_PDU_R2` & `Paper7_DarkUniverse_PDU_R1`)
  3. *Horizon-Condensate Boltzmann Damping $\exp[-\xi_{\rm RB}(E-1)]$* (`RBIC_Foundations_PDU_R2`)
  4. *Pre-Recombination Sound-Horizon Reduction & Shear Concordance* (`Paper4_Hubble_Tension_JCAP`)
  5. *PGT Torsional Drag & Soliton Core Bounds in Compact Dual AGN MG B2016+112 ($z=3.273$)* (`Paper8_DualAGN_Torsion`)

### 4. `Data Vector & MCMC Chain Browser`
- Interactive Corner Plots & Posterior Summaries (`+SH0ES` and `no-SH0ES` extended $z_c \in [1500, 15000]$ runs).
- Downloadable datasets (`kids_legacy_summary.npz`, `weff_phantom_crossing.csv`, `mcmc_model_comparison.csv`).

### 5. `Publications & Code Repository`
- Direct links to LaTeX sources, compiled PDFs, and reproducible Python scripts (`CAMB` + `Cobaya` + `HMCode 2020`).

---

## 🎨 Design System
- **Color Palette:** Deep Space Dark (`#0B0F19`), Electric Cyan (`#00F2FE`), Quantum Violet (`#7F00FF`), Stellar Gold (`#FFD700`).
- **Typography:** Inter (UI), KaTeX (Equations), JetBrains Mono (Code).
