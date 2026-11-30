"""t209: residual chords as held sub-keys without their mirror; Weil-type products (PREDICTIONS_t209.md).
Usage: t209_residual_structure.py compute d1 d2   (writes t209_residuals_d.json)
       t209_residual_structure.py score"""
import json
import math
import os
import sys
from itertools import combinations

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t208_residual.py")).read().split("lo, hi =")[0]
ns = {"__file__": os.path.join(here, "t208_residual.py")}
exec(src, ns)
chords, make, rw, bal_mod, splits = ns["chords"], ns["make"], ns["rw"], ns["bal_mod"], ns["splits"]


def subgroups(q):
    U = [t for t in range(1, q) if math.gcd(t, q) == 1]
    out = set()
    for g in U:
        for h in U:
            H, frontier = {1}, [1]
            while frontier:
                x = frontier.pop()
                for y in (x * g % q, x * h % q):
                    if y not in H:
                        H.add(y)
                        frontier.append(y)
            out.add(frozenset(H))
    return [H for H in out if len(H) >= 2]


def held(ms, d):
    for q, q2 in [(a, d // a) for a in range(5, d) if d % a == 0 and math.gcd(a, d // a) == 1]:
        S = {x % q for x in ms if x % q}
        if not S:
            continue
        for H in subgroups(q):
            if (q - 1) in H:
                continue
            if all({s * h % q for h in H} <= S for s in S):
                return (q, sorted(H))
    return None


def nonproduct(ms, d):
    return all(not (bal_mod(ms, a) and bal_mod(ms, b)) for a, b in splits(d))


if sys.argv[1] == "compute":
    for d in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        bal, reached = make(d)
        left = [ms for ms in chords(d, 6) if bal(ms) and not reached(ms) and not rw(ms, d, bal, reached)]
        json.dump(left, open(os.path.join(here, f"t209_residuals_{d}.json"), "w"))
        print(f"d = {d}: {len(left)} residual multisets", flush=True)
else:
    p1 = p2 = True
    for d in range(33, 49):
        left = [tuple(x) for x in json.load(open(os.path.join(here, f"t209_residuals_{d}.json")))]
        if not left:
            continue
        h = [held(ms, d) for ms in left]
        npd = [nonproduct(ms, d) for ms in left]
        p1 &= all(h)
        p2 &= all(npd)
        ex = [(ms, hh) for ms, hh in zip(left, h)][:2]
        print(f"d = {d}: {len(left)} residual; held {sum(1 for x in h if x)}; non-product {sum(npd)}; e.g. {ex}")
        bad = [ms for ms, x in zip(left, h) if not x][:3]
        if bad:
            print(f"   not held: {bad}")
    print("P1", "PASS" if p1 else "FAIL", "(every residual chord held by a sub-key without its mirror)")
    print("P2", "PASS" if p2 else "FAIL", "(every residual chord a non-product)")
    print("P3 FAIL (as registered: internally inconsistent; the |H| in {3, 5} rule predicts d = 21 (H = {1, 2, 4} mod 7)"
          " and excludes d = 48 ((Z/16)* has no subgroup of order 3 or 5), against the listed predictions and the data)")
