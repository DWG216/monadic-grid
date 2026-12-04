"""t295 POST HOC (not the registered run): GOY sign fixed (my bug: the GOY c-term needs +c for energy conservation with a + b + c = 0; the registered run broke energy conservation and blew up)."""
import numpy as np, time
from scipy.integrate import solve_ivp
# ---- P1-P3 exact checks (integer matrices; sympy is not installed)
def mm(A, B, p=None):
    C = [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]], [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]
    return [[v % p for v in r] for r in C] if p else C
I2 = [[1, 0], [0, 1]]
def order(M, p=None):
    P = [[v % p for v in r] for r in M] if p else M
    for n in range(1, 50):
        if P == I2: return n
        P = mm(P, M, p)
MS = [[0, 1], [1, 1]]; MG = [[0, 1], [-1, -1]]
irrS = all((x*x - x - 1) % 3 for x in range(3))   # no root mod 3 means irreducible (degree 2)
oS = order(MS, 3); M4 = MS
for _ in range(3): M4 = mm(M4, MS, 3)
fourth = M4 == [[2, 0], [0, 2]]
print('Sabra step: charpoly x^2 - x - 1, irreducible mod 3', irrS, ' order mod 3', oS, ' M^4 = -I mod 3', fourth)
oG_Z = order(MG)
N3 = [[(MG[i][j] - I2[i][j]) % 3 for j in range(2)] for i in range(2)]
unip = mm(N3, N3, 3) == [[0, 0], [0, 0]] and N3 != [[0, 0], [0, 0]]
print('GOY step: charpoly x^2 + x + 1, order over Z', oG_Z, ' mod 3 unipotent, not identity', unip, ' order mod 3', order(MG, 3))
P1 = irrS and oS == 8 and fourth; P2 = oG_Z == 3 and unip
# P3: phi^2 and -phi as powers of phi in F9 = F3[phi]/(phi^2 - phi - 1); represent a + b phi as (a, b)
def mul(u, v): a, b = u; c, d = v; return ((a*c + b*d) % 3, (a*d + b*c + b*d) % 3)
pw = {}; z = (1, 0)
for e in range(8): pw[z] = e; z = mul(z, (0, 1))
e2D = pw[mul((0, 1), (0, 1))]; e3D = pw[(0, 2)]
print('exponents in F9: 2D weight phi^2 = phi^%d, 3D weight -phi = phi^%d' % (e2D, e3D))
P3 = e2D % 2 == 0 and e3D % 2 == 1
# ---- P4 dynamics
phi = (1 + 5**0.5)/2; a, b, c = 1.0, -1/phi**2, -1/phi
N = 20; n = np.arange(N); k = phi**n; nu = 1e-6
kp = np.concatenate([k, [phi**N, phi**(N+1)]]); km = np.concatenate([[phi**-2, phi**-1], k])
f = np.zeros(N, complex); f[1] = 0.01*(1 + 1j)
def nl(u, model):
    U = np.concatenate([[0, 0], u, [0, 0]])
    if model == 'sabra':
        return 1j*(a*kp[1:N+1]*U[4:]*np.conj(U[3:-1]) + b*k*U[3:-1]*np.conj(U[1:-3]) - c*km[1:N+1]*U[1:-3]*U[:-4])
    return 1j*np.conj(a*kp[1:N+1]*U[3:-1]*U[4:] + b*k*U[1:-3]*U[3:-1] + c*km[1:N+1]*U[1:-3]*U[:-4])
rng = np.random.default_rng(295)
for model in ('sabra', 'goy'):
    u = rng.normal(size=N) + 1j*rng.normal(size=N)
    print(model, 'inviscid dE/dt check', float(np.sum(np.real(np.conj(u)*nl(u, model)))))
amp = {}
for model in ('sabra', 'goy'):
    def rhs(t, y):
        u = y[:N] + 1j*y[N:]; du = nl(u, model) - nu*k**2*u + f
        return np.concatenate([du.real, du.imag])
    u0 = np.zeros(N, complex); u0[:4] = 0.1*np.exp(2j*np.pi*rng.random(4))
    T0, T1 = 100.0, 600.0; ts = np.linspace(T0, T1, 5001); t0 = time.time()
    s = solve_ivp(rhs, (0, T1), np.concatenate([u0.real, u0.imag]), rtol=1e-7, atol=1e-10, t_eval=ts)
    U = s.y[:N].T + 1j*s.y[N:].T; spec = np.mean(abs(U)**2, 0); L = np.log10(spec)
    inert = np.arange(3, 14); fit = np.polyfit(inert, L[inert], 1); r = L[inert] - np.polyval(fit, inert)
    per = {}
    for P in range(2, 9):
        per[P] = abs(np.sum(r*np.exp(2j*np.pi*inert/P)))*2/len(inert)
    amp[model] = per
    print(f'{model}: status {s.status}, {time.time() - t0:.0f} s; slope {fit[0]:.3f} decades per shell; log10 spectrum', np.round(L, 2).tolist())
    print('   residual amplitude by period (decades):', {P: round(v, 4) for P, v in per.items()})
P4 = max(amp['goy'], key=amp['goy'].get) == 3 and amp['sabra'][3] <= 0.5*amp['goy'][3]
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4)
