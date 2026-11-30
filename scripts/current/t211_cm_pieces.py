"""t211: the residual chords as pieces of CM abelian varieties (PREDICTIONS_t211.md)."""
import json
import math
import os
from fractions import Fraction
from itertools import permutations
from collections import Counter

here = os.path.dirname(os.path.abspath(__file__))


def units(m):
    return [t for t in range(1, m) if math.gcd(t, m) == 1]


def factor(x, y, z, d):
    g = math.gcd(math.gcd(math.gcd(x, y), z), d)
    m = d // g
    x, y, z = x // g, y // g, z // g
    U = units(m)
    Phi = frozenset(t for t in U if ((t * x) % m + (t * y) % m + (t * z) % m) == m)
    W = [w for w in U if frozenset((w * t) % m for t in Phi) == Phi]
    orbit = frozenset(tuple(sorted(((t * x) % m, (t * y) % m, (t * z) % m))) for t in U)
    phi = len(U)
    return (m, orbit), m, phi // 2, phi // (2 * len(W)), len(W)


def chains(ms, d):
    seen = set()
    for p in permutations(ms):
        if p in seen:
            continue
        seen.add(p)
        a = list(p)
        u1 = (-(a[0] + a[1])) % d
        u2 = (-(d - u1 + a[2])) % d
        u3 = (-(d - u2 + a[3])) % d
        trip = [(a[0], a[1], u1), (d - u1, a[2], u2), (d - u2, a[3], u3), (d - u3, a[4], a[5])]
        if any(v % d == 0 for t in trip for v in t) or (d - u3 + a[4] + a[5]) % d:
            continue
        yield trip


def measure(trip, d):
    fs = [factor(*t, d) for t in trip]
    lines = Counter((f[0], tuple(sorted(t))) for f, t in zip(fs, trip))
    distinct = {}
    for f in fs:
        distinct[f[0]] = f
    up = sum(f[2] for f in distinct.values()) + sum(fs[i][2] for i, t in enumerate(trip)
                                                    if lines[(fs[i][0], tuple(sorted(t)))] > 1) // 2
    low = sum(f[3] for f in distinct.values())
    ms_ = sorted({f[1] for f in fs})
    degenerate = any(f[4] > 1 for f in distinct.values())
    return up, low, ms_, degenerate


p1 = True
p2 = True
for d in (33, 36, 39, 42, 45, 48):
    left = [tuple(x) for x in json.load(open(os.path.join(here, f"t209_residuals_{d}.json")))]
    best_up, best_low, fields, ndeg, covered = [], [], Counter(), 0, 0
    has_q = 0
    for ms in left:
        res = [measure(t, d) for t in chains(ms, d)]
        if not res:
            print(f"d = {d}: no chain for {ms}")
            continue
        up = min(r[0] for r in res)
        low = min(r[1] for r in res)
        best_up.append(up)
        best_low.append(low)
        r0 = min(res)
        fields.update(r0[2])
        ndeg += any(r[3] for r in res if r[0] == up)
        covered += up <= 5
        has_q += all(any(m in (11, 13, 33, 39) for m in r[2]) for r in res)
    p1 &= covered == 0
    if d in (33, 39):
        p2 &= has_q == len(left)
    print(f"d = {d}: {len(left)} chords; min D_up {min(best_up)}, max {max(best_up)}; min D_low {min(best_low)}; "
          f"covered {covered}; CM fields Q(zeta_m), m in {sorted(fields)}; degenerate in best chain {ndeg}"
          + (f"; every chain meets m in (11, 13, 33, 39): {has_q}" if d in (33, 39) else ""), flush=True)
print("P1", "PASS" if p1 else "FAIL", "(no residual chord covered by the dimension <= 5 theorem)")
print("P2", "PASS" if p2 else "FAIL", "(d = 33, 39 chords meet Q(zeta_11), Q(zeta_13), Q(zeta_33) or Q(zeta_39))")
