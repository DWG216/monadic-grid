"""t217: the six d = 44 sixfold orbits as Weil classes (PREDICTIONS_t217.md)."""
import math
import os
from itertools import permutations

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t211_cm_pieces.py")).read().split("p1 = True")[0]
g = {"__file__": os.path.join(here, "t211_cm_pieces.py")}
exec(src, g)
factor = g["factor"]

d = 44
REPS = [(1, 4, 5, 13, 33, 37, 41, 42), (1, 5, 8, 9, 33, 37, 41, 42), (1, 5, 9, 16, 29, 33, 41, 42),
        (1, 5, 9, 24, 26, 33, 37, 41), (1, 5, 12, 13, 33, 34, 37, 41), (1, 5, 13, 22, 24, 33, 37, 41)]
U = [t for t in range(1, d) if math.gcd(t, d) == 1]
sq11 = {(x * x) % 11 for x in range(1, 11)}
H_K = [t for t in U if t % 4 == 1 and t % 11 in sq11]
H_i = [t for t in U if t % 4 == 1]
H_11 = [t for t in U if t % 11 in sq11]
print("H_K (Q(i, sqrt -11)):", H_K, " H_Q(i):", len(H_i), " H_Q(sqrt -11):", len(H_11), " -1 in H_K:", d - 1 in H_K)


def held(w, H):
    s = sorted(w)
    return all(sorted((t * x) % d for x in w) == s for t in H)


def chains8(ms):
    seen = set()
    for p in permutations(ms):
        if p in seen:
            continue
        seen.add(p)
        a = list(p)
        trip, u_prev, ok = [], None, True
        u = (-(a[0] + a[1])) % d
        trip.append((a[0], a[1], u))
        for j in range(2, 7):
            if j < 6:
                u_new = (-(d - u + a[j])) % d
                trip.append((d - u, a[j], u_new))
                u = u_new
            else:
                trip.append((d - u, a[6], a[7]))
        if any(v % d == 0 for t in trip for v in t) or sum(trip[-1]) % d:
            continue
        yield trip


p1 = p2 = True
for w in REPS:
    hk, hi, h11 = held(w, H_K), held(w, H_i), held(w, H_11)
    p1 &= hk
    p2 &= not hi and not h11
    best = None
    for trip in chains8(w):
        fs = [factor(*t, d) for t in trip]
        distinct = {f[0]: f for f in fs}
        low = sum(f[3] for f in distinct.values())
        ms_ = sorted({f[1] for f in fs})
        if best is None or low < best[0]:
            best = (low, ms_)
    print(f"{w}: held by H_K {hk}; by H_Q(i) {hi}; by H_Q(sqrt -11) {h11}; D_low {best[0] if best else None}, "
          f"conductors {best[1] if best else None}", flush=True)
print("P1", "PASS" if p1 else "FAIL", "(all six held by the meeting field's sub-key)")
print("P2", "PASS" if p2 else "FAIL", "(none held by either sub-key's field alone)")
