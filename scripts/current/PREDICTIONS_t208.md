# PREDICTIONS t208: where the residual chords fall, d = 41 to 48

Registered 2026-11-29, committed before t208_residual.py is written or run.

Context (§371, §372). After joins and the cycle rule, the only Fermat-fourfold chords left unreached for d ≤ 40 are at d = 33, 36 and 39. Explored after t207, unscored: splitting each residual chord by the Chinese remainder theorem into its parts mod the coprime factors of d, in most cases neither part is balanced alone; the chord is balanced only as a whole.

Rules: t207's (pairs, surfaces, pair + rest, nested joins, the equal-step cycle rule). Nothing added.
P1 [M]: every prime degree d = 41, 43, 47 is fully reached (no prime degree up to 40 had a residual chord).
P2 [M]: residual chords occur only at degrees divisible by 3 (as at 33, 36, 39): none at 44 or 46; 42, 45, 48 may have them.
P3 [report]: counts per d; for each residual chord, whether each CRT part is balanced alone.
Consequence fixed now: P1 and P2 pass, then residual chords keep to degrees divisible by 3 in this range, which points the next derivation at the cubic (d = 3) part. A fail is kept as scored.
Disclosure: no computation for d > 40. The P2 pattern comes from three degrees only (33, 36, 39), with 15, 21, 24, 27, 30 fully reached, so P2 is a guess from a small pattern and may well fail.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t208_run1.log; run in two parts, 41–44 and 45–48)
- P1 PASS: d = 41, 43, 47 fully reached.
- P2 PASS: residual chords at 42 (6 multisets), 45 (6) and 48 (80), all divisible by 3; none at 44 or 46.
- P3 (report): CRT parts balanced alone occur in some chord-splits (18 at 42 over three splits, 6 at 45, 48 at 48); counts in the log.
Noted, not scored: with t207, the degrees with residual chords up to 48 are exactly 33, 36, 39, 42, 45, 48: every multiple of 3 from 33 on, and no multiple of 3 below (15–30 fully reached).
Verdict as fixed in advance: residual chords keep to degrees divisible by 3 in this range; the next derivation points at the cubic part.
