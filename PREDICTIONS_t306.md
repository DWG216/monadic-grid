# PREDICTIONS t306: the last seven primes of the cube-sum rule below 100000
Written and pushed before the code runs. The closed rule (t272-t277): for p = 1 mod 9, x^3 + y^3 = p has rank 2 exactly when p divides V_((p-1)/3)(0). Below 100000 every rule-predicted prime but seven has proved rank 2 (t277); the seven (32833, 35353, 42283, 66457, 72253, 75169, 86131) had no points from ellrank at default effort. t291 showed ellrank's point search is randomized (it missed primes t277 had proved).
Run: rented machine (cost about $0.25, confirmed by the user), PARI via cypari2: for each prime, ellrank(E, effort) with effort 1 to 5 and seeds 1 to 5 until the lower bound reaches 2; saturate and report heights.
- P1: at least 5 of the 7 reach proved rank 2.
- P2: all 7 reach proved rank 2 (the rule then holds with points for every prime p = 1 mod 9 below 100000).
- P3: no prime shows a lower bound above 2 (no contradiction to the rule's rank 2).
Standing: computed.
