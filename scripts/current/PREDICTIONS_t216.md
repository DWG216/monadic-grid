# PREDICTIONS t216: the six d = 44 sixfold orbits: self-mirrored tones at levels 88 and 176, and a cubic at level 132

Registered 2026-11-29, committed before t216_d44.py is written or run.

Context (§380). Six Galois orbits of eight-tone chords on X⁶₄₄ are not reached by the classical rules nor by the double-degree closure with up to two pairs. User's direction: try the self-mirrored tones of both sub-keys at once (levels 88 and 176) and a cubic or degree-11 instrument through a non-monomial map.

Derived limits, fixed now [exact]: no cubic Delsarte variety is covered by X₄₄ itself, since every cubic block determinant is divisible by 3 (§377) and 3 ∤ 44. A cubic can enter only at a level divisible by 3; the first is 132 = 3 · 44, where the loop-5 + Fermat cubic of degree 33 (33 | 132) is reachable. Non-monomial maps are not implemented here (no general method available in this session); only monomial Shioda maps at the lifted level are tried. A degree-11 instrument with Hodge known in codimension 3 is not available, so it is not tried.

Rule, fixed now. For a representative w of each orbit and a level D = k·44, k in {2, 3, 4}, a = k·w mod D. Adjoin a multiset P of pairs {u, D − u} (the self-mirrored pair (D/2, D/2) allowed): k = 2: up to 3 pairs; k = 4: up to 2 pairs plus optionally (88, 88); k = 3: up to 2 pairs. w closes if a + P splits completely into pieces of sizes 2, 4, 6 or 8, each balanced at level D and either reached by the classical rules (pairs, quadruples, pair + rest, nested joins, Aoki's standard characters through the cycle rule) or, for six-tone pieces at k = 3, written by a cubic Delsarte fourfold through a monomial Shioda map (t212's method at level 132).
P1 [M]: at least one of the six orbits closes.
P2 [M]: all six close.
P3 [report]: which mechanism closes each (level, number of pairs, self-mirrored pair used, cubic piece used).
Consequence fixed now: P2 passes, then X⁶₄₄ has a classical certificate (with Zucker's theorem if a cubic piece is used). P1 fails, then the six orbits resist all these mechanisms; kept as scored.
Disclosure: nothing computed beyond t215.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t216_run1.log)
Validation of the splitter (not a prediction): the d = 33 fourfold witness closes at level 66 with one adjoined pair (u = 1), so the search finds closures where they exist.
- P1 FAIL: none of the six orbits closes at level 88 (up to 3 pairs, the self-mirrored pair (44, 44) included), at level 132 (up to 2 pairs, six-tone pieces written by cubic Delsarte fourfolds allowed), or at level 176 (up to 2 pairs, with or without (88, 88)).
- P2 FAIL.
- P3 (report): no mechanism closes any orbit.
Verdict as fixed in advance: the six eight-tone orbits on X⁶₄₄ resist the self-mirrored tones of both sub-keys and the cubic at level 132 (monomial maps only). Non-monomial maps and degree-11 instruments were not tried (no method here). Kept as scored.
