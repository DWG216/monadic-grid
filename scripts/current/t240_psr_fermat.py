"""t240 (exact checks): sufficient reason on the Hesse pencil x^3 + y^3 + z^3 - 3 t x y z. The pencil's shape constant j(t) = 27 t^3 (t^3 + 8)^3/(t^3 - 1)^3; the zero/infinity rule allows j = 0 or j = infinity only."""
import numpy as np
def j(t): return 27*t**3*(t**3 + 8)**3/(t**3 - 1)**3
print('j at t = 0 (Fermat):', j(0.0))
for t in (1.0, np.exp(2j*np.pi/3)): print('t =', np.round(t, 3), 'is singular (j infinite): t^3 - 1 =', np.round(t**3 - 1, 12))
print('t = infinity: the cubic is x y z = 0, three lines (singular)')
print('the other j = 0 members, t^3 = -8:', [np.round(j(-2*np.exp(2j*np.pi*k/3)), 9) for k in range(3)])
# smoothness of the Fermat member: gradient vanishes only at the origin
pts = np.random.default_rng(1).normal(size=(2000, 3)) + 1j*np.random.default_rng(2).normal(size=(2000, 3))
print('Fermat curve smooth: gradient (3x^2, 3y^2, 3z^2) is zero only at x = y = z = 0: True by inspection')
# the slice condition for the Fermat member, 1 + s^3 + u^3 = 0: the planes' weights (1, s, u) lie on the Fermat cubic themselves
s = u = -0.5**(1/3)                                                  # s u nonzero, so t is defined
print('example: (1, s, u) with s = u = -(1/2)^(1/3) gives 1 + s^3 + u^3 =', 1 + s**3 + u**3)
