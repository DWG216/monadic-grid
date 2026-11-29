"""t196: lightest mass from the count and the two heavy voices. See PREDICTIONS_t196.md."""
import numpy as np
from scipy.optimize import brentq
rng = np.random.default_rng(196); N = 20000
HZin = dict(u=2.16e-3, d=4.67e-3, s=0.093, c=1.27, b=4.18)
HZMZ = dict(d=2.67e-3, s=53.16e-3, b=2.839)
HZMt = dict(u=1.18e-3, c=0.594, t=161.98); HZ1e5 = dict(u=0.86e-3, c=0.435, t=123.77)
tv = (np.log(246.22)-np.log(173.1))/(np.log(1e5)-np.log(173.1))
at_v = {k: np.exp((1-tv)*np.log(HZMt[k]) + tv*np.log(HZ1e5[k])) for k in HZMt}
def light_from(Qt, m2, m3):
    f = lambda m1: (m1+m2+m3)/(np.sqrt(m1)+np.sqrt(m2)+np.sqrt(m3))**2 - Qt
    lo, hi = 1e-9, m2
    if f(lo)*f(hi) > 0: return np.nan
    return brentq(f, lo, hi)
# P1 down
ms = rng.normal(93.5e-3, 0.5e-3, N)*HZMZ["s"]/HZin["s"]
mb = rng.normal(4.183, 0.004, N)*HZMZ["b"]/HZin["b"]*rng.normal(1, 0.005, N)
md = np.array([light_from(0.75, a, b) for a, b in zip(ms, mb)])/(HZMZ["d"]/HZin["d"])
md = md[np.isfinite(md)]
z1 = (md.mean()-4.70e-3)/np.hypot(md.std(), 0.04e-3)
print(f"P1: m_d(2 GeV) predicted {md.mean()*1e3:.3f} +- {md.std()*1e3:.3f} MeV vs 4.70(4): z = {z1:+.1f}")
# P2 up
mc = rng.normal(1.2730, 0.0028, N)*at_v["c"]/HZin["c"]*rng.normal(1, 0.01, N)
mt = rng.normal(at_v["t"], 0.755, N)
mu = np.array([light_from(8/9, a, b) for a, b in zip(mc, mt)])
ok = np.isfinite(mu); mu = mu[ok]/(at_v["u"]/HZin["u"])
print(f"P2: solutions in {ok.mean()*100:.1f}% of draws")
if len(mu):
    z2 = (np.median(mu)-2.16e-3)/np.hypot(mu.std(), 0.04e-3)
    print(f"P2: m_u(2 GeV) predicted median {np.median(mu)*1e3:.3f} MeV (16-84%: {np.percentile(mu,16)*1e3:.3f}-{np.percentile(mu,84)*1e3:.3f}) vs 2.16(4): z = {z2:+.1f}")
else:
    z2 = np.inf
print()
print("P1:", "PASS" if abs(z1) <= 3 else "FAIL")
print("P2:", "PASS" if abs(z2) <= 3 and ok.mean() > 0.5 else "FAIL")
