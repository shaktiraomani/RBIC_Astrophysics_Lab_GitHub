import json
import numpy as np
import camb
from scipy.special import j1
from scipy.interpolate import interp1d

KIDS_NPZ = r"D:\research\RBIC_Foundations\supplementary_data\kids_legacy_summary.npz"
kd = np.load(KIDS_NPZ)
z_edges = kd["z_edges"]
z_mids = 0.5 * (z_edges[:-1] + z_edges[1:])
nz_high = kd["nz_hist"][3:6].sum(axis=0)
nz_high = nz_high / np.trapezoid(nz_high, z_mids)
scales_deg = kd["scales_deg"]
obs_var = kd["excess_var"]
obs_err = kd["excess_err"]

with open(r"D:\research\RBIC_Perturbations\chains\early_rbic_with_shoes_minimizer.json") as f:
    min_data = json.load(f)

p_lcdm = min_data["lcdm"]
p_erbic = min_data["early_rbic"]

C_LIGHT = 299792.458
z_grid = np.linspace(0.01, 2.2, 110)
ell_grid = np.logspace(1.0, 3.8, 80)

def compute_kids_mead2020(params, is_erbic=False, inv_k_grid=np.linspace(0.0, 2.5, 51)):
    H0 = params["H0"]
    h = H0 / 100.0
    Om = params["omegam"]
    pars = camb.CAMBparams()
    pars.set_cosmology(H0=H0, ombh2=params["ombh2"], omch2=params["omch2"], tau=params["tau"], mnu=0.06, omk=0.0)
    pars.InitPower.set_params(As=params["As"], ns=params["ns"])
    if is_erbic:
        pars.DarkEnergy = camb.dark_energy.AxionEffectiveFluid(
            w_n=0.5, fde_zc=params["fde_zc"], zc=params["zc"], theta_i=2.8
        )
    pars.set_matter_power(redshifts=list(z_grid), kmax=20.0, nonlinear=True)
    pars.NonLinear = camb.model.NonLinear_both
    pars.NonLinearModel.set_params(halofit_version="mead2020")
    results = camb.get_results(pars)
    kh, zs, pk = results.get_matter_power_spectrum(minkh=1e-4, maxkh=20.0, npoints=200)
    # Note: CAMB sorts redshifts earliest first (or let's use zs directly!)
    # zs is sorted ascending or descending? Let's check and match z_grid
    # Actually get_matter_power_spectrum returns zs in ascending order [0.01, ..., 2.2]
    chi_g = results.comoving_radial_distance(zs) # in Mpc
    Hz = results.hubble_parameter(zs)
    Ez = Hz / H0
    nz_interp = np.interp(zs, z_mids, nz_high, left=0.0, right=0.0)
    n_chi = nz_interp * (H0 * Ez / C_LIGHT) # dn/dchi in Mpc^-1

    W_chi = np.zeros_like(chi_g)
    for i in range(len(chi_g)):
        ci = chi_g[i]
        tail = (chi_g[i:] - ci) / np.maximum(chi_g[i:], 1e-9)
        W_chi[i] = 1.5 * Om * ((H0 / C_LIGHT) ** 2) * (1.0 + zs[i]) * ci * np.trapezoid(n_chi[i:] * tail, chi_g[i:])

    # P(k, z) in Mpc^3 = pk / h^3, k in Mpc^-1 = kh * h
    k_Mpc_grid = kh * h
    chi2_arr = []
    for invk in inv_k_grid:
        Cell = np.zeros(len(ell_grid))
        # Limber: Cell = int dchi (W(chi)^2 / chi^2) * P(k=(ell+0.5)/chi, z)
        integrand = np.zeros((len(ell_grid), len(zs)))
        for iz in range(len(zs)):
            k_Mpc = (ell_grid + 0.5) / np.maximum(chi_g[iz], 1.0)
            k_hMpc = k_Mpc / h
            pk_Mpc3 = interp1d(kh, pk[iz, :], bounds_error=False, fill_value="extrapolate")(k_hMpc) / (h ** 3)
            if invk > 0:
                pk_Mpc3 = pk_Mpc3 / (1.0 + (k_hMpc * invk) ** 2)
            integrand[:, iz] = (W_chi[iz] / chi_g[iz]) ** 2 * pk_Mpc3
        Cell = np.trapezoid(integrand, chi_g, axis=1)
        preds = np.array([
            np.trapezoid(
                ell_grid * Cell * ((2.0 * j1(ell_grid * (np.deg2rad(td) / np.sqrt(np.pi))) / (ell_grid * (np.deg2rad(td) / np.sqrt(np.pi)))) ** 2) / (2 * np.pi),
                ell_grid
            ) for td in scales_deg
        ])
        chi2_arr.append(np.sum(((preds - obs_var) / obs_err) ** 2))
    return np.array(chi2_arr)

inv_k_grid = np.linspace(0.0, 2.5, 51)
c_lcdm = compute_kids_mead2020(p_lcdm, False, inv_k_grid)
c_erbic = compute_kids_mead2020(p_erbic, True, inv_k_grid)

print(f"LCDM  : invk=0 -> {c_lcdm[0]:.3f}, min -> {np.min(c_lcdm):.3f} at invk={inv_k_grid[np.argmin(c_lcdm)]:.2f}, max -> {np.max(c_lcdm):.3f} at invk={inv_k_grid[np.argmax(c_lcdm)]:.2f}")
print(f"ERBIC : invk=0 -> {c_erbic[0]:.3f}, min -> {np.min(c_erbic):.3f} at invk={inv_k_grid[np.argmin(c_erbic)]:.2f}, max -> {np.max(c_erbic):.3f} at invk={inv_k_grid[np.argmax(c_erbic)]:.2f}")
np.savez(r"D:\research\RBIC_Perturbations\kids_mead2020_exact.npz", inv_k_grid=inv_k_grid, c_lcdm=c_lcdm, c_erbic=c_erbic)
