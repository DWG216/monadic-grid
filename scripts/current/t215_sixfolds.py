"""t215: census on Fermat sixfolds (PREDICTIONS_t215.md). Usage: t215_sixfolds.py d"""
import math
import os
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t207_cycle_rule.py")).read().split("res = {}")[0]
ns = {"__file__": os.path.join(here, "t207_cycle_rule.py")}
exec(src, ns)
make, rw = ns["make"], ns["reached_with_rule"]


def balanced_chords(d, L):
    U = [t for t in range(2, d) if math.gcd(t, d) == 1]
    target = (L // 2) * d
    res = {t: [(t * a) % d for a in range(d)] for t in U}
    out = []

    def rec(prefix, lo, left, k):
        if k == 0:
            if left == 0:
                for t in U:
                    r = res[t]
                    if sum(r[a] for a in prefix) != target:
                        return
                out.append(tuple(prefix))
            return
        for a in range(lo, d):
            if a * k > left:
                break
            if left - a > (d - 1) * (k - 1):
                continue
            prefix.append(a)
            rec(prefix, a, left - a, k - 1)
            prefix.pop()

    rec([], 1, target, L)
    return out


def reached_all(ms, d, bal, reached):
    return reached(ms) or rw(ms, d, bal, reached)


def double_closure(w, d):
    D = 2 * d
    bal, reached = make(D)
    ok = lambda p: bal(p) and reached_all(p, D, bal, reached)
    a = [(2 * x) % D for x in w]
    for r in (1, 2):
        for U in combinations_with_replacement(range(1, d + 1), r):
            M = a + [x for u in U for x in (u, D - u)]
            n = len(M)
            for size in (4, 6):
                for Q in combinations(range(n), size):
                    q = tuple(sorted(M[i] for i in Q))
                    if sum(q) % D or not bal(q):
                        continue
                    s = tuple(sorted(M[i] for i in range(n) if i not in Q))
                    if sum(s) % D == 0 and ok(q) and ok(s):
                        return (U, q, s)
    return None


d = int(sys.argv[1])
bal, reached = make(d)
B = balanced_chords(d, 8)
miss = [ms for ms in B if not reached_all(ms, d, bal, reached)]
closed = {ms: double_closure(ms, d) for ms in miss}
left = [ms for ms, c in closed.items() if not c]
print(f"n = 6, d = {d}: balanced multisets {len(B)}; not reached by rules {len(miss)}; "
      f"closed at 2d {len(miss) - len(left)}; remaining {len(left)}" + (f"; e.g. {left[:3]}" if left else ""), flush=True)
