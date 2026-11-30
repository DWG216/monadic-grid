"""t207: does a full equal-step cycle act as one tone? (PREDICTIONS_t207.md)"""
import importlib.util
import os
from collections import Counter

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t206_fermat_joins.py")).read().split("b1 = run(")[0]
ns = {}
exec(src, ns)
chords, make, mult = ns["chords"], ns["make"], ns["mult"]


def replacements(ms, d):
    c = Counter(ms)
    for m in range(2, len(ms) + 1):
        if d % m:
            continue
        st = d // m
        for a in range(1, st):
            cyc = [a + k * st for k in range(m)]
            if all(c[x] >= 1 for x in cyc):
                c2 = c.copy()
                for x in cyc:
                    c2[x] -= 1
                new = list(c2.elements()) + [m * a] + [k * st for k in range(1, m)]
                yield tuple(sorted(new))


def reached_with_rule(ms, d, bal, reached):
    seen, stack = {ms}, [ms]
    while stack:
        x = stack.pop()
        if bal(x) and reached(x):
            return True
        for y in replacements(x, d):
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return False


res = {}
for d in list(range(25, 41)):
    bal, reached = make(d)
    B = [ms for ms in chords(d, 6) if bal(ms)]
    miss = [ms for ms in B if not reached(ms)]
    left = [ms for ms in miss if not reached_with_rule(ms, d, bal, reached)]
    res[d] = (miss, left)
    print(f"d = {d}: not reached {sum(mult(m) for m in miss):6d} ({len(miss)} multisets); "
          f"with the cycle rule {sum(mult(m) for m in left):6d} ({len(left)})"
          + (f", e.g. {left[:2]}" if left else ""), flush=True)

p1 = all(not res[d][1] for d in (25, 32, 35))
p2 = res[33][0] and len(res[33][1]) == len(res[33][0])
print("P1", "PASS" if p1 else "FAIL", "(d = 25, 32, 35 closed by the rule)")
print("P2", "PASS" if p2 else "FAIL", "(d = 33 stays unreached)")
