"""Cubic Hilbert symbols in K = Q(w), w^2 + w + 1 = 0: building block for the Cassels-Tate pairing (record §444).
Elements of Z[w] are pairs (a, b) = a + b w. Tame symbols at primes not above 3 by the residue formula; the symbol at lambda = 1 - w by the product formula (K has no real places)."""
from math import gcd
def mul(x, y): a, b = x; c, d = y; return (a*c - b*d, a*d + b*c - b*d)
def conj(x): a, b = x; return (a - b, -b)
def norm(x): a, b = x; return a*a - a*b + b*b
def divides(d, x):
    n = norm(d); y = mul(x, conj(d))
    return y[0] % n == 0 and y[1] % n == 0
def div(x, d):
    n = norm(d); y = mul(x, conj(d)); return (y[0]//n, y[1]//n)
def factor_int(n):
    n = abs(n); f = {}; q = 2
    while q*q <= n:
        while n % q == 0: f[q] = f.get(q, 0) + 1; n //= q
        q += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
_pcache = {}
def primes_above(l):
    if l in _pcache: return _pcache[l]
    if l == 3: r = [(1, -1)]
    elif l % 3 == 2: r = [(l, 0)]
    else:
        R = int((4*l/3)**0.5) + 2; r = None
        for b in range(1, R):
            for a in range(-R, R):
                if norm((a, b)) == l: r = [(a, b), conj((a, b))]; break
            if r: break
    _pcache[l] = r; return r
def val(x, P):
    k = 0
    while divides(P, x) and x != (0, 0): x = div(x, P); k += 1
    return k
def support(*xs):
    S = set()
    for x in xs:
        for l in factor_int(norm(x)): S.update(primes_above(l))
    return S
def residue(x, P):
    """x mod P as an integer mod N(P) (P of degree 1) or a pair mod l (inert)."""
    n = norm(P)
    if P[1] == 0: return ('inert', x[0] % P[0], x[1] % P[0])
    a, b = P; r = (-a * pow(b, -1, n)) % n          # w = r mod P
    return ('split', (x[0] + x[1]*r) % n, r)
def pow_res(x, P, e):
    """x^e in the residue field of P, then identify with w^k; returns k in {0, 1, 2}."""
    n = norm(P)
    if P[1] == 0:
        l = P[0]; base = (x[0] % l, x[1] % l); acc = (1, 0)
        while e:
            if e & 1: acc = mul(acc, base); acc = (acc[0] % l, acc[1] % l)
            base = mul(base, base); base = (base[0] % l, base[1] % l); e >>= 1
        for k, t in enumerate([(1, 0), (0, 1), (l - 1, l - 1)]):
            if acc == t: return k
        raise ValueError('not a cube root of unity')
    a, b = P; r = (-a * pow(b, -1, n)) % n
    v = pow((x[0] + x[1]*r) % n, e, n)
    for k, t in enumerate([1, r, r*r % n]):
        if v == t: return k
    raise ValueError('not a cube root of unity')
def tame(a, b, P):
    """(a, b)_P in Z/3 for P not above 3 (convention: P-part, w^k with k returned)."""
    va, vb = val(a, P), val(b, P)
    num = (1, 0); den = (1, 0)
    # c = (-1)^{va vb} a^{vb} / b^{va}; compute unit parts
    ua, ub = a, b
    for _ in range(va): ua = div(ua, P)
    for _ in range(vb): ub = div(ub, P)
    s = (-1)**(va*vb)
    n = norm(P); e = (n - 1)//3
    k = (vb*pow_res(ua, P, e) - va*pow_res(ub, P, e)) % 3
    if s == -1: k = (k + pow_res((-1, 0), P, e)) % 3
    return k
def hilbert_lambda(a, b):
    S = support(a, b); tot = 0
    for P in S:
        if P == (1, -1): continue
        tot += tame(a, b, P)
    return (-tot) % 3
if __name__ == '__main__':
    import random
    random.seed(1); bad = 0
    for _ in range(300):
        x = (random.randint(-30, 30), random.randint(-30, 30))
        if x == (0, 0) or x == (1, 0): continue
        y = (1 - x[0], -x[1])                       # 1 - x, Steinberg: (x, 1 - x) = 0 at every place
        if y == (0, 0): continue
        for P in support(x, y):
            v = hilbert_lambda(x, y) if P == (1, -1) else tame(x, y, P)
            if v != 0: bad += 1
    print('Steinberg failures (x, 1 - x) over 300 random x:', bad)
    bad = 0
    for _ in range(300):
        x = (random.randint(-30, 30), random.randint(-30, 30))
        if x == (0, 0): continue
        mx = (-x[0], -x[1])
        for P in support(x):
            v = hilbert_lambda(x, mx) if P == (1, -1) else tame(x, mx, P)
            if v != 0: bad += 1
    print('(x, -x) failures:', bad)
