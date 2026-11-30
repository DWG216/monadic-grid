"""t205: balanced chords on Fermat fourfolds; where the known bodies stop (PREDICTIONS_t205.md)."""
import math
from itertools import combinations_with_replacement, combinations
from collections import Counter


def units(d):
    return [t for t in range(1, d) if math.gcd(t, d) == 1]


def balanced(a, d, U):
    """a: tuple of length n+2; Hodge (twist-balanced) iff |ta| = (n/2+1) d for every unit t."""
    if sum(a) % d:
        return False
    target = (len(a) // 2) * d
    return all(sum((t * x) % d for x in a) == target for t in U)


def ordered_count(ms):
    c = Counter(ms)
    n = math.factorial(len(ms))
    for v in c.values():
        n //= math.factorial(v)
    return n


def reached(ms, d, U):
    """Six entries split into three pairs, or one pair plus a four-block in B_d^2."""
    idx = range(6)
    for i, j in combinations(idx, 2):
        if ms[i] + ms[j] != d:
            continue
        rest = [ms[k] for k in idx if k not in (i, j)]
        if balanced(tuple(rest), d, U):
            return True
    return False


def census(d, n):
    U = units(d)
    B, notr = 0, []
    for ms in combinations_with_replacement(range(1, d), n + 2):
        if balanced(ms, d, U):
            w = ordered_count(ms)
            B += w
            if n == 4 and not reached(ms, d, U):
                notr.append((ms, w))
    return B, notr


rho = {}
for d in (3, 4, 5, 6):
    B2, _ = census(d, 2)
    rho[d] = 1 + B2
print("P0 Picard numbers of Fermat surfaces:", rho)
p0 = rho == {3: 7, 4: 20, 5: 37, 6: 86}
print("P0", "PASS" if p0 else "FAIL", "(registered 7, 20, 37, 86)")

fails = {}
for d in range(3, 25):
    B4, notr = census(d, 4)
    nr = sum(w for _, w in notr)
    fails[d] = nr
    f = {p for p in range(2, d + 1) if d % p == 0 and all(p % q for q in range(2, p))}
    ex = " e.g. " + str(notr[0][0]) if notr else ""
    print(f"d = {d:2d} (primes {sorted(f)}): |B^4| = {B4:7d}, not reached = {nr:6d}, "
          f"multisets not reached = {len(notr)}{ex}")
bad = [d for d, v in fails.items() if v]
print("P1", "PASS" if not bad else "FAIL", f"(degrees with chords not reached: {bad})")


# Post hoc report, unscored (added after run 1): the registered list of known bodies omitted
# Shioda's inductive structure in its 3 + 3 form. A six-chord splits as S + T, |S| = |T| = 3, with
# some u such that S + (u) and T + (d - u) are both in B_d^2 (algebraic by Lefschetz (1,1)).
def reached_inductive(ms, d, U):
    if reached(ms, d, U):
        return True
    for S in combinations(range(6), 3):
        if 0 not in S:
            continue
        s = [ms[k] for k in S]
        t = [ms[k] for k in range(6) if k not in S]
        for u in range(1, d):
            if balanced(tuple(s + [u]), d, U) and balanced(tuple(t + [d - u]), d, U):
                return True
    return False


print("post hoc (unscored): chords not reached with the 3 + 3 inductive structure added")
for d in range(3, 25):
    U = units(d)
    _, notr = census(d, 4)
    left = [(ms, w) for ms, w in notr if not reached_inductive(ms, d, U)]
    ex = " e.g. " + str(left[0][0]) if left else ""
    print(f"d = {d:2d}: not reached = {sum(w for _, w in left):6d}, multisets = {len(left)}{ex}")
