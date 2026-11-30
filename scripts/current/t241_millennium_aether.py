"""t241 (exact checks, not a registered test): structures shared by the Millennium problems and the aether.
(a) Poincare: the aether's steps mod 3 and mod 5 generate SL(2,3) = 2T and SL(2,5) = 2I (binary icosahedral; S^3/2I is Poincare's homology sphere).
(b) Hodge: the 27 lines of the Fermat cubic surface come in 3 groups of 9, each labelled by (a, b) in Z3 x Z3 (an aether plane); each line meets 10 others (Schlafli, symmetry W(E6))."""
import itertools, numpy as np
def gen(gs, p):
    I = (1, 0, 0, 1); G = {I}; fr = [I]
    def mm(A, B): return ((A[0]*B[0] + A[1]*B[2]) % p, (A[0]*B[1] + A[1]*B[3]) % p, (A[2]*B[0] + A[3]*B[2]) % p, (A[2]*B[1] + A[3]*B[3]) % p)
    while fr:
        nx = []
        for g in fr:
            for h in gs:
                k = mm(g, h)
                if k not in G: G.add(k); nx.append(k)
        fr = nx
    return G
for p in (3, 5):
    G = gen([(1, 1, 1, 0), (1, 1, 0, 1)], p); S = [g for g in G if (g[0]*g[3] - g[1]*g[2]) % p == 1]
    print(f'(a) Fibonacci step and counting step mod {p}: group order {len(G)}, determinant-1 part {len(S)}', '(SL(2,3) = 2T, 24)' if p == 3 else '(SL(2,5) = 2I, 120)')
W = np.exp(2j*np.pi/3); lines = []
for pairing in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
    (i, j), (k, l) = pairing
    for a, b in itertools.product(range(3), repeat=2):
        v1 = np.zeros(4, complex); v1[i] = -W**a; v1[j] = 1            # x_i = -w^a x_j
        v2 = np.zeros(4, complex); v2[k] = -W**b; v2[l] = 1            # x_k = -w^b x_l
        lines.append((pairing, (a, b), np.array([v1, v2])))
on = all(abs(sum((s*L[2][0] + t*L[2][1])**3)) < 1e-9 for L in lines for s, t in [(0.3, 1.7), (1.1, -0.4)])
meet = [[abs(np.linalg.det(np.vstack([L[2], M[2]]))) < 1e-9 for M in lines] for L in lines]
deg = {sum(meet[x][y] for y in range(27) if y != x) for x in range(27)}
print('(b) 27 lines on x^3 + y^3 + z^3 + w^3 = 0:', len(lines), ', all on the surface:', on, ', each meets', deg, 'others')
within = {sum(meet[x][y] for y in range(27) if y != x and lines[y][0] == lines[x][0]) for x in range(27)}
print('    lines met within the same group of 9:', within, '(in a group, two lines (a,b), (a2,b2) meet exactly when a = a2 or b = b2: rows and columns of the aether plane)')
ok = all(meet[x][y] == ((lines[x][1][0] == lines[y][1][0]) or (lines[x][1][1] == lines[y][1][1])) for x in range(27) for y in range(27) if x != y and lines[x][0] == lines[y][0])
print('    checked:', ok)
