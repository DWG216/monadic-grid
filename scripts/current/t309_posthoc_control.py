# POST HOC control (not registered): is a split into two level-1 threefold characters special to the unreached classes, or does every pairless Hodge 8-word have one?
import math, itertools
for m, f in ((44, 't293_m44_k8.txt'), (52, 't309_m52_k8.txt')):
    U = [t for t in range(1, m) if math.gcd(t, m) == 1]
    def level1(c):
        p = {sum((t*x) % m for x in c)//m - 1 for t in U}; return 0 not in p and 3 not in p
    W = [tuple(sorted(map(int, l.split()))) for l in open(f)]
    has = 0
    for r in W:
        for S in itertools.combinations(range(8), 4):
            if 0 not in S: continue
            A = [r[i] for i in S]; B = [r[i] for i in range(8) if i not in S]; c = (-sum(A)) % m
            if c and level1(tuple(A + [c])) and level1(tuple(B + [m - c])): has += 1; break
    print(f'm {m}: pairless Hodge 8-words {len(W)}, with a two-level-1-hands split {has} ({has/len(W):.3f})')
