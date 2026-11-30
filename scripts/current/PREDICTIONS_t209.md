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
