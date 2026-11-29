# PREDICTIONS t199: Bell's bound and Tsirelson's bound from the record

Registered 2026-11-28, committed before t199_tsirelson.py is written or run.

Derivation [S]. A two-party correlation in the record has two possible sources.
(a) The meeting term alone: each side's outcome is fixed by what its own record holds (±1 for each setting), with nothing shared but a common past: local instruction sheets.
(b) The cross term of one pair's record, 2 Re(O*R) = 2|O||R| cos φ: with balanced hands (|O| = |R| = 1), the correlation between setting a on one side and b on the other is the inner product of two unit vectors, E(a, b) = u_a · v_b (the phase difference read as an angle; in more voices, an inner product in more dimensions). The phase itself is in no record (§key), so neither side's own outcomes depend on the other's setting.
Consequences, fixed now: CHSH S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′) is at most 2 for (a), and at most 2√2 for (b) (Cauchy–Schwarz on unit vectors), and (b) reaches 2√2. Correlations beyond 2√2 (the PR box, S = 4) cannot be written by the record.
Disclosure: (b) as inner products of unit vectors is Tsirelson's characterization (1980); this test checks that the record's cross term has exactly that form and nothing more, and computes the bounds; it is a consistency derivation, not new data. The number 2√2 was known before registering.

P1 [M]: maximum of S over all deterministic ±1 assignments (16 per side) is exactly 2.
P2 [M]: maximum of S over cross-term correlations with unit vectors in dimensions 2 to 6 (optimizer plus 10⁶ random draws) is 2√2 to within 10⁻⁶, reached in 2 dimensions (a single phase).
P3 [M]: no draw exceeds 2√2 + 10⁻⁹.
P4 [M]: the PR box's correlations (E = +1, +1, +1, −1) are not inner products of unit vectors (no Gram matrix fits; semidefinite check).
Consequence fixed now: all pass → Bell's 2 is the bound of the meeting term alone and Tsirelson's 2√2 is the bound of the record's cross term; the grid allows quantum correlations and nothing stronger.
Gate: statement about nature; public.

## Scoring (2026-11-28), run 1 (t199_run1.log)
- P1 PASS: meeting term alone (deterministic ±1 sheets), max S = 2 exactly.
- P2 PASS: cross-term correlations, max S = 2.828427125 = 2√2 in every dimension 2 to 6; a single phase (2 dimensions) already reaches it.
- P3 PASS: largest of 10⁶ random draws 2.8263, never above 2√2.
- P4 PASS: the PR box (S = 4) admits no unit-vector Gram matrix (smallest eigenvalue at best −0.42).
Unscored information line: the "phase settings" line printed 0 because the script paired the angles with the wrong sign pattern; with a = 0°, a′ = 90°, b = 45°, b′ = 135° the single-phase sum is 2√2 (checked separately).
Verdict as fixed in advance: Bell's 2 is the bound of the meeting term alone; Tsirelson's 2√2 is the bound of the record's cross term; the record allows quantum correlations and nothing stronger.
