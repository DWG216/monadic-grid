# PREDICTIONS t266: certifying cube-sum primes from one form (the unit's line)
Written and pushed before the code runs. Context: record §440. For every p, the covering of the unit's line w is F(s, t) + 24 p z^3 = 0 with F(s, t) = s^3 - 3 s^2 t + t^3, the norm form of Q(zeta_9)^+ (roots of F(1, t) are 2cos(2 pi k/9)). An integer solution gives a rational point on x^3 + y^3 = p, so p is a cube sum (certified, no L-values needed).
Prior knowledge: t252 (the unit's class is in the Selmer group exactly for p = 1, 8 mod 9 among primes; for p = 8 it carries the rank), t265 (for p = 1 mod 9 below 3000, points on the unit's line exactly for the 28 rank-2 primes, all found with |s|, |t| <= 400). Burungale-Tian: every p = 8 mod 9 is a cube sum.
Method: t266_sieve.py runs over all (s, t) with |s|, |t| <= 3000 (about 36 million pairs), keeps F(s, t) divisible by 24, and for z = 1 to 20 records every prime p = |F(s, t)|/(24 z^3) below 100000. Every recorded p is a proved cube sum (lower bound on the true set: points outside the box are missed).
- P1: below 3000, the certified primes p = 1 mod 9 are exactly the 28 of t265 (no other prime, and none of them missing).
- P2: every certified prime is 1 or 8 mod 9 (never 2, 4, 5, 7), as the descent says the unit's line carries points only there.
- P3: at least 95% of the primes p = 8 mod 9 below 10000 are certified (all are cube sums by Burungale-Tian; misses would be box limits).
- P4: at least 250 primes p = 1 mod 9 below 100000 are certified.
- P5: the certified share of primes p = 1 mod 9 falls from the bin 10000-30000 to the bin 70000-100000 (the share with rank 2 should fall as Sha grows; box limits push the same way, so a fall alone does not separate the two, which is stated here in advance).

## Scoring (2026-12-01), t266_run1.log (1 second)
- P1 PASS: below 3000 the certified primes p = 1 mod 9 are exactly the 28 of t265.
- P2 PASS: all 469 certified primes are 1 or 8 mod 9 (232 and 237).
- P3 FAIL: only 72 of the 201 primes p = 8 mod 9 below 10000 are certified (all are cube sums by Burungale-Tian): box limit, not the descent.
- P4 FAIL: 232 primes p = 1 mod 9 below 100000 certified (predicted at least 250).
- P5 PASS: certified share of p = 1 mod 9 falls from 0.166 (10000-30000) to 0.099 (70000-100000); as registered, the fall alone does not separate falling rank-2 density from box limits.
Post hoc: the two classes behave differently on the same line. Rank-two points sit low: all 28 rank-2 primes below 3000 have points within |s|, |t| <= 400, while most rank-one primes p = 8 mod 9 need points beyond |s|, |t| = 3000, already near p = 269. A rank-one generator is a single long vector; a rank-two lattice of the same determinant has a short one. Every certified prime is a proved cube sum: 232 primes p = 1 mod 9 (all of rank 2, by the parity and Sha arguments of §439) and 237 primes p = 8 mod 9 below 100000.
