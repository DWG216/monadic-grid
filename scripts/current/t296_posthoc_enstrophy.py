# POST HOC (not registered): the 2D type never brought 1e-6 of the ENERGY to the top shell; energy is the wrong carrier in 2D.
# Same runs, threshold on the top shell's share of the 2D invariant sum phi^(2n)|u_n|^2 (enstrophy), and the 3D runs on the same measure for comparison.
import numpy as np
from scipy.integrate import solve_ivp
phi = (1 + 5**0.5)/2
TYPES = {'3D': (1.0, -1/phi**2, -1/phi), '2D': (1.0, -(1 + 1/phi**2), 1/phi**2)}
def arrival(N, a, b, c, T=200):
    n = np.arange(N); k = phi**n
    kp = np.concatenate([k, [phi**N, phi**(N+1)]]); km = np.concatenate([[phi**-2, phi**-1], k])
    def rhs(t, y):
        u = y[:N] + 1j*y[N:]; U = np.concatenate([[0, 0], u, [0, 0]])
        du = 1j*(a*kp[1:N+1]*U[4:]*np.conj(U[3:-1]) + b*k*U[3:-1]*np.conj(U[1:-3]) - c*km[1:N+1]*U[1:-3]*U[:-4])
        return np.concatenate([du.real, du.imag])
    rng = np.random.default_rng(296); u0 = np.zeros(N, complex); u0[:4] = np.exp(2j*np.pi*rng.random(4))
    Z0 = np.sum(k**2*abs(u0)**2)
    def ev(t, y): return k[N-1]**2*(y[N-1]**2 + y[2*N-1]**2)/Z0 - 1e-6
    ev.terminal = True; ev.direction = 1
    s = solve_ivp(rhs, (0, T), np.concatenate([u0.real, u0.imag]), rtol=1e-10, atol=1e-14, method='DOP853', events=ev)
    return s.t_events[0][0] if len(s.t_events[0]) else np.inf
for name, (a, b, c) in TYPES.items():
    ts = [arrival(N, a, b, c) for N in (16, 20, 24, 28, 32, 36)]
    d = np.diff(ts)
    print(name, 'enstrophy-share arrival t*:', np.round(ts, 4).tolist(), ' increments', np.round(d, 4).tolist())
