"""t246 (exact checks, not a registered test): 't Hooft's flux sectors (e, m) in Z3 x Z3 under the duality moves.
S: (e, m) to (-m, e) (electric-magnetic exchange); T: (e, m) to (e + m, m) (theta to theta + 2 pi, the Witten effect).
Compare with the aether's steps on its plane: the quantum phase i = phi^2 and the counting step (shear)."""
import itertools, numpy as np
D = {(1, 0): 'electric', (0, 1): 'magnetic', (1, 1): 'dyonic (1,1)', (1, 2): 'dyonic (1,2)'}
def norm(v):
    v = (v[0] % 3, v[1] % 3)
    for d in D:
        if any(((k*d[0]) % 3, (k*d[1]) % 3) == v for k in (1, 2)): return d
S = np.array([[0, -1], [1, 0]]); T = np.array([[1, 1], [0, 1]])
act = lambda M: {D[d]: D[norm(M @ np.array(d))] for d in D}
print('S on directions:', act(S))
print('T on directions:', act(T))
print('S and T preserve the Dirac pairing e m\' - m e\' (det 1 mod 3):', round(np.linalg.det(S)) % 3 == 1, round(np.linalg.det(T)) % 3 == 1)
def gen(gs):
    G = {(1, 0, 0, 1)}; fr = [(1, 0, 0, 1)]
    while fr:
        nx = []
        for g in fr:
            for h in gs:
                k = tuple(((np.array(g).reshape(2, 2) @ h) % 3).ravel())
                if k not in G: G.add(k); nx.append(k)
        fr = nx
    return G
G = gen([S % 3, T % 3]); print('S and T generate a group of order', len(G), '(SL(2,3) = 2T has 24)')
# the aether's identification: labels = electric, magnetic; laws = the two dyonic directions
print('S swaps the labels and swaps the laws (as phi^2 = i does, Theorem 4):', act(S)['electric'] == 'magnetic' and act(S)['magnetic'] == 'electric' and act(S)['dyonic (1,1)'] == 'dyonic (1,2)')
print('T fixes one label and cycles the other through both laws (as the counting step does):', act(T)['electric'] == 'electric' and act(T)['magnetic'] == 'dyonic (1,1)' and act(T)['dyonic (1,1)'] == 'dyonic (1,2)' and act(T)['dyonic (1,2)'] == 'magnetic')
# the pairing that makes tones and flexes duals (Theorem 8) versus the Dirac pairing: which directions are isotropic (mutually local) for each?
dirac = lambda a, b: (a[0]*b[1] - a[1]*b[0]) % 3
four = lambda a, b: (a[0]*b[0] - a[1]*b[1]) % 3
print('isotropic under the Dirac pairing (every line can condense alone):', [D[d] for d in D if dirac(d, d) == 0])
print('self-dual under the aether pairing x c - y l (the laws):', [D[d] for d in D if four(d, d) == 0])
