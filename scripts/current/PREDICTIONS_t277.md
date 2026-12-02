# PREDICTIONS t277: points for the 215 primes the rule says are cube sums
Written and pushed before the run. t276 left 215 primes p = 1 mod 9 between 20000 and 100000 with L(1) = 0 (p | V_{(p-1)/3}(0)) and no points yet. Run on the rented machine: PARI ellrank (2-descent with point search) on y^2 = x^3 - 432 p^2 for each.
- P1: ellrank finds rank exactly 2 (lower bound 2) for at least 80% of the 215.
- P2: no prime gets upper bound 0 (that would mean L(1) = 0 with 2-Selmer rank 0, against BSD).
- P3: no prime gets rank exactly 1 or a lower bound of 1 without reaching 2 (the plane allows only 0 or 2).
