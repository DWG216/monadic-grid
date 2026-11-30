"""t206: where the joins stop; higher degrees and nested joins (PREDICTIONS_t206.md)."""
import math
import sys
from functools import lru_cache
from itertools import combinations
from collections import Counter

sys.setrecursionlimit(10000)


def chords(d, L):
    """Nondecreasing tuples of length L in 1..d-1 with sum (L/2) d."""
    target = (L // 2) * d
    out = []

    def rec(prefix, lo, left, k):
        if k == 0:
            if left == 0:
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


def make(d):
    U = [t for t in range(1, d) if math.gcd(t, d) == 1]

    @lru_cache(maxsize=None)
    def bal(ms):
        if sum(ms) % d:
            return False
        tg = (len(ms) // 2) * d
        return all(sum((t * x) % d for x in ms) == tg for t in U)

    @lru_cache(maxsize=None)
    def reached(ms):
        L = len(ms)
        if L == 2:
            return ms[0] + ms[1] == d
        if L == 4:
            return bal(ms)
        n = L - 2
        idx = range(L)
        for i, j in combinations(idx, 2):
            if ms[i] + ms[j] == d:
                rest = tuple(ms[k] for k in idx if k not in (i, j))
                if bal(rest) and reached(rest):
                    return True
        for r in range(2, n - 1, 2):
            seen = set()
            for S in combinations(idx, r + 1):
                s = tuple(ms[k] for k in S)
                if s in seen:
                    continue
                seen.add(s)
                t = [ms[k] for k in idx if k not in S]
                for u in range(1, d):
                    a = tuple(sorted(s + (u,)))
                    b = tuple(sorted(t + [d - u]))
                    if bal(a) and bal(b) and reached(a) and reached(b):
                        return True
        return False

    return bal, reached


def mult(ms):
    c = Counter(ms)
    m = math.factorial(len(ms))
    for v in c.values():
        m //= math.factorial(v)
    return m


def run(n, ds):
    bad = {}
    for d in ds:
        bal, reached = make(d)
        B = [ms for ms in chords(d, n + 2) if bal(ms)]
        miss = [ms for ms in B if not reached(ms)]
        nb, nm = sum(mult(m) for m in B), sum(mult(m) for m in miss)
        print(f"n = {n}, d = {d:2d}: |B| = {nb:9d} ({len(B)} multisets), not reached = {nm}"
              + (f", e.g. {miss[:3]}" if miss else ""), flush=True)
        if miss:
            bad[d] = miss
    return bad


b1 = run(4, range(25, 37))
print("P1", "PASS" if not b1 else "FAIL", f"(n = 4, degrees with chords not reached: {sorted(b1)})")
b2 = run(6, range(3, 17))
print("P2", "PASS" if not b2 else "FAIL", f"(n = 6, degrees with chords not reached: {sorted(b2)})")
