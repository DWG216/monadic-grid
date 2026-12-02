# PREDICTIONS t265: certifying points or commas, prime by prime (x^3 + y^3 = p, p = 1 mod 9, p < 3000)
Written and pushed before the code runs. Prior knowledge: t252 (the 3-Selmer group over Q(w) has at most the 9 classes w^i (pi pibar^2)^j, all 9 for p = 1 mod 9 below 400), t253 and t262 (L(1) = 0 for 28 of the 71 primes p = 1 mod 9 below 3000). Wu and Zhu (arXiv:2611.29541) settle composite k by the Cassels-Tate pairing; primes are open.
Why this is a proof per prime: the Selmer group has at most 9 elements, so rank E(Q) is at most 2. If points are found on the coverings of two different lines of the Selmer plane, rank E(Q) = 2 exactly and the lambda-part of Sha over Q(w) is trivial (points). If L(1) is not 0, Coates-Wiles gives rank 0 (no points), so a full Selmer plane is all Sha (commas).
Method: for each Selmer class alpha, search the covering B_alpha(s, t) + 24 p z^3 = 0 of t252 over coprime integers |s|, |t| <= 400 (exact integer check of every candidate).
- P1: for at least 24 of the 28 primes with L(1) = 0, points are found on the coverings of two different lines (rank exactly 2 certified).
- P2: for every one of the 43 primes with L(1) != 0, no point is found on any nontrivial covering (any point would contradict Coates-Wiles and so would signal an error).
- P3: no prime shows points on exactly one line.
- P4: the certified generators' heights grow with p: the smallest search box that finds both lines is larger, on average, for p > 1500 than for p < 1500.
