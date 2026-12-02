"""t275: Maass-Shimura Taylor coefficients of eta at tau0 = i, 2i, rho against V_n(x0), x0 = j(tau0)^(1/3)/24."""
from decimal import Decimal as D, getcontext
from math import comb
from fractions import Fraction as Fr
getcontext().prec = 90
def arctan_inv(x):
    x = D(x); s = D(0); t = 1/x; n = 1; x2 = x*x; sign = 1
    while t/n > D(10)**(-95): s += sign*t/n; t /= x2; n += 2; sign = -sign
    return s
PI = 16*arctan_inv(5) - 4*arctan_inv(239); k = D(1)/2
def coeffs(y, half, N=6):
    """tau0 = (-1/2 if half else 0) + i y; common phase dropped."""
    terms = []
    for m in range(-40, 41):
        s2 = (6*m - 1)**2; Nn = (s2 - 1)//24; a = D(s2)/24
        sg = 1 if m % 2 == 0 else -1
        if half and Nn % 2: sg = -sg
        terms.append((sg, a, (-2*PI*y*a).exp()))
    S = [sum(sg*a**j*e for sg, a, e in terms) for j in range(N)]
    out = []
    for n in range(N):
        tot = D(0)
        for j in range(n + 1):
            g = D(1)
            for i in range(j, n): g *= (k + i)
            tot += comb(n, j)*g*(-1/(4*PI*y))**(n - j)*S[j]
        out.append(tot)
    return out
def V(n, x):
    a, b = [0], [1]
    for kk in range(n):
        db = [i*b[i] for i in range(1, len(b))]; d = [0]*(len(b) + 3)
        for i, c in enumerate(db): d[i + 3] += 8*c; d[i] -= c
        for i, c in enumerate(b): d[i + 2] -= (16*kk + 3)*c
        for i, c in enumerate(a): d[i + 1] -= 4*kk*(2*kk - 1)*c
        a, b = b, d
    return sum(Fr(c)*x**i for i, c in enumerate(b))
def close(a, b): return abs(a - D(b.numerator)/D(b.denominator)) < D(10)**(-20)*abs(D(b.numerator)/D(b.denominator))
res = {}
for name, y, half, x0, idx in (('i', D(1), False, Fr(1, 2), (1, 2, 3)), ('2i', D(2), False, Fr(11, 4), (1, 2, 3)), ('rho', D(3).sqrt()/2, True, Fr(0), (3, 6, 9))):
    c = coeffs(y, half, N=idx[2] + 1)
    v = {n: V(n, x0) for n in (0,) + idx}
    a1, a2, a3 = idx
    r = (c[a2]*c[0]/c[a1]**2, c[a3]*c[0]**2/c[a1]**3); t = (v[a2]*v[0]/v[a1]**2, v[a3]*v[0]**2/v[a1]**3)
    ok = close(r[0], t[0]) and close(r[1], t[1]); res[name] = ok
    print(f'tau0 = {name}, x0 = {x0}: eta ratios {r[0]:.22f}, {r[1]:.22f}; V ratios {t[0]} = {float(t[0]):.15f}, {t[1]} = {float(t[1]):.15f}; match {ok}')
print('SCORES  P1', res['i'], ' P2', res['2i'], ' P3', res['rho'])
