"""t245 (exact checks, not a registered test): the gap in the score. Chord frequencies are (sum of weights) . v; the laws sit at 0; every other chord's sum is a nonzero lattice vector, so its frequency is bounded away from 0 outside finitely many hyperplanes of keys."""
import itertools, numpy as np
exec(open('t136_e6_resonance.py').read().split('out = {}')[0])           # W (27 x 9), states, idx
T = list(itertools.combinations(range(27), 3))
sums = {t: W[list(t)].sum(0) for t in T}
laws = [t for t in T if np.abs(sums[t]).max() < 1e-9]
non = [t for t in T if np.abs(sums[t]).max() >= 1e-9]
norms = np.array([np.linalg.norm(sums[t]) for t in non])
print('chords', len(T), 'laws', len(laws), 'others', len(non))
print('(i) smallest |sum of weights| over non-law chords:', round(float(norms.min()), 6), ' (squared', round(float(norms.min()**2), 6), ')')
# distinct directions (hyperplanes of keys where some non-law chord has zero frequency)
dirs = set()
for t in non:
    s = sums[t]; s = s/np.linalg.norm(s); k = next(i for i in range(9) if abs(s[i]) > 1e-9)
    if s[k] < 0: s = -s
    dirs.add(tuple(np.round(s, 6)))
print('(ii) distinct hyperplanes of keys on which some non-law chord stands still:', len(dirs))
# triality: is the sum in the root lattice of SU(3)^3 (each 3-block of coordinates integer)?
root = sum(1 for t in non if np.allclose(sums[t], np.round(sums[t])))
print('(iii) non-law chords neutral under the centre (sum in the root lattice):', root, ' charged:', len(non) - root)
# (iv) for keys uniform on the unit sphere of the 6-dimensional Cartan (sum-zero in each block), the gap Delta(v) = min |s . v|
rng = np.random.default_rng(245); B = np.linalg.svd(W.T @ W)[0][:, :6]            # orthonormal basis of the weight span
S = np.array([sums[t] for t in non])
gaps = []
for _ in range(20000):
    g = rng.normal(size=6); v = B @ (g/np.linalg.norm(g)); gaps.append(np.abs(S @ v).min())
gaps = np.array(gaps)
for eps in (0.001, 0.003, 0.01, 0.03):
    print(f'(iv) share of unit keys with gap below {eps}: {np.mean(gaps < eps):.4f}  (ratio to eps: {np.mean(gaps < eps)/eps:.2f})')
print('(iv) median gap over unit keys:', round(float(np.median(gaps)), 4))
# (v) are the nearest non-white chords exactly one root of E6 away? E6's 72 roots = differences of 27-weights of squared length 2
roots = {tuple(np.round(W[a] - W[b], 6)) for a in range(27) for b in range(27) if a != b and abs(np.dot(W[a] - W[b], W[a] - W[b]) - 2) < 1e-9}
nearest = [t for t in non if abs(np.dot(sums[t], sums[t]) - 2) < 1e-9]
print('(v) E6 roots found:', len(roots), '; non-law chords at the minimum:', len(nearest), '; all of them sum to a root:', all(tuple(np.round(sums[t], 6)) in roots for t in nearest))
print('(v) squared lengths of non-law sums that occur:', sorted({round(float(np.dot(sums[t], sums[t])), 4) for t in non}))
