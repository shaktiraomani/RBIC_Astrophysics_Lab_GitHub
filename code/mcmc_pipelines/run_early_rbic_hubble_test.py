"""
Real Cobaya bobyqa minimization test for Early-RBIC (AxionEffectiveFluid, n=3 -> w_n=0.5)
vs flat LCDM on:
  Suite 1 (no SH0ES): Planck 2018 TT/TE/EE (lite) + Lensing + DESI DR2 BAO + Pantheon+
  Suite 2 (with SH0ES): Same + Gaussian prior H0 = 73.04 +/- 1.04 km/s/Mpc

Saves exact per-likelihood chi2_min, Delta chi2, Delta AIC, Delta BIC, H0, rdrag, Om, sigma8, S8
to D:\\research\\RBIC_Perturbations\\chains\\early_rbic_hubble_minimizer.json.
"""

import os
import json
import numpy as np
from scipy.stats import chi2 as chi2_dist, norm
from cobaya.run import run

os.chdir(r"D:\research\RBIC_Perturbations")
OUT_DIR = r"D:\research\RBIC_Perturbations\chains"
PACKAGES = r"D:\research\cobaya_packages"

BASE_LIKELIHOODS = {
    "planck_2018_lowl.TT": None,
    "planck_2018_lowl.EE": None,
    "planck_2018_highl_plik.TTTEEE_lite_native": None,
    "planck_2018_lensing.native": None,
    "bao.desi_dr2": None,
    "sn.pantheonplus": None,
}

SHOES_LIKELIHOOD = {
    "sh0es_h0": {
        "external": "lambda H0: -0.5 * ((H0 - 73.04) / 1.04) ** 2",
        "requires": ["H0"],
    }
}


def make_params(early=False, shoes=False):
    h0_ref = 71.5 if (early and shoes) else (69.5 if early else 68.0)
    omc_ref = 0.128 if (early and shoes) else (0.123 if early else 0.118)
    params = {
        "H0": {"prior": {"min": 60, "max": 80}, "ref": h0_ref, "proposal": 0.4, "latex": "H_0"},
        "ombh2": {"prior": {"min": 0.019, "max": 0.025}, "ref": 0.0225, "proposal": 0.0001},
        "omch2": {"prior": {"min": 0.09, "max": 0.16}, "ref": omc_ref, "proposal": 0.001},
        "tau": {"prior": {"min": 0.02, "max": 0.12}, "ref": 0.056, "proposal": 0.004},
        "logA": {"prior": {"min": 2.5, "max": 3.5}, "ref": 3.05, "proposal": 0.01, "drop": True},
        "As": {"value": "lambda logA: 1e-10*np.exp(logA)"},
        "ns": {"prior": {"min": 0.90, "max": 1.05}, "ref": 0.985 if early else 0.968, "proposal": 0.003},
        "A_planck": {"prior": {"dist": "norm", "loc": 1.0, "scale": 0.0025}, "ref": 1.0005, "proposal": 0.0005},
        "sigma8": None,
        "S8": {"derived": "lambda sigma8, omegam: sigma8 * np.sqrt(omegam / 0.3)"},
        "rdrag": None,
        "omegam": None,
    }
    if early:
        params["fde_zc"] = {"prior": {"min": 0.0, "max": 0.18}, "ref": 0.09 if shoes else 0.04, "proposal": 0.01}
        params["zc"] = {"prior": {"min": 1500.0, "max": 6500.0}, "ref": 3500.0, "proposal": 200.0}
    return params


def make_info(name, early=False, shoes=False, max_evals=260):
    theory_extra = {"lens_potential_accuracy": 1}
    if early:
        theory_extra["dark_energy_model"] = "AxionEffectiveFluid"
        theory_extra["w_n"] = 0.5
        theory_extra["theta_i"] = 2.8
    likes = dict(BASE_LIKELIHOODS)
    if shoes:
        likes.update(SHOES_LIKELIHOOD)
    return {
        "theory": {"camb": {"extra_args": theory_extra}},
        "params": make_params(early=early, shoes=shoes),
        "likelihood": likes,
        "sampler": {
            "minimize": {
                "method": "bobyqa",
                "override_bobyqa": {"rhobeg": 0.05, "rhoend": 1e-4},
                "max_evals": max_evals,
            }
        },
        "output": os.path.join(OUT_DIR, name),
        "packages_path": PACKAGES,
    }


def extract_row(prod):
    row = prod.minimum.data.iloc[0].to_dict()
    return {k: float(v) for k, v in row.items() if isinstance(v, (int, float, np.floating))}


def sig_2dof(dchi2):
    if dchi2 >= 0:
        return 0.0, 1.0
    p = float(chi2_dist.sf(-dchi2, df=2))
    s = float(norm.isf(p / 2.0))
    return s, p


results = {}
for suite, use_shoes, n_eff in [("no_shoes", False, 2283), ("with_shoes", True, 2284)]:
    print(f"\n==================== SUITE: {suite} ====================", flush=True)
    _, prod_l = run(make_info(f"min_hubble_lcdm_{suite}", early=False, shoes=use_shoes, max_evals=220), force=True)
    rl = extract_row(prod_l)
    print(f"[LCDM {suite}] chi2={rl['chi2']:.3f}, H0={rl['H0']:.2f}, rdrag={rl['rdrag']:.2f}, Om={rl['omegam']:.4f}, S8={rl['S8']:.4f}", flush=True)

    _, prod_e = run(make_info(f"min_hubble_early_{suite}", early=True, shoes=use_shoes, max_evals=320), force=True)
    re_ = extract_row(prod_e)
    dchi2 = re_["chi2"] - rl["chi2"]
    daic = dchi2 + 2.0 * 2
    dbic = dchi2 + 2.0 * np.log(n_eff)
    sig, pval = sig_2dof(dchi2)
    print(f"[Early-RBIC {suite}] chi2={re_['chi2']:.3f}, H0={re_['H0']:.2f}, rdrag={re_['rdrag']:.2f}, fde={re_['fde_zc']:.4f}, zc={re_['zc']:.1f}, Om={re_['omegam']:.4f}, S8={re_['S8']:.4f}", flush=True)
    print(f"[DIFF {suite}] dchi2={dchi2:+.3f} ({sig:.2f} sigma, p={pval:.4g}), dAIC={daic:+.2f}, dBIC={dbic:+.2f}", flush=True)

    results[suite] = {
        "N_eff": n_eff,
        "lcdm": rl,
        "early_rbic": re_,
        "dchi2": dchi2,
        "sigma_2dof": sig,
        "p_2dof": pval,
        "dAIC": daic,
        "dBIC": dbic,
    }

out_path = os.path.join(OUT_DIR, "early_rbic_hubble_minimizer.json")
with open(out_path, "w") as f:
    json.dump(results, f, indent=2)
print(f"\nSaved {out_path}!", flush=True)
