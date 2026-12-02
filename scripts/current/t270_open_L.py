"""t270: L(1) for x^3 + y^3 = p (y^2 = x^3 - 432 p^2) at the four primes t268/t269 left open, with controls.
a_q for q = 1 mod 3 from the cubic residue of p modulo the primary prime pi_q = a + b w (a = 2, b = 0 mod 3):
a_q = s * Tr(w^(e k) * pi'), k from p^((q-1)/3) = r^k mod q, r = w mod pi_q; the sign s, exponent e and pi' in {pi, pibar}
are fixed once by matching point counts for q < 200 at p = 19, then validated on q < 500 at p = 19, 73 (P1)."""
import math, numpy as np, time
t0 = time.time()
OPEN = [10531, 15319, 15859, 19891]
CTRL2 = [10099, 12097, 14149, 17011, 19927]; CTRL0 = [10009, 12007, 14221, 17029, 19963]
NMAX = int(7.6*math.sqrt(27)*max(OPEN + CTRL0 + CTRL2)) + 10
spf = np.zeros(NMAX + 1, np.int64)
for i in range(2, NMAX + 1):
    if spf[i] == 0: spf[i::i][spf[i::i] == 0] = i
PR = [q for q in range(2, NMAX + 1) if spf[q] == q]
PI = {}
for q in PR:
    if q % 3 != 1: continue
    for b in range(1, int(2*math.sqrt(q/3)) + 2):
        d = 4*q - 3*b*b
        if d < 0: break
        c = math.isqrt(d)
        if c*c != d: continue
        for bb in (b, -b):
            for cc in (c, -c):
                if (cc + bb) % 2: continue
                a = (cc + bb)//2
                if a*a - a*bb + bb*bb == q and a % 3 == 2 and bb % 3 == 0: PI[q] = (a, bb)
        if q in PI: break
def tr(x, y): return 2*x - y
def wmul(u, v):
    a, b = u; c, d = v; return (a*c - b*d, a*d + b*c - b*d)
WP = [(1, 0), (0, 1), (-1, -1)]
def kexp(q, p):
    a, b = PI[q]; r = (-a*pow(b, -1, q)) % q; v = pow(p % q, (q - 1)//3, q)
    return 0 if v == 1 else (1 if v == r else 2)
def aq(q, p, combo):
    if q % 3 != 1 or q == p: return 0
    s, e, bar = combo; a, b = PI[q]; pp = (a - b, -b) if bar else (a, b)
    return s*tr(*wmul(WP[(e*kexp(q, p)) % 3], pp))
def brute(q, p):
    x = np.arange(q, dtype=np.int64); cnt = np.bincount((x*x % q)*x % q, minlength=q); v = np.arange(q)
    return q + 1 - (int(np.dot(cnt, cnt[(p - v) % q])) + 3)
combos = [(s, e, bar) for s in (1, -1) for e in (1, -1) for bar in (0, 1)]
fit = [c for c in combos if all(aq(q, 19, c) == brute(q, 19) for q in PR if 3 < q < 200 and q % 3 == 1 and q != 19)]
combo = fit[0]
P1a = all(aq(q, p, combo) == brute(q, p) for p in (19, 73) for q in PR if 3 < q < 500 and q % 3 == 1 and q != p)
print('combo fitted on q < 200 at p = 19:', fit, '; validated q < 500 at p = 19, 73:', P1a, flush=True)
def L1(p):
    sN = math.sqrt(27*p*p); n = int(7.6*sN) + 10
    A = {q: aq(q, p, combo) for q in PR if q <= n}
    a = np.zeros(n + 1); a[1] = 1
    for m in range(2, n + 1):
        q = int(spf[m]); r = m; pk = 1
        while r % q == 0: r //= q; pk *= q
        if r > 1: a[m] = a[pk]*a[r]
        elif q in (3, p): a[m] = A[q] if m == q else 0
        else: a[m] = A[q]*a[m//q] - (q*a[m//(q*q)] if m >= q*q else 0)
    k = np.arange(1, n + 1)
    vals = [float(np.sum(a[1:]/k*(np.exp(-2*math.pi*k*t/sN) + np.exp(-2*math.pi*k/(t*sN))))) for t in (1.0, 1.2)]
    return vals[0], abs(vals[0] - vals[1])
res = {}
for p in CTRL2 + CTRL0 + OPEN:
    L, sp = L1(p); res[p] = (L, sp)
    tag = 'control rank 2' if p in CTRL2 else 'control rank 0' if p in CTRL0 else 'OPEN'
    print(f'p {p}: L(1) = {L:.10f}  t-spread {sp:.1e}  ({tag})', flush=True)
Z = lambda p: abs(res[p][0]) < 1e-6
P1 = P1a and all(Z(p) for p in CTRL2) and not any(Z(p) for p in CTRL0)
print('SCORES  P1', P1, ' P2', not any(Z(p) for p in OPEN))
print('ELAPSED', round(time.time() - t0), 's')
