"""t214 follow-up check: are the step-5 polygon chords Aoki's standard characters
s_(p,i) = (i, k+i, ..., (p-1)k+i, d - p i), d = p k, p not dividing i, up to permutation and Galois twist?"""
import json, math, os
here = os.path.dirname(os.path.abspath(__file__))
def standard(d, p):
    k = d // p
    out = set()
    for i in range(1, k):
        if i % p == 0: continue
        s = [i + j * k for j in range(p)] + [(d - p * i) % d]
        if all(0 < x < d for x in s): out.add(tuple(sorted(s)))
    return out
tot = hit = 0
for d in (25, 35, 40, 45):
    left = [tuple(x) for x in json.load(open(os.path.join(here, f"t213nc_res_{d}.json")))]
    U = [t for t in range(1, d) if math.gcd(t, d) == 1]
    S = standard(d, 5)
    for w in left:
        tot += 1
        twists = {tuple(sorted((t * x) % d for x in w)) for t in U}
        ok = bool(twists & S)
        hit += ok
        print(d, w, "standard up to twist:", ok)
print(f"polygon chords: {tot}; Aoki standard up to twist and permutation: {hit}")
