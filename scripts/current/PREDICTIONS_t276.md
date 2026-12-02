# PREDICTIONS t276: the closed rule to 100000
Written and pushed before the code runs. Rule (t272, §449): for p = 1 mod 9, p does not divide V_{(p-1)/3}(0) implies L(1) != 0, so rank 0 (Coates-Wiles): a proved non-cube-sum. p dividing it means L(1) = 0 (Rodriguez Villegas-Zagier), a cube sum under BSD, proved when points are found.
Run: V_{(p-1)/3}(0) mod p for every prime p = 1 mod 9 below 100000 (truncated recurrence: V_N(0) needs only degrees <= N - n of V_n).
- P1: every one of t266's 232 certified cube-sum primes p = 1 mod 9 below 100000 has p | V (a necessary consequence: rank 2 forces L(1) = 0).
- P2: below 20000 the rule gives exactly t272's 129.
- P3: the share of p | V among primes p = 1 mod 9 in 50000-100000 is below 0.29.
