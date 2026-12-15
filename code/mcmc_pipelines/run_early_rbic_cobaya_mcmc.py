"""
Production Cobaya MCMC Chain Runner for Early-RBIC (+ SH0ES)
Full real data likelihoods:
  - Planck 2018 lowl TT + EE
  - Planck 2018 highl plik TTTEEE lite native
  - Planck 2018 lensing native
  - DESI DR2 BAO (13 distance ratios)
  - Pantheon+ Supernovae (full 1701x1701 STAT+SYS)
  - SH0ES H0 prior (73.04 +/- 1.04 km/s/Mpc)

Theory:
  - CAMB AxionEffectiveFluid (w_n=0.5, theta_i=2.8)
  - Parameters: H0, ombh2, omch2, tau, logA, ns, fde_zc, zc, A_planck
  - Derived: sigma8, S8, rdrag, omegam

Sampler:
  - Cobaya MCMC with R-1 stopping criteria
  - Writes to D:\\research\\RBIC_Perturbations\\chains\\early_rbic_mcmc.*
"""

import os
import sys
import numpy as np
import yaml
from cobaya.run import run

os.chdir(r"D:\research\RBIC_Perturbations")
OUT_DIR = r"D:\research\RBIC_Perturbations\chains"
PACKAGES = r"D:\research\cobaya_packages"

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
            "ref": {"dist": "norm", "loc": 71.59, "scale": 0.35},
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
            "prior": {"min": 0.005, "max": 0.16},
            "ref": {"dist": "norm", "loc": 0.063, "scale": 0.012},
            "proposal": 0.008,
            "latex": r"f_{\rm EDE}(z_c)",
        },
        "zc": {
            "prior": {"min": 2500.0, "max": 6500.0},
            "ref": {"dist": "norm", "loc": 4981.0, "scale": 250.0},
            "proposal": 150.0,
            "latex": r"z_c",
        },
        "A_planck": {
            "prior": {"dist": "norm", "loc": 1.0, "scale": 0.0025},
            "ref": {"dist": "norm", "loc": 1.0015, "scale": 0.0005},
            "proposal": 0.0005,
            "latex": r"A_{\rm Planck}",
        },
        "sigma8": {
            "latex": r"\sigma_8",
        },
        "S8": {
            "derived": "lambda sigma8, omegam: sigma8 * np.sqrt(omegam / 0.3)",
            "latex": r"S_8",
        },
        "rdrag": {
            "latex": r"r_{\rm drag}\;[\mathrm{Mpc}]",
        },
        "omegam": {
            "latex": r"\Omega_m",
        },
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
            "burn_in": 150,
            "max_tries": 5000,
            "Rminus1_stop": 0.03,
            "Rminus1_cl_stop": 0.20,
            "max_samples": 25000,
            "output_every": "30s",
            "learn_proposal": True,
            "learn_every": "40d",
        }
    },
    "output": os.path.join(OUT_DIR, "early_rbic_with_shoes"),
    "packages_path": PACKAGES,
}

if __name__ == "__main__":
    lock = os.path.join(OUT_DIR, "early_rbic_with_shoes.input.yaml.locked")
    if os.path.exists(lock):
        os.remove(lock)
    
    ckpt = os.path.join(OUT_DIR, "early_rbic_with_shoes.checkpoint")
    if os.path.exists(ckpt):
        print("=== RESUMING EXISTING COBAYA MCMC CHAIN FOR EARLY-RBIC (+SH0ES) ===", flush=True)
        updated_info, sampler = run(info, resume=True)
    else:
        print("=== STARTING NEW COBAYA MCMC RUN FOR EARLY-RBIC (+SH0ES) ===", flush=True)
        updated_info, sampler = run(info, force=True)
    print("=== COBAYA MCMC COMPLETE! ===", flush=True)
