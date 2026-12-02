"""t266: certify cube-sum primes from the unit line's covering F(s, t) + 24 p z^3 = 0, F = s^3 - 3 s^2 t + t^3 (norm form of Q(zeta_9)^+)."""
import numpy as np, time
N = 3000; X = 100000; ZMAX = 20
sv = np.ones(X, bool); sv[:2] = False
for i in range(2, int(X**0.5) + 1):
    if sv[i]: sv[i*i::i] = False
cert = {}; t0 = time.time()
tt = np.arange(-N, N + 1, dtype=np.int64)
for s in range(-N, N + 1):
    F = s**3 - 3*s*s*tt + tt**3
    m = (F % 24 == 0) & (F != 0)
    if not m.any(): continue
    n = np.abs(F[m]) // 24; T = tt[m]
    for z in range(1, ZMAX + 1):
        z3 = z**3; k = (n % z3 == 0)
        q = n[k] // z3
        ok = (q < X); q = q[ok]; Tk = T[k][ok]
        pr = sv[q]
        for p, t in zip(q[pr].tolist(), Tk[pr].tolist()):
            if p not in cert or max(abs(s), abs(t)) < cert[p][3]: cert[p] = (s, t, z, max(abs(s), abs(t)))
P = [p for p in range(2, X) if sv[p]]
res = {r: sorted(p for p in cert if p % 9 == r) for r in range(9)}
print('certified primes by class mod 9:', {r: len(v) for r, v in res.items() if v})
for p in sorted(cert)[:40]: print(f'p {p}: F({cert[p][0]}, {cert[p][1]}) = +-24 p {cert[p][2]}^3')
t265 = [19, 37, 127, 163, 271, 379, 397, 433, 523, 631, 829, 883, 919, 937, 1063, 1171, 1459, 1531, 1567, 1621, 1657, 1801]
t265 += [p for p in []]
z_t262 = set()
for l in open('t262_run1.log'):
    if l.startswith('p ') and 'L(1) = 0: True' in l: z_t262.add(int(l.split()[1].rstrip(':')))
c1 = set(p for p in res[1] if p < 3000)
P1 = c1 == z_t262
P2 = all(p % 9 in (1, 8) for p in cert if p > 3)
p8 = [p for p in P if p % 9 == 8 and p < 10000]; c8 = [p for p in p8 if p in cert]
P3 = len(c8) >= 0.95*len(p8)
P4 = len(res[1]) >= 250
def share(a, b):
    tot = [p for p in P if p % 9 == 1 and a <= p < b]; return sum(p in cert for p in tot)/len(tot), len(tot)
s1, n1 = share(10000, 30000); s2, n2 = share(70000, 100000)
print('below 3000, p = 1 mod 9 certified:', sorted(c1), ' extra vs t262:', sorted(c1 - z_t262), ' missing:', sorted(z_t262 - c1))
print('certified outside classes 1, 8 mod 9:', [p for p in cert if p % 9 not in (1, 8)])
print(f'p = 8 mod 9 below 10000: {len(c8)} of {len(p8)} certified; missing: {[p for p in p8 if p not in cert][:30]}')
print(f'p = 1 mod 9 below 100000: {len(res[1])} certified of {sum(1 for p in P if p % 9 == 1)}')
print(f'share certified, p = 1 mod 9: {s1:.3f} of {n1} in 10000-30000; {s2:.3f} of {n2} in 70000-100000')
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4, ' P5', s2 < s1)
print('ELAPSED', round(time.time() - t0), 's')
