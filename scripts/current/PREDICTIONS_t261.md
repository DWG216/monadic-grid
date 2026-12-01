# PREDICTIONS t261: is the persistent ln r1 offset a method effect?
Written and pushed before any L = 8 code runs. Prior knowledge: t259 (L = 8: ln r1 = -0.41 +- 0.18, cold start, 12 points) and t260 (L = 10: -0.37 +- 0.26, cold start, 8 points). Smoke test at L = 4 with 20 sweeps only, to check the code runs (numbers meaningless). Note from that test: the integrand is large and changes sign across lambda, so ln r1 is a small difference of large terms, and a small bias at any point matters.

Run: t261_start_check.py, L = 8, beta 5.7, r1 only, 8 Gauss points, each from a cold start (as t258 to t260) and a hot start (random links): 16 chains, 10000 sweeps after 300, same machine. About 40 minutes, about $0.50.

Signs of a method effect (any one counts): (a) cold and hot ln r1 differ by more than 2 sigma of their difference; (b) at some lambda point the cold and hot integrands differ by more than 3 sigma; (c) at some point the first and second halves of a chain differ by more than 3 sigma.

- P1: at least one sign of a method effect appears (my working suspicion from t260).
- P2: the hot-start ln r1 is within 2 sigma of 0.
- P3: the cold-start ln r1 here is within 2 sigma of the t259 value -0.41 (reproducibility with new seeds and 8 points).

## Scoring (2026-12-01), t261_aws_results.log (31 minutes, about $0.45)
Criteria: (a) cold ln r1 = -0.16 +- 0.29, hot ln r1 = +0.23 +- 0.17, difference 1.2 sigma: no. (b) largest cold-hot gap at one point is 2.7 sigma (lambda 0.10): no. (c) one chain crosses 3 sigma: cold start at lambda 0.24, first half against second half 3.2 sigma: yes, once, out of 16 chains.
- P1 PASS on the wording, weakly: one sign appears, once, just over the line.
- P2 PASS: hot ln r1 is 1.3 sigma from 0.
- P3 PASS: cold ln r1 is 0.7 sigma from the t259 value.

Post hoc (not pre-registered):
- The hot chains show no drift anywhere (all under 1.6 sigma). The cold chains drift at 0.24 (3.2 sigma) and in the same direction at 0.59, 0.76, 0.90 (1.7 to 1.9 sigma). A cold start with 300 thermalisation sweeps may be still settling in the twisted ensembles.
- The three L = 8 estimates of ln r1 (t259 cold -0.41 +- 0.18, t261 cold -0.16 +- 0.29, t261 hot +0.23 +- 0.17) scatter more than their errors allow: weighted mean -0.09 +- 0.11, chi-squared 6.8 for 2 degrees of freedom (p about 0.03). So the quoted errors (10 blocks) are too small, by roughly a factor 1.8, and the -0.4 offset of t259 and t260 is best read as scatter, not as a magnetic cost. With the mean, R(electric) at L = 8 is about 0.03.
