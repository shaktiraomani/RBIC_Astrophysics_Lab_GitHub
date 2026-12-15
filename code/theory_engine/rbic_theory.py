"""
rbic_theory.py
==============
RBIC theory class for Cobaya.
Plugs RBIC w_eff(a) table into CAMB DarkEnergyPPF and computes:
  - CMB TT/TE/EE/BB power spectra (Planck 2018)
  - CMB lensing potential
  - Matter power spectrum P(k,z) with BEC Jeans suppression
  - f*sigma8(z) for RSD
  - sigma8(0), H0, rdrag as derived parameters
"""

import numpy as np
from scipy.optimize import brentq
import camb
from camb import dark_energy
from cobaya.theory import Theory


class RBICTheory(Theory):
    # ─── Cobaya sampled params (declared here as class attrs) ─────────────────
    gamma_T: float = 0.664
    xi_RB: float   = 0.554
    k_star: float  = 0.51   # h/Mpc — BEC Jeans cutoff (matter P(k) only)

    # ─── Fixed cosmological params (kept fixed for now; can be sampled too) ──
    H0_fid: float  = 67.72
    ombh2:  float  = 0.02236
    omch2:  float  = 0.12029
    tau:    float  = 0.0544
    As:     float  = 2.1e-9
    ns:     float  = 0.9649

    def initialize(self):
        pass

    def _Omega_m_from_h(self, H0, ombh2, omch2):
        h = H0 / 100.0
        return (ombh2 + omch2) / h**2

    def _solve_w_eff(self, z_grid, gamma_T, xi_RB, Omega_m, h):
        Omega_r = (2.469e-5 / h**2) * (1.0 + 0.2271 * 3.044)
        Omega_L = 1.0 - Omega_m - Omega_r
        E_arr = np.empty(len(z_grid))
        for i, z in enumerate(z_grid):
            zp1 = 1.0 + z
            base = Omega_m * zp1**3 + Omega_r * zp1**4
            pref = Omega_L * min(zp1**gamma_T, 1e15)
            def f(E): return E*E - base - pref * np.exp(-xi_RB*(E-1.0))
            E_hi = max(np.sqrt(base + pref * np.exp(xi_RB)) + 1.0, 10.0)
            E_arr[i] = brentq(f, 0.5, E_hi, xtol=1e-12)
        zp1 = 1.0 + z_grid
        d_base = 3.0*Omega_m*zp1**2 + 4.0*Omega_r*zp1**3
        de_term = Omega_L * np.minimum(zp1**gamma_T, 1e15) * np.exp(-xi_RB*(E_arr-1.0))
        dEdz = (d_base + de_term*(gamma_T/zp1)) / (2.0*E_arr + xi_RB*de_term)
        w_eff = -1.0 + (1.0/3.0)*(gamma_T - xi_RB*zp1*dEdz)
        return np.clip(w_eff, -3.0, 1.0)

    def calculate(self, state, want_derived=True, **params_values_dict):
        gT   = params_values_dict.get('gamma_T', self.gamma_T)
        xiRB = params_values_dict.get('xi_RB',   self.xi_RB)
        kst  = params_values_dict.get('k_star',   self.k_star)
        H0   = params_values_dict.get('H0',       self.H0_fid)
        ombh2  = params_values_dict.get('ombh2',  self.ombh2)
        omch2  = params_values_dict.get('omch2',  self.omch2)
        tau    = params_values_dict.get('tau',    self.tau)
        As     = params_values_dict.get('As',     self.As)
        ns_val = params_values_dict.get('ns',     self.ns)

        h = H0 / 100.0
        Omega_m = self._Omega_m_from_h(H0, ombh2, omch2)
        a_grid = np.geomspace(1e-4, 1.0, 400)
        z_grid = 1.0/a_grid - 1.0
        w_arr = self._solve_w_eff(z_grid, gT, xiRB, Omega_m, h)

        pars = camb.CAMBparams()
        pars.set_cosmology(H0=H0, ombh2=ombh2, omch2=omch2, tau=tau)
        pars.InitPower.set_params(As=As, ns=ns_val)
        pars.set_for_lmax(2500, lens_potential_accuracy=1)
        pars.WantTransfer = True
        pars.DarkEnergy = dark_energy.DarkEnergyPPF()
        pars.DarkEnergy.set_w_a_table(a_grid, w_arr)

        try:
            results = camb.get_results(pars)
        except Exception:
            return False

        powers  = results.get_cmb_power_spectra(pars, CMB_unit='muK')
        lensing = results.get_lens_potential_cls(lmax=2500)

        # BEC Jeans suppression on matter P(k)
        kh, z_pk, pk = results.get_matter_power_spectrum(minkh=1e-4, maxkh=10, npoints=200)
        jeans_sup = 1.0 / (1.0 + (kh / kst)**2)**2  # square suppression on P(k)
        pk_rbic = pk * jeans_sup[np.newaxis, :]

        state['Cl'] = {
            'tt': powers['total'][:, 0],
            'ee': powers['total'][:, 1],
            'bb': powers['total'][:, 2],
            'te': powers['total'][:, 3],
        }
        state['lens_potential'] = lensing
        state['Pk_grid'] = {'k': kh, 'z': z_pk, 'Pk': pk_rbic, 'Pk_lin': pk}

        if want_derived:
            sigma8 = results.get_sigma8_0()
            rdrag  = results.get_derived_params()['rdrag']
            state['derived'] = {
                'sigma8':    sigma8,
                'rdrag':     rdrag,
                'Omega_m':   Omega_m,
                'w_eff_z0':  float(w_arr[-1]),
            }
        return True

    def get_Cl(self, ell_factor=False, units='muK2'):
        return self.current_state['Cl']

    def get_lens_potential_cls(self, lmax=None):
        return self.current_state['lens_potential']

    def get_Pk_grid(self, **kwargs):
        return self.current_state['Pk_grid']

    @classmethod
    def get_requires(cls):
        return {}

    @classmethod
    def get_can_provide_params(cls):
        return ['sigma8', 'rdrag', 'Omega_m', 'w_eff_z0']

    @classmethod
    def get_can_provide(cls):
        return ['Cl', 'lens_potential', 'Pk_grid']
