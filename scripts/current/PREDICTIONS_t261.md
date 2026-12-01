# PREDICTIONS t261: is the persistent ln r1 offset a method effect?
Written and pushed before any L = 8 code runs. Prior knowledge: t259 (L = 8: ln r1 = -0.41 +- 0.18, cold start, 12 points) and t260 (L = 10: -0.37 +- 0.26, cold start, 8 points). Smoke test at L = 4 with 20 sweeps only, to check the code runs (numbers meaningless). Note from that test: the integrand is large and changes sign across lambda, so ln r1 is a small difference of large terms, and a small bias at any point matters.

Run: t261_start_check.py, L = 8, beta 5.7, r1 only, 8 Gauss points, each from a cold start (as t258 to t260) and a hot start (random links): 16 chains, 10000 sweeps after 300, same machine. About 40 minutes, about $0.50.

Signs of a method effect (any one counts): (a) cold and hot ln r1 differ by more than 2 sigma of their difference; (b) at some lambda point the cold and hot integrands differ by more than 3 sigma; (c) at some point the first and second halves of a chain differ by more than 3 sigma.

- P1: at least one sign of a method effect appears (my working suspicion from t260).
- P2: the hot-start ln r1 is within 2 sigma of 0.
- P3: the cold-start ln r1 here is within 2 sigma of the t259 value -0.41 (reproducibility with new seeds and 8 points).
