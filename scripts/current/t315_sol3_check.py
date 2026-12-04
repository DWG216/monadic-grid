import sys, numpy as np; sys.argv=['x','calib','1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
def v3(a, K):
    out = np.full(a.shape, K); a = a.copy()
    for k in range(K):
        m = (a % 3 != 0) & (out == K); out[m] = k; a //= 3
    return out
def sol3(F, K=5):
    M = 3**K; g = np.arange(M, dtype=np.int64)
    x, y, z = np.meshgrid(g, g, g, indexing='ij'); x, y, z = x.ravel(), y.ravel(), z.ravel()
    prim = (x % 3 != 0) | (y % 3 != 0) | (z % 3 != 0)
    x, y, z = x[prim], y[prim], z[prim]
    def ev(F, x, y, z):
        r = np.zeros_like(x)
        for (i, j, k), c in F.items(): r = (r + (c % M)*pow_(x, i)*pow_(y, j) % M*pow_(z, k)) % M
        return r
    def pow_(a, e): return np.ones_like(a) if e == 0 else (a**e) % M
    def der(F, idx): 
        d = {}
        for mono, c in F.items():
            if mono[idx]: m = list(mono); m[idx] -= 1; d[tuple(m)] = d.get(tuple(m), 0) + c*mono[idx]
        return d
    G = ev(F, x, y, z); gr = np.minimum(np.minimum(v3(ev(der(F, 0), x, y, z), K), v3(ev(der(F, 1), x, y, z), K)), v3(ev(der(F, 2), x, y, z), K))
    vG = v3(G, K)
    return bool(np.any((2*gr + 1 <= K) & (vG >= 2*gr + 1)))
if __name__ == '__main__':
    pats = [(a, b, c) for a in range(3) for b in range(3) for c in range(3) if (a + b + c) % 3 == 1]
    labels = [(i, j, pt) for i in range(3) for j in range(3) for pt in pats]
    for p in (19, 127, 1621, 68743, 86131):
        als = alphas(p); ok = [labels[k][:2] for k, al in enumerate(als) if sol3(ternary(al)[1], 4)]
        print(p, len(ok), sorted(set(ok)), flush=True)
