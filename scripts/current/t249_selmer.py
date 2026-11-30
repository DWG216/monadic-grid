"""t249: the 3-isogeny Selmer group S(p) of E_p: y^2 = x^3 + 16 p^2 (descent map y - 4p), torsors C_u: u s^3 - u^2 t^3 + 8p r^3 = 0, u in <2, 3, p> mod cubes; exact local tests at 2, 3, p."""
import itertools, math, numpy as np
from functools import lru_cache
def primes(n): return [q for q in range(2, n) if all(q % d for d in range(2, int(q**0.5) + 1))]
def v(n, q):
    k = 0
    while n % q == 0: n //= q; k += 1
    return k
def is_cube_mod(x, q):
    x %= q
    if x == 0: return True
    return True if q % 3 == 2 else pow(x, (q - 1)//3, q) == 1
def norm(coefs, q):
    out = []
    for c in coefs:
        k = v(c, q); out.append((k % 3, c // q**(3*(k//3)) // q**(k % 3)))   # (valuation mod 3, unit part)
    return out
M7 = 3**7; r = np.arange(M7, dtype=np.int64); r3 = (r**3) % M7
@lru_cache(None)
def solv3(key):
    # key: three (valuation, class) with class in {1, 2, 4}; search primitive points mod 3^7 with a Hensel certificate
    co = [(3**k)*cl for k, cl in key]
    for i in range(3):
        j, l = [x for x in range(3) if x != i]
        if key[i][0] != 0: continue                       # the unit coordinate must carry a unit coefficient or the min-valuation argument applies below
        base = co[i] % M7
        F = (base + (co[j]*r3)[:, None] + (co[l]*r3)[None, :]) % M7
        if (F == 0).any(): return True                    # m = 1 at the unit coordinate: 3^3 suffices, 3^7 is more than enough
    # no unit-coefficient chart: general search with certificate m <= 3
    for i in range(3):
        j, l = [x for x in range(3) if x != i]
        F = (co[i] + (co[j]*r3)[:, None] + (co[l]*r3)[None, :]) % M7
        idx = np.argwhere(F == 0)
        for a, b in idx[:2000]:
            x = {i: 1, j: int(a), l: int(b)}
            m = min(1 + v(co[t], 3) + 2*(v(x[t], 3) if x[t] else 99) for t in range(3))
            if 2*m + 1 <= 7: return True
    return False
def local(coefs, q):
    nv = norm(coefs, q); vals = [k for k, _ in nv]
    mn = min(vals); vals = [(x - mn) % 3 for x in vals]
    if len(set(vals)) == 3: return False                 # valuations distinct mod 3: the minimum is unique, no primitive solution
    if q != 3:
        if len(set(vals)) == 1: return True              # good reduction (q != 3): Hasse-Weil and Hensel
        i, j = [t for t in range(3) if vals.count(vals[t]) == 2]
        return is_cube_mod(-nv[j][1] * pow(nv[i][1], -1, q), q)
    def cl(u):
        u %= 9
        return 1 if u in (1, 8) else 2 if u in (2, 7) else 4
    key = tuple((vals[t], cl(nv[t][1])) for t in range(3))
    # put the pair of equal valuations first is unnecessary; the search covers all charts
    return solv3(key)
def selmer(p):
    S = []
    for i, j, k in itertools.product(range(3), repeat=3):
        u = 2**i * 3**j * p**k
        co = (u, -u*u, 8*p)
        if all(local(co, q) for q in (2, 3, p)): S.append((i, j, k))
    return S
ps = [p for p in primes(400) if p >= 5]
rows = []
for p in ps:
    S = selmer(p); Sset = set(S)
    closed = all(tuple((a + b) % 3 for a, b in zip(x, y)) in Sset for x in S for y in S)
    s = math.log(len(S), 3)
    rows.append((p, p % 9, S, s, closed, is_cube_mod(3, p)))
    print(p, 'mod 9 =', p % 9, ' |S| =', len(S), ' s =', round(s, 3), ' closed:', closed, ' 3 a cube mod p:', is_cube_mod(3, p), ' S:', S)
P1 = all((0, 0, 1) in r_[2] and (0, 0, 2) in r_[2] and r_[4] for r_ in rows)
P2 = all(e[0] == 0 for r_ in rows for e in r_[2])
P3 = all(round(r_[3]) == 1 for r_ in rows if r_[1] in (2, 5))
P4 = all(len({round(r_[3]) for r_ in rows if r_[1] == c}) == 1 for c in (4, 7, 8))
P5 = all(round(r_[3]) == (2 if r_[5] else 1) for r_ in rows if r_[1] == 1)
for c in (1, 2, 4, 5, 7, 8):
    print('class', c, 'mod 9: s values', sorted({round(r_[3]) for r_ in rows if r_[1] == c}), ' counts', {sv: sum(1 for r_ in rows if r_[1] == c and round(r_[3]) == sv) for sv in sorted({round(r_[3]) for r_ in rows if r_[1] == c})})
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4, ' P5', P5)
