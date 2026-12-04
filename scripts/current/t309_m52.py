"""t309: X_52^6: unreached orbits after cones, joins and one-pair quasi-decomposition; are they joins of two level-1 threefold characters?"""
import math, itertools, functools
m = 52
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
W = [tuple(sorted(map(int, l.split()))) for l in open('t309_m52_k8.txt')]
nr = [w for w in W if not reached(w)]
orb = {}
for w in nr: orb.setdefault(min(tuple(sorted((t*x) % m for x in w)) for t in U), []).append(w)
reps = sorted(orb); print('unreached', len(nr), 'orbits', len(reps))

left = []
for r in reps:
    qd = None
    for d in range(1, m//2 + 1):
        J = join(tuple(sorted(r + (d, m - d))), True)
        if J: qd = (d, J); break
    if not qd: left.append(r)
print('orbits left after quasi-decomposition:', len(left))
def types(c): return {t: sum((t*x) % m for x in c)//m - 1 for t in U}
def level1(c):
    p = set(types(c).values()); return 0 not in p and 3 not in p
def nconj(c): return len({tuple(sorted((t*x) % m for x in c)) for t in U})
P2 = True; P3 = True
for r in left:
    found = None
    for S in itertools.combinations(range(8), 4):
        if 0 not in S: continue
        A = [r[i] for i in S]; B = [r[i] for i in range(8) if i not in S]
        c = (-sum(A)) % m
        if c == 0: continue
        a5 = tuple(sorted(A + [c])); b5 = tuple(sorted(B + [m - c]))
        if level1(a5) and level1(b5): found = (a5, b5); break
    P2 &= found is not None
    if found: P3 &= nconj(found[0]) == len(U) and nconj(found[1]) == len(U)
    print(r, ' two level-1 hands:', found, ' conjugates', (nconj(found[0]), nconj(found[1])) if found else None, flush=True)
print('SCORES  P1', len(left) > 0, ' P2', P2 and len(left) > 0, ' P3', P3 and len(left) > 0)
