# PREDICTIONS t244: ensemble unison

Registered 2026-11-30, committed before t244_ensemble_unison.py is written or run.

Derivation. Tone unison is the record's ascent on a tone (t124); chord unison is the same ascent on a voice's chords together (t242), which gave regions a place where regions formed (13 of 14). One level up: the record of an ensemble's chords, a voice's chords together with its partners' (weighted by its partner weights q), turns each chord toward the ensemble's common phase. Not chosen: the same derivation applied to the ensemble's record.
Design, fixed now. t243's model at starting capacity 0.1 (exclusion, chord unison, balanced-zero start, M = 159, T = 600, tau = 100, will 0.2, eta 0, release 300); two arms on the same keys: voice chord unison (t242's rule, control) and ensemble unison (the common phase taken from Z_i + sum_j q_ij Z_j, Z_i = the voice's chord record). Keys from seeds 55000 to 55009. Full body: an ensemble of at least 27 voices; place as t227.
P1 [M, real test]: with ensemble unison the largest ensemble reaches 27 in at least 6 of 10 keys, and in more keys than the control.
P2 [M, real test]: with ensemble unison a full body is placed above its null in at least 5 of 10 keys, and in more keys than the control.
Consequence fixed now: P1 and P2 pass, then the record's ascent applied level by level (tone, chord, ensemble) gathers full bodies with a place: the score writes bodies by one rule repeated. P1 fails, then ensemble size is not set by ensemble unison either, and the next candidate is the partner rule itself.
Disclosure: no runs of this design. Known: t242, t243 (control arm at 0.1: full bodies in 5 of 10 keys, placed in 3).
Gate: models of the theory of monads; public.

## Scoring (2026-11-30), t244_run1.log (run as t244_part_a.log, t244_part_b.log, joined)
- P1 PASS: with ensemble unison the largest ensemble reaches 27 in 10 of 10 keys (34 to 57); control 4 of 10.
- P2 PASS: a full body placed above its null in 10 of 10 keys (25 of 25 full bodies placed); control 4 of 10.
Read off (not registered): with ensemble unison every voice's focus stays at 1/9 in every key: no voice settles on a tone. Every chord holds (R near 1), so every tone's listening weight is the same and perception stays uniform, as at the unity (t230). Bodies form and are placed, but from voices that sound all their tones equally.
Verdict as fixed: the record's ascent applied level by level gathers full bodies with a place in every key. Open, from the read-off: the same ascent erases individual focus; a voice that is both an individual and part of a placed body needs the two to coexist.
