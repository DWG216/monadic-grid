# PREDICTIONS t268: PARI on the rented machine; 2-descent ranks for x^3 + y^3 = p, p = 1 mod 9, p < 20000
Written and pushed before the run. Tool check already made (not a test): PARI 2.15.4 installs on the rented machine; ellrank gives rank 2 for p = 19 (points found) and rank 0 for p = 73.
Run: for every prime p = 1 mod 9 below 20000, ellrank(ellinit([0,0,0,0,-432 p^2])) (2-descent with point search), recording the lower and upper rank bounds and the points.
- P1: below 3000 the ranks agree with t265 exactly: rank 2 for the 28, rank 0 for the 43.
- P2: below 20000 the 2-descent settles the rank (lower bound = upper bound) for at least 90% of the primes.
- P3: every settled rank is 0 or 2 (never 1), as the plane argument (§439) requires.
- P4: the share of rank 2 among settled primes is lower in 10000-20000 than in 3000-10000.
