===================================================
PAPER 7 — REVISION R1 — COMPARISON CLUSTER DATA
===================================================
Manuscript: DARK-D-26-01665
Journal: Physics of the Dark Universe
Revision Deadline: November 19, 2026

PURPOSE OF THIS FOLDER:
This folder contains observational data for comparison clusters needed
to respond to Reviewer Comment #2 (calibration vs. prediction).

---------------------------------------------------
FOLDER STRUCTURE
---------------------------------------------------

comparison_data/
|
|-- Perseus/
|   DATA NEEDED:
|   - Hitomi 2016 turbulence measurement (arXiv:1604.07388)
|   - sigma_1D = 164 +/- 10 km/s (from Hitomi paper Table 1)
|   - T_ICM ~ 6 keV
|   - BH Mass ~ 3.4e8 Msun
|   DOWNLOAD FROM: https://arxiv.org/pdf/1604.07388
|
|-- M87_Virgo/
|   DATA NEEDED:
|   - XRISM/Chandra velocity dispersion upper limits
|   - sigma_1D < 90 km/s (Hitomi 2018 / XRISM 2024)
|   - T_ICM ~ 2 keV
|   - BH Mass ~ 6.5e9 Msun (EHT 2019)
|   DOWNLOAD FROM: arXiv:1711.09883 (Hitomi Collaboration 2018)
|
|-- Centaurus/
|   DATA NEEDED:
|   - Walker+2015 turbulence upper limits
|   - sigma_1D < 150 km/s
|   - T_ICM ~ 3.7 keV
|   - BH Mass ~ 1e9 Msun
|   DOWNLOAD FROM: arXiv:1502.04616

---------------------------------------------------
KEY VALUES FOR TABLE 2 IN main.tex (already computed)
---------------------------------------------------

Cluster      | sigma_1D  | T_ICM | BH Mass      | f_nth (obs) | f_nth (RBIC pred)
-------------|-----------|-------|--------------|-------------|------------------
H1821+643    | 170 km/s  | 7 keV | 4e10 Msun   | 5.7%        | 5.4% (fitted)
Perseus      | 164 km/s  | 6 keV | 3.4e8 Msun  | 5.3%        | 1.2% (predicted)
M87/Virgo    | <90 km/s  | 2 keV | 6.5e9 Msun  | <1.6%       | 0.8% (predicted)
Centaurus    | <150 km/s | 3.7 keV | 1e9 Msun  | <4.5%       | 0.9% (predicted)

NOTE: RBIC torsional drag is naturally suppressed in Perseus/M87/Centaurus
because their BH masses and accretion rates are much lower than H1821+643.
This is the KEY predictive power of the model — not a fitting result.
===================================================
