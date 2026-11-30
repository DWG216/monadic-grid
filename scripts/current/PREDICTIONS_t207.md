# PREDICTIONS t207: does a full equal-step cycle act as one tone?

Registered 2026-11-29, committed before t207_cycle_rule.py is written or run.

Context (§370). t206: on Fermat fourfolds the known joins stop at d = 25, 32, 33, 35, 36. Post hoc, the missed chords at 25 and 35 (and 32) contain a full equal-step cycle; at 33 none does.

Rule added [exact arithmetic, Hasse–Davenport product relation]: if m divides d and a chord contains the full cycle a, a + d/m, …, a + (m − 1)d/m (1 ≤ a < d/m), those m tones may be replaced by the tone m·a together with the m − 1 tones d/m, 2d/m, …, (m − 1)d/m. (This is the product relation ∏ₖ g(a + k/m) ∝ g(ma) ∏ₖ g(k/m) for Gauss sums, read on characters.) The replaced chord has the same length and stays balanced. A chord is reached if, after any number of such replacements, it is reached by t206's rules (pairs, surfaces, pair + rest, nested joins).
Standing of the rule: the arithmetic is exact; that a replacement carries an algebraic cycle to an algebraic cycle is not established here (open). So a pass shows that one principle covers the gaps, not that they are algebraic.

P1 [M]: n = 4: every chord not reached in t206 at d = 25, 32 and 35 is reached with the rule.
P2 [M]: n = 4, d = 33: the chords not reached in t206 stay unreached with the rule (none contains a full cycle).
P3 [report]: d = 36, and the new range d = 37 to 40: chords not reached without and with the rule.
Consequence fixed now: P1 passes, then the d = 25, 32, 35 gaps close by one principle: an equal-step cycle sounds as one tone. P2 passes, then d = 33 needs a different reason. Failures are kept as scored.
Disclosure: from t206's post hoc check I know which missed chords contain cycles; I have not applied the replacement to any of them, except that while designing I noticed (1, 6, 11, 16, 21, 20) at d = 25 becomes (5, 5, 10, 15, 20, 20), which splits into three pairs. That one case is known before the run.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t207_run1.log)
- P1 PASS: with the cycle rule, every chord missed in t206 at d = 25, 32 and 35 is reached.
- P2 PASS: d = 33's four missed multisets stay unreached (no full cycle).
- P3 (report): d = 36: 96 missed multisets, 84 remain with the rule. New range: d = 37, 38 fully reached; d = 39: 12 missed, all remain; d = 40: 4 missed, all closed by the rule.
Noted, not scored: d = 33's remaining chords have every tone in one class mod 3 (e.g. (1, 4, 16, 22, 25, 31), all ≡ 1 mod 3) and one tone divisible by 11.
Verdict as fixed in advance: the gaps at 25, 32, 35 and 40 close by one principle, an equal-step cycle sounding as one tone; d = 33, 39 and most of 36 need a different reason. The rule's arithmetic is exact; that it carries cycles to cycles is open.
