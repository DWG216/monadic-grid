"""t213 independent check of every closure: multiset identity, balance of each piece by direct twist sums,
and whether the closure needs the finer tuning (an odd adjoined tone) or works at level d."""
import json, math, os, glob
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
def bal(a, D):
    U = [t for t in range(1, D) if math.gcd(t, D) == 1]
    return sum(a) % D == 0 and all(sum((t * x) % D for x in a) == (len(a) // 2) * D for t in U)
tot = ok = odd = 0
for f in sorted(glob.glob(os.path.join(here, "t213_d*_*.log"))):
    d = int(os.path.basename(f).split("_")[1][1:])
    D = 2 * d
    for w, r in json.load(open(f)):
        tot += 1
        U, q, s = r
        a = [(2 * x) % D for x in w]
        M = Counter(a + [x for u in U for x in (u, D - u)])
        good = M == Counter(q) + Counter(s) and bal(q, D) and bal(s, D) and bal(a, D)
        ok += good
        odd += any(u % 2 for u in U)
print(f"closures checked: {tot}; identity and balance hold: {ok}; needing an odd (finer-tuning) tone: {odd}")
