"""t327: 3-adic valuation of class numbers h(D), D = -3p, -4p, -12p, -27p, against c(p) (t325)."""
# implementation note (labelled): -3p and -4p are discriminants only for p = 1 mod 4 and p = 3 mod 4 respectively; the field discriminants are used, and the registered -4p, -12p, -27p appear as the matching orders.
import numpy as np, math
from math import gcd
def h(D):
    a_max = int(math.isqrt(-D // 3)) + 1; cnt = 0
    for a in range(1, a_max + 1):
        b = np.arange(-a + 1, a + 1)
        b = b[(b*b - D) % (4*a) == 0]
        c = (b*b - D) // (4*a)
        ok = c >= a
        b, c = b[ok], c[ok]
        keep = ~((c == a) & (b < 0))
        b, c = b[keep], c[keep]
        for bb, cc in zip(b.tolist(), c.tolist()):
            if gcd(gcd(a, abs(bb)), cc) == 1: cnt += 1
    return cnt
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
rows = [l.split() for l in open('scripts/current/t325_run.log')]
data = [(int(r[0]), int(r[3]) > 0) for r in rows]
assert h(-23) == 3 and h(-20) == 2 and h(-84) == 4
res = {}
for D_of in (('disc Q(sqrt(-3p))', lambda p: -3*p if p % 4 == 1 else -12*p), ('disc Q(sqrt(-p))', lambda p: -p if p % 4 == 3 else -4*p), ('-27p order', lambda p: -27*p if p % 4 == 1 else -108*p), ('-12p', lambda p: -12*p)):
    name, f = D_of
    vals = [(v3(h(f(p))), c0) for p, c0 in data]
    table = {}
    for v, c0 in vals: table.setdefault(v, [0, 0])[c0] += 1
    exact = None
    for k in range(0, 6):
        if all((v >= k) == c0 for v, c0 in vals): exact = k
    res[name] = exact
    print(name, 'v3(h) -> [c(p) != 0 count, c(p) = 0 count]:', dict(sorted(table.items())), ' exact threshold:', exact, flush=True)
print('SCORES  P1', any(v is not None for v in res.values()))
