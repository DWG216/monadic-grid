"""t253: L(1) of X^3 + Y^3 = pZ^3 for p = 1 mod 9 up to 2000 via cubic Jacobi sums; does "2 is a cube mod p" decide rank 2 against hidden commas?"""
import math, numpy as np
NMAX = 80000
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
old = {}
for line in open('t251_run1.log'):
    if line.startswith('p '):
        old[int(line.split()[1])] = float(line.split('L(1) = ')[1].split(';')[0])
rows = []
for p in [x for x in PR if x < 2000 and x % 9 == 1]:
    L, spread = L1(p); two = pow(2, (p - 1)//3, p) == 1; three = pow(3, (p - 1)//3, p) == 1
    rows.append((p, L, spread, two, three))
    print(f'p {p:4d}: L(1) = {L:.9f} (t-spread {spread:.1e}); 2 a cube: {two}; 3 a cube: {three}' + (f'; t251 {old[p]:.9f}' if p in old else ''))
P2 = all(abs(r[1] - old[r[0]]) < 1e-8 for r in rows if r[0] in old)
ins = [r for r in rows if r[0] < 400]; out = [r for r in rows if r[0] > 400]
zero = lambda r: abs(r[1]) < 1e-6
P3 = all(zero(r) == r[3] for r in ins)
P4 = all(zero(r) == r[3] for r in out) if P3 else all(zero(r) != r[3] for r in out) if all(zero(r) != r[3] for r in ins) else None
share = sum(zero(r) for r in out)/len(out)
P5 = 0.3 <= share <= 0.8
print('in-sample: zero iff 2 a cube:', P3, '; zero iff 2 NOT a cube:', all(zero(r) != r[3] for r in ins))
print(f'out-of-sample: {len(out)} primes, share with L(1) = 0: {share:.3f}; zero iff 2 a cube on out-sample: {all(zero(r) == r[3] for r in out)}')
print('max t-spread:', max(r[2] for r in rows))
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4, ' P5', P5)
