# PREDICTIONS t270: L(1) for the four open primes
Written and pushed before any code runs. t268 (2-descent) and t269 (3-coverings, box 1500) found no points for p = 10531, 15319, 15859, 19891. Rank is 0 or 2. L(1) = 0 means rank 2 (Gross-Zagier-Kolyvagin does not reach rank 2, so here it is the analytic side, with Coates-Wiles: L(1) != 0 gives rank 0 proved).
Method: t262's smoothed L-series extended to about 40 p terms, with a_q from the cubic residue of p modulo the primary prime above q (no Jacobi-sum tables).
- P1 (validation): a_q matches point counts for q < 500 at p = 19, 73, and L(1) = 0 exactly matches t268's rank 2 for ten control primes in 10000-20000 (five of each).
- P2: L(1) != 0 for all four open primes (rank 0 proved; Sha then holds both a 2-part and the 3-plane).
