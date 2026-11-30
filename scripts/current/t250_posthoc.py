"""t250 post hoc (not registered): is the 3D helicity drift in P1 integration error? Measure it against the scale sum phi^n |u|^2 and under a tighter tolerance."""
import numpy as np
from scipy.integrate import solve_ivp
import t250_golden_shells as M
a, b, c = M.TYPES['3D']; z = a/c
for rtol in (1e-11, 1e-13):
    s = solve_ivp(M.rhs_factory(a, b, c, 0.0), (0, 2), M.y0, rtol=rtol, atol=rtol*1e-2, method='DOP853', t_eval=np.linspace(0, 2, 201))
    U = s.y[:M.N].T + 1j*s.y[M.N:].T
    q = np.array([M.Q(u, z) for u in U]); sc = np.array([M.Q(u, M.phi) for u in U])
    print(f'rtol {rtol:g}: H(0) = {q[0]:.4f}, max |H - H(0)| = {np.max(abs(q - q[0])):.3e}, relative to max scale sum {np.max(abs(q - q[0]))/sc.max():.2e}; highest shell reached log10|u_25|^2 = {np.log10(abs(U[-1, -1])**2 + 1e-300):.1f}')
