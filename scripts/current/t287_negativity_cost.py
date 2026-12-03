"""t287: classical simulation cost of t Strange states under Clifford circuits, set by Wigner negativity on F3^(2t)."""
import numpy as np, itertools, functools
rng = np.random.default_rng(287); w = np.exp(2j*np.pi/3)
X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, w, w*w]); A0 = np.zeros((3, 3)); [A0.__setitem__(((-j) % 3, j), 1) for j in range(3)]
def D1(a, b): return w**(2*a*b)*np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b)
A1 = {(a, b): D1(a, b) @ A0 @ D1(a, b).conj().T for a in range(3) for b in range(3)}
def W1(rho): return {k: np.trace(rho @ A).real/3 for k, A in A1.items()}
s = np.array([0, 1, -1])/np.sqrt(2); RS = np.outer(s, s.conj()); WS = W1(RS)
M1 = sum(abs(v) for v in WS.values()); print(f'P1: sum |W| of the Strange state = {M1:.15f} (5/3 = {5/3:.15f})')
# single-qutrit gates and their point maps (searched over affine SL(2,3) maps)
F = np.array([[w**(j*k) for k in range(3)] for j in range(3)])/np.sqrt(3); Ps = np.diag([w**((2*j*j) % 3) for j in range(3)])
def rand_rho(n):
    G = rng.normal(size=(3**n, 3**n)) + 1j*rng.normal(size=(3**n, 3**n)); R = G @ G.conj().T; return R/np.trace(R).real
def find_map1(U):
    tests = [rand_rho(1) for _ in range(5)]
    for m in itertools.product(range(3), repeat=4):
        Mx = np.array(m).reshape(2, 2)
        if round(np.linalg.det(Mx)) % 3 != 1: continue
        for c in itertools.product(range(3), repeat=2):
            ok = all(abs(W1(U @ r @ U.conj().T)[tuple((Mx @ np.array(v) + c) % 3)] - W1(r)[v]) < 1e-12 for r in tests for v in A1)
            if ok: return Mx, np.array(c)
    return None
mapF, mapP = find_map1(F), find_map1(Ps)
print('point maps: F', mapF[0].tolist(), mapF[1].tolist(), ' P', mapP[0].tolist(), mapP[1].tolist())
SUM = np.zeros((9, 9))
for x in range(3):
    for y in range(3): SUM[3*x + (x + y) % 3, 3*x + y] = 1
def Wn(rho, n):
    out = {}
    for v in itertools.product(range(3), repeat=2*n):
        A = functools.reduce(np.kron, [A1[(v[2*i], v[2*i+1])] for i in range(n)]); out[v] = np.trace(rho @ A).real/3**n
    return out
MS = np.array([[1, 0, 0, 0], [0, 1, 0, -1], [1, 0, 1, 0], [0, 0, 0, 1]]) % 3
tests = [rand_rho(2) for _ in range(3)]
sum_ok = all(abs(Wn(SUM @ r @ SUM.T, 2)[tuple(MS @ np.array(v) % 3)] - Wn(r, 2)[v]) < 1e-12 for r in tests for v in Wn(r, 2))
print('SUM point map (a1, b1 - b2, a1 + a2, b2) verified:', sum_ok)
def circuit(t):
    g = []
    for layer in range(3):
        for q in range(t): g.append(('F' if rng.random() < 0.5 else 'P', q))
        for q in range(t - 1): g.append(('S', q))
    return g
def push(pts, gates):   # pts: array (N, 2t)
    for g, q in gates:
        if g in 'FP':
            Mx, c = mapF if g == 'F' else mapP; sub = pts[:, 2*q:2*q+2]; pts[:, 2*q:2*q+2] = (sub @ Mx.T + c) % 3
        else:
            sub = pts[:, 2*q:2*q+4]; pts[:, 2*q:2*q+4] = (sub @ MS.T) % 3
    return pts
WE = W1(np.diag([1, 0, 0]).astype(complex)); ind = {k: round(3*v) for k, v in WE.items()}   # indicator of Z outcome 0 on qutrit 1
print('measurement indicator (3 W_E):', ind)
keys = list(WS); probs = np.array([abs(WS[k]) for k in keys])/M1; signs = np.array([np.sign(WS[k]) for k in keys])
def estimate(t, gates, N, stab=False):
    if stab:
        W0 = W1(np.diag([1, 0, 0]).astype(complex)); k0 = list(W0); pr = np.array([abs(W0[k]) for k in k0]); M0 = pr.sum(); pr = pr/M0; sg = np.array([np.sign(W0[k]) for k in k0])
        idx = rng.choice(9, size=(N, t), p=pr); pts = np.array(k0)[idx].reshape(N, 2*t); sign = np.prod(sg[idx], axis=1); Mt = M0**t
    else:
        idx = rng.choice(9, size=(N, t), p=probs); pts = np.array(keys)[idx].reshape(N, 2*t); sign = np.prod(signs[idx], axis=1); Mt = M1**t
    pts = push(pts, gates)
    hit = np.array([ind[(a, b)] for a, b in pts[:, :2]])
    est = sign*Mt*hit; return est.mean(), est.std()
def exact(t, gates):
    psi = functools.reduce(np.kron, [s]*t).astype(complex)
    for g, q in gates:
        U = F if g == 'F' else Ps if g == 'P' else SUM; k = 1 if g in 'FP' else 2
        U = functools.reduce(np.kron, [np.eye(3**q), U, np.eye(3**(t - q - k))]); psi = U @ psi
    return float(np.sum(np.abs(psi.reshape(3, -1)[0])**2))
sds = {}; P3 = True
for t in range(1, 9):
    gates = circuit(t); m, sd = estimate(t, gates, 10**6); sds[t] = sd
    line = f't {t}: estimate {m:.4f}, sd per sample {sd:.3f}, M = (5/3)^t = {M1**t:.3f}'
    if t <= 6:
        p = exact(t, gates); z = (m - p)/(sd/1e3); P3 &= abs(z) < 4; line += f', exact {p:.4f}, z {z:+.2f}'
    print(line, flush=True)
ts = np.arange(2, 9); slope = np.polyfit(ts, np.log([sds[t] for t in ts]), 1)[0]
print(f'P2: fitted slope of log(sd) vs t = {slope:.3f} (log 5/3 = {np.log(5/3):.3f}, ratio {slope/np.log(5/3):.3f})')
stab_sd = [estimate(t, circuit(t), 10**5, stab=True)[1] for t in range(1, 9)]
print('P4: stabilizer-state sd for t = 1 to 8:', [round(x, 3) for x in stab_sd])
print('SCORES  P1', abs(M1 - 5/3) < 1e-12, ' P2', abs(slope/np.log(5/3) - 1) < 0.1, ' P3', P3, ' P4', max(stab_sd) < 1)
