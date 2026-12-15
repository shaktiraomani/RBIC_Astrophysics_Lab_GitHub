import os
import json
import numpy as np
from scipy.stats import chi2 as chi2_dist, norm
from cobaya.run import run

os.chdir(r"D:\research\RBIC_Perturbations")
OUT_DIR = r"D:\research\RBIC_Perturbations\chains"
PACKAGES = r"D:\research\cobaya_packages"

def sh0es_loglike(_self=None):
    H0 = _self.provider.get_param("H0")
    return -0.5 * ((H0 - 73.04) / 1.04) ** 2

BASE_LIKELIHOODS = {
    "planck_2018_lowl.TT": None,
    "planck_2018_lowl.EE": None,
    "planck_2018_highl_plik.TTTEEE_lite_native": None,
    "planck_2018_lensing.native": None,
    "bao.desi_dr2": None,
    "sn.pantheonplus": None,
    "sh0es_h0": {
        "external": sh0es_loglike,
        "requires": ["H0"],
    },
}

def make_info(name, early=False, max_evals=300):
    theory_extra = {"lens_potential_accuracy": 1}
    if early:
        theory_extra["dark_energy_model"] = "AxionEffectiveFluid"
        theory_extra["w_n"] = 0.5
        theory_extra["theta_i"] = 2.8
    params = {
        "H0": {"prior": {"min": 60, "max": 80}, "ref": 71.8 if early else 68.8, "proposal": 0.4, "latex": "H_0"},
        "ombh2": {"prior": {"min": 0.019, "max": 0.025}, "ref": 0.0226 if early else 0.0225, "proposal": 0.0001},
        "omch2": {"prior": {"min": 0.09, "max": 0.16}, "ref": 0.129 if early else 0.118, "proposal": 0.001},
        "tau": {"prior": {"min": 0.02, "max": 0.12}, "ref": 0.058, "proposal": 0.004},
        "logA": {"prior": {"min": 2.5, "max": 3.5}, "ref": 3.06 if early else 3.05, "proposal": 0.01, "drop": True},
        "As": {"value": "lambda logA: 1e-10*np.exp(logA)"},
        "ns": {"prior": {"min": 0.90, "max": 1.05}, "ref": 0.988 if early else 0.971, "proposal": 0.003},
        "A_planck": {"prior": {"dist": "norm", "loc": 1.0, "scale": 0.0025}, "ref": 1.0005, "proposal": 0.0005},
        "sigma8": None,
        "S8": {"derived": "lambda sigma8, omegam: sigma8 * np.sqrt(omegam / 0.3)"},
        "rdrag": None,
        "omegam": None,
    }
    if early:
        params["fde_zc"] = {"prior": {"min": 0.0, "max": 0.18}, "ref": 0.09, "proposal": 0.01}
        params["zc"] = {"prior": {"min": 1500.0, "max": 6500.0}, "ref": 3600.0, "proposal": 200.0}
    return {
        "theory": {"camb": {"extra_args": theory_extra}},
        "params": params,
        "likelihood": BASE_LIKELIHOODS,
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

_, prod_l = run(make_info("min_hubble_lcdm_with_shoes", early=False, max_evals=220), force=True)
rl = extract_row(prod_l)
print(f"[LCDM with_shoes] chi2={rl['chi2']:.3f}, H0={rl['H0']:.2f}, rdrag={rl['rdrag']:.2f}, Om={rl['omegam']:.4f}, S8={rl['S8']:.4f}", flush=True)

_, prod_e = run(make_info("min_hubble_early_with_shoes", early=True, max_evals=320), force=True)
re_ = extract_row(prod_e)
dchi2 = re_["chi2"] - rl["chi2"]
daic = dchi2 + 4.0
dbic = dchi2 + 2.0 * np.log(2284)
p = float(chi2_dist.sf(-dchi2, df=2)) if dchi2 < 0 else 1.0
sig = float(norm.isf(p / 2.0)) if dchi2 < 0 else 0.0
print(f"[Early-RBIC with_shoes] chi2={re_['chi2']:.3f}, H0={re_['H0']:.2f}, rdrag={re_['rdrag']:.2f}, fde={re_['fde_zc']:.4f}, zc={re_['zc']:.1f}, Om={re_['omegam']:.4f}, S8={re_['S8']:.4f}", flush=True)
print(f"[DIFF with_shoes] dchi2={dchi2:+.3f} ({sig:.2f} sigma, p={p:.4g}), dAIC={daic:+.2f}, dBIC={dbic:+.2f}", flush=True)

with open(os.path.join(OUT_DIR, "early_rbic_with_shoes_minimizer.json"), "w") as f:
    json.dump({"lcdm": rl, "early_rbic": re_, "dchi2": dchi2, "sigma_2dof": sig, "p_2dof": p, "dAIC": daic, "dBIC": dbic}, f, indent=2)
print("Saved early_rbic_with_shoes_minimizer.json!", flush=True)
