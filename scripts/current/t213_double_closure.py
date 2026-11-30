"""t213: closure at double the degree through partners and the self-mirrored tone (PREDICTIONS_t213.md).
Usage: t213_double_closure.py d"""
import json
import math
import os
import sys
from itertools import combinations

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t207_cycle_rule.py")).read().split("res = {}")[0]
ns = {"__file__": os.path.join(here, "t207_cycle_rule.py")}
exec(src, ns)
make, rw = ns["make"], ns["reached_with_rule"]


def closes(w, d):
    D = 2 * d
    bal, reached = make(D)
    ok = lambda piece: bal(piece) and (reached(piece) or rw(piece, D, bal, reached))
    a = [(2 * x) % D for x in w]
    us = range(1, d + 1)
    for k in (1, 2):
        for U in combinations(us, k) if k == 1 else [(u1, u2) for u1 in us for u2 in us if u1 <= u2]:
            M = a + [x for u in U for x in (u, D - u)]
            pairs = {tuple(sorted((u, D - u))) for u in U}
            n = len(M)
            idx = range(n)
            for Q in combinations(idx, 4):
                q = tuple(sorted(M[i] for i in Q))
                if sum(q) % D or not bal(q):
                    continue
                s = tuple(sorted(M[i] for i in idx if i not in Q))
                if sum(s) % D:
                    continue
                if ok(s):
                    return (U, q, s)
    return None


d = int(sys.argv[1])
left = [tuple(x) for x in json.load(open(os.path.join(here, f"t209_residuals_{d}.json")))]
lo, hi = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, len(left))
left = left[lo:hi]
res = [closes(w, d) for w in left]
n = sum(1 for r in res if r)
ex = next(((w, r) for w, r in zip(left, res) if r), None)
print(f"d = {d} [{lo}:{hi}]: residual {len(left)}, closed at level {2 * d}: {n}" + (f"; e.g. {ex}" if ex else ""), flush=True)
open(os.path.join(here, f"t213_d{d}_{lo}_{hi}.log"), "w").write(json.dumps([[list(w), r] for w, r in zip(left, res)]))
