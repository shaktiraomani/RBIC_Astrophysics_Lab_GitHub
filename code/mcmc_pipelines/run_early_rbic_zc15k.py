"""
Production Cobaya MCMC Chain Runner for Early-RBIC (+ SH0ES) with Extended z_c Prior [1500, 15000]
"""

import os
import numpy as np
from cobaya.run import run

os.chdir(r"D:\research\RBIC_Perturbations")
OUT_DIR = r"D:\research\RBIC_Perturbations\chains"
PACKAGES = r"D:\research\cobaya_packages"
COVMAT_PATH = os.path.join(OUT_DIR, "early_rbic_with_shoes.covmat")

def sh0es_loglike(_self=None):
    H0 = _self.provider.get_param("H0")
    return -0.5 * ((H0 - 73.04) / 1.04) ** 2

info = {
    "theory": {
        "camb": {
            "extra_args": {
                "lens_potential_accuracy": 1,
                "dark_energy_model": "AxionEffectiveFluid",
                "w_n": 0.5,
                "theta_i": 2.8,
            }
        }
    },
    "params": {
        "H0": {
            "prior": {"min": 62.0, "max": 79.0},
            "ref": {"dist": "norm", "loc": 71.52, "scale": 0.35},
            "proposal": 0.25,
            "latex": r"H_0",
        },
        "ombh2": {
            "prior": {"min": 0.020, "max": 0.026},
            "ref": {"dist": "norm", "loc": 0.02282, "scale": 0.00015},
            "proposal": 0.00012,
            "latex": r"\Omega_b h^2",
        },
        "omch2": {
            "prior": {"min": 0.10, "max": 0.155},
            "ref": {"dist": "norm", "loc": 0.1294, "scale": 0.0012},
            "proposal": 0.0008,
            "latex": r"\Omega_c h^2",
        },
        "tau": {
            "prior": {"min": 0.02, "max": 0.10},
            "ref": {"dist": "norm", "loc": 0.0578, "scale": 0.006},
            "proposal": 0.004,
            "latex": r"\tau",
        },
        "logA": {
            "prior": {"min": 2.8, "max": 3.3},
            "ref": {"dist": "norm", "loc": 3.064, "scale": 0.015},
            "proposal": 0.012,
            "drop": True,
            "latex": r"\log(10^{10} A_s)",
        },
        "As": {
            "value": "lambda logA: 1e-10*np.exp(logA)",
            "latex": r"A_s",
        },
        "ns": {
            "prior": {"min": 0.92, "max": 1.04},
            "ref": {"dist": "norm", "loc": 0.989, "scale": 0.005},
            "proposal": 0.003,
            "latex": r"n_s",
        },
        "fde_zc": {
            "prior": {"min": 0.005, "max": 0.18},
            "ref": {"dist": "norm", "loc": 0.060, "scale": 0.012},
            "proposal": 0.008,
            "latex": r"f_{\rm EDE}(z_c)",
        },
        "zc": {
            "prior": {"min": 1500.0, "max": 15000.0},
            "ref": {"dist": "norm", "loc": 5400.0, "scale": 400.0},
            "proposal": 250.0,
            "latex": r"z_c",
        },
        "A_planck": {
            "prior": {"dist": "norm", "loc": 1.0, "scale": 0.0025},
            "ref": {"dist": "norm", "loc": 1.0015, "scale": 0.0005},
            "proposal": 0.0005,
            "latex": r"A_{\rm Planck}",
        },
        "sigma8": {"latex": r"\sigma_8"},
        "S8": {
            "derived": "lambda sigma8, omegam: sigma8 * np.sqrt(omegam / 0.3)",
            "latex": r"S_8",
        },
        "rdrag": {"latex": r"r_{\rm drag}\;[\mathrm{Mpc}]"},
        "omegam": {"latex": r"\Omega_m"},
    },
    "likelihood": {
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
    },
    "sampler": {
        "mcmc": {
            "burn_in": 100,
            "max_tries": 5000,
            "Rminus1_stop": 0.025,
            "Rminus1_cl_stop": 0.15,
            "max_samples": 25000,
            "output_every": "30s",
            "learn_proposal": True,
            "learn_every": "40d",
            **({"covmat": COVMAT_PATH} if os.path.exists(COVMAT_PATH) else {}),
        }
    },
    "output": os.path.join(OUT_DIR, "early_rbic_with_shoes_zc15k"),
    "packages_path": PACKAGES,
    "resume": True,
}

if __name__ == "__main__":
    lock = os.path.join(OUT_DIR, "early_rbic_with_shoes_zc15k.input.yaml.locked")
    if os.path.exists(lock):
        os.remove(lock)
    updated_info, sampler = run(info)
