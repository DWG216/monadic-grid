"""t203: mutual locking of stars that share a sky (PREDICTIONS_t203.md).
Sample from the literature search after registration: systems with published cycles for two components.
Each component: first published primary cycle found; 10% error where none is quoted."""
import math
import itertools
import numpy as np

SAMPLE = [
    ("61 Cyg A/B", 7.3, None, 11.7, None, "Baliunas et al. 1995 (via Robrade et al. 2012)"),
    ("alpha Cen A/B", 13.5, 1.5, 9.0, None, "A: Robrade et al. 2012 (12-15 yr); B: Ayres 2009 (~9 yr)"),
    ("zeta Ret 1/2", 4.2, None, 10.0, None, "zeta2: Flores et al. 2018 (~10 yr); zeta1: Flores et al. 2021 (~4.2 yr)"),
    ("Gl 375 A/B", 2.2, None, 2.2, None, "Diaz et al. 2007 (~800 d in both, in phase)"),
]
TARGETS = [1.0, 1.5, 2.0, 3.0]
LN4 = math.log(4.0)


def frac(p, e):
    return (e / p) if e else 0.10


rows = []
for name, pa, ea, pb, eb, src in SAMPLE:
    hi, lo = max(pa, pb), min(pa, pb)
    r = hi / lo
    w = max(0.03, math.hypot(frac(pa, ea), frac(pb, eb)))
    near = min(TARGETS, key=lambda t: abs(math.log(r / t)))
    locked = abs(r / near - 1) <= w
    lw = math.log(1 + w)
    segs = [(max(0.0, math.log(t) - lw), min(LN4, math.log(t) + lw)) for t in TARGETS]
    segs.sort()
    cover, cur = 0.0, None
    for a, b in segs:
        if cur is None or a > cur[1]:
            if cur:
                cover += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    cover += cur[1] - cur[0]
    chance = cover / LN4
    rows.append((name, r, near, w, locked, chance, src))
    print(f"{name:14s} ratio {r:.3f}, nearest {near:g}, off {100*(r/near-1):+.1f}%, window {100*w:.1f}%,"
          f" locked {locked}, chance {chance:.3f}  [{src}]")

k = sum(r[4] for r in rows)
ps = [r[5] for r in rows]
n = len(rows)
p_tail = 0.0
for combo in itertools.product([0, 1], repeat=n):
    if sum(combo) >= k:
        p_tail += math.prod(p if c else 1 - p for p, c in zip(ps, combo))
print(f"locked {k} of {n}; expected by chance {sum(ps):.2f}; P(>= {k}) = {p_tail:.3f}")
print("P1", "PASS" if p_tail < 0.05 else "FAIL", f"(p = {p_tail:.3f}, needs < 0.05)")
print("P2", "PASS" if k >= n / 2 else "FAIL", f"({k} of {n} locked, needs at least half)")
