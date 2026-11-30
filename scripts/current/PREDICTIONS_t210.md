# PREDICTIONS t210: (a) is the equal-step three-cycle the Koide chord? (b) does a larger key give the missing partner?

Registered 2026-11-29, committed before t210_partner.py is written or run.

## (a) Item 3 of §373: Koide's chord and the equal-step three-cycle
Both are three voices at equal steps of a third of a circle: Koide's √m_k = A(1 + c cos(δ + 2πk/3)); the cycle a, a + d/3, a + 2d/3 that the Hasse–Davenport relation collapses to the tone 3a. If this were the same meaning and not only the same form, Koide's phase δ would be a tone of a finite key: a rational fraction of a turn, as every Fermat tone a/d is.
P1 [M]: the lepton phase δ_ℓ = 0.2222 rad (measured; §349) is within 10⁻³ turn of a fraction k/m with m ≤ 27. Predicted FAIL: δ_ℓ/2π ≈ 0.0354, between 1/29 and 1/28; worked while designing, disclosed. The grid's own value for δ_ℓ involves 2/9 in radians, not in turns.
Consequence fixed now: P1 fails, then the Koide chord and the three-cycle share form only (syntactic match), and the open value 2/9 is not a tone of any finite key. P1 passes, then the identification is worth deriving.

## (b) The next step: a partner from a larger key
Derivation [exact, standard]. The map X_(kd) to X_d sending each coordinate x_i to x_i^k pulls the character a back to k·a (mod kd), and pushing forward after pulling back multiplies a class by the degree of the map. So if the pulled-back chord k·a is reached by bodies on X_(kd), the original class is algebraic on X_d (rational coefficients). In the larger key there are new mediator tones u (not multiples of k) for joins: a chord that cannot meet its own mirror in its own key may meet through a tone that exists only in the larger key.
P2 [M]: every residual chord of t209 at d = 33, 39, 42, 45 (28 multisets), pulled back with k = 2, is reached at d′ = 2d by t207's rules (pairs, surfaces, pair + rest, nested joins, the equal-step cycle rule).
P3 [M]: the same for d = 36 and 48 (164 multisets) with k = 2 or k = 3 (either counts).
P4 [report]: for each d, how many are reached at k = 2, at k = 3, and how (pair, join, cycle).
Consequence fixed now: P2 and P3 pass, then every residual chord to d = 48 is algebraic by a known construction (pull back, reach, push forward), and the frontier closes in this range by one principle: the partner is a tone of a larger key. A fail is kept as scored, with the chords that remain.
Disclosure: for (b), no computation done and no pulled-back chord examined.
Gate: mathematics; public.
