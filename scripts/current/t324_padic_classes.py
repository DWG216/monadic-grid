"""t324 (implementation change, labelled: the Hensel search was too slow at p >= 73): local solubility of the 27 sub-coverings by cube classes.
At 2: 2 is inert in K = Q(zeta_9)^+, L x Q_2 = Q_8 unramified, every unit of Q_8 is a cube (F_8* has order 7) and u - t v is a unit for primitive (u, v): always soluble (exact).
At p: p splits completely in K; u - t v = alpha gamma^3 is soluble over Q_p iff the vector of cube classes (alpha_1, alpha_2, alpha_3) in (Q_p*/Q_p*^3)^3 lies in the image set {classes of (u - t_i v)_i : (u:v) in P^1(Q_p)} up to the diagonal Q_p* (exact)."""
import sys
_argv = sys.argv; sys.argv = ['x', 'calib', '1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
_s3 = open('t315_sol3_check.py').read(); exec(_s3[_s3.index('def v3'):_s3.rindex("if __name__ == '__main__':")])
sys.argv = _argv
def vq(n, q):
    if n == 0: raise ValueError("zero")
    k = 0
    while n % q == 0: n //= q; k += 1
    return k
def cls(x, p, g):  # class in Q_p*/cubes of a p-adic integer given mod p^K: (valuation mod 3, index of unit part in F_p*/cubes)
    k = vq(x, p); u = (x // p**k) % p
    r = pow(u, (p - 1)//3, p)
    idx = [1, pow(g, (p - 1)//3, p), pow(g, 2*(p - 1)//3, p)].index(r)
    return (k % 3, idx)
def addc(a, b): return ((a[0] + b[0]) % 3, (a[1] + b[1]) % 3)
def run(p):
    K = 6; P = p**K
    g = next(x for x in range(2, p) if pow(x, (p - 1)//3, p) != 1)
    # roots of s^3 - 3 s + 1 mod p, lifted to mod p^K
    roots = [r for r in range(p) if (r**3 - 3*r + 1) % p == 0]; assert len(roots) == 3
    def lift(r):
        for _ in range(K + 2): r = (r - (r**3 - 3*r + 1) * pow(3*r*r - 3, -1, P)) % P
        return r
    S = [lift(r) for r in roots]; T = [(3 - s*s) % P for s in S]      # t = 1/s = 3 - s^2
    # image set of (u - t_i v)_i, (u : v) in P^1(Q_p)
    I = set()
    for u in range(p):  # v = 1, u generic unit-level
        vec = []
        okv = True
        for t in T:
            x = (u - t) % P
            if x % p == 0: okv = False; break
            vec.append(cls(x, p, g))
        if okv: I.add(tuple(vec))
    I.add(((0, 0),) * 3)  # v in p Z_p, u = 1: all three are 1 mod p
    for i in range(3):  # near u/v = t_i: l_i = p^k eps (any class), l_j = (t_i - t_j) v
        others = [cls((T[i] - T[j]) % P, p, g) if j != i else (0, 0) for j in range(3)]
        for k in range(3):
            for e in range(3):
                vec = list(others); vec[i] = (k, e); I.add(tuple(vec))
    D = [((a, b),) * 3 for a in range(3) for b in range(3)]
    IplusD = {tuple(addc(x, d[0]) for x in vec) for vec in I for d in D}
    als = [al for al in alphas(p) if sol3(ternary(al)[1], 4)]
    sol = 0
    for al in als:
        av = [ (al[0] + al[1]*s + al[2]*s*s) % P for s in S ]
        vec = tuple(cls(x, p, g) for x in av)
        sol += vec in IplusD
    return sol, len(als)
RANK2 = [19, 37, 127, 163, 271, 379, 397]; RANK0 = [73, 109, 181, 199, 307]
S1 = S2 = True
for p in sorted(RANK2 + RANK0):
    sol, n = run(p); r2 = p in RANK2; c0 = sol > 0
    S1 &= (c0 or not r2); S2 &= (not c0 or r2)
    print(f'p {p} (rank {2 if r2 else 0}): sub-coverings soluble at p (and so everywhere) {sol} of {n}; c(p) = 0: {c0}', flush=True)
print('SCORES  P1', S1, ' P2', S2, ' P3 (2 never obstructs: exact; failures at p)', True)
