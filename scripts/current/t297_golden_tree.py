"""t297: golden tree models (b^n nodes per shell, Sabra triads parent-child-grandchild), inviscid arrival at the top shell."""
import numpy as np, time
from scipy.integrate import solve_ivp
phi = (1 + 5**0.5)/2
A, B, C = 1.0, -1/phi**2, -1/phi
def make(N, b):
    sizes = [b**n for n in range(N)]; off = np.concatenate([[0], np.cumsum(sizes)]); M = off[-1]
    k = phi**np.arange(N)
    def rhs(t, y):
        u = y[:M] + 1j*y[M:]; du = np.zeros(M, complex)
        for n in range(N - 2):
            up = u[off[n]:off[n+1]]; uc = u[off[n+1]:off[n+2]]; ug = u[off[n+2]:off[n+3]]
            w = b**((n - 1)/2)*k[n+1]
            ucg = uc.reshape(-1, 1); upg = np.repeat(up, b*b).reshape(-1, b, b)
            G = ug.reshape(-1, b)                      # grandchildren grouped by child
            du[off[n]:off[n+1]] += 1j*A*w*np.sum((G*np.conj(ucg)).reshape(-1, b*b), 1)
            du[off[n+1]:off[n+2]] += 1j*B*w*np.sum(G, 1)*np.conj(np.repeat(up, b))
            du[off[n+2]:off[n+3]] += -1j*C*w*np.repeat(uc*np.repeat(up, b), b)
        return np.concatenate([du.real, du.imag])
    return rhs, off, M, k
def shellE(y, off, M, N):
    u2 = y[:M]**2 + y[M:]**2
    return np.array([u2[off[n]:off[n+1]].sum() for n in range(N)])
def sabra(N, u0, ts):
    n = np.arange(N); k = phi**n
    kp = np.concatenate([k, [phi**N, phi**(N+1)]]); km = np.concatenate([[phi**-2, phi**-1], k])
    def rhs(t, y):
        u = y[:N] + 1j*y[N:]; U = np.concatenate([[0, 0], u, [0, 0]])
        du = 1j*(A*kp[1:N+1]*U[4:]*np.conj(U[3:-1]) + B*k*U[3:-1]*np.conj(U[1:-3]) - C*km[1:N+1]*U[1:-3]*U[:-4])
        return np.concatenate([du.real, du.imag])
    s = solve_ivp(rhs, (0, ts[-1]), np.concatenate([u0.real, u0.imag]), rtol=1e-11, atol=1e-14, method='DOP853', t_eval=ts)
    return abs(s.y[:N].T + 1j*s.y[N:].T)**2
# P1: exact embedding
N, b = 12, 2; rhs, off, M, k = make(N, b); rng = np.random.default_rng(297)
U0 = np.zeros(N, complex); U0[:4] = np.exp(2j*np.pi*rng.random(4))
y0 = np.concatenate([np.repeat(U0, [b**n for n in range(N)])/np.repeat(b**(np.arange(N)/2), [b**n for n in range(N)])]*1)
y0 = np.concatenate([y0.real, y0.imag]); ts = np.linspace(0, 0.4, 41)
s = solve_ivp(rhs, (0, 0.4), y0, rtol=1e-11, atol=1e-14, method='DOP853', t_eval=ts)
Et = np.array([shellE(s.y[:, i], off, M, N) for i in range(len(ts))]); Es = sabra(N, U0, ts)
dev = np.max(abs(Et - Es)); P1 = dev < 1e-9
print(f'P1 embedding: max shell-energy deviation tree vs Sabra {dev:.2e}', flush=True)
def arrival(N, b, seed=2970):
    rhs, off, M, k = make(N, b); rng = np.random.default_rng(seed); u = np.zeros(M, complex)
    for n in range(4):
        m = b**n; w = rng.random(m); w /= w.sum()
        u[off[n]:off[n+1]] = np.sqrt(w)*np.exp(2j*np.pi*rng.random(m))
    E0 = np.sum(abs(u)**2)
    def ev(t, y): return np.sum(y[off[N-1]:M]**2 + y[M+off[N-1]:]**2)/E0 - 1e-6
    ev.terminal = True; ev.direction = 1
    s = solve_ivp(rhs, (0, 5), np.concatenate([u.real, u.imag]), rtol=1e-9, atol=1e-13, method='DOP853', events=ev)
    yf = s.y[:, -1]; drift = abs(np.sum(yf**2) - E0)/E0
    return (s.t_events[0][0] if len(s.t_events[0]) else np.inf), drift
R = {}
for b, Ns in ((2, (10, 12, 14, 16, 18)), (4, (6, 7, 8, 9))):
    R[b] = []
    for N in Ns:
        t0 = time.time(); ta, dr = arrival(N, b); R[b].append(ta)
        print(f'b = {b}, N = {N}: nodes {(b**N - 1)//(b - 1)}, t* = {ta:.5f}, energy drift {dr:.1e}, {time.time() - t0:.0f} s', flush=True)
d2 = np.diff(R[2]); r2 = d2[1:]/d2[:-1]; d4 = np.diff(R[4]); r4 = d4[1:]/d4[:-1]
print('b = 2 increments', np.round(d2, 5).tolist(), ' ratios per two shells', np.round(r2, 3).tolist())
print('b = 4 increments', np.round(d4, 5).tolist(), ' ratios per shell', np.round(r4, 3).tolist())
m2 = np.mean(r2[-2:]); m4 = np.mean(r4[-2:])
P2 = bool(np.all(np.isfinite(R[2]))) and bool(np.all(r2 < 0.8))
P3 = m2 < 0.436
P4 = m2 > phi**-4 and m4 > phi**-2
print(f'b = 2 mean ratio (last two) {m2:.3f}  [Sabra 0.436, viscous 0.146];  b = 4 mean per-shell ratio {m4:.3f}  [Sabra {0.19**0.25:.3f}, viscous 0.382]')
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4)
