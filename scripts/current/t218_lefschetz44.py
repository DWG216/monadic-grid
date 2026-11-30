"""t218: Lefschetz pairing test for the six d = 44 orbits (PREDICTIONS_t218.md)."""
import math
import os

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t217_weil44.py")).read().split("p1 = p2 = True")[0]
g = {"__file__": os.path.join(here, "t217_weil44.py")}
exec(src.replace('print("H_K', '_ = ("H_K'), g)
chains8, REPS, d = g["chains8"], g["REPS"], 44
U = [t for t in range(1, d) if math.gcd(t, d) == 1]


def tau(line):
    return tuple(int(sum((t * v) % d for v in line) == d) for t in U)


def pairing(lines):
    T = [tau(l) for l in lines]
    if any(sum(T[i][j] for i in range(len(T))) != len(T) // 2 for j in range(len(U))):
        return None
    def rec(idx):
        if not idx:
            return []
        a = idx[0]
        for b in idx[1:]:
            if all(T[a][j] + T[b][j] == 1 for j in range(len(U))):
                rest = rec([i for i in idx if i not in (a, b)])
                if rest is not None:
                    return [(a, b)] + rest
        return None
    return rec(list(range(len(T))))


def lefschetz(w):
    for trip in chains8(w):
        p = pairing(trip)
        if p is not None:
            return trip, p
    return None


ctrl = (1, 2, 3, 4, 40, 41, 42, 43)
c = lefschetz(ctrl)
print("P0", "PASS" if c else "FAIL", "(linear chord has a Lefschetz pairing)", c)
p1 = True
for w in REPS:
    r = lefschetz(w)
    p1 &= r is None
    print(w, "Lefschetz pairing:", r, flush=True)
print("P1", "PASS" if p1 else "FAIL", "(no Lefschetz pairing for any orbit: exceptional)")
