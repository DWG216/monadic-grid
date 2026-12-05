"""t324: c(p) through the second descent on the counting step's line: is one of the 27 sub-coverings G_alpha = 0 (3-adically soluble, t315) also soluble over Q_2 and Q_p?"""
import sys, time
_argv = sys.argv; sys.argv = ['x', 'calib', '1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
_s3 = open('t315_sol3_check.py').read(); exec(_s3[_s3.index('def v3'):_s3.rindex("if __name__ == '__main__':")])
sys.argv = _argv
def vq(n, q):
    if n == 0: return 10**6
    k = 0
    while n % q == 0: n //= q; k += 1
    return k
def ev(G, x, y, z): return sum(c * x**i * y**j * z**k for (i, j, k), c in G.items())
def grad(G, x, y, z):
    gx = sum(c * i * x**(i-1) * y**j * z**k for (i, j, k), c in G.items() if i)
    gy = sum(c * j * x**i * y**(j-1) * z**k for (i, j, k), c in G.items() if j)
    gz = sum(c * k * x**i * y**j * z**(k-1) for (i, j, k), c in G.items() if k)
    return gx, gy, gz
def soluble_chart(G, chart, q, D=7):
    # breadth-first over residue classes; a class survives if f = 0 mod q^k; Hensel test at each survivor
    level = [(0, 0)]; k = 0
    while k < D:
        nxt = []
        for a, b in level:
            for da in range(q):
                for db in range(q):
                    A, B = a + da*q**k, b + db*q**k
                    x, y, z = chart(A, B)
                    f = ev(G, x, y, z)
                    if f % q**(k + 1) != 0: continue
                    g = grad(G, x, y, z); vg = min(vq(t, q) for t in g); vf = vq(f, q)
                    if vg <= k and vf >= 2*vg + 1: return True
                    nxt.append((A, B))
        if not nxt: return False
        level = nxt; k += 1
        if len(level) > 20000: return None
    return None
def soluble(G, q, D=7):
    charts = [lambda a, b: (a, b, 1), lambda a, b: (a, 1, q*b), lambda a, b: (1, q*a, q*b)]
    res = [soluble_chart(G, c, q, D) for c in charts]
    if True in res: return True
    if None in res: return None
    return False
RANK2 = [19, 37, 127, 163, 271, 379, 397]; RANK0 = [73, 109, 181, 199, 307]
S1 = True; S2 = True; S3 = True
for p in sorted(RANK2 + RANK0):
    t0 = time.time()
    als = [al for al in alphas(p) if sol3(ternary(al)[1], 4)]
    ok_all = 0; fail_at = {'p': 0, '2': 0, 'both': 0, 'undecided': 0}
    for al in als:
        G = ternary(al)[1]
        s2 = soluble(G, 2, 8); sp = soluble(G, p, 4)
        if s2 and sp: ok_all += 1
        elif s2 is None or sp is None: fail_at['undecided'] += 1
        elif not sp and not s2: fail_at['both'] += 1
        elif not sp: fail_at['p'] += 1
        else: fail_at['2'] += 1
    c0 = ok_all > 0
    r2 = p in RANK2
    if r2 and not c0: S1 = False
    if (not r2) and c0: S2 = False
    if (not r2) and (fail_at['2'] > 0): S3 = False
    print(f'p {p} (rank {2 if r2 else 0}): everywhere-soluble sub-coverings {ok_all} of {len(als)}; failures {fail_at}; c(p) = 0: {c0}; {time.time() - t0:.0f} s', flush=True)
print('SCORES  P1', S1, ' P2', S2, ' P3', S3)
