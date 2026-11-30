"""t248: the cube-sum problem on the aether. The 9 flexes of the Fermat cubic as AG(2,3); the CM automorphism W: (x,y,z) to (x,y,wz) as the counting step; the Galois twist of X^3+Y^3=pZ^3; a direct search for cube sums."""
import itertools, numpy as np
w = np.exp(2j*np.pi/3)
# flexes labelled (which coordinate is zero, k): the ratio of the other two (in cyclic order after the zero) is -w^k
def flex(i, k, r=-1):
    v = np.zeros(3, complex); a, b = (i+1) % 3, (i+2) % 3; v[a] = r*w**k; v[b] = 1; return v
labels = [(i, k) for i in range(3) for k in range(3)]
P = {lab: flex(*lab) for lab in labels}
def same(u, v): return np.isclose(abs(np.vdot(u, v))**2, np.vdot(u, u).real*np.vdot(v, v).real)
def ident(v, pts):
    for lab, f in pts.items():
        if same(v, f): return lab
def coll(a, b, c, pts): return abs(np.linalg.det(np.array([pts[a], pts[b], pts[c]]))) < 1e-9
def third(a, b, pts): return next(c for c in pts if c not in (a, b) and coll(a, b, c, pts))
assert all(coll(*l, P) for l in [[(2, k) for k in range(3)]])
lines = {frozenset(t) for t in itertools.combinations(labels, 3) if coll(*t, P)}
print('flexes on the cubic:', all(abs(sum(x**3 for x in P[l])) < 1e-9 for l in labels), '; collinear triples:', len(lines), '(AG(2,3) has 12)')
O = (2, 0)
def add(a, b, pts): return O if False else (third(O, third(a, b, pts), pts) if third(a, b, pts) != O else O)
def addf(a, b, pts):
    c = third(a, b, pts) if a != b else None
    if a == b:   # tangent at a flex meets only a: third point of (a,a) is a itself on a flex; use 2a = -a
        c = a
    return O if c == O else third(O, c, pts)
Pp = (0, 0); Qp = next(l for l in labels if l not in (O, Pp) and not coll(O, Pp, l, P))
def mul(n, a):
    r = O
    for _ in range(n % 3): r = addf(r, a, P)
    return r
coord = {}
for a in range(3):
    for b in range(3): coord[addf(mul(a, Pp), mul(b, Qp), P)] = (a, b)
print('coordinates are a bijection onto F3^2:', len(coord) == 9)
def perm_of(f, pts=P): return {lab: ident(f(pts[lab]), pts) for lab in labels}
Wp = perm_of(lambda v: v*np.array([1, 1, w]))
fixed = [l for l in labels if Wp[l] == l]
def lin(perm):
    o = np.array(coord[perm[O]]); c1 = (np.array(coord[perm[Pp]]) - o) % 3; c2 = (np.array(coord[perm[Qp]]) - o) % 3
    L = np.array([c1, c2]).T % 3
    ok = all(tuple((L @ np.array(coord[l]) + o) % 3) == coord[perm[l]] for l in labels)
    return L, ok
L, affine = lin(Wp)
I2 = np.eye(2, dtype=int); N = (L - I2) % 3
def power(perm, n):
    out = {}
    for l in labels:
        x = l
        for _ in range(n): x = perm[x]
        out[l] = x
    return out
