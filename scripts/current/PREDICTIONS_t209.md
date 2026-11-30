# PREDICTIONS t209: what the residual chords are: held sub-keys without their mirror, and Weil-type products

Registered 2026-11-29, committed before t209_residual_structure.py is written or run.

Context (§372). Residual chords (not reached by pairs, surfaces, joins or the equal-step cycle rule) occur up to d = 48 exactly at 33, 36, 39, 42, 45, 48. Seen while exploring (unscored, disclosed): at d = 33, (1, 4, 16, 22, 25, 31) has parts mod 11 equal to {1, 3, 4, 5, 9}, the squares mod 11, plus one tone divisible by 11; at d = 39, (1, 7, 16, 22, 34, 37) has parts mod 13 equal to {1, 3, 9} ∪ 7·{1, 3, 9}, two cosets of the subgroup of order 3. At 39, two residual chords have a mod-3 part balanced alone.

Derivation [S]. Twisting by t multiplies every tone by t; that is Frobenius/Galois acting on the chord. A chord invariant under a subgroup H of twists is held by H: its tones are unions of H-orbits (cosets). If the mirror t = −1 lies in H, the held chord contains each tone with its mirror, splits into pairs, and is reached. So a held chord that resists pairs needs −1 ∉ H. Such a chord can be balanced only together with another part: in the record's terms, a sub-key that holds the chord but not its mirror, balanced only with the rest.

Measures, fixed now, for each residual chord at d = 33 … 48:
- held: there is a coprime factorisation d = q·q′ with q ≥ 5 and a subgroup H of (Z/q)^* with |H| ≥ 2 and −1 ∉ H such that the chord's tones that are nonzero mod q form, mod q, a union of H-cosets (multiplicities ignored);
- product: for that or another coprime split d = d₁·d₂, the chord's parts mod d₁ and mod d₂ are not both balanced alone.
P1 [M]: every residual chord is held (task 1: why the residuals start where they do).
P2 [M]: every residual chord is a non-product for every coprime split: its two parts are never both balanced alone (task 2: Weil-type, balanced only jointly).
P3 [M, threshold]: for d = 3q with gcd(3, q) = 1 and 5 ≤ q ≤ 16, residual chords occur at d exactly when (Z/q)^* has a subgroup H with −1 ∉ H and |H| ∈ {3, 5}: predicted at q = 11, 13, 14, 16 (d = 33, 39, 42, 48), and not at q = 5, 7, 8, 10 (d = 15, 21, 24, 30). Known already: 15, 21, 24, 30 have none; 33, 39, 42, 48 have some. So P3 is a fit to known data, scored only as a consistency check.
Consequence fixed now: P1 and P2 pass, then the frontier chords are held sub-key chords whose mirror lies outside the sub-key, balanced only as products: the arithmetic shape of Weil classes. Fails are kept as scored.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t209_compute.log, t209_run1.log)
- P1 FAIL: held (as registered: coprime factor q, all tones nonzero mod q a union of H-cosets, −1 ∉ H) for every residual chord at d = 33 (q = 11, H = the squares {1, 3, 4, 5, 9}), 39 (q = 13, H = {1, 3, 9}) and 42 (q = 21, H = {1, 8}); for none at 36, 45, 48.
- P2 PASS: every residual chord at every d is a non-product: its parts are never both balanced alone.
- P3 FAIL: as registered it is internally inconsistent (its |H| ∈ {3, 5} rule predicts d = 21 through H = {1, 2, 4} mod 7, and excludes d = 48), so it is scored as failed. The error was in writing the rule.
Post hoc, unscored (t209_posthoc_full.py, t209_posthoc.log), with a wider criterion (any divisor q of d; the tones that are units mod q, carried by H, stay among the chord's tones mod q): every residual chord at 36 is held mod 12, at 45 mod 15 (and mod 45), at 48 mod 12 and 24 (and mod 48). With that criterion every residual chord up to 48 is held by a sub-key without its mirror. The criterion was chosen after seeing the fail.
Verdict as fixed in advance: P2 passes, so the frontier chords are balanced only jointly (Weil-type in arithmetic shape). P1 holds in its registered form only for d = 3q with q = 11, 13 (and 42 via 21); the wider form fits everything but is post hoc.
