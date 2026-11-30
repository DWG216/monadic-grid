"""t237 (exact finite checks, not a registered test): the aether's group. Built from the golden step, the hand swap, the counting step and the 9 shifts on F9 = F3[phi]; its action on the plane's 4 directions; the Hesse configuration of the Fermat cubic's flexes."""
import itertools, numpy as np
def mul(x, y): a, b = x; c, d = y; return ((a*c + b*d) % 3, (a*d + b*c + b*d) % 3)
def frob(x): r = (1, 0); [r := mul(r, x) for _ in range(3)]; return r
def mat(f): return tuple(int(v) % 3 for v in np.array([f((1, 0)), f((0, 1))]).T.ravel())
PHI = mat(lambda x: mul(x, (0, 1))); FROB = mat(frob); COUNT = (1, 1, 0, 1)        # counting step: unipotent shear
def mm(A, B): A = np.array(A).reshape(2, 2); B = np.array(B).reshape(2, 2); return tuple(((A @ B) % 3).ravel())
def det(A): return (A[0]*A[3] - A[1]*A[2]) % 3
def gen(gs):
    G = {(1, 0, 0, 1)}; frontier = [(1, 0, 0, 1)]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gs:
                k = mm(g, h)
                if k not in G: G.add(k); nxt.append(k)
        frontier = nxt
    return G
for name, gs in (('golden step', [PHI]), ('golden step + hand swap', [PHI, FROB]), ('+ counting step', [PHI, FROB, COUNT])):
    G = gen(gs); S = {g for g in G if det(g) == 1}
    print(f'{name}: order {len(G)}, determinant-1 part {len(S)}', end='')
    if len(S) == 8: print(' (quaternions Q8: every element of order 4 squares to -1:', all(mm(g, g) == (2, 0, 0, 2) for g in S if g not in {(1, 0, 0, 1), (2, 0, 0, 2)}), ')')
    elif len(S) == 24: print(' (SL(2,3) = binary tetrahedral 2T, centre {1, -1}:', {g for g in S if all(mm(g, h) == mm(h, g) for h in S)} == {(1, 0, 0, 1), (2, 0, 0, 2)}, ')')
    else: print()
print('with the 9 shifts: affine group order', 9*len(gen([PHI, FROB, COUNT])), '; determinant-1 affine group (Hessian, ASL(2,3)) order', 9*24)
# action of GL(2,3) on the 4 directions
D = [(0, 1), (1, 0), (1, 1), (1, 2)]
def dact(g):
    A = np.array(g).reshape(2, 2)
    return tuple(next(j for j, e in enumerate(D) if any(tuple((k*np.array(e)) % 3) == tuple((A @ np.array(d)) % 3) for k in (1, 2))) for d in D)
GL = gen([PHI, FROB, COUNT]); perms = {dact(g) for g in GL}
print('GL(2,3) moves the 4 directions as', len(perms), 'permutations (S4 = 24)')
# the family identification of t233 (Frobenius = transpose); label directions rows (0,1), cols (1,0); laws (1,1), (1,2) in family coordinates
keep_split = [g for g in GL if {dact(g)[2], dact(g)[3]} == {2, 3}]
keep_each = [g for g in GL if dact(g)[2] == 2 and dact(g)[3] == 3]
print('in family coordinates: elements keeping laws as laws:', len(keep_split), '; keeping each sign:', len(keep_each))
# Hesse configuration: base points of the pencil x^3 + y^3 + z^3 - 3 t x y z, the flexes of the Fermat cubic
w = np.exp(2j*np.pi/3)
P = [np.array(v, complex) for v in ([0, 1, -1], [0, 1, -w], [0, 1, -w**2], [-1, 0, 1], [-w, 0, 1], [-w**2, 0, 1], [1, -1, 0], [1, -w, 0], [1, -w**2, 0])]
on_fermat = all(abs((p**3).sum()) < 1e-12 and abs(p.prod()) < 1e-12 for p in P)
col = [t for t in itertools.combinations(range(9), 3) if abs(np.linalg.det(np.array([P[i] for i in t]))) < 1e-9]
print('9 points on every cubic of the Hesse pencil (Fermat included):', on_fermat, '; collinear triples:', len(col), '; lines through each point:', {sum(i in t for t in col) for i in range(9)})
