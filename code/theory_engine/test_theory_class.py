import sys
sys.path.insert(0, r'D:\research\RBIC_Perturbations')
from rbic_theory import RBICTheory

t = RBICTheory()
t.initialize()
state = {}
ok = t.calculate(state, want_derived=True,
    gamma_T=0.664, xi_RB=0.554, k_star=0.51,
    H0=67.72, ombh2=0.02236, omch2=0.12029, tau=0.0544, As=2.1e-9, ns=0.9649)

if ok:
    d = state['derived']
    print('Theory class OK!')
    print('  sigma8  =', round(d['sigma8'], 4))
    print('  rdrag   =', round(d['rdrag'], 3), 'Mpc')
    print('  w_eff(z0)=', round(d['w_eff_z0'], 4))
    print('  Omega_m =', round(d['Omega_m'], 4))
    print('  Cl TT l=200 =', round(state['Cl']['tt'][200], 2), 'uK^2')
    print('  Cl EE l=200 =', round(state['Cl']['ee'][200], 2), 'uK^2')
    print('  Pk at k=0.1 h/Mpc, z=0 =', round(float(state['Pk_grid']['Pk'][-1, 50]), 2), 'Mpc^3/h^3')
else:
    print('Theory FAILED')
