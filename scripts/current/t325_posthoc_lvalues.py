"""t325 post hoc (labelled, not registered): the 3-part of 9 L(1) p^(1/3)/Omega0 for rank-0 primes where the local test says c(p) = 0 (deeper Sha expected) against rank-0 primes where it says c(p) != 0.
a_q from the primary prime pi_q (J(chi_pi, chi_pi) = pi for primary pi), validated against t253's Jacobi sums for q < 500."""
import math, numpy as np, sys
def primes(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].tolist()
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 900000
PR = primes(NMAX)
def zw_div_round(a, b):  # a / b in Z[w] rounded; elements (x, y) = x + y w
    (x1, y1), (x2, y2) = a, b
    n = x2*x2 - x2*y2 + y2*y2
    # a * conj(b), conj(x + y w) = (x - y) - y w
    cx, cy = x2 - y2, -y2
    px = x1*cx - y1*cy; py = x1*cy + y1*cx - y1*cy
    return (round(px / n), round(py / n))
def zw_mul(a, b): (x1, y1), (x2, y2) = a, b; return (x1*x2 - y1*y2, x1*y2 + y1*x2 - y1*y2)
def zw_sub(a, b): return (a[0] - b[0], a[1] - b[1])
def zw_norm(a): return a[0]*a[0] - a[0]*a[1] + a[1]*a[1]
def gcd_zw(a, b):
    while b != (0, 0):
        q = zw_div_round(a, b); a, b = b, zw_sub(a, zw_mul(q, b))
    return a
UNITS = [(1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1), (1, 1)]
PI = {}
for q in PR:
    if q % 3 != 1: continue
    r = next(x for x in range(2, q) if (x*x + x + 1) % q == 0)
    g = gcd_zw((q, 0), (r, -1))           # pi | (r - w): w = r mod pi
    assert zw_norm(g) == q
    pri = next(zw_mul(g, u) for u in UNITS if zw_mul(g, u)[0] % 3 == 2 and zw_mul(g, u)[1] % 3 == 0)
    PI[q] = (pri, r)
W = np.exp(2j*np.pi/3)
def a_q(q, p):
    if q % 3 != 1 or q == p: return 0
    (x, y), r = PI[q]
    pc = pow(p, (q - 1)//3, q); k = [1, r, r*r % q].index(pc)
    J = x + y*W
    return int(round(-2*(np.conj(W**k)*J).real))
# validation against t253's Jacobi-sum a_q
ns = {}; exec(open('t253_rank2_law.py').read().split("P1 = all(")[0].replace('NMAX = 80000', 'NMAX = 500'), ns); CH = ns['CH']
ok = all(a_q(q, p) == CH and False or a_q(q, p) == (lambda qq, pp: int(round(-2*(np.conj(W**CH[qq][0][pp % qq])*(CH[qq][1][0] + CH[qq][1][1]*W + CH[qq][1][2]*W*W)).real)))(q, p) for p in (19, 73) for q in ns['PR'] if q < 500 and q % 3 == 1 and q != p)
print('a_q from primary pi matches Jacobi sums (q < 500, p = 19, 73):', ok, flush=True)
def coeffs(p, n):
    a = np.zeros(n + 1); a[1] = 1
    for q in PR:
        if q > n: break
        aq = a_q(q, p); bad = q in (3, p); pw = [1, aq]; qk = q
        while qk*q <= n: pw.append(0 if bad else aq*pw[-1] - q*pw[-2]); qk *= q
        if aq == 0 and not bad and q % 3 == 2:
            pass
        new = a.copy(); qk = q; kk = 1
        while qk <= n:
            m = np.arange(1, n//qk + 1); m = m[m % q != 0]; new[m*qk] = a[m]*pw[kk]; qk *= q; kk += 1
        a = new
    return a
Om0 = math.gamma(1/3)**3/(2*math.pi*math.sqrt(3))
def L1(p):
    N = 27*p*p; sN = math.sqrt(N); n = min(int(7.6*sN) + 10, NMAX)
    a = coeffs(p, n); k = np.arange(1, len(a))
    return float(np.sum(a[1:]/k*(np.exp(-2*math.pi*k/sN) + np.exp(-2*math.pi*k/sN))))
def v3(m):
    m = abs(m); k = 0
    while m and m % 3 == 0: m //= 3; k += 1
    return k
rows = [l.split() for l in open('t325_run.log')]
deep = [int(r[0]) for r in rows if r[1] == '0' and int(r[3]) > 0]
plain = [int(r[0]) for r in rows if r[1] == '0' and int(r[3]) == 0]
pick = lambda xs: [x for x in xs if 7.6*math.sqrt(27)*x + 10 < NMAX][:12]
for label, xs in (('rank 0, test says c = 0', pick(deep)), ('rank 0, test says c != 0', pick(plain[60:]))):
    for p in xs:
        v = 9*L1(p)*p**(1/3)/Om0; m = round(v)
        print(f'{label}: p {p}: 9 L p^(1/3)/Omega0 = {v:.4f} (nearest {m}), 3-adic valuation {v3(m)}', flush=True)
