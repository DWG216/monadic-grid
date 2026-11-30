"""t252: the descent for x^3 + y^3 = p over K = Q(w): candidates alpha in K*/K*^3 of norm a cube, torsors B_alpha(s, t) + 24p z^3 = 0 (alpha (s + t w)^3 = A + B w), local solvability by Hensel-certified tree search."""
import itertools, math, numpy as np
def mul(x, y):
    a, b = x; c, d = y
    return (a*c - b*d, a*d + b*c - b*d)
def pw(x, n):
    r = (1, 0)
    for _ in range(n): r = mul(r, x)
    return r
def conj(x): a, b = x; return (a - b, -b)
def binary_B(alpha):
    # u = s + t w ; coefficients of s^(3-k) t^k in alpha u^3, keep the w-part
    u = [(1, 0), (0, 1)]
    def pmul(P, Q):
        R = [(0, 0)]*(len(P) + len(Q) - 1)
        for i, x in enumerate(P):
            for j, y in enumerate(Q):
                z = mul(x, y); R[i+j] = (R[i+j][0] + z[0], R[i+j][1] + z[1])
        return R
    u3 = pmul(pmul(u, u), u)
    return [mul(alpha, c)[1] for c in u3]
def vq(n, q):
    if n == 0: return 99
    k = 0
    while n % q == 0: n //= q; k += 1
    return k
def make_F(b, c):
    def F(s, t, z, M): return (b[0]*s**3 + b[1]*s*s*t + b[2]*s*t*t + b[3]*t**3 + c*z**3) % M
    def G(s, t, z):
        return (3*b[0]*s*s + 2*b[1]*s*t + b[2]*t*t, b[1]*s*s + 2*b[2]*s*t + 3*b[3]*t*t, 3*c*z*z)
    return F, G
CAP = 4000; capped = [0]
def local(b, c, q, KMAX=12):
    F, G = make_F(b, c)
    # charts: (s, t, 1); (s, 1, q z'); (1, q t', q z')
    charts = [lambda x, y: (x, y, 1), lambda x, y: (x, 1, q*y), lambda x, y: (1, q*x, q*y)]
    for ch in charts:
        nodes = [(x, y) for x in range(q) for y in range(q)] if q <= 61 else None
        if nodes is None:
            X, Y = np.meshgrid(np.arange(q, dtype=object), np.arange(q, dtype=object))
            nodes = list(zip(X.ravel().tolist(), Y.ravel().tolist()))
        k = 1; M = q
        nodes = [(x, y) for x, y in nodes if F(*ch(x, y), M) == 0]
        while nodes and k <= KMAX:
            for x, y in nodes:
                g = G(*ch(x, y)); m = min(vq(int(gi), q) for gi in g)
                if 2*m + 1 <= k: return True
            if k == KMAX: break
            new = []
            for x, y in nodes:
                for dx in range(q):
                    for dy in range(q):
                        X2, Y2 = x + dx*q**k, y + dy*q**k
                        if F(*ch(X2, Y2), q**(k+1)) == 0: new.append((X2, Y2))
                if len(new) > CAP: capped[0] += 1; break
            nodes = new[:CAP]; k += 1
    return False
def fast_local(b, c, q):
    # quick smooth-point test mod q (vectorised) for larger q
    s = np.arange(q, dtype=np.int64)[:, None]; t = np.arange(q, dtype=np.int64)[None, :]
    bb = [x % q for x in b]; cc = c % q
    Fv = (bb[0]*s**3 % q + bb[1]*s*s*t % q + bb[2]*s*t*t % q + bb[3]*t**3 % q + cc) % q
    g1 = (3*bb[0]*s*s + 2*bb[1]*s*t + bb[2]*t*t) % q; g2 = (bb[1]*s*s + 2*bb[2]*s*t + 3*bb[3]*t*t) % q; g3 = (3*cc) % q
    ok = (Fv == 0) & ((g1 != 0) | (g2 != 0) | (g3 != 0))
    return bool(ok.any())
def primes(n): return [x for x in range(2, n) if all(x % d for d in range(2, int(x**0.5) + 1))]
def find_pi(p):
    for a in range(-40, 41):
        for b in range(-40, 41):
            if a*a - a*b + b*b == p: return (a, b)
def selmer(p):
    w = (0, 1)
    if p % 3 == 2: cands = {(i, 0): pw(w, i) for i in range(3)}
    else:
        pi = find_pi(p)
        # cube-free representatives: (pi pibar^2)^j = pi^j pibar^(2j mod 3) times a cube
        cands = {(i, j): mul(pw(w, i), mul(pw(pi, j), pw(conj(pi), (2*j) % 3))) for i in range(3) for j in range(3)}
    S = []; detail = {}
    test_primes = sorted(set([2, 3, p] + primes(60)))
    for key, al in cands.items():
        b = binary_B(al); c = 24*p; ok = True; bad = None
        for q in test_primes:
            res = fast_local(b, c, q) if q > 3 else False
            if not res: res = local(b, c, q, KMAX=12 if q <= 3 else 4)
            if not res: ok = False; bad = q; break
        detail[key] = bad
        if ok: S.append(key)
    return S, detail, cands
an = {}
for line in open('t251_run1.log'):
    if line.startswith('p '):
        p = int(line.split()[1]); L = float(line.split('L(1) = ')[1].split(';')[0])
        r9 = p % 9
        an[p] = 1 if r9 in (4, 7, 8) else (0 if abs(L) > 1e-8 else 2)
import sys
PMIN = int(sys.argv[1]) if len(sys.argv) > 1 else 5
rows = []
for p in [x for x in primes(400) if x >= PMIN]:
    S, det, cands = selmer(p); sp = round(math.log(len(S), 3)) if S else -1
    closed = all(tuple((a + b) % 3 for a, b in zip(x, y)) in set(S) for x in S for y in S)
    rows.append((p, p % 9, S, sp, an[p], closed))
    print(f'p {p:3d} ({p%9} mod 9): S\' = {S}  s\' = {sp}  analytic rank {an[p]}  closed {closed}  first failing prime per candidate {det}')
P1 = all((0, 0) in r[2] for r in rows)
P2 = all(r[3] == r[4] for r in rows)
P3 = all(((1, 0) in r[2]) == (r[1] == 8) for r in rows if r[0] % 3 == 2)
P4 = all(len(r[2]) == 3 and all(k[1] != 0 for k in r[2] if k != (0, 0)) for r in rows if r[1] in (4, 7))
print('mismatches s\' vs rank:', [(r[0], r[3], r[4]) for r in rows if r[3] != r[4]])
print('tree cap hits:', capped[0])
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4)
