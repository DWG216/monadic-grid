# PREDICTIONS t324: c(p) by the second descent on the counting step's line, and where the obstruction sits
Written and pushed before the code runs. The pairing on the plane is alternating, so c(p) = 0 exactly when the class w lies in its kernel, which is the image of the next descent: w lifts exactly when one of its sub-coverings G_alpha = 0 (t315: 81 candidates, 27 soluble at 3) has a point over every completion of Q. So c(p) is computed by local solubility of the 27 ternary cubics at 2, at p and over R (3 is already imposed; no other prime divides their coefficients or discriminant).
Primes p = 1 mod 9 below 400: rank 2 (rule, explicit points) 19, 37, 127, 163, 271, 379, 397; rank 0 with Sha = plane (t252) 73, 109, 181, 199, 307.
- P1: at every rank-2 prime at least one of the 27 is locally soluble everywhere (c(p) = 0).
- P2: at every rank-0 prime none of the 27 is locally soluble everywhere (c(p) != 0).
- P3: the obstruction at the rank-0 primes sits at p (the prime's place, t_pi), never at 2 alone: every sub-covering that fails, fails at p.
Method: p-adic and 2-adic solubility by lifting points of the reduction (Hensel with the valuation of the gradient), to depth 5.
