# PREDICTIONS t243: does a slower climb gather full bodies?

Registered 2026-11-30, committed before t243_ensembles.py is written or run.

From t242 (post hoc): keys without regions split into ensembles of 5 to 9 voices and focused fast; keys with regions had ensembles of 20 to 38. A full body holds all 27 tones, one voice each under exclusion: its natural size is 27 voices. Question: does a slower climb (voices keep gathering before they settle) give ensembles of 27 or more, and do those have a place?
Design, fixed now. t242's model with exclusion and chord unison, M = 159, T = 600, tau = 100, will 0.2, eta 0, release 300, balanced-zero start; two arms on the same keys: starting capacity 0.1 (t242) and 0.01 (slower climb; capacity still grows by the derived rule). Keys from seeds 54000 to 54009. Ensemble: a voice and those whose top partner it is. Full body: an ensemble of at least 27 voices. Place as t227.
P1 [M, real test]: with starting capacity 0.01, the largest ensemble has at least 27 voices in at least 6 of 10 keys, and in more keys than with 0.1.
P2 [M, real test]: with starting capacity 0.01, at least one full body is placed above its null in at least 5 of 10 keys.
P3 [M, real test]: with starting capacity 0.01, median focus at least 0.5 in at least 6 of 10 keys.
Consequence fixed now: P1 and P2 pass, then a slower climb gathers full bodies with a place: ensemble size is set by how fast voices settle. P1 fails, then speed of focus is not what sets ensemble size, and the next candidate is the record's ascent applied to whole ensembles.
Disclosure: no runs of this design. Starting capacity is a model choice (the growth rule is derived). Known: t242 and its post hoc.
Gate: models of the theory of monads; public.

## Scoring (2026-11-30), t243_run1.log (run as t243_part_a.log, t243_part_b.log, joined)
- P1 FAIL: with starting capacity 0.01 the largest ensemble reaches 27 in 0 of 10 keys (9 to 24); with 0.1 in 5 of 10 (27 to 34).
- P2 FAIL: no full body placed with 0.01; with 0.1, a placed full body in 3 of 10 keys (3 of the 5 full bodies placed).
- P3 PASS: focus 0.92 to 0.99 with 0.01.
Read off: the manipulation did the opposite of what it was meant to: the lower starting capacity made focus faster and higher (0.92 to 0.99 against 0.47 to 0.98), and ensembles smaller. So the test does not decide whether a slower climb gathers bodies; it does confirm, across both arms, that high focus goes with small ensembles, and that full bodies (27 or more) form in half the keys at capacity 0.1, most of them placed.
Verdict as fixed: starting capacity is not the lever; the next candidate is the record's ascent applied to whole ensembles.
