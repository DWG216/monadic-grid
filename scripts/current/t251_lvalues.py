"""t251: L(E_p, 1) for X^3 + Y^3 = pZ^3 from point counts; conductor and root number fixed by t-independence; normalised values 9 R(p) and their square parts."""
import math, numpy as np
def primes(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].tolist()
NMAX = 16000
PR = primes(NMAX)
CNT = {}
for q in PR:
    if q % 3 == 1:
        x = np.arange(q, dtype=np.int64); CNT[q] = np.bincount((x*x % q)*x % q, minlength=q)
def a_q(q, p):
    if q % 3 != 1 or q == p: return 0
    cnt = CNT[q]; v = np.arange(q); naff = int(np.dot(cnt, cnt[(p - v) % q]))
    return q + 1 - (naff + 3)
def coeffs(p, n):
    a = np.zeros(n + 1); a[1] = 1
    for q in PR:
        if q > n: break
        aq = a_q(q, p); bad = q in (3, p)
        pw = [1, aq]
        qk = q; k = 1
        while qk*q <= n: pw.append(0 if bad else aq*pw[-1] - q*pw[-2]); qk *= q
        # multiply into a: a[m q^k] = a[m] a[q^k] for m coprime to q
        new = a.copy()
        qk = q; k = 1
        while qk <= n:
            m = np.arange(1, n//qk + 1); m = m[m % q != 0]
            new[m*qk] = a[m]*pw[k]
            qk *= q; k += 1
        a = new
    return a
def L1(a, N, eps, t):
    n = np.arange(1, len(a)); sN = math.sqrt(N)
    return float(np.sum(a[1:]/n*(np.exp(-2*math.pi*n*t/sN) + eps*np.exp(-2*math.pi*n/(t*sN)))))
Om0 = math.gamma(1/3)**3/(2*math.pi*math.sqrt(3))
def cube_sum(p, M=300):
    ar = np.arange(-M, M + 1, dtype=np.int64); a3 = ar**3
    for c in range(1, M + 1):
        t = p*c**3 - a3; b = np.rint(np.cbrt(t.astype(float))).astype(np.int64)
        ok = (b**3 == t) & (np.abs(b) <= M)
        if ok.any(): j = np.nonzero(ok)[0][0]; return int(ar[j]), int(b[j]), c
    return None
def is_sq(m): r = math.isqrt(m); return r*r == m
rows = []
for p in [q for q in PR if 5 <= q < 400]:
    a = coeffs(p, NMAX)
    best = []
    for N in (9*p*p, 27*p*p):
        for eps in (1, -1):
            vals = [L1(a, N, eps, t) for t in (1.0, 1.1, 1.25)]
            best.append((max(vals) - min(vals), N, eps, vals[0]))
    good = [b for b in best if b[0] < 1e-8]
    expN = 9*p*p if p % 9 in (1, 8) else 27*p*p; expe = -1 if p % 9 in (4, 7, 8) else 1
    ok1 = len(good) == 1 and good[0][1] == expN and good[0][2] == expe
    spread, N, eps, L = min(best)
    R9 = 9*L*p**(1/3)/Om0; m = round(R9)
    j = 0; s = m
    while s and s % 3 == 0: s //= 3; j += 1
    cs = cube_sum(p) if p % 9 == 1 else None
    rows.append(dict(p=p, r=p % 9, ok1=ok1, ngood=len(good), N=N//(p*p), eps=eps, L=L, R9=R9, m=m, near=abs(R9 - m), j=j, s=s, cs=cs))
    print(f'p {p:3d} ({p%9} mod 9): N = {N//(p*p)} p^2, eps {eps:+d}, unique {ok1}; L(1) = {L:.10f}; 9R = {R9:.8f}' + (f' = 3^{j} * {s}' if abs(L) > 1e-8 else '') + (f'; cube sum {cs}' if p % 9 == 1 else ''))
P1 = all(r['ok1'] for r in rows)
P2 = all(abs(r['L']) < 1e-8 for r in rows if r['r'] in (4, 7, 8))
nz = [r for r in rows if r['r'] in (1, 2, 5) and abs(r['L']) > 1e-8]
P3 = all(r['near'] < 1e-6 for r in nz)
P4 = all(r['m'] > 0 and is_sq(r['s']) for r in nz)
P5 = all((abs(r['L']) < 1e-8) == (r['cs'] is not None) for r in rows if r['r'] == 1)
print('square parts s > 1:', [(r['p'], r['s']) for r in nz if r['s'] > 1])
print('3-exponent j by class:', {c: sorted({r['j'] for r in nz if r['r'] == c}) for c in (1, 2, 5)})
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4, ' P5', P5)
