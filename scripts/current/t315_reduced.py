"""t315 (reduced basis, changed after the registered local stage failed; labelled): gamma is searched in an LLL basis of Z[s] for the alpha-weighted norm sum |alpha_k|^(2/3) |gamma_k|^2, so the box balances the three embeddings. Otherwise as t315_second_descent.py.
t315: second 3-descent on the counting-step covering F(u, v) = u^3 - 3u^2 v + v^3 = 3 p w^3, through K = Q(zeta_9)^+ = Q(s), s^3 = 3s - 1.
usage: python3 t315_second_descent.py calib R | hard R"""
import sys, math, time, numpy as np
from fractions import Fraction as Fr
from itertools import product
# ---------- Z[s] with polynomial or integer coefficients ----------
def red(c):  # c: list of 5 coefficients (s^0..s^4) -> 3, using s^3 = 3s - 1, s^4 = 3s^2 - s
    c0, c1, c2, c3, c4 = c
    return (sub(c0, c3), add(add(c1, sc(c3, 3)), sc(c4, -1)), add(c2, sc(c4, 3)))
def add(a, b):
    if isinstance(a, dict):
        r = dict(a)
        for k, v in b.items(): r[k] = r.get(k, 0) + v
        return {k: v for k, v in r.items() if v}
    return a + b
def sc(a, n): return {k: n*v for k, v in a.items()} if isinstance(a, dict) else n*a
def sub(a, b): return add(a, sc(b, -1))
def pm(a, b):
    if isinstance(a, dict) or isinstance(b, dict):
        if not isinstance(a, dict): a = {(0, 0, 0): a} if a else {}
        if not isinstance(b, dict): b = {(0, 0, 0): b} if b else {}
        r = {}
        for k1, v1 in a.items():
            for k2, v2 in b.items():
                k = tuple(x + y for x, y in zip(k1, k2)); r[k] = r.get(k, 0) + v1*v2
        return {k: v for k, v in r.items() if v}
    return a*b
def zero(x): return {} if isinstance(x, dict) else 0
def mul(x, y):
    c = [zero(x[0])]*5
    for i in range(3):
        for j in range(3): c[i + j] = add(c[i + j], pm(x[i], y[j]))
    return red(c)
def pw(x, k):
    r = (1, 0, 0)
    for _ in range(k): r = mul(r, x)
    return r
def norm(x):
    cols = [x, mul(x, (0, 1, 0)), mul(x, (0, 0, 1))]
    M = [[cols[j][i] for j in range(3)] for i in range(3)]
    return (M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))
def sigma(x):  # s -> s^2 - 2
    return red_lin(x, (-2, 0, 1))
def red_lin(x, S):
    r = (x[0], 0, 0); S2 = mul(S, S)
    return tuple(r[i] + x[1]*S[i] + x[2]*S2[i] for i in range(3))
EMB = sorted([2*math.cos(2*math.pi*k/9) for k in (1, 2, 4)])
def emb(x): return [x[0] + x[1]*e + x[2]*e*e for e in EMB]
def is_cube(x):
    r = [math.copysign(abs(v)**(1/3), v) for v in emb(x)]
    V = np.array([[1, e, e*e] for e in EMB]); c = np.linalg.solve(V, r); g = tuple(int(round(v)) for v in c)
    return pw(g, 3) == tuple(x)
# ---------- checks of the ground ----------
s = (0, 1, 0); one = (1, 0, 0)
assert all(abs(e**3 - 3*e + 1) < 1e-12 for e in EMB)
assert mul(s, (3, 0, -1)) == one                    # t = 1/s = 3 - s^2
assert sigma(sigma(sigma(s))) == s and sigma(s) != s
U1, U2 = s, (-1, 1, 0)                             # units s, s - 1
assert abs(norm(U1)) == 1 and abs(norm(U2)) == 1
UNITS = [mul(pw(U1, i), pw(U2, j)) for i in range(3) for j in range(3)]
assert not any(is_cube(u) for u in UNITS[1:])      # 9 distinct classes mod cubes: all of U / U^3
P3 = (1, 1, 0); assert abs(norm(P3)) == 3            # s + 1 above 3
def Fform(u, v): return u**3 - 3*u*u*v + v**3
for (u, v) in [(2, 5), (-3, 7), (11, 4)]:
    assert norm((u - 3*v, 0, v)) == Fform(u, v)        # N(u - t v) = F(u, v)
def find_pi(p, B=80):
    rng = np.arange(-B, B + 1)
    a, b, c = np.meshgrid(rng, rng, rng, indexing='ij')
    N = np.ones_like(a, dtype=float)
    for e in EMB: N *= a + b*e + c*e*e
    for idx in np.argwhere(np.abs(np.abs(N) - p) < 0.5):
        x = tuple(int(rng[i]) for i in idx)
        if abs(norm(x)) == p: return x
def assoc(x, y):  # x / y a unit?
    n = norm(y); yb = mul(y, sigma(y)); ybar = mul(sigma(y), sigma(sigma(y)))
    q = mul(x, ybar)
    return all(v % n == 0 for v in q) and abs(norm(x)) == abs(n)
