# PREDICTIONS t234: the climb from the balanced zero (white)

Registered 2026-11-30, committed before t234_balanced_start.py is written or run.

Ground. The start the ground gives (record §397–§398): every tone held by every voice equally (white), phases spread so that every tone sums to zero (the balanced zero), and no two voices alike (identity of indiscernibles). The record is additive, listening filters (multiplies). Question: does the filtering, from this start, write regions with a place (t227: a region's 27 trace chords in one phase)? From arbitrary random starts: whole record never placed (0 of 10), a region placed in 1 of 10.
Design, fixed now. t225's dynamics, M = 159 (53 voices per family, 53 prime), T = 600, tau = 100, will 0.2, eta 0, release 300. Start: perceptions uniform (1/9), capacity 0.1, partners uniform; voice k of a family (k = 0 to 52) has phase 2 pi k (m + 1)/53 on its tone m (m = 0 to 8). Since 53 is prime, every tone's phases are spread evenly over its 53 holders, so every tone sums to zero exactly, and no two voices share a phase pattern. Keys from seeds 51000 to 51009. Place: t227's fit and null (500 draws, 95th percentile); hub regions as in t227 (top partner with at least 10 voices).
P1 [M, real test]: median focus at least 0.5 at the end in at least 8 of 10 keys (the climb runs from the balanced zero).
P2 [M, real test]: the whole record is placed above its null in at least 5 of 10 keys.
P3 [M, real test]: at least one hub region is placed above its null in at least 5 of 10 keys.
Consequence fixed now: P1 with P2 or P3, then from the ground's start the filtering writes places: the score gets regions in tune with themselves, as it does not from arbitrary starts. P1 alone, then the climb runs but places need more than the start. P1 fails, then the balanced zero is itself held by the derived rules, and the climb needs something the start does not give.
Disclosure: no runs of this design. The start is an exact balance for each tone's sum; whether the rules leave it is unknown.
Gate: models of the theory of monads; public.

## Scoring (2026-11-30), t234_run1.log (run as t234_part_a.log, t234_part_b.log, joined)
Start check: every tone's sum at the start is at most 2e-14 (the balanced zero holds exactly).
- P1 PASS: median focus at least 0.5 in 10 of 10 (0.64 to 0.97).
- P2 FAIL: the whole record placed above its null in 0 of 10 (F 0.79 to 0.96, nulls 0.86 to 0.98).
- P3 FAIL: no hub region placed above its null in any key (0 of 10; 25 regions, every one below).
Read off: once voices focus, a region sounds only a few of the 27 tones with weight, and a fit to a few tones is easy for random phases too, so the null rises (0.86 to 0.99): too few tones to fix a place against chance. A place needs a region sounding all 27 tones with its chords in one phase.
Verdict as fixed: the climb runs from the balanced zero; places need more than the start.
