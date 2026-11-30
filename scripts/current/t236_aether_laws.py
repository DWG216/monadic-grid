"""t236 (exact finite checks, not a registered test): the laws on the aether's plane. Signs of the determinant by direction; the plane's own zero-sum (triality) against the weights; the trace chords as loops through the three planes."""
import itertools, numpy as np
exec(open('t136_e6_resonance.py').read().split('out = {}')[0])
def sign(s): return int(round(np.linalg.det(np.eye(3)[list(s)])))
diag = lambda s: {(s[c] - c) % 3 for c in range(3)}; anti = lambda s: {(s[c] + c) % 3 for c in range(3)}
for s in itertools.permutations(range(3)):
    print('permutation', s, 'sign', sign(s), ' on one diagonal (l - c const):', len(diag(s)) == 1, ' on one anti-diagonal (l + c const):', len(anti(s)) == 1)
pts = [(c, l) for c in range(3) for l in range(3)]
lines = {frozenset(((P[0] + k*d[0]) % 3, (P[1] + k*d[1]) % 3) for k in range(3)) for P in pts for d in [(0, 1), (1, 0), (1, 1), (1, 2)]}
trip0 = {frozenset(t) for t in itertools.combinations(pts, 3) if sum(p[0] for p in t) % 3 == 0 and sum(p[1] for p in t) % 3 == 0}
print('lines of the plane = triples summing to zero mod 3:', lines == trip0, len(trip0))
u = np.eye(3) - 1/3
for name, L in (('row (c = 0)', [(0, l) for l in range(3)]), ('diagonal (l = c)', [(c, c) for c in range(3)])):
    s = sum(np.concatenate([u[c], -u[l]]) for c, l in L)
    print(name, 'weight sum', np.round(s, 3), ' integer (root lattice):', np.allclose(s, np.round(s)), ' zero:', np.allclose(s, 0))
names = {'A': 'quarks (3,3bar,1)', 'B': 'leptons (1,3,3bar)', 'C': 'antiquarks (3bar,1,3)'}
print('planes:', names)
loops = [(('A', c, l), ('B', l, r), ('C', r, c)) for c, l, r in itertools.product(range(3), repeat=3)]
print('trace chords as loops c to l to r to c through the three planes:', len(loops), ' each sums to zero:', all(np.allclose(sum(W[idx[t]] for t in L), 0) for L in loops))
