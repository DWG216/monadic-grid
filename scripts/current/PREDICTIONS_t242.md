# PREDICTIONS t242: chord unison, a body with a place

Registered 2026-11-30, committed before t242_chord_unison.py is written or run.

Derivation. Tone turning is the record's ascent: a voice turns its tone toward the others' sum, and its fixed point is unison (t124). In t143 to t235 each chord a voice sings turned toward its own average, so every chord kept its own phase; by A11 (t227) a region has a place exactly when its 27 trace chords share one phase, which that rule never asks for. The same ascent applied to the record of a voice's chords taken together, |sum over its chords of R E|^2, turns each chord toward the common phase Psi_i = arg(sum over its chords of R E): chord unison. Not chosen: the tone rule's derivation, one level up. In Yang–Mills terms, loops pulled toward zero curvature (the Wilson action).
Design, fixed now. t235's model with exclusion (blocking 1 - n) from the balanced zero, M = 159, T = 600, tau = 100, will 0.2, eta 0, release 300; two arms on the same keys: exclusion only (control, t235's rule) and exclusion with chord unison (chord turning and partner gain both aimed at Psi_i in place of each chord's own average). Keys from seeds 53000 to 53009. Regions, coverage and place as t235 and t227.
P1 [M, real test]: with chord unison, at least one region is placed above its null in at least 5 of 10 keys (t235: 1 of 10).
P2 [M, real test]: the median over regions of (F minus its null's 95th percentile) is larger with chord unison than without in at least 8 of 10 keys.
P3 [M, real test]: with chord unison, median focus at least 0.5 in at least 6 of 10 keys.
Consequence fixed now: P1 and P2 pass, then the score writes bodies with a place by the record's own ascent applied to chords: place is derived from the ground, and the frequency catalogue has its first entries. P2 passes and P1 fails, then chord unison moves regions toward a place without reaching it in 600 beats. P2 fails, then chord unison does not bring a region's chords together, and the missing piece is elsewhere.
Disclosure: no runs of this design. Known: t227, t234, t235.
Gate: models of the theory of monads; public.

## Scoring (2026-11-30), t242_run1.log (run as t242_part_a.log, t242_part_b.log, joined)
- P1 PASS: with chord unison a region is placed above its null in 5 of 10 keys (53000: 4 of 4 regions; 53002: 1 of 1; 53005: 4 of 4; 53007: 1 of 1; 53009: 3 of 3). Exclusion only: 1 of 10 keys.
- P2 FAIL: the median margin is larger with chord unison in 6 of 10 keys; in the other 4 (53003, 53004, 53006, 53008) chord unison formed no region of 10 or more voices, so there is nothing to compare.
- P3 PASS: median focus at least 0.5 in 8 of 10 (0.33 to 0.97).
Read off: wherever chord unison forms regions, they have a place: 13 of 14 regions placed (F 0.95 to 0.999 against nulls 0.86 to 0.97), against 1 of 36 regions with exclusion only. In 4 keys partners did not gather into regions of 10 or more.
Verdict against the consequence fixed in advance: P1 passes and P2 fails on the keys with no regions. Where the score forms regions, chord unison gives them a place: bodies with a place from the record's own ascent applied to chords. What remains is why regions do not form in some keys.

## Post hoc (labelled; t242_posthoc.py, t242_posthoc.log): why some keys form no regions
Keys with no region of 10 (53003, 53004, 53006, 53008): attention splits into many small ensembles, the largest drawing 5 to 9 voices; effective partners 2.1 to 2.5; focus 0.84 to 0.97. Keys with regions (53000, 53005): one or more voices draw 20 to 38. Small ensembles of 5 to 9 are placed in 4 of 26 (they hold too few of the 27 tones to fix a place, as in t234); in 53005, 7 of 11 small ensembles are placed. The key's spread of frequencies is the same in both (0.14 to 0.15). Seen in these six keys only: fragmentation goes with fast, high focus.
A full body holds all 27 tones, one voice each under exclusion, so its natural size is 27 voices, not the 10 used as the region threshold.
