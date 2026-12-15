import numpy as np
from scipy.optimize import brentq
import camb
from camb import dark_energy

def solve_rbic_E_and_w(z_grid, Omega_m=0.3129, h=0.6772, gamma_T=0.664, xi_RB=0.554):
    # Radiation density fraction including 3.044 neutrinos
    T_cmb = 2.7255
    Omega_gamma = 2.469e-5 / (h**2)
    Omega_r = Omega_gamma * (1.0 + 0.2271 * 3.044)
    Omega_L0 = 1.0 - Omega_m - Omega_r

    E_arr = np.empty_like(z_grid)
    for i, z in enumerate(z_grid):
        zp1 = 1.0 + z
        base = Omega_m * zp1**3 + Omega_r * zp1**4
        # Boltzmann factor shuts off DE at early times: exp[-xi_RB*(E-1)] -> 0
        # So pref term is negligible at high z — keep it but clamp large exponents
        pref = Omega_L0 * min((zp1**gamma_T), 1e15)
        def f(E):
            return E*E - base - pref * np.exp(-xi_RB * (E - 1.0))
        E_hi = np.sqrt(base + pref * np.exp(xi_RB)) + 1.0
        E_arr[i] = brentq(f, 0.5, max(E_hi, 1e4), xtol=1e-12)

    # Exact analytical derivative dE/dz from implicit differentiation
    zp1 = 1.0 + z_grid
    d_base = 3.0 * Omega_m * zp1**2 + 4.0 * Omega_r * zp1**3
    de_term = Omega_L0 * np.minimum(zp1**gamma_T, 1e15) * np.exp(-xi_RB * (E_arr - 1.0))
    dE_dz = (d_base + de_term * (gamma_T / zp1)) / (2.0 * E_arr + xi_RB * de_term)
    w_eff = -1.0 + (1.0 / 3.0) * (gamma_T - xi_RB * zp1 * dE_dz)
    # Physical clamp: at early times Boltzmann factor kills DE contribution
    # so w_eff must approach 0 (radiation-like) at z >> 1
    # Clamp to prevent CAMB PPF from seeing unphysical w < -10 at high z
    w_eff = np.clip(w_eff, -3.0, 1.0)
    return E_arr, w_eff

# Build scale-factor grid from a=1e-4 to a=1.0
a_grid = np.geomspace(1e-4, 1.0, 400)
z_grid = 1.0 / a_grid - 1.0
E_rbic, w_rbic = solve_rbic_E_and_w(z_grid)
print(f"RBIC w_eff(z=0) = {w_rbic[-1]:.4f}, w_eff(z->inf) = {w_rbic[0]:.4f}")

# Feed into CAMB DarkEnergyPPF
pars = camb.CAMBparams()
pars.set_cosmology(H0=67.72, ombh2=0.02236, omch2=0.3129*(0.6772**2)-0.02236, tau=0.0544)
pars.InitPower.set_params(As=2.1e-9, ns=0.9649)
pars.set_for_lmax(2500, lens_potential_accuracy=1)
pars.WantTransfer = True
pars.DarkEnergy = dark_energy.DarkEnergyPPF()
pars.DarkEnergy.set_w_a_table(a_grid, w_rbic)

res = camb.get_results(pars)
powers = res.get_cmb_power_spectra(pars, CMB_unit='muK')
print("CAMB RBIC PPF OK!")
print("  sigma8(0) =", round(res.get_sigma8_0(), 4))
print("  rdrag [Mpc] =", round(res.get_derived_params()['rdrag'], 3))
print("  H(z=0.5)/H0 =", round(res.hubble_parameter(0.5)/67.72, 4), "vs exact RBIC =", round(np.interp(0.5, z_grid[::-1], E_rbic[::-1]), 4))
print("  TT peak l~220 [uK^2] =", round(powers['total'][220, 0], 1))
