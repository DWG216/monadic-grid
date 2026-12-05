# PREDICTIONS t338 (registered before running)

Prior knowledge: t337 (exploratory, post hoc) computed signed amplitudes (s1, s2) of the cube-class voices at all 47 primes p = 1 mod 9 below 2000 and found, by F3-linear fitting over 13 residue-symbol features (rank 7), the formula

  s1 = 2 al1 + al2 + p3_0 + 2 p3_1 (mod 3),

where, with w the image of w mod the primary prime pi = 1 - G0 of K, e(x) the exponent of x^((p-1)/3) in {1, w, w^2}, S0 the root of s^3 - 3s + 1 mod p where pi_L = find_pi(p) vanishes, S1 = S0^2 - 2, S2 = S1^2 - 2, alpha = U2^coset P3 pi_L (t325 normalization, soluble at 3): al_k = e(alpha(S_k)), p3_k = e((s+1)(S_k)).
It holds at 47 of 47 primes (L = 0, plain). No deep prime is below 2000.

Prediction P1: the formula holds at every p = 1 mod 9 with 2000 < p < 9000 (s1 from t337's method, error below 1e-6).
Prediction P2: at the five deep primes 4987, 5527, 6121, 7507, 8317 the formula gives 0 (s1 = -3, -3, 3, -3, -3).
Prediction P3: s2 = formula + 2 e(3) (mod 3) at the same primes (equivalent to §531's law given P1).
Failure of P1 at any prime falsifies the formula. Script: scripts/current/t338_check.py (t337 amplitudes + t337 features).
