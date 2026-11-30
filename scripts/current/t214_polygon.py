"""t214: closing step-5 chords without the cycle rule (PREDICTIONS_t214.md). Usage: t214_polygon.py d"""
import json
import os
import sys
from itertools import combinations, combinations_with_replacement

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t206_fermat_joins.py")).read().split("b1 = run(")[0]
ns = {}
exec(src, ns)
make = ns["make"]


def closes(w, d):
    for k in (2, 3, 4, 5):
        D = k * d
        bal, reached = make(D)
        a = [(k * x) % D for x in w]
        for r in ((1, 2, 3) if k == 2 else (1, 2)):
            for U in combinations_with_replacement(range(1, D // 2 + 1), r):
                M = a + [x for u in U for x in (u, D - u)]
                n = len(M)
                for Q in combinations(range(n), 4):
                    q = tuple(sorted(M[i] for i in Q))
                    if sum(q) % D or not bal(q):
                        continue
                    rest = [M[i] for i in range(n) if i not in Q]
                    if r < 3:
                        s = tuple(sorted(rest))
                        if sum(s) % D == 0 and bal(s) and reached(s):
                            return (k, U, q, s)
                    else:
                        for Q2 in combinations(range(len(rest)), 4):
                            q2 = tuple(sorted(rest[i] for i in Q2))
                            if sum(q2) % D or not bal(q2):
                                continue
                            s = tuple(sorted(rest[i] for i in range(len(rest)) if i not in Q2))
                            if sum(s) % D == 0 and bal(s) and reached(s):
                                return (k, U, q, q2, s)
    return None


d = int(sys.argv[1])
left = [tuple(x) for x in json.load(open(os.path.join(here, f"t213nc_res_{d}.json")))]
for w in left:
    print(f"d = {d}: {w} closure: {closes(w, d)}", flush=True)
