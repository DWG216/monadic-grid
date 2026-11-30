# PREDICTIONS t215: the census on Fermat sixfolds, d = 17 to 24 and d = 44

Registered 2026-11-29, committed before t215_sixfolds.py is written or run.

Item 1 of the previous step (Aoki's definition), checked as far as reachable: Aoki's 1987 paper could not be fetched (access block). Jumagulov (arXiv:2608.18134) uses Aoki's standard elements σ_(p,x) for every prime p dividing m, with σ_(2,x) = (x, x + m/2, m − 2x, m/2) quoted from Aoki; the odd-p family is his "AP family". So the standard characters are taken here for every prime p dividing d, not only prime powers; this rests on secondary sources.

Rules, fixed now (all classical): pairs; Lefschetz quadruples; pair + rest; nested joins (Shioda's inductive structure, any mediator); Aoki's standard characters through the equal-step cycle rule (identified with standard character plus join and deletion, §379); and the double-degree closure: lift by 2, adjoin up to two pairs, split into two pieces each reached by the rules above at level 2d, then descend (Aoki's lift, join and deletion).
P1 [M]: n = 6, every d from 17 to 24: every twist-balanced chord (eight tones) is reached.
P2 [M]: n = 6, d = 44: every twist-balanced chord is reached.
P3 [report]: counts, and for any chord not reached, the chord.
Consequence fixed now: P1 and P2 pass, then the census certificate extends to Fermat sixfolds in these degrees from classical results only; for d = 44, listed open in all dimensions in arXiv:2609.27301, this gives the sixfold. A fail lists what remains.
Disclosure: nothing computed for n = 6 beyond d = 16 (t206, all reached).
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t215_run1.log)
- P1 PASS: n = 6, every d from 17 to 24: every twist-balanced chord is reached by the rules (no closure needed): 330, 3,413, 495, 4,483, 1,915, 3,121, 1,001 and 11,617 multisets.
- P2 FAIL: n = 6, d = 44: of 29,610 balanced multisets, 120 are not reached and none closes at 2d.
- P3 (report): the 120 form 6 Galois orbits; representatives (1, 4, 5, 13, 33, 37, 41, 42), (1, 5, 8, 9, 33, 37, 41, 42), (1, 5, 9, 16, 29, 33, 41, 42), (1, 5, 9, 24, 26, 33, 37, 41), (1, 5, 12, 13, 33, 34, 37, 41), (1, 5, 13, 22, 24, 33, 37, 41). Post hoc, unscored (t215_posthoc44.py): none closes with a three-piece split 4 + 4 + 4 at 2d either.
Verdict as fixed in advance: the classical certificate extends to sixfolds for d = 17 to 24; at d = 44 it stops at six Galois orbits of eight-tone chords. These are consistent with d = 44 being listed open (arXiv:2609.27301, where the obstruction is exceptional tuples longer than 6).
