"""t293: are the open Fermat Hodge characters reached by pairs, splits, Hodge 4-words (Lefschetz) and Shioda gluing?"""
import math, itertools, functools, sys
def run(m, words):
    U = [t for t in range(1, m) if math.gcd(t, m) == 1]
    def hodge(w): return all(2*sum((t*x) % m for x in w) == m*len(w) for t in U)
    @functools.lru_cache(maxsize=None)
    def reached(w):  # w sorted tuple, assumed Hodge
        k = len(w)
        if k == 0 or k == 2 or k == 4: return 'base'
        for i, j in itertools.combinations(range(k), 2):
            if w[i] + w[j] == m:
                rest = tuple(x for n, x in enumerate(w) if n not in (i, j))
                if reached(rest): return 'pair'
        idx = range(k)
        for r in range(2, k - 1, 2):
            for S in itertools.combinations(idx, r):
                if 0 not in S: continue
                A = tuple(w[n] for n in S); B = tuple(w[n] for n in idx if n not in S)
                if hodge(A) and hodge(B) and reached(A) and reached(B): return 'split'
        for r in range(3, k - 2, 2):
            for S in itertools.combinations(idx, r):
                A = [w[n] for n in S]; B = [w[n] for n in idx if n not in S]
                for c in range(1, m):
                    A1 = tuple(sorted(A + [c])); B1 = tuple(sorted(B + [m - c]))
                    if hodge(A1) and hodge(B1) and reached(A1) and reached(B1):
                        return ('glue', tuple(A1), tuple(B1))
        return None
    return [(w, reached(w)) for w in words]
out = {}
for m, k in [(21, 6), (27, 6), (33, 6), (51, 6), (51, 8)]:
    W = [tuple(sorted(map(int, l.split()))) for l in open(f't293_m{m}_k{k}.txt')]
    res = run(m, W); out[(m, k)] = res
    nr = [w for w, r in res if not r]
    print(f'm {m} k {k}: words {len(W)}, reached {len(W) - len(nr)}, not reached {nr}')
    for w, r in res[:3]: print('   e.g.', w, r)
rep = (1, 2, 19, 23, 35, 36, 40, 48)
m = 51; U = [t for t in range(1, m) if math.gcd(t, m) == 1]
hodge = lambda w: all(2*sum((t*x) % m for x in w) == m*len(w) for t in U)
coset_glue = hodge((2, 19, 36, 45)) and hodge(tuple(sorted((1, 23, 35, 40, 48, 6))))
print('rep coset gluing: {2,19,36,45} Hodge', hodge((2, 19, 36, 45)), ' {1,23,35,40,48,6} Hodge', hodge((1, 6, 23, 35, 40, 48)))
P1 = all(r for w, r in out[(51, 8)]) and coset_glue
P2 = all(r for w, r in out[(27, 6)]) and all(r for w, r in out[(51, 6)])
P3 = not all(r for w, r in out[(21, 6)] + out[(33, 6)])
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
