"""t200: conformal stage (alpha = 1 attractor) with self-consistent e-folds. See PREDICTIONS_t200.md."""
import math
from scipy.optimize import brentq
As, k, H0, Mpl = 2.1e-9, 0.05, 67.4, 2.435e18
a0H0 = H0/2.998e5
def V(N): return 1.5*math.pi**2*As*(12/N**2)                       # in reduced Planck units
def Nstar(N): return 67 - math.log(k/a0H0) + 0.25*math.log(V(N))     # instant reheating, rho_end ~ V
N = brentq(lambda n: Nstar(n) - n, 30, 90)
ns, r = 1 - 2/N, 12/N**2
print(f"N_* = {N:.2f}; V^1/4 = {V(N)**0.25*Mpl:.2e} GeV; n_s = {ns:.4f}; r = {r:.4f}")
data = {"P1 Planck+BK": (0.9649, 0.0042), "P2 SPT+Planck+ACT": (0.9679, 0.0033), "P3 Planck+ACT+DESI": (0.9743, 0.0034)}
res = {}
for kname, (m, s) in data.items():
    z = (ns - m)/s; res[kname] = z; print(f"{kname}: {m} +- {s}: z = {z:+.2f}")
print()
print("P1:", "PASS" if abs(res["P1 Planck+BK"]) <= 2 else "FAIL")
print("P2:", "PASS" if abs(res["P2 SPT+Planck+ACT"]) <= 2 else "FAIL")
print("P3 (report):", "within 2 sigma" if abs(res["P3 Planck+ACT+DESI"]) <= 2 else "outside 2 sigma")
print("P4:", "PASS" if r < 0.036 else "FAIL")
