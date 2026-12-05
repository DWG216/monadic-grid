"""t326: the first layer of the anticyclotomic Z_3-tower of K = Q(w) is K_1 = K(cbrt 3) (Q(cbrt 3) has discriminant -243, Gal(K_1/Q) = S_3, conjugation inverts).
Over Q(cbrt 3), x^3 + y^3 = p splits up to isogeny into the cubic twists by 1, 3, 9: C_p, C_3p, C_9p. So the first layer is read from L(C_3p, 1) and L(C_9p, 1).
Conductor by the smallest spread of the approximate functional equation over N = 3^a p^2; values 9 L(1) n^(1/3)/Omega0."""
import math, numpy as np, sys
def primes(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].tolist()
NMAX = 400000
PR = primes(NMAX)
def zw_mul(a, b): (x1, y1), (x2, y2) = a, b; return (x1*x2 - y1*y2, x1*y2 + y1*x2 - y1*y2)
def zw_sub(a, b): return (a[0] - b[0], a[1] - b[1])
def zw_norm(a): return a[0]*a[0] - a[0]*a[1] + a[1]*a[1]
def zw_div_round(a, b):
    (x1, y1), (x2, y2) = a, b; n = zw_norm(b); cx, cy = x2 - y2, -y2
    px = x1*cx - y1*cy; py = x1*cy + y1*cx - y1*cy
    return (round(px / n), round(py / n))
def gcd_zw(a, b):
    while b != (0, 0):
        q = zw_div_round(a, b); a, b = b, zw_sub(a, zw_mul(q, b))
    return a
def sqrtm3(q):  # sqrt(-3) mod q, q = 1 mod 3, Tonelli-Shanks
    a = q - 3; s, e = q - 1, 0
    while s % 2 == 0: s //= 2; e += 1
    z = 2
    while pow(z, (q - 1)//2, q) != q - 1: z += 1
    m, c, t, r = e, pow(z, s, q), pow(a, s, q), pow(a, (s + 1)//2, q)
    while t != 1:
        i, tt = 0, t
        while tt != 1: tt = tt*tt % q; i += 1
        b = pow(c, 1 << (m - i - 1), q); m, c, t, r = i, b*b % q, t*b*b % q, r*b % q
    return r
UNITS = [(1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1), (1, 1)]
PI = {}
for q in PR:
    if q % 3 != 1: continue
    r = (-1 + sqrtm3(q)) * pow(2, -1, q) % q
    g = gcd_zw((q, 0), (r, -1))
    pri = next(zw_mul(g, u) for u in UNITS if zw_mul(g, u)[0] % 3 == 2 and zw_mul(g, u)[1] % 3 == 0)
    PI[q] = (pri, r)
W = np.exp(2j*np.pi/3)
def a_q(q, n):
    if q % 3 != 1 or n % q == 0: return 0
    (x, y), r = PI[q]
    k = [1, r, r*r % q].index(pow(n, (q - 1)//3, q))
    return int(round(-2*(np.conj(W**k)*(x + y*W)).real))
def coeffs(n_tw, n):
    a = np.zeros(n + 1); a[1] = 1
    bads = {3} | {q for q in PR if q < 1000 and n_tw % q == 0}
    for q in PR:
        if q > n: break
        aq = a_q(q, n_tw); bad = q in bads; pw = [1, aq]; qk = q
        while qk*q <= n: pw.append(0 if bad else aq*pw[-1] - q*pw[-2]); qk *= q
        new = a.copy(); qk = q; kk = 1
        while qk <= n:
            m = np.arange(1, n//qk + 1); m = m[m % q != 0]; new[m*qk] = a[m]*pw[kk]; qk *= q; kk += 1
        a = new
    return a
Om0 = math.gamma(1/3)**3/(2*math.pi*math.sqrt(3))
def L1(n_tw, p):
    best = None
    for aexp in (2, 3, 4, 5, 6):
        N = 3**aexp * p * p; sN = math.sqrt(N); n = min(int(8*sN) + 10, NMAX)
        a = coeffs(n_tw, n); k = np.arange(1, len(a))
        for eps in (1, -1):
            f = lambda t: float(np.sum(a[1:]/k*(np.exp(-2*math.pi*k/(t*sN)) + eps*np.exp(-2*math.pi*k*t/sN))))
            v1, v2 = f(1.0), f(1.25)
            spread = abs(v1 - v2)
            if best is None or spread < best[0]: best = (spread, aexp, eps, v1)
    return best
def v3(m):
    m = abs(int(m)); k = 0
    if m == 0: return 'inf'
    while m % 3 == 0: m //= 3; k += 1
    return k
rule = set(int(x) for x in open('/tmp/rule482.txt').read().split())
ps = [p for p in primes(1000) if p % 9 == 1]
for p in ps:
    out = []
    for n_tw in (p, 3*p, 9*p):
        spread, aexp, eps, L = L1(n_tw, p)
        val = 9*L*n_tw**(1/3)/Om0
        out.append(f'n = {n_tw}: N = 3^{aexp} p^2, eps {eps:+d}, spread {spread:.1e}, 9 L n^(1/3)/Om0 = {val:.4f}')
    three_cube = pow(3, (p - 1)//3, p) == 1
    print(f'p {p} (rank {2 if p in rule else 0}; 3 a cube mod p: {three_cube}):', ' | '.join(out), flush=True)
