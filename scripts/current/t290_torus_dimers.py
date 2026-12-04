"""t290: perfect matchings of L x M tori: brute force against the four twisted Kasteleyn Pfaffians."""
import numpy as np, functools, itertools
def pfaffian(A):
    A = A.astype(float).copy(); n = A.shape[0]; pf = 1.0
    for k in range(0, n - 1, 2):
        p = k + 1 + np.argmax(np.abs(A[k, k+1:]))
        if A[k, p] == 0: return 0.0
        if p != k + 1:
            A[[k+1, p]] = A[[p, k+1]]; A[:, [k+1, p]] = A[:, [p, k+1]]; pf = -pf
        pf *= A[k, k+1]
        if k + 2 < n:
            tau = A[k, k+2:]/A[k, k+1]
            A[k+2:, k+2:] += np.outer(tau, A[k+1, k+2:]) - np.outer(A[k+1, k+2:], tau)
    return pf
def edges(L, M):
    E = []
    for x in range(L):
        for y in range(M):
            E.append(((x, y), ((x + 1) % L, y), 'h', x == L - 1))
            E.append(((x, y), (x, (y + 1) % M), 'v', y == M - 1))
    return E
def idx(L, M, s): return s[0]*M + s[1]
def kasteleyn(L, M, a, b):
    n = L*M; A = np.zeros((n, n))
    for u, v, d, wrap in edges(L, M):
        w = 1.0 if d == 'h' else (-1.0)**u[0]
        if wrap: w *= (-1.0)**(a if d == 'h' else b)
        i, j = idx(L, M, u), idx(L, M, v); A[i, j] += w; A[j, i] -= w
    return A
def brute(L, M):
    n = L*M; mult = {}
    for u, v, d, wrap in edges(L, M):
        i, j = sorted((idx(L, M, u), idx(L, M, v))); mult[(i, j)] = mult.get((i, j), 0) + 1
    nbr = {i: [] for i in range(n)}
    for (i, j), c in mult.items(): nbr[i].append((j, c)); nbr[j].append((i, c))
    @functools.lru_cache(maxsize=None)
    def count(mask):
        if mask == (1 << n) - 1: return 1
        i = next(k for k in range(n) if not mask >> k & 1); tot = 0
        for j, c in nbr[i]:
            if not mask >> j & 1: tot += c*count(mask | 1 << i | 1 << j)
        return tot
    return count(0)
patterns = set(); P2 = True; ok_all = True
for L, M in [(2, 4), (2, 6), (4, 2), (4, 4), (4, 6), (6, 2), (6, 4), (6, 6)]:
    Z = brute(L, M); pf = {(a, b): pfaffian(kasteleyn(L, M, a, b)) for a in (0, 1) for b in (0, 1)}
    fits = [s for s in itertools.product((1, -1), repeat=4) if abs(abs(sum(si*pf[k] for si, k in zip(s, sorted(pf))))/2 - Z) < 1e-6]
    one_odd = [s for s in fits if sorted(s).count(-1) in (1, 3)]
    canon = {tuple(x if s[0] == 1 else -x for x in s) for s in one_odd}
    patterns |= canon; ok_all &= bool(one_odd)
    if min(L, M) >= 4: P2 &= all(abs(abs(v) - Z) > 1e-6 for v in pf.values())
    print(f'{L} x {M}: matchings {Z}; Pfaffians ' + ', '.join(f'{k}: {v:.0f}' for k, v in sorted(pf.items())) + f'; one-odd sign patterns {sorted(canon)}', flush=True)
print('patterns across tori:', patterns)
common = set.intersection(*[set([p]) for p in patterns]) if len(patterns) == 1 else set()
print('SCORES  P1', ok_all and len(patterns) >= 1 and any(all(True for _ in [0]) for _ in [0]) and len(patterns) == 1, ' P2', P2)
