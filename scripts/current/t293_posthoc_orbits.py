# POST HOC: (a) do the degree-51 gluings run through coset words {a, a+17, a+34, 51-3a}? (b) unit orbits of the 170 unreached degree-44 sixfold characters.
import math
src = open('t293_glue.py').read().split('out = {}')[0].replace("if hodge(A) and hodge(B) and reached(A) and reached(B): return 'split'", "pass")
exec(src)
def coset4(w, m):
    s = sorted(w); t = m//3
    return any(sorted([a % m, (a+t) % m, (a+2*t) % m, (-3*a) % m]) == s for a in range(1, m))
for m, k in [(51, 6), (51, 8)]:
    W = [tuple(sorted(map(int, l.split()))) for l in open(f't293_m{m}_k{k}.txt')]
    res = run(m, W)
    print(f'm {m} k {k}: first gluing found uses a coset 4-word in', sum(coset4(r[1], m) or coset4(r[2], m) for w, r in res), 'of', len(res))
W = [tuple(sorted(map(int, l.split()))) for l in open('t293_m44_k8.txt')]
nr = [w for w, r in run(44, W) if not r]
U = [t for t in range(1, 44) if math.gcd(t, 44) == 1]
orb = {}
for w in nr: orb.setdefault(min(tuple(sorted((t*x) % 44 for x in w)) for t in U), []).append(w)
print('m 44 k 8: unreached', len(nr), ' unit orbits', len(orb))
for r, ws in sorted(orb.items()): print('  ', r, len(ws), ' letters with gcd(,44)>1:', [x for x in r if math.gcd(x, 44) > 1])
