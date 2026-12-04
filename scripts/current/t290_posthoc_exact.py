"""t290 POST HOC (not the registered run): the registered pfaffian() had a wrong elimination update (its values were not even integers).
Exact Pfaffian by skew Gaussian elimination over the rationals; same Kasteleyn matrices and brute force as t290_torus_dimers.py."""
from fractions import Fraction as Fr
import itertools, numpy as np
src = open('t290_torus_dimers.py').read()
exec(src.split('def pfaffian')[0])
exec('def edges' + src.split('def edges')[1].split('patterns = set()')[0])
def pf_exact(A):
    n = A.shape[0]; M = [[Fr(int(round(A[i, j]))) for j in range(n)] for i in range(n)]; pf = Fr(1)
    for k in range(0, n, 2):
        p = next((j for j in range(k + 1, n) if M[k][j] != 0), None)
        if p is None: return Fr(0)
        if p != k + 1:
            M[k+1], M[p] = M[p], M[k+1]
            for row in M: row[k+1], row[p] = row[p], row[k+1]
            pf = -pf
        piv = M[k][k+1]; pf *= piv
        for i in range(k + 2, n):
            f = M[k][i]/piv
            if f:
                for r in range(n): M[r][i] -= f*M[r][k+1]
                for c in range(n): M[i][c] -= f*M[k+1][c]
    return pf
patterns = []; P2 = True; good = True
for L, M in [(2, 4), (2, 6), (4, 2), (4, 4), (4, 6), (6, 2), (6, 4), (6, 6)]:
    Z = brute(L, M); pf = {(a, b): pf_exact(kasteleyn(L, M, a, b)) for a in (0, 1) for b in (0, 1)}
    keys = sorted(pf)
    fits = [s for s in itertools.product((1, -1), repeat=4) if abs(sum(si*pf[k] for si, k in zip(s, keys)))/2 == Z]
    one_odd = sorted({tuple(x*s[0] for x in s) for s in fits if s.count(-1) in (1, 3)})
    patterns.append(set(one_odd)); good &= bool(one_odd)
    if min(L, M) >= 4: P2 &= all(abs(v) != Z for v in pf.values())
    print(f'{L} x {M}: matchings {Z}; Pfaffians ' + ', '.join(f'{k}: {v}' for k, v in sorted(pf.items())) + f'; one-odd patterns {one_odd}')
common = set.intersection(*patterns)
print('pattern common to all tori:', common)
print('post hoc  P1', good and bool(common), ' P2', P2)
