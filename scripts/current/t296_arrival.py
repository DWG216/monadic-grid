"""t296: inviscid golden Sabra, arrival time of energy at the top shell, 3D type against 2D type."""
import numpy as np, time
from scipy.integrate import solve_ivp
phi = (1 + 5**0.5)/2
TYPES = {'3D': (1.0, -1/phi**2, -1/phi), '2D': (1.0, -(1 + 1/phi**2), 1/phi**2)}
def arrival(N, a, b, c):
    n = np.arange(N); k = phi**n
    kp = np.concatenate([k, [phi**N, phi**(N+1)]]); km = np.concatenate([[phi**-2, phi**-1], k])
    def rhs(t, y):
        u = y[:N] + 1j*y[N:]; U = np.concatenate([[0, 0], u, [0, 0]])
        du = 1j*(a*kp[1:N+1]*U[4:]*np.conj(U[3:-1]) + b*k*U[3:-1]*np.conj(U[1:-3]) - c*km[1:N+1]*U[1:-3]*U[:-4])
        return np.concatenate([du.real, du.imag])
    rng = np.random.default_rng(296); u0 = np.zeros(N, complex); u0[:4] = np.exp(2j*np.pi*rng.random(4))
    E0 = np.sum(abs(u0)**2)
    def ev(t, y): return (y[N-1]**2 + y[2*N-1]**2)/E0 - 1e-6
    ev.terminal = True; ev.direction = 1
    s = solve_ivp(rhs, (0, 60), np.concatenate([u0.real, u0.imag]), rtol=1e-10, atol=1e-14, method='DOP853', events=ev)
    yf = s.y[:, -1]; Ef = np.sum(yf**2)
    ts = s.t_events[0]
    return (ts[0] if len(ts) else np.inf), abs(Ef - E0)/E0
res = {}; P3 = True
for name, (a, b, c) in TYPES.items():
    res[name] = []
    for N in (16, 20, 24, 28, 32, 36):
        t0 = time.time(); ta, dE = arrival(N, a, b, c); res[name].append(ta); P3 &= dE < 1e-6
        print(f'{name} N = {N}: t* = {ta:.4f}, energy drift {dE:.1e}, {time.time() - t0:.0f} s', flush=True)
def incs(ts): return np.diff(ts)
d3 = incs(res['3D']); r3 = d3[1:]/d3[:-1]
P1 = bool(np.all(np.isfinite(res['3D']))) and bool(np.all(r3 < 0.8)) and d3[-1] < 0.1*res['3D'][0]
d2 = incs(res['2D'])
P2 = (not np.all(np.isfinite(res['2D']))) or bool(np.mean(d2[1:]/d2[:-1]) >= 0.8)
print('3D increments', np.round(d3, 4).tolist(), ' ratios', np.round(r3, 3).tolist())
print('2D increments', np.round(d2, 4).tolist() if np.all(np.isfinite(d2)) else d2.tolist())
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
