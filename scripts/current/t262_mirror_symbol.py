"""t262: the mirror cubic symbol (pibar/pi)_3 against points (L(1) = 0, rank 2) or commas (L(1) != 0, Sha 3-part 9) for x^3 + y^3 = p z^3, p = 1 mod 9. L-values by t253's method (cubic Jacobi sums); new primes 2000 to 3000."""
import math, numpy as np
NMAX = 120000
def primes(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].tolist()
PR = primes(NMAX)
def powmod(a, e, q):
    r = np.ones_like(a); b = a % q
    while e:
        if e & 1: r = r*b % q
        b = b*b % q; e >>= 1
    return r
CH = {}   # q -> (chi index array, J as (c0, c1, c2))
for q in PR:
    if q % 3 != 1: continue
    u = np.arange(q, dtype=np.int64); v = powmod(u, (q - 1)//3, q)
    r1 = next(int(x) for x in v[1:] if x != 1)
    k = np.full(q, -1); k[v == 1] = 0; k[v == r1] = 1; k[v == (r1*r1) % q] = 2; k[0] = -1
    uu = np.arange(2, q); s = (k[uu] + k[(1 - uu) % q]) % 3
    J = np.bincount(s, minlength=3)
    CH[q] = (k, J)
W = np.exp(2j*np.pi/3)
def a_q(q, p):
    if q % 3 != 1 or q == p: return 0
    k, J = CH[q]; Jc = J[0] + J[1]*W + J[2]*W*W; kp = k[p % q]
    return int(round(-2*(np.conj(W**kp)*Jc).real))
def brute_a(q, p):
    x = np.arange(q, dtype=np.int64); cnt = np.bincount((x*x % q)*x % q, minlength=q); v = np.arange(q)
    return q + 1 - (int(np.dot(cnt, cnt[(p - v) % q])) + 3)
P1 = all(a_q(q, p) == brute_a(q, p) for p in (19, 73) for q in PR if q < 500 and q % 3 == 1 and q != p)
print('P1 Jacobi formula matches point counts for q < 500 at p = 19, 73:', P1)
def coeffs(p, n):
    a = np.zeros(n + 1); a[1] = 1
    for q in PR:
        if q > n: break
        aq = a_q(q, p); bad = q in (3, p); pw = [1, aq]; qk = q
        while qk*q <= n: pw.append(0 if bad else aq*pw[-1] - q*pw[-2]); qk *= q
        new = a.copy(); qk = q; kk = 1
        while qk <= n:
            m = np.arange(1, n//qk + 1); m = m[m % q != 0]; new[m*qk] = a[m]*pw[kk]; qk *= q; kk += 1
        a = new
    return a
def L1(p):
    N = 27*p*p; sN = math.sqrt(N); n = int(7.6*sN) + 10
    a = coeffs(p, min(n, NMAX)); k = np.arange(1, len(a))
    vals = [float(np.sum(a[1:]/k*(np.exp(-2*math.pi*k*t/sN) + np.exp(-2*math.pi*k/(t*sN))))) for t in (1.0, 1.2)]
    return vals[0], abs(vals[0] - vals[1])

def primary(p):
    # pi = a + b w with norm a^2 - ab + b^2 = p, a = 2 mod 3, b = 0 mod 3
    for b in range(-int(2*math.sqrt(p)) - 3, int(2*math.sqrt(p)) + 4):
        for a in range(-int(2*math.sqrt(p)) - 3, int(2*math.sqrt(p)) + 4):
            if a*a - a*b + b*b == p and a % 3 == 2 and b % 3 == 0: return a, b
def mirror_symbol(p):
    a, b = primary(p)
    r = next(x for x in range(2, p) if (x*x + x + 1) % p == 0 and (a + b*x) % p == 0)   # w -> r kills pi
    pib = (a + b*r*r) % p                                                                  # pibar = a + b w^2
    v = pow(pib, (p - 1)//3, p)
    return a, b, {1: 0, r: 1, r*r % p: 2}[v]
rows = []
known = {}
for line in open('t253_run1.log'):
    if line.startswith('p ') and 'L(1) =' in line:
        known[int(line.split()[1].rstrip(':'))] = abs(float(line.split('L(1) = ')[1].split(' ')[0])) < 1e-6
for p in [x for x in PR if x < 3000 and x % 9 == 1]:
    a, b, s = mirror_symbol(p)
    if p in known: zero = known[p]; L = None; spread = None
    else: L, spread = L1(p); zero = abs(L) < 1e-6
    rows.append((p, s, zero))
    print(f'p {p:4d}: pi = {a} + {b}w; s = w^{s}; L(1) = 0: {zero}' + ('' if L is None else f' (L = {L:.9f}, t-spread {spread:.1e}, new)'), flush=True)
ins = [r for r in rows if r[0] < 2000]; out = [r for r in rows if r[0] >= 2000]
def decides(rs):
    z = {r[1] for r in rs if r[2]}; nz = {r[1] for r in rs if not r[2]}; return not (z & nz), z, nz
d1, z1, nz1 = decides(ins)
print('in-sample:', len(ins), 'primes; symbol values with L = 0:', sorted(z1), 'with L != 0:', sorted(nz1))
P2 = d1 and z1 == {0}
rule = (lambda r: (r[1] == 0) == r[2])
P3 = d1 and all(((r[1] in z1) == r[2]) for r in out)
print('out-of-sample:', len(out), 'primes; zero share', round(sum(r[2] for r in out)/max(len(out), 1), 3))
print('SCORES  P1', d1, ' P2', P2 if d1 else None, ' P3', P3 if d1 else None)
