# PREDICTIONS t227: place of a group's joint record

Registered 2026-11-30, committed before t227_t229_bodies.py is written or run.

Derivation (made and checked before registration; linear algebra, exact). Write a joint record's phases on the three families as f(c,l), g(l,r), h(r,c). It is placed (phases w . x plus one constant per family, x a point on the three SU(3) tori) exactly when f(c,l) + g(l,r) + h(r,c) is the same for all 27 (c,l,r): the solutions of the 27 equations form a 9-dimensional space, the placed records form a 9-dimensional space inside it, so they coincide. In words: a region of the score has a place exactly when its 27 trace chords all sound in one phase. A single voice holds one family only, so it can have no such place (t226); a place needs voices of all three families together.
Design, fixed now. Runs: t225's dynamics, seeds 46000 to 46009 (re-run, deterministic), final state. Joint record of a set G of voices at tone f: S_G,f = sum over members holding f of sqrt(p) e^{i phi}. Place fit over all 27 tones, weights |S_G,f|: maximise F = sum_f |S| cos(arg S_f - theta_f(x))/sum_f |S| over the 6 coordinates and 3 family constants (alternating updates, 16 starts). Null: the same fit with the 27 phases replaced by uniform random phases, same magnitudes (500 draws per record). Groups: G_all (every voice); hub groups G_h (the voices whose top partner is voice h, with h itself), for every h with at least 10 such voices.
P1 [M, exact check]: on 1,000 planted placed records the fit gives F = 1 to 1e-9 and the 27 trace chord phases agree to 1e-9; on 1,000 random records F < 0.999 and the chord phases disagree.
P2 [M, real test]: G_all is placed above its null's 95th percentile in at least 8 of 10 runs.
P3 [M, real test]: in at least 8 of 10 runs, at least one hub group is placed above its null's 95th percentile.
Consequence fixed now: P2 or P3 pass, then the score has places written by many voices together, as the corpus's point needs all tones. Both fail, then in these runs nothing makes the laws sound in one phase across a region, and that is what a body needs; the start (t228) and the link (t229) are where to look.
Disclosure: no runs of this design. Expectation: nothing in the derived rules pulls different chords to one common phase, so P2 and P3 are more likely to fail than pass.
Gate: models of the theory of monads; public.

## Scoring (2026-11-30), t227_check.log and t227_t229_run1.log (run as t227_part_a.log, t227_part_b.log, joined)
- P1 PASS: planted placed records F = 1 (to machine precision), trace chords agree to 9e-16; random records F at most 0.832, chord spread at least 0.44.
- P2 FAIL: the whole record is placed above its null's 95th percentile in 0 of 10 runs (F 0.82 to 0.95, nulls 0.87 to 0.96).
- P3 FAIL: a hub group placed above its null in 1 of 10 runs (run 46007, group of 85 voices, F 0.993 against 0.982).
Verdict as fixed: in these runs nothing makes the laws sound in one phase across a region; one region in ten does. The derivation stands: place is a region whose 27 trace chords share one phase.
