"""t294: the 11 unreached orbits of X_44^6 against the order-4 circle group, and Shioda's quasi-decomposition."""
import math, itertools, functools
m = 44
U = [t for t in range(1, m) if math.gcd(t, m) == 1]
def hodge(w): return all(2*sum((t*x) % m for x in w) == m*len(w) for t in U)
def linear(w):  # all letters pair off a + b = m
    w = list(w)
    while w:
        a = w.pop(0)
        if m - a in w: w.remove(m - a)
        else: return False
    return True
@functools.lru_cache(maxsize=None)
def reached(w):
    k = len(w)
    if k <= 4: return True
    for i, j in itertools.combinations(range(k), 2):
        if w[i] + w[j] == m and reached(tuple(x for n, x in enumerate(w) if n not in (i, j))): return True
    return bool(join(w, False))
def join(w, nonlinear):
    k = len(w); idx = range(k)
    for r in range(3, k - 2, 2):
        for S in itertools.combinations(idx, r):
            A = [w[n] for n in S]; B = [w[n] for n in idx if n not in S]
            c = (-sum(A)) % m
            if c == 0: continue
            A1 = tuple(sorted(A + [c])); B1 = tuple(sorted(B + [m - c]))
            if nonlinear and (linear(A1) or linear(B1)): continue
            if hodge(A1) and hodge(B1) and reached(A1) and reached(B1): return (A1, B1)
    return None
W = [tuple(sorted(map(int, l.split()))) for l in open('t293_m44_k8.txt')]
nr = [w for w in W if not reached(w)]
orb = {}
for w in nr: orb.setdefault(min(tuple(sorted((t*x) % m for x in w)) for t in U), []).append(w)
reps = sorted(orb); print('unreached', len(nr), 'orbits', len(reps))
P1 = True; left = []
for r in reps:
    s = set(r)
    half = [a for a in s if (a + 22) % m in s and a < 22]
    quad = [a for a in s if a < 11 and all((a + 11*j) % m in s for j in range(4))]
    P1 &= bool(half)
    qd = None
    for d in range(1, 23):
        J = join(tuple(sorted(r + (d, m - d))), True)
        if J: qd = (d, J); break
    if not qd: left.append(r)
    print(r, ' half-pairs (a, a+22):', half, ' order-4 cosets:', quad, ' quasi-decomposition:', qd)
P2 = len(left) <= 2
P3 = all(any(all((a + 11*j) % m in set(r) for j in range(4)) for a in range(11)) for r in left)
print('left after quasi-decomposition:', left)
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
