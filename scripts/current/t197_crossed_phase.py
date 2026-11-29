"""t197: neutrino chord with delta = 2/9 + pi/12. See PREDICTIONS_t197.md."""
import numpy as np
from scipy.optimize import brentq
rng = np.random.default_rng(197)
c, d = np.sqrt(2), 2/9 + np.pi/12
s = np.array([1 + c*np.cos(d + 2*np.pi*k/3) for k in range(3)])
m = np.sort(s**2)                       # masses up to scale (square of signed roots)
r_pred = (m[1]**2 - m[0]**2)/(m[2]**2 - m[0]**2)
print("signed roots", np.round(s, 5), "(one negative: crossed voice)" if (s < 0).any() else "")
d21, e21, d31, e31 = 7.50e-5, 0.12e-5, 2.513e-3, 0.020e-3
r_meas = d21/d31; e_r = r_meas*np.hypot(e21/d21, e31/d31)
z1 = (r_pred - r_meas)/e_r
print(f"P1: predicted r = {r_pred:.5f}; measured {r_meas:.5f} +- {e_r:.5f}; z = {z1:+.2f}")
scale = np.sqrt(d31/(m[2]**2 - m[0]**2)); mm = m*scale
print(f"P2: masses {np.round(mm*1e3, 4)} meV, sum {mm.sum()*1e3:.3f} meV (t40: 59.164)")
def Qs(l, a, b):
    ms = [l, np.sqrt(l*l + a), np.sqrt(l*l + b)]; x = np.array([-np.sqrt(ms[0]), np.sqrt(ms[1]), np.sqrt(ms[2])])
    return (x**2).sum()/x.sum()**2 - 2/3, x
def delta(x):
    A = x.mean(); y = x/A - 1; z = (2/3)*sum(y[k]*np.exp(-2j*np.pi*k/3) for k in range(3)); return np.angle(z) % (2*np.pi/3)
ds = []
for _ in range(4000):
    a, b = rng.normal(d21, e21), rng.normal(d31, e31)
    l = brentq(lambda t: Qs(t, a, b)[0], 1e-6, 2e-3); ds.append(delta(Qs(l, a, b)[1]))
ds = np.array(ds); z3 = (ds.mean() - d)/ds.std()
print(f"P3: delta_nu from data = {ds.mean():.5f} +- {ds.std():.5f}; 2/9 + pi/12 = {d:.5f}; pull {z3:+.2f}")
print()
print("P1:", "PASS" if abs(z1) <= 2 else "FAIL")
print("P2:", "PASS" if abs(mm.sum()*1e3 - 59.164) <= 0.5 else "FAIL")
