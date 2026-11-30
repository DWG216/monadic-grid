"""t215 post hoc, unscored: the 120 sixfold chords at d = 44 not reached by the registered rules.
Tries (a) three-piece splits 4 + 4 + 4 after the double-degree closure, (b) Galois-orbit count,
(c) whether each splits as a fourfold residual (six tones) plus a pair or as two balanced quadruples at level d."""
import math, os, sys
from itertools import combinations, combinations_with_replacement
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t215_sixfolds.py")).read().split("d = int(sys.argv[1])")[0]
ns = {"__file__": os.path.join(here, "t215_sixfolds.py")}
exec(src, ns)
make, rw, B8 = ns["make"], ns["rw"], ns["balanced_chords"]
d = 44
bal, reached = make(d)
miss = [ms for ms in B8(d, 8) if not (reached(ms) or rw(ms, d, bal, reached))]
U = [t for t in range(1, d) if math.gcd(t, d) == 1]
orbits = {min(tuple(sorted((t * x) % d for x in ms)) for t in U) for ms in miss}
print("missed:", len(miss), "Galois orbits:", len(orbits), sorted(orbits)[:4])
D = 2 * d
bal2, reached2 = make(D)
ok2 = lambda p: bal2(p) and (reached2(p) or rw(p, D, bal2, reached2))
def three(w):
    a = [(2 * x) % D for x in w]
    for r in (1, 2):
        for Us in combinations_with_replacement(range(1, d + 1), r):
            M = a + [x for u in Us for x in (u, D - u)]
            n = len(M)
            for Q in combinations(range(n), 4):
                q = tuple(sorted(M[i] for i in Q))
                if sum(q) % D or not bal2(q): continue
                rest = [M[i] for i in range(n) if i not in Q]
                for Q2 in combinations(range(len(rest)), 4):
                    q2 = tuple(sorted(rest[i] for i in Q2))
                    if sum(q2) % D or not bal2(q2): continue
                    s = tuple(sorted(rest[i] for i in range(len(rest)) if i not in Q2))
                    if sum(s) % D == 0 and ok2(s): return (Us, q, q2, s)
    return None
reps = sorted(orbits)
for w in reps:
    print(w, "three-piece closure:", three(w), flush=True)
