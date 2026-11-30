"""t220 (run 2, checker fixed: the remainder was not tested against the forbidden pieces, and the chord itself was allowed as a piece): independent re-check of the d = 44 sixfold frontier, and its shape (PREDICTIONS_t220.md).
Shares no code with t206-t216."""
import math
from functools import lru_cache
from itertools import combinations, combinations_with_replacement

d, L = 44, 8
units = [t for t in range(1, d) if math.gcd(t, d) == 1]
REPS = [(1, 4, 5, 13, 33, 37, 41, 42), (1, 5, 8, 9, 33, 37, 41, 42), (1, 5, 9, 16, 29, 33, 41, 42),
        (1, 5, 9, 24, 26, 33, 37, 41), (1, 5, 12, 13, 33, 34, 37, 41), (1, 5, 13, 22, 24, 33, 37, 41)]


def balanced(c):
    if len(c) % 2 or sum(c) % d:
        return False
    return all(sum((t * x) % d for x in c) == (len(c) // 2) * d for t in units)


count = 0
for c in combinations_with_replacement(range(1, d), L):
    if sum(c) == 4 * d and balanced(c):
        count += 1
print("P1", "PASS" if count == 29610 else "FAIL", f"(balanced eight-tone multisets at 44: {count})")


@lru_cache(maxsize=None)
def splits_into_balanced(c, forbid=()):
    """c sorted tuple; True if c splits into >= 2 balanced sub-chords, none equal to a forbidden pair."""
    n = len(c)
    if n == 0:
        return True
    first, rest = c[0], c[1:]
    for size in range(1, n, 2):
        for S in combinations(range(len(rest)), size):
            piece = tuple(sorted((first,) + tuple(rest[i] for i in S)))
            if len(piece) == n:
                continue
            if piece in forbid or not balanced(piece):
                continue
            rem = tuple(rest[i] for i in range(len(rest)) if i not in S)
            if not rem:
                return True
            if rem in forbid:
                continue
            if balanced(rem) or splits_into_balanced(rem, forbid):
                return True
    return False


orbit = set()
for w in REPS:
    for t in units:
        orbit.add(tuple(sorted((t * x) % d for x in w)))
print("frontier chords from the six orbits:", len(orbit))
p2 = True
for c in sorted(orbit):
    dec = splits_into_balanced(c)
    qd = False
    for u in range(1, d // 2 + 1):
        pair = tuple(sorted((u, d - u)))
        M = tuple(sorted(c + pair))
        if splits_into_balanced(M, forbid=(pair, c)):
            qd = True
            break
    if dec or qd:
        p2 = False
        print("  decomposable or quasi-decomposable:", c, dec, qd)
print("P2", "PASS" if p2 else "FAIL", "(no frontier chord decomposable or quasi-decomposable)")
p3 = all(sum(1 for x in c if x % 11 == 0) == 1 and sum(1 for x in c if x % 4 == 0) == 1 for c in orbit)
bad = [c for c in orbit if not (sum(1 for x in c if x % 11 == 0) == 1 and sum(1 for x in c if x % 4 == 0) == 1)]
print("P3", "PASS" if p3 else "FAIL", "(one tone silent in each key)", bad[:3])
