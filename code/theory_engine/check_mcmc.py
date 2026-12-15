"""
RBIC MCMC Status Checker
Run: python check_mcmc.py
Tells you how the Cobaya MCMC is going
"""
import os, sys, time, glob

CHAINS_DIR = r"D:\research\RBIC_Perturbations\chains"
PREFIX = "rbic_cpl_approx"

def check():
    print("=" * 60)
    print(f"RBIC MCMC Status @ {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Progress file
    prog = os.path.join(CHAINS_DIR, f"{PREFIX}.progress")
    if os.path.exists(prog):
        with open(prog) as f:
            content = f.read().strip()
        lines = content.splitlines()
        print("\n[PROGRESS FILE]")
        for l in lines:
            print(" ", l)
        # Parse last line
        data_lines = [l for l in lines if not l.startswith('#') and l.strip()]
        if data_lines:
            vals = data_lines[-1].split()
            if len(vals) >= 5:
                try:
                    N = int(vals[0])
                    acc = float(vals[2])
                    r1 = vals[3]
                    r1cl = vals[4]
                    print(f"\n  → Steps: {N}, Acceptance: {acc:.3f}, R-1: {r1}, R-1_cl: {r1cl}")
                    if r1 not in ['.inf', 'inf', 'nan']:
                        rv = float(r1)
                        if rv < 0.03:
                            print("  🎉 CONVERGED! (R-1 < 0.03)")
                        elif rv < 0.1:
                            print("  🔄 Getting close... (R-1 < 0.1)")
                        else:
                            print(f"  ⏳ Still running (need R-1 < 0.03)")
                except:
                    pass
    else:
        print("\n[!] No progress file yet — still in burn-in")
    
    # Checkpoint
    chk = os.path.join(CHAINS_DIR, f"{PREFIX}.checkpoint")
    if os.path.exists(chk):
        mtime = os.path.getmtime(chk)
        mins_ago = (time.time() - mtime) / 60
        print(f"\n[CHECKPOINT] Last updated: {mins_ago:.1f} minutes ago")
        with open(chk) as f:
            print(f.read().strip())
    
    # Chain files
    chain_files = glob.glob(os.path.join(CHAINS_DIR, f"{PREFIX}.*.txt"))
    chain_files += glob.glob(os.path.join(CHAINS_DIR, f"{PREFIX}.1.txt"))
    chain_files = list(set(chain_files))
    if chain_files:
        total_lines = 0
        for cf in sorted(chain_files):
            try:
                with open(cf) as f:
                    n = sum(1 for _ in f)
                total_lines += n
                size = os.path.getsize(cf)
                print(f"\n[CHAIN FILE] {os.path.basename(cf)}: {n} samples, {size/1024:.1f} KB")
            except:
                pass
        print(f"  Total samples so far: {total_lines}")
    else:
        print("\n[CHAIN] No .txt chain files yet (burn-in still running)")
    
    # Python process
    import subprocess
    result = subprocess.run(['powershell', '-c', 
        'Get-Process python -ErrorAction SilentlyContinue | Select-Object Id,CPU,WorkingSet | Format-Table'],
        capture_output=True, text=True)
    if result.stdout.strip():
        print(f"\n[PYTHON PROCESS]\n{result.stdout.strip()}")
    else:
        print("\n[!] No python process found — MCMC may have stopped!")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    check()
