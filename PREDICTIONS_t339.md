# PREDICTIONS t339 (registered before running)

Result so far: t338 confirmed PREDICTIONS_t338 (P1 137/137, P2 5/5 deep primes give 0, P3 137/137; 2000 < p < 9000). So, at 184 primes, s1 = Sigma(p) mod 3 with
  Sigma(p) = 2 al1 + al2 + p3_0 + 2 p3_1 (mod 3)  (residue symbols at p; definitions in PREDICTIONS_t338).
Theorem B in rank 0 reads: 3 | s1 iff c(p) = 0. Combined with t338 it becomes an identity with no L-values:
  Sigma(p) = 0  iff  Theorem A's test holds (c(p) = 0).
The zero set of Sigma does not depend on which primary prime of K is used for w (w to w^2 negates Sigma).

Prediction: Sigma(p) = 0 exactly at the primes where t325's test gives c(p) = 0, at all 1592 primes p = 1 mod 9 below 100000 (598 with c(p) = 0).
Prior knowledge: implied by t338 and the L-values for p < 9000 (184 primes); new for 9000 < p < 100000 (1408 primes).
Script: scripts/current/t339_sigma_vs_c.py (t337 features with pi from p directly).