order = next(n for n in range(1, 10) if all(power(Wp, n)[l] == l for l in labels))
print('P1: W affine on the plane:', affine, '; order', order, '; fixed flexes', fixed, '; (L-1)^2 = 0:', not ((N @ N) % 3).any(), '; L != 1:', N.any())
p1 = affine and order == 3 and sorted(fixed) == [(2, 0), (2, 1), (2, 2)] and not ((N @ N) % 3).any() and N.any()
SL = [np.array(m).reshape(2, 2) for m in itertools.product(range(3), repeat=4) if round(np.linalg.det(np.array(m).reshape(2, 2))) % 3 == 1]
T = np.array([[1, 1], [0, 1]]); Ti = np.array([[1, 2], [0, 1]])
def inv(g): return next(h for h in SL if (((g @ h) % 3) == I2).all())
cT = {tuple(((g @ T @ inv(g)) % 3).ravel()) for g in SL}; cTi = {tuple(((g @ Ti @ inv(g)) % 3).ravel()) for g in SL}
p2 = tuple(L.ravel() % 3) in cT | cTi
print('P2: L =', L.tolist(), 'det', round(np.linalg.det(L)) % 3, '; conjugate in SL(2,3) to T:', tuple(L.ravel() % 3) in cT, ', to T^-1:', tuple(L.ravel() % 3) in cTi)
tri = [frozenset((i, k) for k in range(3)) for i in range(3)]
par = all(t in lines for t in tri) and not set().union(*[set(tri[0]) & set(tri[1]), set(tri[1]) & set(tri[2])])
dirs = {}
for l in lines:
    a, b = sorted(l)[:2]; d = tuple((np.array(coord[b]) - np.array(coord[a])) % 3); d = d if d[0] in (1,) or (d[0] == 0 and d[1] == 1) else tuple((2*np.array(d)) % 3)
    dirs.setdefault(d, set()).add(l)
fixdir = [d for d in dirs if d == tuple((L @ np.array(d)) % 3) or d == tuple((2*L @ np.array(d)) % 3)]
tridir = [d for d in dirs if tri[0] in dirs[d]]
p3 = par and fixdir == tridir
print('P3: the coordinate lines x=0, y=0, z=0 are parallel lines of the plane:', par, '; W fixes direction', fixdir, '; coordinate-triangle direction', tridir)
# P4: the twist X^3 + Y^3 = p Z^3, flexes labelled the same way by the ratio after the zero coordinate
p = 17; c = p**(1/3)
def tflex(i, k, cc):
    v = np.zeros(3, complex); a, b = (i+1) % 3, (i+2) % 3
    # ratios: x=0: Y/Z = c w^k ; y=0: Z/X = (1/c) w^k ; z=0: X/Y = -w^k
    if i == 0: v[1] = cc*w**k; v[2] = 1
    if i == 1: v[2] = w**k; v[0] = cc
    if i == 2: v[0] = -w**k; v[1] = 1
    return v
TP = {lab: tflex(*lab, c) for lab in labels}
print('twisted flexes on X^3+Y^3=17Z^3:', all(abs(v[0]**3 + v[1]**3 - p*v[2]**3) < 1e-6 for v in TP.values()))
sig = {lab: ident(tflex(*lab, w*c), TP) for lab in labels}   # Galois: c to w c, w fixed
# W on the Fermat flexes in the same labelling style (ratio after the zero coordinate)
Wlab = perm_of(lambda v: v*np.array([1, 1, w]))
print('P4: Galois sigma (c to wc) on the twist:', sig)
print('    W on the Fermat flexes:          ', Wlab)
Wi = {l: Wlab[Wlab[l]] for l in labels}
p4 = sig == Wlab
print('    sigma equals W:', p4, '; sigma equals W^-1:', sig == Wi)
# P5: direct search a^3 + b^3 = p c^3
M = 3000
cubes = {}
ar = np.arange(-M, M+1, dtype=np.int64); a3 = ar**3
def search(p):
    for cc in range(1, M+1):
        t = p*cc**3 - a3                      # b^3 = p c^3 - a^3
        b = np.rint(np.cbrt(t.astype(float))).astype(np.int64)
        ok = (b**3 == t) & (np.abs(b) <= M) & (ar != 0) & (b != 0)
        idx = np.nonzero(ok)[0]
        for j in idx:
            aa, bb = int(ar[j]), int(b[j])
            if np.gcd.reduce([abs(aa), abs(bb), cc]) == 1: return aa, bb, cc
    return None
good = [7, 13, 17, 31, 43, 53]; bad = [2, 5, 11, 23, 29, 41]
found = {q: search(q) for q in good}; nofind = {q: search(q) for q in bad}
for q, r in found.items(): print('  p =', q, '(', q % 9, 'mod 9):', r if r is None else f'{r[0]}^3 + {r[1]}^3 = {q} * {r[2]}^3')
print('  p = 2, 5 mod 9:', nofind)
p5 = sum(r is not None for r in found.values()) >= 5 and all(r is None for r in nofind.values())
print('SCORES  P1', p1, ' P2', p2, ' P3', p3, ' P4', p4, ' P5', p5)
