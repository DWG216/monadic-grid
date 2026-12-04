# PREDICTIONS t307: audit, two explicit independent points for every rule-predicted cube sum below 100000
Written and pushed before the code runs. From t306: PARI's ellrank lower bound 2 sometimes rests on one point plus a parity deduction (conditional on finite Sha). The closed rule predicts rank 2 for the 482 primes p = 1 mod 9 below 100000 with p | V_((p-1)/3)(0) (t276). This run asks for explicit certificates: two independent rational points on y^2 = x^3 - 432 p^2 for each.
Run: rented machine (about 5-15 minutes, about $0.15, confirmed by the user), PARI via cypari2: for each prime, ellrank at effort 0 to 5 with seeds 1 to 8, pooling every point returned, stopping when two pooled points have a nonzero height-matrix determinant; at most 60 s per prime.
- P1: two independent points are found for at least 95% of the 482 primes.
- P2: at least one point is found for all 482 (rank at least 1 proved by a point everywhere).
- P3: for no prime does the pooled set contain three independent points (consistent with rank exactly 2).
Standing: computed.
