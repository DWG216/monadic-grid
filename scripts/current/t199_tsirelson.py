"""t199: CHSH bounds for meeting-term (local) and cross-term (record) correlations. See PREDICTIONS_t199.md."""
import itertools, numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(199)
def S(E): return E[0] - E[1] + E[2] + E[3]   # E(a,b), E(a,b'), E(a',b), E(a',b')
# P1: deterministic local assignments
best = max(S([A[0]*B[0], A[0]*B[1], A[1]*B[0], A[1]*B[1]]) for A in itertools.product([-1,1],repeat=2) for B in itertools.product([-1,1],repeat=2))
print("P1 max S (meeting term only):", best)
# P2/P3: unit vectors
def S_vec(x, d):
    v = x.reshape(4, d); v = v/np.linalg.norm(v, axis=1, keepdims=True); a, a2, b, b2 = v
    return S([a@b, a@b2, a2@b, a2@b2])
tops = {}
for d in range(2, 7):
    m = max(-minimize(lambda x: -S_vec(x, d), rng.normal(size=4*d)).fun for _ in range(20)); tops[d] = m
print("P2 optimizer max by dimension:", {d: round(m, 9) for d, m in tops.items()}, "2sqrt2 =", round(2*np.sqrt(2), 9))
mx = 0
for d in range(2, 7):
    v = rng.normal(size=(200000, 4, d)); v /= np.linalg.norm(v, axis=2, keepdims=True)
    a, a2, b, b2 = v[:,0], v[:,1], v[:,2], v[:,3]
    s = (a*b).sum(1) - (a*b2).sum(1) + (a2*b).sum(1) + (a2*b2).sum(1); mx = max(mx, s.max())
print("P3 largest of 10^6 random draws:", round(mx, 6))
# single phase (d = 2) closed form at 0, 90, 45, -45 degrees
ang = np.radians([0, 90, 45, -45]); c = lambda x, y: np.cos(x - y)
print("phase settings 0,90 | 45,-45:", round(S([c(ang[0],ang[2]), c(ang[0],ang[3]), c(ang[1],ang[2]), c(ang[1],ang[3])]), 9))
# P4: PR box Gram feasibility: 4x4 Gram of (a,a',b,b') with unit diagonal, cross block = PR correlations
E = np.array([[1, 1], [1, -1]]); best_min = -np.inf
for _ in range(20000):
    t = rng.uniform(-1, 1, 2); G = np.eye(4); G[0,1] = G[1,0] = t[0]; G[2,3] = G[3,2] = t[1]; G[:2,2:] = E; G[2:,:2] = E.T
    best_min = max(best_min, np.linalg.eigvalsh(G).min())
print("P4 PR box: largest minimum Gram eigenvalue over free entries:", round(best_min, 4), "(must be >= 0 to be inner products)")
r2 = 2*np.sqrt(2)
print()
print("P1:", "PASS" if best == 2 else "FAIL")
print("P2:", "PASS" if all(abs(m - r2) < 1e-6 for m in tops.values()) else "FAIL")
print("P3:", "PASS" if mx <= r2 + 1e-9 else "FAIL")
print("P4:", "PASS" if best_min < 0 else "FAIL")
