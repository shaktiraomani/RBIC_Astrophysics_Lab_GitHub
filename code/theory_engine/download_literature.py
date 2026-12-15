"""Download 5 key 2025-2026 DESI DR2 / Dynamical Dark Energy arXiv PDFs to D: drive."""
import os
import urllib.request

OUT_DIR = r"D:\research\RBIC_Perturbations\literature"
os.makedirs(OUT_DIR, exist_ok=True)

PAPERS = {
    "2511.22512": "2511.22512_Li2025_DESI_DR2_ACT_SPT_Planck.pdf",
    "2512.07281": "2512.07281_Zhang2025_DDE_Hubble_Tension.pdf",
    "2504.15222": "2504.15222_Wang2025_Did_DESI_DR2_Reveal_DDE.pdf",
    "2510.21976": "2510.21976_Capozziello2025_DESI_DR2_Lya.pdf",
    "2609.10567": "2609.10567_Wang2026_DESI_DR2_BAO_CMB_SNe.pdf",
}

for aid, fname in PAPERS.items():
    url = f"https://arxiv.org/pdf/{aid}.pdf"
    dest = os.path.join(OUT_DIR, fname)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=45) as resp, open(dest, "wb") as f:
            f.write(resp.read())
        sz = os.path.getsize(dest) / 1024.0
        print(f"OK [{sz:8.1f} KB] -> {fname}")
    except Exception as e:
        print(f"FAIL {aid}: {e}")
