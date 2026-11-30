"""t216: the six d = 44 sixfold orbits at levels 88, 132, 176 (PREDICTIONS_t216.md).
Usage: t216_d44.py k [orbit_index]"""
import math
import os
import sys
from functools import lru_cache
from itertools import combinations, combinations_with_replacement

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t207_cycle_rule.py")).read().split("res = {}")[0]
ns = {"__file__": os.path.join(here, "t207_cycle_rule.py")}
exec(src, ns)
make, rw = ns["make"], ns["reached_with_rule"]

REPS = [(1, 4, 5, 13, 33, 37, 41, 42), (1, 5, 8, 9, 33, 37, 41, 42), (1, 5, 9, 16, 29, 33, 41, 42),
        (1, 5, 9, 24, 26, 33, 37, 41), (1, 5, 12, 13, 33, 34, 37, 41), (1, 5, 13, 22, 24, 33, 37, 41)]
d = 44


def cubic_written(D):
    t212 = open(os.path.join(here, "t212_cubic_writers.py")).read().split("monos = []")[0]
    g = {"__file__": os.path.join(here, "t212_cubic_writers.py")}
    exec(t212, g)
    monos = []
    for c in combinations_with_replacement(range(6), 3):
        mu = [0] * 6
        for i in c:
            mu[i] += 1
        monos.append(mu)
    out = set()
    U = [t for t in range(1, D) if math.gcd(t, D) == 1]
    for blocks in g["blocks_partitions"](6):
        A = g["matrix"](blocks)
        Ai = g["inverse"](A)
        dA = g["lcm_den"](Ai)
        if D % dA:
            continue
        B = [[int(x * D) for x in row] for row in Ai]
        for mu in monos:
            v = [m + 1 for m in mu]
            a = [sum(v[i] * B[i][j] for i in range(6)) for j in range(6)]
            if all(1 <= x <= D - 1 for x in a) and g["balanced"](a, D):
                for t in U:
                    out.add(tuple(sorted((t * x) % D for x in a)))
    return out


def run(k, reps):
    D = k * d
    bal, reached = make(D)
    cub = cubic_written(D) if k == 3 else set()

    @lru_cache(maxsize=None)
    def ok(p):
        if not bal(p):
            return False
        if reached(p) or rw(p, D, bal, reached):
            return True
        return len(p) == 6 and p in cub

    @lru_cache(maxsize=None)
    def splits(M):
        if not M:
            return True
        first, rest = M[0], M[1:]
        n = len(rest)
        for size in (1, 3, 5, 7):
            if size > n:
                break
            seen = set()
            for S in combinations(range(n), size):
                piece = tuple(sorted((first,) + tuple(rest[i] for i in S)))
                if piece in seen:
                    continue
                seen.add(piece)
                if sum(piece) % D or not ok(piece):
                    continue
                rem = tuple(rest[i] for i in range(n) if i not in S)
                if splits(rem):
                    return True
        return False

    us = range(1, D // 2 + 1)
    maxr = {2: 3, 3: 2, 4: 2}[k]
    for w in reps:
        a = tuple((k * x) % D for x in w)
        found = None
        for r in range(1, maxr + 1):
            for U in combinations_with_replacement(us, r):
                extra = [(D // 2, D // 2)] if (k == 4) else [None]
                for e in ([None, (D // 2, D // 2)] if k == 4 else [None]):
                    P = [x for u in U for x in (u, D - u)] + (list(e) if e else [])
                    M = tuple(sorted(a + tuple(P)))
                    if splits(M):
                        found = (r, U, e)
                        break
                if found:
                    break
            if found:
                break
        print(f"k = {k}, level {D}: {w} closure: {found}", flush=True)


k = int(sys.argv[1])
reps = REPS if len(sys.argv) < 3 else [REPS[int(sys.argv[2])]]
run(k, reps)
