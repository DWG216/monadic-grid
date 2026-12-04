# POST HOC rerun (not the registered run): the registered script required the letter sum m(k/2 + 1) instead of m(k/2) = m(n/2 + 1) for k = n + 2 letters, so it found no Hodge characters at all. Fixed here.
"""t289: pairless Hodge characters of Fermat fourfolds of degree 21, 27, 33, 51 and the order-3 cosets."""
import numpy as np, itertools, math, time
from collections import Counter
t0 = time.time()
def hodge_chars(m, k=6):
    units = np.array([t for t in range(1, m) if math.gcd(t, m) == 1])
    combs = np.array(list(itertools.combinations_with_replacement(range(1, m), k - 1)), dtype=np.int32)
    last = (-combs.sum(1)) % m
    ok = (last != 0) & (last >= combs[:, -1])
    C = np.concatenate([combs[ok], last[ok, None]], axis=1)
    keep = np.ones(len(C), bool)
    for t in units:
        keep &= ((t*C) % m).sum(1) == m*(k//2)
    return C[keep]
def pairless(row, m):
    s = set(row.tolist()); return not any((m - a) in s for a in s)
def has_coset(row, m):
    c = Counter(row.tolist()); s = m//3
    return any(c[a] and c[(a + s) % m] and c[(a + 2*s) % m] for a in c if a % s)
res = {}
for m in (21, 27, 33, 51):
    H = hodge_chars(m)
    PL = [r for r in H if pairless(r, m)]
    cov = sum(has_coset(r, m) for r in PL)
    units = [t for t in range(1, m) if math.gcd(t, m) == 1]
    orbits = {tuple(sorted(min(tuple(sorted((t*r) % m)) for t in units))) for r in PL}
    res[m] = (len(H), len(PL), cov, len(orbits))
    bad = [tuple(r) for r in PL if not has_coset(r, m)][:3]
    print(f'm {m}: Hodge multisets {len(H)}, pairless {len(PL)}, with an order-3 coset {cov}, Galois orbits of pairless {len(orbits)}' + (f'; without coset e.g. {bad}' if bad else ''), flush=True)
P1 = all(res[m][1] > 0 for m in res); P2 = all(res[m][2] == res[m][1] for m in res); P3 = res[51][3] < 100
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
print('ELAPSED', round(time.time() - t0), 's')
