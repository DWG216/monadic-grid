"""t220 follow-up: the quasi-decomposition of each frontier chord, and whether each piece is algebraic
by the fourfold census (pairs, quadruples, joins, the cycle rule, the double-degree closure at 88)."""
import math, os, json
from itertools import combinations
here = os.path.dirname(os.path.abspath(__file__))
d = 44
units = [t for t in range(1, d) if math.gcd(t, d) == 1]
def balanced(c):
    return len(c) % 2 == 0 and sum(c) % d == 0 and all(sum((t * x) % d for x in c) == (len(c) // 2) * d for t in units)
src = open(os.path.join(here, "t213_double_closure.py")).read().split("d = int(sys.argv[1])")[0]
ns = {"__file__": os.path.join(here, "t213_double_closure.py")}; exec(src, ns)
make, rw, closes = ns["make"], ns["rw"], ns["closes"]
bal, reached = make(d)
def four_ok(p):
    p = tuple(sorted(p))
    if len(p) == 2: return p[0] + p[1] == d
    if len(p) == 4: return balanced(p)
    if len(p) == 6: return balanced(p) and (reached(p) or rw(p, d, bal, reached) or closes(p, d) is not None)
    return False
REPS = [(1, 4, 5, 13, 33, 37, 41, 42), (1, 5, 8, 9, 33, 37, 41, 42), (1, 5, 9, 16, 29, 33, 41, 42),
        (1, 5, 9, 24, 26, 33, 37, 41), (1, 5, 12, 13, 33, 34, 37, 41), (1, 5, 13, 22, 24, 33, 37, 41)]
for w in REPS:
    found = None
    for u in range(1, d // 2 + 1):
        M = list(w) + [u, d - u]
        for size in (4, 6):
            for Q in combinations(range(10), size):
                q = tuple(sorted(M[i] for i in Q)); s = tuple(sorted(M[i] for i in range(10) if i not in Q))
                if q == tuple(sorted((u, d - u))) or s == tuple(sorted((u, d - u))): continue
                if balanced(q) and balanced(s) and four_ok(q) and four_ok(s):
                    found = (u, q, s); break
            if found: break
        if found: break
    print(w, "quasi-decomposition with algebraic pieces:", found, flush=True)
