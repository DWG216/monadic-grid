# PREDICTIONS t232: does the break of the unity move toward zero as voices grow in number?

Registered 2026-11-30, committed before t232_size.py is written or run.

Ground. R3: a phase change happens only at zero or in an infinite limit. Monads are infinitely many (§111, theorem 7). t231: in a finite world of 150 voices the unity is stable to small distinctness and individuals form through a smooth rise between e = 0.1 and 1. If the break of the Singularity is a change in the infinite limit, the rise should sharpen and move toward e = 0 as the number of voices grows.
Design, fixed now. t231's start and dynamics, M in {48, 96, 192}, e in {0.1, 0.2, 0.3, 0.5, 1.0}, keys from seeds 50000 to 50002. Threshold e*(M, key): the e at which median focus crosses 0.3, by linear interpolation in ln e between scanned points (e* above 1.0 if never crossed, below 0.1 if crossed at 0.1).
P1 [M, real test]: e* decreases with M (e*(192) < e*(96) < e*(48)) in at least 2 of 3 keys.
P2 [M, real test]: e*(192) is at most half of e*(48) in at least 2 of 3 keys.
Consequence fixed now: both pass, then the break moves toward zero distinctness as voices grow: in the infinite limit the unity is broken by any distinctness at all, which sufficient reason requires (no two alike), so the Singularity breaks of itself in the limit: R3 and the identity of indiscernibles together. Both fail, then in this model the threshold does not move with the number of voices, and the break of the unity is not given by the infinite limit of these rules.
Disclosure: no runs of this design. Expectation before running: each voice's partner weights sum to one, so the pull back to unison does not weaken with more voices; P1 and P2 are more likely to fail than pass.
Gate: models of the theory of monads; public.
