"""t314 post hoc (labelled): (i) H drift with |w| normalisation (the registered check divided by a signed sum); (ii) larger N for |r| < 1."""
import numpy as np
from scipy.integrate import solve_ivp
phi = (1 + 5**0.5)/2
def run(N, c, tmax=60):
    a, b, r = 1.0, -1 - c, 1/c
    n = np.arange(N); k = phi**n
    kp = np.concatenate([k, [phi**N, phi**(N+1)]]); km = np.concatenate([[phi**-2, phi**-1], k])
    def rhs(t, y):
        u = y[:N] + 1j*y[N:]; U = np.concatenate([[0, 0], u, [0, 0]])
        du = 1j*(a*kp[1:N+1]*U[4:]*np.conj(U[3:-1]) + b*k*U[3:-1]*np.conj(U[1:-3]) - c*km[1:N+1]*U[1:-3]*U[:-4])
        return np.concatenate([du.real, du.imag])
    rng = np.random.default_rng(296); u0 = np.zeros(N, complex); u0[:4] = np.exp(2j*np.pi*rng.random(4))
    E0 = np.sum(abs(u0)**2); w = r**n
    def ev(t, y): return (y[N-1]**2 + y[2*N-1]**2)/E0 - 1e-6
    ev.terminal = True; ev.direction = 1
    s = solve_ivp(rhs, (0, tmax), np.concatenate([u0.real, u0.imag]), rtol=1e-10, atol=1e-14, method='DOP853', events=ev)
    yf = s.y[:, -1]; uf2 = yf[:N]**2 + yf[N:]**2; u02 = abs(u0)**2
    dH = abs(np.sum(w*(uf2 - u02)))/np.sum(abs(w)*(uf2 + u02))
    ts = s.t_events[0]
    return (ts[0] if len(ts) else np.inf), dH
print('(i) H drift, |w| normalisation, N = 24')
for c in (-3, -2, -1, -0.3, -0.1, 1.1, 2):
    print(f'  c = {c:+.2f}: dH = {run(24, c)[1]:.1e}')
print('(ii) t*(N) to N = 52')
for c in (-3, -2, -phi, 1.1, 1.4, 2, 3):
    ts = [run(N, c)[0] for N in (36, 40, 44, 48, 52)]
    print(f'  c = {c:+.3f}: {np.round(ts, 4).tolist()}', flush=True)
