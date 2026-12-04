# PREDICTIONS t310: the last six primes, through the 3-isogenous curve
Written and pushed before the code runs. From t307: two explicit points for 476 of 482 rule primes; one point only for 32203, 49339, 56773, 68743, 75169, 86131. The curve y^2 = x^3 - 432 p^2 (isomorphic to x^3 + y^3 = p) is 3-isogenous to E': y^2 = x^3 + 16 p^2 (t249); isogenous curves have the same rank, and heights on E' of the images of generators are smaller by a factor near 3 for one of the two generators, so missing points may be easier to find there.
Run: rented machine (minutes, about $0.10, confirmed by the user), PARI via cypari2: for each of the six, pool points from ellrank on E' (efforts 0-6, seeds 1-10) and on E (efforts 6-8, seeds 1-5), test independence by the height determinant on each curve separately.
- P1: at least 4 of the 6 get two independent points on E or on E'.
- P2: all 6 do (rank 2 then proved with points for all 482 rule primes below 100000).
- P3: no curve shows three independent points.
Standing: computed.
