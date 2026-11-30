"""t208: where the residual chords fall, d = 41 to 48 (PREDICTIONS_t208.md). Usage: t208_residual.py d1 d2"""
import math
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t207_cycle_rule.py")).read().split("res = {}")[0]
ns = {"__file__": os.path.join(here, "t207_cycle_rule.py")}
exec(src, ns)
chords, make, rw, mult = ns["chords"], ns["make"], ns["reached_with_rule"], ns["mult"]


def bal_mod(a, q):
    a = [x % q for x in a if x % q]
    if not a or len(a) % 2 or sum(a) % q:
        return False
    U = [t for t in range(1, q) if math.gcd(t, q) == 1]
    return all(sum((t * x) % q for x in a) == (len(a) // 2) * q for t in U)


def splits(d):
    out = []
    for p in range(2, d):
        if d % p == 0 and math.gcd(p, d // p) == 1 and p < d // p:
            out.append((p, d // p))
    return out


lo, hi = int(sys.argv[1]), int(sys.argv[2])
for d in range(lo, hi + 1):
    bal, reached = make(d)
    left = [ms for ms in chords(d, 6) if bal(ms) and not reached(ms) and not rw(ms, d, bal, reached)]
    alone = sum(1 for ms in left for p, q in splits(d) if bal_mod(ms, p) or bal_mod(ms, q))
    print(f"d = {d}: residual {sum(mult(m) for m in left)} ({len(left)} multisets); "
          f"parts balanced alone in {alone} chord-splits; splits {splits(d)}"
          + (f"; e.g. {left[:2]}" if left else ""), flush=True)
