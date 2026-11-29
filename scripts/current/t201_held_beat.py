"""t201: a held beat in the Sun's cycle (PREDICTIONS_t201.md).
Data: SILSO cycle minima, 13-month smoothed sunspot number, cycles 1-25."""
import math
import numpy as np

MINIMA = [(1755, 2), (1766, 6), (1775, 6), (1784, 9), (1798, 4), (1810, 7),
          (1823, 5), (1833, 11), (1843, 7), (1855, 12), (1867, 3), (1878, 12),
          (1890, 3), (1902, 1), (1913, 7), (1923, 8), (1933, 9), (1944, 2),
          (1954, 4), (1964, 10), (1976, 3), (1986, 9), (1996, 8), (2008, 12),
          (2019, 12)]
t = np.array([y + (m - 0.5) / 12 for y, m in MINIMA])
L = np.diff(t)
n = len(t)


def rho1(x):
    x = x - x.mean()
    return float(np.sum(x[1:] * x[:-1]) / np.sum(x * x))


def dicke(times):
    k = np.arange(len(times))
    a, b = np.polyfit(k, times, 1)
    r = times - (a * k + b)
    return float(np.sum(r * r) / np.sum(np.diff(r) ** 2))


def e_clock(N):
    return (N * N - 1) / (2 * (N * N + 2 * N + 3))


def e_walk(N):
    return (N + 1) * (N * N - 1) / (3 * (5 * N * N + 6 * N - 3))


r1 = rho1(L)
di = dicke(t)
ec, ew = e_clock(n), e_walk(n)
print(f"minima: {n}, lengths: {len(L)}, mean P = {L.mean():.3f} yr, sd = {L.std(ddof=1):.3f} yr")
print(f"rho1 = {r1:+.3f}   (1 sigma = {1/math.sqrt(len(L)):.3f})")
print(f"held share of jitter variance (from rho1, model 3): "
      f"{max(0.0, -2*r1/(1+2*r1)) if r1 > -0.5 else 1.0:.2f}" if r1 < 0 else "held share: 0")
print(f"Dicke ratio = {di:.3f}; expectation clock {ec:.3f}, walk {ew:.3f}")
dc, dw = abs(math.log(di / ec)), abs(math.log(di / ew))
print(f"log distance: to clock {dc:.3f}, to walk {dw:.3f}")

rng = np.random.default_rng(201)
P, s = L.mean(), L.std(ddof=1)
M = 20000
mc = {"clock": [], "walk": []}
for _ in range(M):
    tau = rng.normal(0, s / math.sqrt(2), n)
    tc = t[0] + P * np.arange(n) + tau
    tw = t[0] + np.concatenate([[0], np.cumsum(P + rng.normal(0, s, n - 1))])
    for key, tt in (("clock", tc), ("walk", tw)):
        mc[key].append((rho1(np.diff(tt)), dicke(tt)))
for key in mc:
    a = np.array(mc[key])
    print(f"MC {key}: rho1 mean {a[:,0].mean():+.3f}, P(rho1 <= obs) = {np.mean(a[:,0] <= r1):.3f}; "
          f"Dicke mean {a[:,1].mean():.3f}, P(Di <= obs) = {np.mean(a[:,1] <= di):.3f}")

print("P1", "PASS" if r1 < -0.20 else "FAIL", f"(rho1 = {r1:+.3f}, needs < -0.20)")
print("P2", "PASS" if r1 <= -0.25 else "FAIL", f"(rho1 = {r1:+.3f}, needs <= -0.25)")
print("P3", "PASS" if dc < dw else "FAIL", f"(Dicke {di:.3f}: closer to {'clock' if dc < dw else 'walk'})")
print("P4 pending: no other star has ten recorded cycles")
