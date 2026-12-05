"""t330 (exploratory, to find the congruence): the cube-class partial sums of the Eisenstein sum are the Galois conjugates of
Lam_p(theta) = A0 + A1 theta + A2 theta^2 in K(cbrt p), theta = p^(-1/3) w^c, with A1 = 9 L(C_p) p^(1/3)/Omega0, A2 = 9 L(C_p2) p^(2/3)/Omega0, A0 = u * 9 L(C_1)/Omega0 * N(1 + pi)/p.
p = 1 mod 9 makes p a cube in Z_3, so one theta0 lies in Z_3. Find the unit u for which v_3(Lam_p(theta0)) is large at every sample prime."""
import math
from fractions import Fraction as Fr
src = open('t326_first_layer.py').read().split("rule = set(")[0]
exec(src)
sp, aexp, eps, L1v = L1(1, 1)
Lam1 = 9*L1v/Om0
print('9 L(C_1)/Omega0 =', round(Lam1, 6), ' (conductor 3^%d, sign %+d, spread %.0e)' % (aexp, eps, sp))
data = {}
for line in open('t329_run.log'):
    k, p, rest = line.split(' ', 2)
    vals = eval(rest)
    data[int(p)] = (k, round(vals[0][3]), round(vals[1][3]))
def find_pi(p):
    for a in range(-400, 401):
        for b in range(-400, 401):
            if a*a - a*b + b*b == p and a % 3 == 2 and b % 3 == 0: return a, b
M = 3**12
def cbrt_inv(p):  # theta0 in Z/3^12 with theta0^3 * p = 1, theta0 = 1 mod 3
    for t in range(1, 3**12, 3):
        pass
    t = 1
    for k in range(1, 12):
        for d in range(3):
            c = t + d*3**k
            if (pow(c, 3, 3**(k + 2)) * p - 1) % 3**(k + 2) == 0: t = c; break
    return t % M
def v3m(x):
    x %= M
    if x == 0: return 12
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
lam1 = Fr(Lam1).limit_denominator(100)
print('9 L(C_1)/Omega0 as a fraction:', lam1)
cands = [Fr(n, d) for n in range(-12, 13) if n for d in (1, 2, 3, 4, 6, 9, 12)]
best = []
for u in set(cands):
    vs = []
    for p, (k, A1, A2) in data.items():
        a, b = find_pi(p); N1 = (1 + a)**2 - (1 + a)*b + b*b
        A0 = u * lam1 * Fr(N1, p)
        if A0.denominator % 3 == 0: vs = None; break
        A0m = A0.numerator * pow(A0.denominator, -1, M) % M
        th = cbrt_inv(p)
        vs.append(v3m(A0m + A1*th + A2*th*th))
    if vs: best.append((min(vs), u, vs))
best.sort(key=lambda x: -x[0])
for b_ in best[:5]: print('u =', b_[1], ' min v3 =', b_[0], ' per prime:', b_[2])
print('classes:', [(p, data[p][0]) for p in data])
print('--- extended: Lam = A0 + s1 A_i theta + s2 A_j theta^2, (i, j) in {(1, 2), (2, 1)}, signs, units u ---')
best = []
for u in set(cands):
    for s1 in (1, -1):
        for s2 in (1, -1):
            for swap in (False, True):
                vs = []
                for p, (k, A1, A2) in data.items():
                    a, b = find_pi(p); N1 = (1 + a)**2 - (1 + a)*b + b*b
                    A0 = u * lam1 * Fr(N1, p)
                    if A0.denominator % 3 == 0: vs = None; break
                    A0m = A0.numerator * pow(A0.denominator, -1, M) % M
                    th = cbrt_inv(p); X, Y = (A2, A1) if swap else (A1, A2)
                    vs.append(v3m(A0m + s1*X*th + s2*Y*th*th))
                if vs: best.append((min(vs), sum(vs), u, s1, s2, swap, vs))
best.sort(key=lambda x: (-x[0], -x[1]))
for b_ in best[:6]: print('min v3', b_[0], 'u', b_[2], 's1', b_[3], 's2', b_[4], 'swap', b_[5], b_[6])
print('--- at the three primes of K(cbrt p) above lambda: theta = theta0 w^c in Z_3[w]; lambda-valuations of Lam(theta) ---')
def zmul(x, y): a, b = x; c, d = y; return ((a*c - b*d) % M, (a*d + b*c - b*d) % M)
def zadd(x, y): return ((x[0] + y[0]) % M, (x[1] + y[1]) % M)
def vl(x):
    a, b = x
    if a % M == 0 and b % M == 0: return 99
    a = a if a < M//2 else a - M; b = b if b < M//2 else b - M
    n = a*a - a*b + b*b; k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
Wz = (0, 1)
for u in (Fr(1), Fr(-1), Fr(1, 2), Fr(-1, 2), Fr(4), Fr(-4)):
    rows_ = []
    for p, (k, A1, A2) in sorted(data.items(), key=lambda t: t[1][0]):
        a, b = find_pi(p); N1 = (1 + a)**2 - (1 + a)*b + b*b
        A0 = u * lam1 * Fr(N1, p); A0m = A0.numerator * pow(A0.denominator, -1, M) % M
        th0 = cbrt_inv(p); out = []
        for c in range(3):
            th = zmul((th0, 0), (1, 0) if c == 0 else (Wz if c == 1 else zmul(Wz, Wz)))
            val = zadd(zadd((A0m, 0), zmul((A1 % M, 0), th)), zmul((A2 % M, 0), zmul(th, th)))
            out.append(vl(val))
        rows_.append((k, p, out))
    print('u =', u, rows_)
