# PREDICTIONS t220: the d = 44 frontier re-checked independently, and its shape by sufficient reason

Registered 2026-11-29, committed before t220_recheck44.py is written or run.

Part A, independent re-check (so the frontier does not rest on one implementation). A separate script, sharing no code with t206–t216: enumerate all eight-tone multisets at d = 44 with tone sum 4·44 by itertools, keep those balanced under every unit twist (direct sums), and for the six orbits test decomposability and quasi-decomposability in Shioda and da Silva's sense directly: a chord is decomposable if it splits into balanced sub-chords; quasi-decomposable if, after adjoining one pair {u, 44 − u}, it splits into balanced sub-chords none equal to the adjoined pair.
P1 [M]: the count of balanced eight-tone multisets at d = 44 is 29,610 (as in t215).
P2 [M]: none of the 120 frontier chords is decomposable or quasi-decomposable.

Part B, shape by sufficient reason [S]. 44 = 4 · 11. By the Chinese remainder theorem each tone x is a pair (x mod 4, x mod 11). A tone divisible by 11 is silent in the 11-key; a tone divisible by 4 is silent in the 4-key. If every frontier chord has exactly one tone silent in each key, then each key hears seven tones: an odd number, so neither key's part can be balanced alone (balance needs an even count), and the chord is balanced only as a meeting of two odd-voiced parts, the arithmetic shape of a Hodge class on a product of two odd-dimensional pieces (as H¹ ⊗ H¹ of two curves).
P3 [M]: every one of the 120 frontier chords has exactly one tone divisible by 11 and exactly one tone divisible by 4.
Consequence fixed now: P1, P2 pass, then the frontier stands on an independent implementation. P3 passes, then the six orbits are meetings of two odd-voiced parts, one in each sub-key: by sufficient reason the body to look for is a cycle on a product of two odd-dimensional pieces, one of level 4 and one of level 11. A fail is kept as scored.
Disclosure: from t215–t218 I know the six representatives; I noticed each contains 33 (divisible by 11). I have not counted tones divisible by 4 in all 120.
Gate: mathematics; public.

## Scoring (2026-11-29)
Run 1 (t220_run1_buggy.log) had a checker bug: the remainder of a split was not tested against the forbidden pieces, so "chord + adjoined pair" was accepted as a split of itself. It reported all 120 chords quasi-decomposable; t220_splits.py (checking each piece against the fourfold census) found no such decomposition, which exposed the bug. The fix (remainder tested; the chord itself forbidden as a piece) changes no rule. Run 2 (t220_run2.log) is scored:
- P1 PASS: 29,610 balanced eight-tone multisets at d = 44, by an independent enumeration.
- P2 PASS: none of the 120 frontier chords is decomposable or quasi-decomposable, by an independent implementation.
- P3 FAIL: some frontier chords have two tones divisible by 11 (e.g. (3, 7, 11, 22, 27, 31, 32, 43)) or none divisible by 4 in the expected way; the "one silent tone in each key" shape does not hold for all 120.
Verdict as fixed in advance: the d = 44 frontier stands on an independent implementation. The meeting-of-two-odd-parts shape is not confirmed.
