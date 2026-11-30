# PREDICTIONS t235: exclusion within a region

Registered 2026-11-30, committed before t235_exclusion.py is written or run.

Ground and corpus. No two monads alike (identity of indiscernibles) applied inside a region: no two voices of a region on one tone. The corpus: "Wolfgang Pauli's Exclusion Principle is used to explain the way in which the elements are organised in the periodic table. This principle flows directly from the antisymmetry property of the sine wave" and "The Big Bang is a symmetry breaking event that unleashes the force of anti-gravity, creating the fermionic, material world of spacetime" (corpus b158ca1d). t228 to t231: the symmetric unity is stable; t234: from the balanced zero voices focus but regions sound too few tones to have a place.
Rule (form chosen, standard physics): fermionic blocking. In kinetic theory a fermion entering a state already occupied with fraction n is weighted by (1 - n) (bosons by 1 + n). Here a voice's listening gain at tone f is multiplied by (1 - n_if), n_if = sum_j q_ij p_jf, the share of tone f already held by its partners (between 0 and 1 since partner weights sum to 1).
Design, fixed now. t234's start (balanced zero, M = 159) and t225's dynamics, with and without blocking, keys from seeds 52000 to 52009. Regions: hub groups as in t227 (top partner with at least 10 voices). Coverage of a region: the number of distinct tones (of 27) on which its members focus (each member's largest p). Place: t227's fit and null.
P1 [M, real test]: median region coverage is larger with blocking than without in at least 8 of 10 keys.
P2 [M, real test]: with blocking, at least one region is placed above its null in at least 5 of 10 keys.
P3 [M, real test]: with blocking, median focus is at least 0.5 in at least 8 of 10 keys (individuals still form).
Consequence fixed now: P1 to P3 pass, then exclusion inside a region fills its tones and gives it a place: the antisymmetric side writes located bodies, as the corpus says the fermionic world is the material one. P1 passes and P2 fails, then filling is not yet enough for one phase across the region's chords. P1 fails, then this blocking does not spread a region over its tones.
Disclosure: no runs of this design. Blocking acts through partners only; most partners are in other families (t225), so blocking within a family's tones comes from the few same-family partners.
Gate: models of the theory of monads; public.

## Scoring (2026-11-30), t235_run1.log (run as t235_part_a.log, t235_part_b.log, joined)
Median region coverage (distinct focus tones of 27), without / with blocking: 1.5/none, 2/10, 3/10.5, 2/8, 2/8.5, 2/13, 1.5/6, 2/16, 1/6, 2/5 (largest single region with blocking: 18 of 27).
- P1 PASS: coverage larger with blocking in 9 of 10 (key 52000 formed no region with blocking).
- P2 FAIL: a region placed above its null in 1 of 10 (key 52009).
- P3 FAIL: focus at least 0.5 with blocking in 6 of 10 (0.18 to 0.89; without blocking 0.81 to 0.98).
Verdict as fixed: blocking spreads a region over its tones (about five times the coverage) but filling is not yet one phase across the region's chords; and exclusion competes with focus.
