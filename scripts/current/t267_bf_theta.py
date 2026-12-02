"""t267: Z3 BF (two-form) partition functions with the theta weight w^(2 p q(B)) on T^4 and CP^2."""
import cmath, itertools
w = cmath.exp(2j*cmath.pi/3)
def Z_T4(p):
    tot = 0
    for b in itertools.product(range(3), repeat=6):
        b12, b34, b13, b24, b14, b23 = b
        q = 2*(b12*b34 - b13*b24 + b14*b23)
        tot += w**((2*p*q) % 3)
    return tot
def Z_CP2(p): return sum(w**((2*p*x*x) % 3) for x in range(3))
for p in range(3):
    print(f'p = {p}: Z(T^4) = {Z_T4(p).real:.3f}{Z_T4(p).imag:+.3f}i   Z(CP^2) = {Z_CP2(p).real:.3f}{Z_CP2(p).imag:+.3f}i')
P1 = abs(Z_T4(0) - 729) < 1e-9 and all(abs(Z_T4(p) - 27) < 1e-9 for p in (1, 2))
P2 = abs(Z_CP2(1) - Z_CP2(2).conjugate()) < 1e-9 and abs(Z_CP2(1).real) < 1e-9 and abs(abs(Z_CP2(1)) - 3**0.5) < 1e-9
fixA = [p for p in range(3) if (-p) % 3 == p]; fixB = [p for p in range(3) if (-p + 1) % 3 == p]
P3 = fixA == [0] and fixB == [2] and not set(fixA) & set(fixB)
print('time reversal fixed p:', fixA, ' time reversal with a counting step fixed p:', fixB)
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
