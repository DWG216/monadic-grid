"""t233 (exact finite check, not a pre-registered test): a family's 9 tones with rows, columns and determinant chords are the affine plane of order 3, the aether's 9 points; the hand swap and the golden step act on it."""
import itertools, numpy as np
exec(open('t136_e6_resonance.py').read().split('out = {}')[0])
D = [(0, 1), (1, 0), (1, 1), (1, 2)]; pts = [(c, l) for c in range(3) for l in range(3)]
line = lambda P, d: frozenset(((P[0] + k*d[0]) % 3, (P[1] + k*d[1]) % 3) for k in range(3))
lines = {line(P, d) for P in pts for d in D}; cls = lambda L: next(d for d in D if any(line(P, d) == L for P in pts))
rows = {frozenset((c, l) for l in range(3)) for c in range(3)}; cols = {frozenset((c, l) for c in range(3)) for l in range(3)}
dets = {frozenset((i, s[i]) for i in range(3)) for s in itertools.permutations(range(3))}
print('12 lines of AG(2,3) = rows + columns + determinant chords:', (rows | cols | dets) == lines, len(lines))
wA = {(c, l): W[idx[('A', c, l)]] for c, l in pts}
print('resonant (weights sum 0) lines per direction:', {d: sum(np.abs(sum(wA[p] for p in L)).max() < 1e-9 for L in lines if cls(L) == d) for d in D})
def mul(x, y): a, b = x; c, d = y; return ((a*c + b*d) % 3, (a*d + b*c + b*d) % 3)          # F9 = F3[phi], phi^2 = phi + 1
def frob(x): r = (1, 0); [r := mul(r, x) for _ in range(3)]; return r
Mphi = np.array([mul((1, 0), (0, 1)), mul((0, 1), (0, 1))]).T % 3; Mfr = np.array([frob((1, 0)), frob((0, 1))]).T % 3
def inv(G): d = int(round(np.linalg.det(G))) % 3; return np.array([[G[1, 1], -G[0, 1]], [-G[1, 0], G[0, 0]]])*pow(d, -1, 3) % 3
def act(M): return {d: next(e for e in D if any(tuple((k*np.array(e)) % 3) == tuple(int(v) % 3 for v in M @ np.array(d)) for k in (1, 2))) for d in D}
T = np.array([[0, 1], [1, 0]])
good = [np.array(g).reshape(2, 2) for g in itertools.product(range(3), repeat=4) if round(np.linalg.det(np.array(g).reshape(2, 2))) % 3 and ((inv(np.array(g).reshape(2, 2)) @ Mfr @ np.array(g).reshape(2, 2)) % 3 == T).all()]
print('identifications with hand swap (Frobenius) = 3 <-> 3bar (transpose):', len(good))
for G in good: print(' golden step on directions (rows (0,1), columns (1,0), laws (1,1), (1,2)):', act((inv(G) @ Mphi @ G) % 3), ' two steps (phi^2 = i):', act((inv(G) @ Mphi @ Mphi @ G) % 3))
