# PREDICTIONS t206: where the joins stop; higher degrees and nested joins

Registered 2026-11-29, committed before t206_fermat_joins.py is written or run.

Context. t205: on Fermat fourfolds up to d = 24, every twist-balanced chord is reached once Shioda's 3 + 3 join is included (post hoc). This test fixes the full list of known bodies in advance and pushes to where joins could stop: fourfolds of higher degree, and sixfolds, where joins nest.

Known bodies, fixed now (all standard; Shioda's inductive structure, Lefschetz (1,1)):
- R0: a pair (a, d − a) is reached (B_d^0).
- R2: every chord in B_d^2 is reached (Lefschetz).
- Rp: a chord in B_d^n is reached if it has a pair (a_i, a_j), a_i + a_j = d, and the rest is a reached chord in B_d^(n−2).
- Rj: a chord in B_d^n of length n + 2 is reached if it splits as S + T, |S| = r + 1, |T| = s + 1, r + s = n, r and s even and at least 2, with some u such that S + (u) is reached in B_d^r and T + (d − u) is reached in B_d^s.
Nothing else counts (in particular no classes built from products of odd-dimensional pieces).

P1 [M]: n = 4, every d from 25 to 36: every chord in B_d^4 is reached.
P2 [M]: n = 6, every d from 3 to 16: every chord in B_d^6 is reached.
P3 [report]: for any chord not reached, the chord, its degree's factorisation, and whether it is reached when odd products are allowed (unscored).
Consequence fixed now: P1 and P2 pass, then in this range every balanced count's chain of reasons ends in known bodies, joins included (consistent with §368's premise). A fail gives the first chords where known joins stop: the place where the premise needs bodies not built here; it does not decide the Hodge conjecture.
Derivation for the prediction [S, §368 G4]: sufficient reason asks every phase-blind count to have a reason ending in bodies; joins through a tone and its mirror (u, d − u) are bodies by joining. The prediction that known joins suffice in this range is stronger than G4 and may fail.
Disclosure: no computation done for these ranges. Known: t205's result for d ≤ 24, n = 4; a 2026 preprint reports gap classes for even-degree Fermat fourfolds up to degree 250, at degrees I do not know. So P1 may fail at some even d.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t206_run1.log)
- P1 FAIL: n = 4, chords not reached by R0, R2, Rp, Rj at d = 25, 32, 33, 35, 36 (2,880; 2,880; 2,880; 4,320; 69,120 of them). All other d from 25 to 34 fully reached, including every prime d.
- P2 PASS: n = 6, every chord reached for every d from 3 to 16; nested joins close every gap in this range.
- P3 (report): first chord not reached, d = 25: (1, 6, 11, 16, 20, 21).
Post hoc, unscored (t206_posthoc_cycles.py, t206_posthoc.log): every missed chord at d = 25 and 35 contains a full step-5 cycle a, a + d/5, …, a + 4d/5 (e.g. 1, 6, 11, 16, 21 at d = 25); at d = 32 a step-8 cycle (m = 4); at d = 33 none with m ≤ 6; at d = 36, 24 of 96 multisets. A full equal-step cycle is where the Hasse–Davenport product relation applies (m tones a + k d/m behave as the single tone m·a); whether such classes are algebraic is not decided here.
Verdict as fixed in advance: P1 gives the first chords where the known joins stop, the place where §368's premise needs bodies not built here. It does not decide the Hodge conjecture.
