# PREDICTIONS t311: the six primes by explicit 2-coverings
Written and pushed before the code runs. From t307-t310: 32203, 49339, 56773, 68743, 75169, 86131 have one known generator (height 3.6-3.8) and resist ellrank on E and on the 3-isogenous curve. PARI's ell2cover gives the everywhere locally soluble 2-coverings y^2 = q(x) with maps to E; a generator of canonical height h shows up on a 2-covering with naive height about h/4, so a second generator of height up to about 40 needs coordinates up to roughly e^10 = 22000 on the right covering.
Run: rented machine (under an hour, under $1, confirmed by the user): for each prime, hyperellratpoints on every 2-covering with bounds 10^4, 3*10^4, 10^5, 3*10^5 (at most 15 minutes per prime), images mapped to E and pooled with ellrank's points; independence by the height determinant.
- P1: at least 3 of the 6 get two independent points.
- P2: all 6 do.
Standing: computed. Implementation risk stated: the ell2cover output format is used as documented for PARI 2.15 and not tested locally (no PARI here); a format error will show in the log and count as a fail.
