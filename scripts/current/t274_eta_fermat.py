"""t274: Maass-Shimura Taylor coefficients delta^n eta(rho), rho = e^(2 pi i/3), against V_n(0) (Rodriguez Villegas-Zagier)."""
from decimal import Decimal as D, getcontext
from math import comb, factorial
getcontext().prec = 90
def pi():
    def arctan_inv(x):
        x = D(x); s = D(0); t = 1/x; n = 1; x2 = x*x; sign = 1
        while True:
            term = t/n
            if term < D(10)**(-95): break
            s += sign*term; t /= x2; n += 2; sign = -sign
        return s
    return 16*arctan_inv(5) - 4*arctan_inv(239)
PI = pi(); S3 = D(3).sqrt(); y = S3/2; k = D(1)/2
# eta = sum_m (-1)^m q^{a_m}, a_m = (6m - 1)^2/24 = 1/24 + N_m; at rho, q^{a} = e^{-pi i a} e^{-pi sqrt3 a}; common phase e^{-pi i/24} dropped
terms = []
for m in range(-40, 41):
    s2 = (6*m - 1)**2; N = (s2 - 1)//24; a = D(s2)/24
    terms.append((1 if (m + N) % 2 == 0 else -1, a, (-PI*S3*a).exp()))
def S(j): return sum(sg*a**j*e for sg, a, e in terms)
Sj = [S(j) for j in range(10)]
def c(n):
    tot = D(0)
    for j in range(n + 1):
        g = D(1)
        for i in range(j, n): g *= (k + i)
        tot += comb(n, j)*g*(-1/(4*PI*y))**(n - j)*Sj[j]
    return tot
C = [c(n) for n in range(10)]
for n in range(10): print(f'c_{n} = {C[n]:.25E}')
P1 = all(abs(C[n]) < D(10)**(-30)*abs(C[0]) for n in (1, 2, 4, 5, 7, 8))
W = {0: 1, 3: -2, 6: -152, 9: -6848}
def ratios(c):
    return c[6]*c[0]/c[3]**2, c[9]*c[0]**2/c[3]**3
Cf = [C[n]/factorial(n) for n in range(10)]
r_raw = ratios(C); r_fac = ratios(Cf)
target = (D(W[6]*W[0])/W[3]**2, D(W[9]*W[0]**2)/W[3]**3)
print('target R2, R3:', target)
print('raw     R2, R3:', [f'{x:.25f}' for x in r_raw])
print('over n! R2, R3:', [f'{x:.25f}' for x in r_fac])
ok = lambda r: all(abs(r[i] - target[i]) < D(10)**(-20)*abs(target[i]) for i in (0, 1))
print('SCORES  P1', P1, ' P2', ok(r_raw) or ok(r_fac), '(raw', ok(r_raw), ', n!', ok(r_fac), ')')
