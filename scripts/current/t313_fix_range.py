"""t313 (range fix, post hoc in implementation only): find_pi searched |a|, |b| <= 200, too small for p near 10^5 (the registered run crashed there before P3); now 400. Logic unchanged."""
import numpy as np, math
from fractions import Fraction as Fr
def isprime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
# Z[omega] elements as (a, b) = a + b omega, omega^2 = -1 - omega
def mul(x, y): a, b = x; c, d = y; return (a*c - b*d, a*d + b*c - b*d)
def pw(x, k):
    r = (1, 0)
    for _ in range(k): r = mul(r, x)
    return r
SQ3 = (1, 2)   # sqrt(-3) = 1 + 2 omega
QS = [q for q in range(7, 4000) if isprime(q) and q % 3 == 1][:40]
ROOTS = {}
for q in QS:
    r = next(r for r in range(2, q) if (r*r + r + 1) % q == 0); ROOTS[q] = (r, (q - 1 - r) % q)
def symvec(x):
    v = []
    for q in QS:
        for r in ROOTS[q]:
            a = (x[0] + x[1]*r) % q
            if a == 0: v.append(None); continue
            s = pow(a, (q - 1)//3, q)
            v.append(0 if s == 1 else (1 if s == r else 2))
    return v
def find_pi(p):
    for a in range(-400, 401):
        for b in range(-400, 401):
            if a*a - a*b + b*b == p: return (a, b)
def conj(x): a, b = x; return (a - b, -b)
def in_span(v, gens):
    good = [i for i in range(len(v)) if v[i] is not None and all(g[i] is not None for g in gens)]
    for c in [(i, j) for i in range(3) for j in range(3)]:
        if all((c[0]*gens[0][i] + c[1]*gens[1][i]) % 3 == v[i] for i in good): return c
    return None
def points(p, dmax=40, nmax=2*10**6):
    out = []; K = 432*p*p
    for d in range(1, dmax + 1):
        d6 = d**6; n0 = int((K*d6)**(1/3)) + 1
        if n0 > nmax: continue
        n = np.arange(n0, nmax + 1, dtype=np.int64)
        if math.gcd(d, 1) != 1: continue
        val = n.astype(object)**3 - K*d6 if False else None
        f = n.astype(np.float64)**3 - float(K*d6)
        m = np.floor(np.sqrt(np.maximum(f, 0)) + 0.5)
        cand = n[np.abs(m*m - f) <= 1e-6*np.maximum(f, 1)*0 + 4096]
        for nn in cand:
            nn = int(nn); F = nn**3 - K*d6
            if F < 0: continue
            mm = math.isqrt(F)
            if mm*mm == F and math.gcd(nn, d) == 1: out.append((nn, mm, d))
    return out
def cls(pt, p):
    n, m, d = pt; return (m + 12*p*d**3*1, 12*p*d**3*2) if False else ((m + 12*p*d**3), 2*12*p*d**3)
# element m + 12 p d^3 sqrt(-3) = m + 12 p d^3 (1 + 2 omega)
def elem(pt, p): n, m, d = pt; return (m + 12*p*d**3, 24*p*d**3)
# exact elliptic arithmetic on y^2 = x^3 + A (A = -432 p^2) to test small relations
def add(P, Q, A):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2: return None
    l = (3*x1*x1)/(2*y1) if (x1 == x2 and y1 == y2) else (y2 - y1)/(x2 - x1)
    x3 = l*l - x1 - x2; return (x3, l*(x1 - x3) - y1)
def related(P, Q, A, K=6):
    R = None; mults = []
    for k in range(1, K + 1):
        R = add(R, P, A); mults.append(R)
    for M in mults:
        if M is None: continue
        if M == Q or (M[0] == Q[0] and M[1] == -Q[1]): return True
    return False
rule = [int(x) for x in open('/tmp/rule482.txt').read().split()]
P1 = True; P2 = True; spans2 = 0; tested = 0
for p in [q for q in rule if q < 2000]:
    pi = find_pi(p); g = [symvec((0, 1)), symvec(mul(pi, pw(conj(pi), 2)))]
    pts = points(p, 30, 10**6)
    A = Fr(-432*p*p); cs = []; E = []
    for pt in pts[:12]:
        v = symvec(elem(pt, p)); c = in_span(v, g)
        if c is None: P1 = False; print('p', p, 'point', pt, 'class outside the span'); continue
        cs.append(c); E.append((Fr(pt[0], pt[2]**2), Fr(pt[1], pt[2]**3)))
    tested += 1
    indep = any(not related(E[i], E[j], A) and not related(E[j], E[i], A) for i in range(len(E)) for j in range(i + 1, len(E)))
    nz = {c for c in cs if c != (0, 0)}
    span2 = any((a*d - b*c) % 3 != 0 for (a, b) in nz for (c, d) in nz)
    spans2 += span2
    if indep and not span2: P2 = False
    print(f'p {p}: points {len(pts)}, classes {sorted(set(cs))}, two independent found {indep}, span 2 {span2}', flush=True)
print(f'rank-2 primes below 2000 tested {tested}; classes in span: {P1}; span 2 at {spans2}')
# covering search for the hidden generators
def B_form(xi):
    # xi (u + v omega)^3 = A + B sqrt(-3); with x = a + b omega: sqrt(-3) coefficient = b/2
    a0, b0 = xi
    terms = {}
    # (u + v w)^3 coefficients in basis 1, w: expand symbolically with integer polynomials
    c = [(1, 0), (0, 1)]
    def polymul(P, Q):
        R = {}
        for (i, j), x in P.items():
            for (k, l), y in Q.items():
                R[(i + k, j + l)] = R.get((i + k, j + l), (0, 0))
                R[(i + k, j + l)] = (R[(i + k, j + l)][0] + mul(x, y)[0], R[(i + k, j + l)][1] + mul(x, y)[1])
        return R
    L = {(1, 0): (1, 0), (0, 1): (0, 1)}
    C = polymul(polymul(L, L), L); C = {k: mul(xi, v) for k, v in C.items()}
    return {k: Fr(v[1], 2) for k, v in C.items()}   # B(u, v) = sum coeff u^i v^j
P3 = True
for p, known in ((68743, None), (86131, (1033572, 852696900, 7))):
    pi = find_pi(p); g = [symvec((0, 1)), symvec(mul(pi, pw(conj(pi), 2)))]
    if known is None:
        pts = points(p, 8, 2*10**6); known = pts[0] if pts else None
    if known is None: print('p', p, 'no known point found locally'); P3 = False; continue
    c0 = in_span(symvec(elem(known, p)), g); print(f'p {p}: known point {known}, class {c0}', flush=True)
    comp = next((a, b) for a in range(3) for b in range(3) if (a*c0[1] - b*c0[0]) % 3 != 0)
    xi = mul(pw((0, 1), comp[0]), pw(mul(pi, pw(conj(pi), 2)), comp[1]))
    Bf = B_form(xi); U = 20000; hit = None
    coeffs = {k: float(v) for k, v in Bf.items()}
    for u in range(-U, U + 1):
        v = np.arange(-U, U + 1, dtype=np.float64)
        val = sum(cf*(u**i)*(v**j) for (i, j), cf in coeffs.items())/(12*p)
        w = np.round(np.cbrt(val)); ok = np.nonzero(np.abs(w**3 - val) < 1e-11*np.maximum(1, np.abs(val)) + 1e-6)[0]
        for idx in ok:
            vv = int(v[idx]); ww = int(w[idx])
            if ww == 0 or math.gcd(math.gcd(u, vv), ww) != 1: continue
            B = sum(Fr(cf)*(u**i)*(vv**j) for (i, j), cf in Bf.items())
            if B == 12*p*ww**3: hit = (u, vv, ww); break
        if hit: break
    print(f'p {p}: complementary class {comp}, covering point within {U}: {hit}', flush=True)
    if not hit: P3 = False
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
