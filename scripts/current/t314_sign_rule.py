"""t314: golden Sabra family a = 1, b = -1 - c: does the sign/size of the mirror weight r = 1/c decide finite-time arrival?"""
import numpy as np, time
from scipy.integrate import solve_ivp
phi = (1 + 5**0.5)/2
def arrival(N, a, b, c, r):
    n = np.arange(N); k = phi**n
    kp = np.concatenate([k, [phi**N, phi**(N+1)]]); km = np.concatenate([[phi**-2, phi**-1], k])
    def rhs(t, y):
        u = y[:N] + 1j*y[N:]; U = np.concatenate([[0, 0], u, [0, 0]])
        du = 1j*(a*kp[1:N+1]*U[4:]*np.conj(U[3:-1]) + b*k*U[3:-1]*np.conj(U[1:-3]) - c*km[1:N+1]*U[1:-3]*U[:-4])
        return np.concatenate([du.real, du.imag])
    rng = np.random.default_rng(296); u0 = np.zeros(N, complex); u0[:4] = np.exp(2j*np.pi*rng.random(4))
    E0 = np.sum(abs(u0)**2); w = r**n; H0 = np.sum(w*abs(u0)**2)
    def ev(t, y): return (y[N-1]**2 + y[2*N-1]**2)/E0 - 1e-6
    ev.terminal = True; ev.direction = 1
    s = solve_ivp(rhs, (0, 60), np.concatenate([u0.real, u0.imag]), rtol=1e-10, atol=1e-14, method='DOP853', events=ev)
    yf = s.y[:, -1]; uf2 = yf[:N]**2 + yf[N:]**2
    dE = abs(uf2.sum() - E0)/E0; dH = abs(np.sum(w*uf2) - H0)/np.sum(w*abs(u0)**2 + w*uf2).__abs__()
    ts = s.t_events[0]
    return (ts[0] if len(ts) else np.inf), dE, dH
CS = [-3, -2, -phi, -1, -1/phi, -0.3, -0.1, 0.1, 0.3, 1/phi**2, 0.5, 0.7, 0.9, 1.1, 1.4, phi, 2, 3]
NS = (16, 20, 24, 28, 32, 36)
P1 = True; P3 = True; out = {}
for c in CS:
    a, b, r = 1.0, -1 - c, 1/c
    ts = []
    for N in NS:
        ta, dE, dH = arrival(N, a, b, c, r); ts.append(ta); P3 &= (dE < 1e-6 and dH < 1e-6)
        if not (dE < 1e-6 and dH < 1e-6): print(f'   drift c={c:.3f} N={N}: dE {dE:.1e} dH {dH:.1e}')
    ts = np.array(ts); fin = bool(np.all(np.isfinite(ts)))
    if fin:
        d = np.diff(ts); rat = d[1:]/d[:-1]
        arr = bool(np.all(rat < 0.8)) and d[-1] < 0.1*ts[0]
    else:
        rat = None; arr = False
    pred = r < 1; ok = (arr == pred); P1 &= ok; out[c] = ts
    print(f'c = {c:+.4f}  r = {r:+.4f}  t* = {np.round(ts, 4).tolist()}  ratios = {None if rat is None else np.round(rat, 3).tolist()}  arrival {arr}  predicted {pred}  {"ok" if ok else "MISS"}', flush=True)
P2 = abs(out[-1/phi][-1] - 0.4295) < 5e-5 and not np.any(np.isfinite(out[1/phi**2]))
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
