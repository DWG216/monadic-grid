"""t209 post hoc, unscored: are the residual chords held by a subgroup H of (Z/d)* itself (-1 not in H),
the tone set (multiplicities ignored) being a union of H-cosets mod d? And mod a prime-power factor?"""
import json, math, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t209_residual_structure.py")).read().split("if sys.argv[1]")[0]
ns = {"__file__": os.path.join(here, "t209_residual_structure.py")}
exec(src, ns)
subgroups = ns["subgroups"]
def held_mod(ms, q):
    S = {x % q for x in ms if x % q and math.gcd(x % q, q) == 1}
    T = {x % q for x in ms if x % q}
    if not S: return None
    for H in subgroups(q):
        if (q - 1) in H: continue
        if all({s * h % q for h in H} <= T for s in S):
            return sorted(H)
    return None
for d in (36, 45, 48):
    left = [tuple(x) for x in json.load(open(os.path.join(here, f"t209_residuals_{d}.json")))]
    full = sum(1 for ms in left if held_mod(ms, d))
    print(f"d = {d}: {len(left)} residual; held mod d (units only) {full}")
    for q in [q for q in range(4, d) if d % q == 0]:
        c = sum(1 for ms in left if held_mod(ms, q))
        print(f"   held mod {q}: {c}")
