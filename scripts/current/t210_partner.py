"""t210: (a) Koide phase as a finite-key tone? (b) partner from a larger key (PREDICTIONS_t210.md)."""
import json
import math
import os
from fractions import Fraction

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t207_cycle_rule.py")).read().split("res = {}")[0]
ns = {"__file__": os.path.join(here, "t207_cycle_rule.py")}
exec(src, ns)
make, rw = ns["make"], ns["reached_with_rule"]

# (a)
dl = 0.2222
turn = dl / (2 * math.pi)
best = min(((abs(turn - k / m), k, m) for m in range(1, 28) for k in range(0, m + 1)))
print(f"(a) delta_l = {dl} rad = {turn:.5f} turn; nearest k/m (m <= 27): {best[1]}/{best[2]}, off {best[0]:.5f}")
print("P1", "PASS" if best[0] <= 1e-3 else "FAIL", "(within 1e-3 turn of a finite-key tone)")


def how(ms, d, bal, reached):
    if reached(ms):
        return "joins"
    if rw(ms, d, bal, reached):
        return "cycle"
    return None


cache = {}
def tools(d):
    if d not in cache:
        cache[d] = make(d)
    return cache[d]


summary = {}
for d in (33, 39, 42, 45, 36, 48):
    left = [tuple(x) for x in json.load(open(os.path.join(here, f"t209_residuals_{d}.json")))]
    rows = {}
    for k in (2, 3):
        D = k * d
        bal, reached = tools(D)
        res = [how(tuple(sorted(k * x for x in ms)), D, bal, reached) for ms in left]
        rows[k] = res
        print(f"(b) d = {d}, k = {k}, d' = {D}: reached {sum(1 for r in res if r)} of {len(left)} "
              f"(joins {res.count('joins')}, cycle {res.count('cycle')})", flush=True)
    summary[d] = rows

p2 = all(all(summary[d][2]) for d in (33, 39, 42, 45))
p3 = all(all(a or b for a, b in zip(summary[d][2], summary[d][3])) for d in (36, 48))
print("P2", "PASS" if p2 else "FAIL", "(d = 33, 39, 42, 45 reached at k = 2)")
print("P3", "PASS" if p3 else "FAIL", "(d = 36, 48 reached at k = 2 or 3)")
