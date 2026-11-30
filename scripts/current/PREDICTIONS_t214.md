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
