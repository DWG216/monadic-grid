# PREDICTIONS t212: sufficient reason for the residual chords: written by a cubic

Registered 2026-11-29, committed before t212_cubic_writers.py is written or run.

Context. Residual chords (t209) sit only at multiples of 3: 33, 36, 39, 42, 45, 48. For d = 33, Favero–Kelly (arXiv:2609.12759) prove the residual class algebraic by pulling it back from a special cubic fourfold X_A, F_A = x₀²x₁ + x₁²x₂ + x₂²x₃ + x₃²x₄ + x₄²x₀ + x₅³ (as printed: "x₃³"; read here as x₅³, the only reading with six variables), through a Shioda monomial map from X⁴₃₃; the residual character is α = (19, 7, 13, 10, 28, 22). Item 1 of §376 is closed separately (see the scoring note on t210 below).

Derivation [S, sufficient reason]. A balanced chord with no reason among meetings (pairs, joins, cycles) must still have a reason. The only pattern in where such chords occur is divisibility by 3. A cubic Delsarte fourfold is a sum of six cubic monomials built from blocks: x³ (determinant 3), a chain x₁²x₂ + … + x_k³ (determinant 3·2^(k−1)), a loop x₁²x₂ + … + x_k²x₁ (determinant 2^k − (−1)^k). Since 2 ≡ −1 mod 3, every loop determinant 2^k − (−1)^k is divisible by 3 [exact]; so every block, and every Fermat degree d that covers a cubic Delsarte fourfold, is a multiple of 3. A cubic is a three-voice instrument; the reason residual chords appear only at multiples of 3 would be that they are written by cubics. The Hodge conjecture holds for every cubic fourfold (Zucker), so any balanced chord pulled back from a cubic is algebraic on X_d.

Method, fixed now. For each block structure on six variables (Fermat, chain, loop blocks) with matrix A, and each d with B = d·A⁻¹ integral, form the Shioda map and, for each cubic monomial x^μ, the pulled-back character α = (μ + 1)·B (or its transpose; the convention is fixed by the validation P1). Keep α with every entry in 1 … d − 1 that is balanced. A residual chord is written by a cubic if some twist t·α (t a unit mod d), as a multiset, equals it.

P1 [M, validation]: the loop-5 + Fermat block gives, at d = 33, a character equal (as a multiset, up to twist) to (19, 7, 13, 10, 28, 22).
P2 [M]: every residual chord at d = 33, 36 and 48 is written by a cubic.
P3 [M]: no residual chord at d = 39, 42 or 45 is written by a cubic (no admissible block set has 13 or 7 in its determinants within six variables; 45 would need loop-4 and loop-3, seven variables).
Consequence fixed now: P1, P2, P3 pass, then sufficient reason holds for the cubic-written residuals: they are algebraic (pull-back from a cubic fourfold, where Hodge is known), and the residual set splits into cubic-written chords (33, 36, 48) and chords needing another reason (39, 42, 45). A fail is kept as scored.
Disclosure: the arithmetic in the derivation and in P3 was worked while designing; no character has been computed.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t212_run1.log)
- P1 PASS: the loop-5 + Fermat cubic (determinant 2⁵ + 1 = 33) with the monomial x₀x₁x₂ reproduces Favero–Kelly's α = (19, 7, 13, 10, 28, 22) at d = 33 (row convention).
- P2 FAIL: at d = 33 all 4 residual multisets are written by that cubic; at d = 36 and 48 none of the 84 and 80 are written by any cubic Delsarte fourfold through a monomial Shioda map (43 and 36 cubic-written balanced chords exist there, all already reached).
- P3 PASS: none at 39, 42, 45.
Verdict as fixed in advance: sufficient reason holds for d = 33: its residual chords are written by a cubic, a loop of five voices and one voice cubed, and are algebraic by Zucker's theorem on cubic fourfolds and pull-back. The residual chords at 36, 39, 42, 45, 48 need another reason. Limits: only monomial Shioda maps from Delsarte cubics were tried.
Note on t210 (item 1 of §376, closed): Jumagulov's level-66 closure adjoins two pairs at once, {1, 65} and {25, 41}; 2w with both splits into the balanced quadruple (1, 25, 44, 62) and a six-tone S that closes through the self-mirrored pair (33, 33) as (2, 32, 33, 65) and (8, 33, 41, 50). All three blocks were checked balanced here. t210's divisibility argument assumed one adjoined pair; with two odd pairs a block can hold one odd tone from each. The argument was wrong; t210's scores stand as run, but its "forced" claim and §374(b) are withdrawn.