def alphas(p):
    pi = find_pi(p); pis = [pi, sigma(pi), sigma(sigma(pi))]
    assert not assoc(pis[0], pis[1]) and not assoc(pis[0], pis[2])
    pats = [(a, b, c) for a in range(3) for b in range(3) for c in range(3) if (a + b + c) % 3 == 1]
    out = []
    for e in UNITS:
        for (a, b, c) in pats:
            al = mul(mul(e, P3), mul(mul(pw(pis[0], a), pw(pis[1], b)), pw(pis[2], c)))
            out.append(al)
    return out
def lll(Bm, delta=0.75):
    B = [list(map(float, r)) for r in Bm]; T = [[int(i == j) for j in range(3)] for i in range(3)]
    def gs(B):
        Bs = []; mu = [[0.0]*3 for _ in range(3)]
        for i in range(3):
            v = B[i][:]
            for j in range(i):
                mu[i][j] = sum(a*b for a, b in zip(B[i], Bs[j]))/sum(a*a for a in Bs[j]); v = [a - mu[i][j]*b for a, b in zip(v, Bs[j])]
            Bs.append(v)
        return Bs, mu
    k = 1
    while k < 3:
        for j in range(k - 1, -1, -1):
            Bs, mu = gs(B); q = round(mu[k][j])
            if q: B[k] = [a - q*b for a, b in zip(B[k], B[j])]; T[k] = [a - q*b for a, b in zip(T[k], T[j])]
        Bs, mu = gs(B); n = lambda v: sum(a*a for a in v)
        if n(Bs[k]) >= (delta - mu[k][k - 1]**2)*n(Bs[k - 1]): k += 1
        else: B[k], B[k - 1] = B[k - 1], B[k]; T[k], T[k - 1] = T[k - 1], T[k]; k = max(k - 1, 1)
    return T
