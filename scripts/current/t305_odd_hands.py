"""t305: Hodge types of the odd (threefold) pieces of the six unreached degree-44 sixfold orbits."""
import math
m = 44; U = [t for t in range(1, m) if math.gcd(t, m) == 1]
L = [(1,4,5,13,33,37,41,42),(1,5,8,9,33,37,41,42),(1,5,9,16,29,33,41,42),(1,5,9,24,26,33,37,41),(1,5,12,13,33,34,37,41),(1,5,13,22,24,33,37,41)]
a = (1, 5, 8, 33, 41)
def types(c): return {t: sum((t*x) % m for x in c)//m - 1 for t in U}
def level(c):
    p = set(types(c).values()); return p, (0 not in p and 3 not in p)
pa, la = level(a); print('a', a, ' Hodge p values over units', sorted(pa), ' level 1:', la)
conj = {tuple(sorted((t*x) % m for x in a)) for t in U}; print('distinct unit conjugates of a:', len(conj), ' (CM degree', len(conj), ', abelian dimension', len(conj)//2, ')')
P2 = True
for w in L:
    rest = list(w)
    for x in (1, 5, 33, 41): rest.remove(x)
    b = tuple(sorted(rest + [36])); pb, lb = level(b); P2 &= lb
    cb = {tuple(sorted((t*x) % m for x in b)) for t in U}
    print('partner', b, ' p values', sorted(pb), ' level 1:', lb, ' distinct conjugates', len(cb))
print('SCORES  P1', la, ' P2', P2, ' P3', len(conj) <= 8)
