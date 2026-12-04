"""t288: Hodge characters of Fermat varieties X_m^n and those with no perfect matching a_i + a_j = 0 mod m."""
import numpy as np, itertools, math, functools, time
from collections import Counter
t0 = time.time()
@functools.lru_cache(maxsize=None)
def matchable(ms, m):   # ms: sorted tuple (multiset)
    if not ms: return True
    a = ms[0]; rest = list(ms[1:])
    b = (-a) % m
    if b in rest:
        rest.remove(b); return matchable(tuple(rest), m)
    return False
def run(m, n):
    k = n + 2; units = [t for t in range(1, m) if math.gcd(t, m) == 1]
    hodge = 0; exc = 0; examples = []
    # enumerate multisets (combinations with replacement), weight by permutation count
    for comb in itertools.combinations_with_replacement(range(1, m), k):
        if sum(comb) % m: continue
        if not all(sum((t*a) % m for a in comb) == m*(n//2 + 1) for t in units): continue
        c = Counter(comb); perms = math.factorial(k)
        for v in c.values(): perms //= math.factorial(v)
        hodge += perms
        if not matchable(comb, m):
            exc += perms
            if len(examples) < 3: examples.append(comb)
    return hodge, exc, examples
res = {}
for m in (3, 4, 5, 6, 7, 9):
    for n in (2, 4, 6):
        h, e, ex = run(m, n); res[(m, n)] = (h, e)
        print(f'm {m} n {n}: Hodge characters {h}, exceptional (no matching) {e}' + (f', e.g. {ex}' if ex else ''), flush=True)
P1 = all(res[(3, n)] == (math.comb(n + 2, (n + 2)//2), 0) for n in (2, 4, 6))
P2 = all(res[(m, 2)][1] == 0 for m in (3, 4, 5, 6, 7, 9))
P3 = all(res[(m, n)][1] == 0 for m in (5, 7) for n in (4, 6))
P4 = any(res[(m, n)][1] > 0 for m in (6, 9) for n in (4, 6))
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4)
print('ELAPSED', round(time.time() - t0), 's')
