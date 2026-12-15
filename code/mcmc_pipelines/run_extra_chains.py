"""
Sequential runner for the 3 extra RBIC exact perturbation chains:
1. rbic_desy5_cobaya.yaml   -> chains/rbic_exact_desy5
2. rbic_union3_cobaya.yaml  -> chains/rbic_exact_union3
3. rbic_sdss_fs8_cobaya.yaml -> chains/rbic_exact_rsd

Automatically resumes if a partial chain exists, skips if already converged,
and removes stale .locked files before running.
"""

import os
import yaml
from cobaya.run import run

os.chdir(r"D:\research\RBIC_Perturbations")

YAMLS = [
    "rbic_desy5_cobaya.yaml",
    "rbic_union3_cobaya.yaml",
    "rbic_sdss_fs8_cobaya.yaml",
]

for y in YAMLS:
    info = yaml.safe_load(open(y))
    out_prefix = info["output"]
    ckpt_file = f"{out_prefix}.checkpoint"
    chain_file = f"{out_prefix}.1.txt"
    lock_file = f"{out_prefix}.input.yaml.locked"

    if os.path.exists(lock_file):
        os.remove(lock_file)

    if os.path.exists(ckpt_file):
        ckpt = yaml.safe_load(open(ckpt_file)) or {}
        if ckpt.get("sampler", {}).get("mcmc", {}).get("converged", False):
            print(f"=== SKIPPING {y} (already converged) ===", flush=True)
            continue

    if os.path.exists(chain_file):
        print(f"=== RESUMING {y} ===", flush=True)
        run(info, resume=True)
    else:
        print(f"=== STARTING {y} ===", flush=True)
        run(info, force=True)

    print(f"=== COMPLETED {y} ===", flush=True)

print("=== ALL EXTRA CHAINS COMPLETE! ===", flush=True)
