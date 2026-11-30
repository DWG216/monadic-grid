# PREDICTIONS t213: closure at double the degree, through partners and the self-mirrored tone

Registered 2026-11-29, committed before t213_double_closure.py is written or run.

Context (§377). The d = 33 residual chord w closes at level 66 (Jumagulov, checked here): 2w with two adjoined pairs {u, 66 − u} splits as a balanced quadruple Q plus a six-tone S, and S closes through the self-mirrored pair (33, 33). The construction is standard (adjoining algebraic pairs and splitting in the formal module, then descent along the squaring map from X_(2d) to X_d; Aoki, da Silva).
Derivation [S]. A voice that cannot meet its own mirror at level d meets, at level 2d, partners from the finer tuning (odd tones) and the tone d, which is its own mirror under the twist −1. Sufficient reason asks this to be the reason wherever the residual chords lack one.

Rule, fixed now. For a residual chord w at d, let a = 2w (mod 2d). w is closed if, for one or two adjoined pairs {u, 2d − u} (1 ≤ u ≤ d), the multiset a + pairs splits into pieces each reached at level 2d by t207's rules (pairs, balanced quadruples, pair + rest, nested joins with any mediator including d, the equal-step cycle rule), with no piece equal to an adjoined pair alone.
P1 [M, validation]: every residual chord at d = 33 closes.
P2 [M]: every residual chord at d = 36, 42 and 48 closes.
P3 [report]: d = 39 and 45: how many close.
Consequence fixed now: P2 passes, then every residual chord up to d = 48 at even degree is algebraic by the double-degree closure, and with the literature for 39 and 45 the census has a found reason for every twist-balanced chord on Fermat fourfolds up to degree 48. A fail lists what remains.
Disclosure: only the d = 33 closure (from the literature) is known; nothing at 36, 42, 48 has been tried.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t213_run1.log)
- P1 PASS: all 4 residual multisets at d = 33 close at level 66 (the first one reproduces Jumagulov's closure exactly: pairs {1, 65}, {25, 41}; Q = (1, 25, 44, 62)).
- P2 PASS: all residual multisets close: d = 36 (84 of 84), 42 (6 of 6), 48 (80 of 80).
- P3 (report): d = 39 (12 of 12) and 45 (6 of 6) also close.
Independent check (t213_verify.py): for all 192 closures the multiset identity holds and every piece is balanced at level 2d by direct twist sums; 78 closures need an odd adjoined tone (the finer tuning); the rest work at level d itself.
Post hoc, unscored (t213_nocycle.py, t213_nc_res.py, t213_nocycle.log): with the equal-step cycle rule removed, the closure still reaches every chord missed by joins alone at d = 32, 33, 36, 39, 42, 44, 48, and none at d = 25, 35, 40, 45 (all multiples of 5, where the missed chords contain a full step-5 cycle).
Verdict as fixed in advance: every residual chord up to d = 48 closes at double the degree. Standing of the conclusion is stated in §378.