BASIS = {}
def basis_for(al):
    key = tuple(al)
    if key not in BASIS:
        wts = [abs(v)**(1/3) for v in emb(al)]
        rows = [[wts[k]*e for k, e in enumerate(emb(b))] for b in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        T = lll(rows); BASIS[key] = [tuple(T[i][0]*1 + 0 for _ in [0]) and (T[i][0], T[i][1], T[i][2]) for i in range(3)]
    return BASIS[key]
def ternary(al):
    bs = basis_for(al)
    g = tuple({mono: c for mono, c in ((tuple(int(i == m) for i in range(3)), bs[m][k]) for m in range(3)) if c} for k in range(3))
    g3 = mul(mul(g, g), g)
    al_p = tuple({(0, 0, 0): v} if v else {} for v in al)
    b = mul(al_p, g3)
    return b    # b[1] = 0 is the cubic; b[0], b[2] give u - 3v, v
# ---------- search ----------
def cubic_roots(a3, a2, a1, a0):
    B = a2/a3; C = a1/a3; D = a0/a3
    p_ = C - B*B/3; q_ = 2*B**3/27 - B*C/3 + D
    disc = (q_/2)**2 + (p_/3)**3
    sq = np.sqrt(disc.astype(complex)); w = -q_/2 + sq
    w = np.where(np.abs(w) < 1e-300, -q_/2 - sq, w)
    u = w**(1/3)
    om = np.exp(2j*np.pi/3); roots = []
    for k in range(3):
        uk = u*om**k
        y = np.where(np.abs(uk) > 0, uk - p_/(3*np.where(np.abs(uk) > 0, uk, 1)), 0)
        roots.append(y - B/3)
    return roots
def evalform(F, r, s_, t):
    return sum(v*(r**i)*(s_**j)*(t**k) for (i, j, k), v in F.items())
def search(F, R, cap=None):
    # choose a variable with a pure cube term to solve for
    perm = next(pm_ for pm_ in [(0, 1, 2), (1, 2, 0), (2, 0, 1)] if F.get(tuple(3 if i == pm_[2] else 0 for i in range(3)), 0))
    def coef_t(F, k):  # coefficients of t^k as dict over (i, j) of the other two variables
        d = {}
        for mono, v in F.items():
            if mono[perm[2]] == k: d[(mono[perm[0]], mono[perm[1]])] = d.get((mono[perm[0]], mono[perm[1]]), 0) + v
        return d
    cs = [coef_t(F, k) for k in range(4)]
    a3 = float(cs[3].get((0, 0), 0)); hits = set()
    y = np.arange(-R, R + 1, dtype=np.float64)
    for x in range(0, R + 1):
        co = [sum(v*(float(x)**i)*(y**j) for (i, j), v in cs[k].items()) if cs[k] else np.zeros_like(y) for k in range(3)]
        roots = cubic_roots(a3, co[2], co[1], co[0])
        for rt in roots:
            t = np.round(rt.real); ok = (np.abs(rt.imag) < 1e-4*(1 + np.abs(rt.real))) & (np.abs(rt.real - t) < 1e-3)
            for idx in np.nonzero(ok)[0]:
                vals = [0, 0, 0]; vals[perm[0]] = x; vals[perm[1]] = int(y[idx]); vals[perm[2]] = int(t[idx])
                if vals == [0, 0, 0]: continue
                if evalform(F, *vals) == 0:
                    g = math.gcd(math.gcd(vals[0], vals[1]), vals[2]); hits.add(tuple(v//g for v in vals))
        if cap and time.time() > cap: return hits, x
    return hits, R
# ---------- classes (from t313) ----------
def isprime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
def mw(x, y): a, b = x; c, d = y; return (a*c - b*d, a*d + b*c - b*d)
def pww(x, k):
    r = (1, 0)
    for _ in range(k): r = mw(r, x)
    return r
QS = [q for q in range(7, 4000) if isprime(q) and q % 3 == 1][:40]
ROOTS = {}
for q in QS:
    rr = next(r for r in range(2, q) if (r*r + r + 1) % q == 0); ROOTS[q] = (rr, (q - 1 - rr) % q)
def symvec(x):
    v = []
    for q in QS:
        for r in ROOTS[q]:
            a = (x[0] + x[1]*r) % q
            if a == 0: v.append(None); continue
            t = pow(a, (q - 1)//3, q); v.append(0 if t == 1 else (1 if t == r else 2))
    return v
def find_piw(p):
    for a in range(-400, 401):
        for b in range(-400, 401):
            if a*a - a*b + b*b == p: return (a, b)
def conjw(x): a, b = x; return (a - b, -b)
def in_span(v, gens):
    good = [i for i in range(len(v)) if v[i] is not None and all(g[i] is not None for g in gens)]
    for c in [(i, j) for i in range(3) for j in range(3)]:
        if all((c[0]*gens[0][i] + c[1]*gens[1][i]) % 3 == v[i] for i in good): return c
    return None
def to_E(rst, al, p):
    b = ternary(al)
    vals = [evalform(c, *rst) if c else 0 for c in b]
    assert vals[1] == 0
    v = vals[2]; u = vals[0] + 3*v
    Fv = Fform(u, v); q = Fr(Fv, 3*p)
    num, den = q.numerator, q.denominator
    cn = round(abs(num)**(1/3)) if num else 0; cd = round(den**(1/3))
    for d1 in (-1, 0, 1):
        for d2 in (-1, 0, 1):
            if (cn + d1)**3 == abs(num) and (cd + d2)**3 == den: w = Fr((cn + d1)*(1 if num > 0 else -1), cd + d2); break
        else: continue
        break
    else: return None
    U, V = 2*u, 2*v; W = w
    x = Fr(U*U - U*V + V*V)/(W*W)
    A = Fr(-3*U*U*V + 3*U*V*V) - Fr(Fform(U, V), 2)
    y = A/(W**3)
    assert y*y == x**3 - 432*p*p, 'not on E'
    return x, y
def cls_of(x, y, p, gens):
    d = math.isqrt(x.denominator); assert d*d == x.denominator
    m = y*d**3; assert m.denominator == 1; m = int(m)
    return in_span(symvec((m + 12*p*d**3, 24*p*d**3)), gens)
def run(p, R, cap=None):
    piw = find_piw(p); gens = [symvec((0, 1)), symvec(mw(piw, pww(conjw(piw), 2)))]
    found = []; reach = R
    for al in alphas(p):
        F = ternary(al)[1]
        hits, reach_al = search(F, R, cap); reach = min(reach, reach_al)
        for h in hits:
            pt = to_E(h, al, p)
            if pt is None or pt[0] == 0: continue
            c = cls_of(pt[0], pt[1], p, gens)
            found.append((c, pt, h))
        if cap and time.time() > cap: break
    return found, reach
if __name__ == '__main__':
    mode, R = sys.argv[1], int(sys.argv[2])
    if mode == 'calib':
        rule = [int(x) for x in open('/tmp/rule482.txt').read().split()]
        ps = [q for q in rule if q < 2000 and q % 9 == 1]
        good = 0
        for p in ps:
            t0 = time.time(); found, _ = run(p, R)
            om = [f for f in found if f[0] and f[0][0] != 0]
            good += bool(om)
            best = min((max(abs(f[1][0].numerator), f[1][0].denominator) for f in om), default=None)
            print(f'p {p}: points {len(found)}, with omega component {len(om)}, smallest x-size {best}, {time.time() - t0:.0f} s', flush=True)
        print(f'calibration: {good} of {len(ps)}'); print('SCORE P1', good >= 20)
    else:
        for p in (68743, 86131):
            t0 = time.time(); found, reach = run(p, R)
            om = [f for f in found if f[0] and f[0][0] != 0]
            print(f'p {p}: R {reach}: points {len(found)}, with omega component {len(om)}, {time.time() - t0:.0f} s', flush=True)
            for f in om[:3]: print('   class', f[0], 'x =', f[1][0], 'from', f[2], flush=True)
