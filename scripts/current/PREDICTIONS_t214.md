# PREDICTIONS t214: is the five-voice polygon a body? Closing the step-5 chords without the cycle rule

Registered 2026-11-29, committed before t214_polygon.py is written or run.

Context (§378). Without the equal-step cycle rule, the double-degree closure reaches every chord missed by joins up to d = 48 except at d = 25, 35, 40, 45, where each missed chord contains a full step-5 cycle. d = 40 is the one degree not covered by a cited theorem.
Derivation [S]. If the polygon is a body, it is written by meetings at a finer tuning: lifting by k (level kd) and adjoining partner pairs should let the polygon chord split into pieces reached by pairs, quadruples and joins alone. Sufficient reason asks for this, since every other residual reason found so far was a meeting.

Rule, fixed now (no cycle rule anywhere). For a missed chord w at d and k in {2, 3, 4, 5}, a = k·w (mod kd); adjoin r pairs {u, kd − u}, 1 ≤ u ≤ kd/2, with r ≤ 2 for k ≥ 3 and r ≤ 3 for k = 2; w closes if a plus the pairs splits into a balanced quadruple and a remainder reached at level kd by pairs, quadruples, pair + rest and nested joins (or, for r = 3, into two balanced quadruples and a reached remainder).
P1 [M]: every missed chord at d = 40 closes.
P2 [M]: every missed chord at d = 25, 35, 45 closes (controls: covered by cited theorems by other means).
P3 [report]: the smallest k and r that close each degree.
Consequence fixed now: P1 and P2 pass, then the five-voice polygon is written by meetings at a finer tuning (a body, by construction), and with §378 the Hodge conjecture holds for every Fermat fourfold of degree at most 48, conditional only on the standard lemmas. A fail is kept, with what remains.
Disclosure: nothing tried at k ≥ 3 or r = 3.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t214_run1.log)
- P1 FAIL: none of the 4 missed chords at d = 40 closes for any k in {2, 3, 4, 5} with the registered pair counts (search completed).
- P2 FAIL: none closes at d = 25 (4), 35 (6) or 45 (12).
- P3 (report): no k, r closes any of them.
Verdict as fixed in advance: within these bounds the five-voice polygon is not written by meetings at a finer tuning. The controls fail the same way, so this is a property of step-5 polygon chords, not of degree 40: at 25 they are algebraic by Aoki's theorem through cycles that are not meetings of this kind. Remaining at d = 40: these 4 multisets, needing a body of the kind Aoki built for p².
Follow-up check, unscored (t214_aoki_standard.py, t214_aoki.log): every polygon chord at d = 25, 35, 40 (14 of 14) and 6 of 12 at d = 45 is, up to permutation and Galois twist, one of Aoki's standard characters s_(p,i) = (i, k + i, …, (p − 1)k + i, d − p·i), p = 5, d = 5k, p ∤ i (definition as quoted in arXiv:2609.27301, Definition 3.7; the printed condition reads "d = p^k", which looks garbled, so the range of the definition is to be checked against Aoki's original). The equal-step cycle rule of t207 is the same thing: a cycle C with remainder X, chord ∗ (p·a, d − p·a) = s ∪ (X ∪ {p·a}), and the extra tones k, 2k, 3k, 4k are two pairs; so the rule is Aoki's standard character with join and deletion (semantic identity).
