"""t202: the Sun's rests as phrases (PREDICTIONS_t202.md).
Data: Usoskin, Solanki and Kovaltsov 2007 (arXiv:0706.0385), grand minima centres (-BC/AD)."""
import math
import numpy as np

C = np.array([1680, 1470, 1305, 1040, 685, -360, -765, -1390, -2860, -3335, -3500,
              -3625, -3940, -4225, -4325, -5260, -5460, -5620, -5710, -5985, -6215,
              -6400, -7035, -7305, -7515, -8215, -9165], float)
n = len(C)


def rayleigh(t, P):
    ph = 2 * math.pi * t / P
    R = math.hypot(np.cos(ph).sum(), np.sin(ph).sum()) / len(t)
    Z = len(t) * R * R
    p = math.exp(-Z) * (1 + (2 * Z - Z * Z) / (4 * len(t))
                        - (24 * Z - 132 * Z**2 + 76 * Z**3 - 9 * Z**4) / (288 * len(t)**2))
    return R, Z, max(p, 0.0)


for name, P in (("P1", 208.0), ("P2", 2400.0)):
    R, Z, p = rayleigh(C, P)
    print(f"{name}: period {P:.0f} yr, R = {R:.3f}, Z = {Z:.2f}, p = {p:.4f} ->",
          "PASS" if p < 0.05 else "FAIL")

periods = np.arange(150, 301, 1.0)
scan = [(P, *rayleigh(C, P)) for P in periods]
best = min(scan, key=lambda s: s[3])
rng = np.random.default_rng(202)
lo, hi = C.min(), C.max()
M = 5000
mins = []
for _ in range(M):
    u = rng.uniform(lo, hi, n)
    mins.append(min(rayleigh(u, P)[2] for P in periods[::2]))
glob = float(np.mean(np.array(mins) <= best[3]))
print(f"P3 (report): best period {best[0]:.0f} yr, R = {best[1]:.3f}, p_local = {best[3]:.4f}, "
      f"p_global (scan 150-300, uniform dates, {M} runs) = {glob:.3f}")
gaps = -np.diff(C)
print("gaps (yr):", " ".join(f"{g:.0f}" for g in gaps))
print(f"gaps under 400 yr: {int((gaps < 400).sum())}; their ratio to 208: "
      + " ".join(f"{g/208:.2f}" for g in gaps if g < 400))
