"""t254: golden Sabra 3D type at N = 22, 26, 30 shells, nu = phi^(-4(N-4)/3); the reversing strand's small-scale share f at the enstrophy peak."""
import numpy as np, time
from scipy.integrate import solve_ivp
phi = (1 + 5**0.5)/2
a, b, c = 1.0, -1/phi**2, -1/phi
def run(N):
    n = np.arange(N); k = phi**n; nu = phi**(-4*(N - 4)/3)
    kp = np.concatenate([k, [phi**N, phi**(N+1)]]); km = np.concatenate([[phi**-2, phi**-1], k])
    def rhs(t, y):
        u = y[:N] + 1j*y[N:]; U = np.concatenate([[0, 0], u, [0, 0]])
        du = 1j*(a*kp[1:N+1]*U[4:]*np.conj(U[3:-1]) + b*k*U[3:-1]*np.conj(U[1:-3]) - c*km[1:N+1]*U[1:-3]*U[:-4]) - nu*k**2*u
        return np.concatenate([du.real, du.imag])
    rng = np.random.default_rng(250); u0 = np.zeros(N, complex); u0[:4] = np.exp(2j*np.pi*rng.random(4))
    ts = np.linspace(0, 6, 1201)
    s = solve_ivp(rhs, (0, 6), np.concatenate([u0.real, u0.imag]), rtol=1e-8, atol=1e-11, method='RK45', t_eval=ts)
    U = s.y[:N].T + 1j*s.y[N:].T
    E = np.sum(abs(U)**2, 1); Om = np.sum(k**2*abs(U)**2, 1); ip = Om.argmax(); up = U[ip]
    hi = n > 10; H = np.sum((-phi)**n[hi]*abs(up[hi])**2); S = np.sum(phi**n[hi]*abs(up[hi])**2)
    spec = abs(up)**2
    mono = bool(np.all(np.diff(E) <= 1e-12))
    drop = spec.max()/max(spec[-1], 1e-300)
    return dict(N=N, nu=nu, status=s.status, tpk=s.t[ip], f=abs(H)/S, mono=mono, drop=drop, spec=np.log10(spec + 1e-300))
R = {}
for N in (22, 26, 30):
    t0 = time.time(); r = run(N); R[N] = r
    print(f"N = {N}: nu = {r['nu']:.3e}, status {r['status']}, peak t = {r['tpk']:.2f}, f = {r['f']:.4f}, energy monotone {r['mono']}, spectrum max/top = {r['drop']:.2e}, {time.time()-t0:.0f} s", flush=True)
    print('   log10 |u_n|^2 at peak:', np.round(r['spec'], 1).tolist(), flush=True)
P1 = all(r['mono'] and r['drop'] >= 100 for r in R.values())
P2 = R[22]['f'] > R[26]['f'] > R[30]['f']
P3 = R[30]['f'] < 0.10
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
