"""t198: mirror-leg weights from 2024 inputs. See PREDICTIONS_t198.md."""
import numpy as np
rng = np.random.default_rng(198); N = 100_000
HZin = dict(u=2.16e-3, d=4.67e-3, s=0.093, c=1.27, b=4.18)
HZMZ = dict(d=2.67e-3, s=53.16e-3, b=2.839)
HZMt = dict(u=1.18e-3, c=0.594, t=161.98); HZ1e5 = dict(u=0.86e-3, c=0.435, t=123.77)
tv = (np.log(246.22)-np.log(173.1))/(np.log(1e5)-np.log(173.1))
at_v = {k: np.exp((1-tv)*np.log(HZMt[k]) + tv*np.log(HZ1e5[k])) for k in HZMt}
def chord_d(ms):
    s = np.sqrt(ms); A = s.mean(0); x = s/A - 1
    z = (2/3)*sum(x[k]*np.exp(-2j*np.pi*k/3) for k in range(3))
    d = np.angle(z) % (2*np.pi/3); return np.minimum(d, 2*np.pi/3 - d)
def r_of(d): t = np.tan(d); return t/(np.sqrt(3)/2 + t/2)
rl = r_of(2/9)
def g(c, s, n): x = rng.normal(c, s, 2*n); return x[x > 0][:n]
md = g(4.70e-3, 0.04e-3, N)*HZMZ["d"]/HZin["d"]; ms = g(93.5e-3, 0.5e-3, N)*HZMZ["s"]/HZin["s"]
mb = g(4.183, 0.004, N)*HZMZ["b"]/HZin["b"]*rng.normal(1, 0.005, N)
dd = chord_d(np.array([md, ms, mb])); rd = r_of(dd)
mu = g(2.16e-3, 0.04e-3, N)*at_v["u"]/HZin["u"]; mc = g(1.2730, 0.0028, N)*at_v["c"]/HZin["c"]*rng.normal(1, 0.01, N)
mt = g(at_v["t"], 0.755, N)
du = chord_d(np.array([mu, mc, mt])); ru = r_of(du)
z1 = (rd.mean() - rl/2)/rd.std(); z2 = (ru.mean() - rl/4)/ru.std()
print(f"r_l = {rl:.5f}")
print(f"down: delta {dd.mean():.5f} +- {dd.std():.5f}; r_d {rd.mean():.5f} +- {rd.std():.5f} vs r_l/2 {rl/2:.5f}: z = {z1:+.2f}")
print(f"up:   delta {du.mean():.5f} +- {du.std():.5f}; r_u {ru.mean():.5f} +- {ru.std():.5f} vs r_l/4 {rl/4:.5f}: z = {z2:+.2f}")
print()
print("P1:", "PASS" if abs(z1) <= 2 else "FAIL")
print("P2:", "PASS" if abs(z2) <= 2 else "FAIL")
