"""t325: the t324 cube-class test at p for all p = 1 mod 9 below 100000, against p | V_{(p-1)/3}(0). usage: python3 t325_local_test_all.py part nparts"""
import sys
part, nparts = int(sys.argv[1]), int(sys.argv[2])
sys.argv = ['x', 'calib', '1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
_s3 = open('t315_sol3_check.py').read(); exec(_s3[_s3.index('def v3'):_s3.rindex("if __name__ == '__main__':")])
def vq(n, q):
    if n == 0: raise ValueError('zero')
    k = 0
    while n % q == 0: n //= q; k += 1
    return k
def test(p):
    K = 6; P = p**K
    g = next(x for x in range(2, p) if pow(x, (p - 1)//3, p) != 1)
    cubes = [1, pow(g, (p - 1)//3, p), pow(g, 2*(p - 1)//3, p)]
    def cls(x):
        k = vq(x, p); u = (x // p**k) % p
        return (k % 3, cubes.index(pow(u, (p - 1)//3, p)))
    roots = [r for r in range(p) if (r**3 - 3*r + 1) % p == 0]
    def lift(r):
        for _ in range(K + 2): r = (r - (r**3 - 3*r + 1) * pow(3*r*r - 3, -1, P)) % P
        return r
    S = [lift(r) for r in roots]; T = [(3 - s*s) % P for s in S]
    I = set()
    for u in range(p):
        xs = [(u - t) % P for t in T]
        if all(x % p for x in xs): I.add(tuple(cls(x) for x in xs))
    I.add(((0, 0),) * 3)
    for i in range(3):
        others = [cls((T[i] - T[j]) % P) if j != i else (0, 0) for j in range(3)]
        for k in range(3):
            for e in range(3):
                v = list(others); v[i] = (k, e); I.add(tuple(v))
    add = lambda a, b: ((a[0] + b[0]) % 3, (a[1] + b[1]) % 3)
    ID = {tuple(add(x, (a, b)) for x in vec) for vec in I for a in range(3) for b in range(3)}
    pi = find_pi(p); pis = [pi, sigma(pi), sigma(sigma(pi))]
    coset = None
    for c in range(3):
        al = mul(mul(pw(U2, c), P3), pis[0])
        if sol3(ternary(al)[1], 4): coset = c; break
    res = []
    for (a, b, c3) in [(a, b, c) for a in range(3) for b in range(3) for c in range(3) if (a + b + c) % 3 == 1]:
        al = mul(mul(pw(U2, coset), P3), mul(mul(pw(pis[0], a), pw(pis[1], b)), pw(pis[2], c3)))
        av = [(al[0] + al[1]*s + al[2]*s*s) % P for s in S]
        res.append(tuple(cls(x) for x in av) in ID)
    return coset, res
def isprime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
rule = set(int(x) for x in open('/tmp/rule482.txt').read().split())
ps = [p for p in range(19, 100000) if p % 9 == 1 and isprime(p)]
for idx, p in enumerate(ps):
    if idx % nparts != part: continue
    coset, res = test(p)
    print(p, int(p in rule), coset, sum(res), len(res), flush=True)
