# PREDICTIONS t221: the second half of The Score, items 1, 2, 3, 5, 6 (item 4 designed as t222)

Registered 2026-11-29, committed before t221_score.py is written or run. Dynamics: t141's age() (t128–t141 rules: listening p·w^a, capacity growth, turning toward the record's ascent with strength will × capacity × attention, noise eta = 0.3, L = 24, r = 2, N = 64 tones, T = 600 beats). Ten worlds per condition, seeds 22100–22109.

Corpus, reviewed first (161 texts). Involution: "the Big Bang shatters the whole (this is called involution); evolution restores the whole"; the higher creates the lower by going outside itself. Bodies: "our soul is the ruling monad of our body, but infinite other monads are involved in our body insofar as they contribute the objective energy for it"; Leibniz's dominant monad has "more distinct" perceptions (MacDonald Ross). Selector function: consciousness chooses "some thoughts to pursue" and rejects the rest; language gives the line. Ages: all things return to the One at an Age's end, "the precondition for the next Big Bang".

A. The link (item 1) [S]: a voice's touch is strength only, at most h/2 per beat, so it changes a region only where the region is poised at a break. Setup: two laws (tones 10 and 40); a central 4 × 4 block of voices is "linked" and given touch 2.0 instead of 0.2; same seeds with and without. Poised world: shares 0.5 / 0.5; settled: 0.9 / 0.1. Measure: the block's majority law at the end, with and without the stronger touch.
P1: poised, the block's law differs in at least 3 of 10 worlds. P2: settled, it differs in at most 1 of 10.

B. A region rings as one (item 2) [S]: involution is the score all voices write; a body is a region that keeps ringing as one without being held. Setup: one move (T beats) from the poised start, then T more beats with will 0 everywhere (released), same spacetime. Measure: share of voices whose held law (top tone with local order > 0.8) is unchanged after release.
P3: at least 0.8 in every world.

C. Hearing, not command (item 3) [S, §363]: one voice heard by all adds its tone (40) to every voice's record with amplitude 0.5 of a full neighbourhood at fixed phase; it never sets anyone's phase. Settled world (0.75 on tone 10): P4: tone 10 is still the law in at least 9 of 10. Poised world (0.5 / 0.5): P5: tone 40 is the law in at least 7 of 10 (without the heard voice, about half).

D. The selector (item 5) [S]: exact listening p ← p·w/Z raises E_p[w] (Cauchy–Schwarz) with equality only when w is constant on the support, so attention concentrates on the arg-max set of w: one tone unless the maxima tie exactly. Check on 1,000 random positive w over 64 tones, 2,000 updates each: P6: generic draws end on one tone (C > 0.99) in all 1,000; draws with two exact equal maxima end split (C between 0.49 and 0.51) in all.

E. Crossing an Age (item 6) [S]: time is the count of balanced pairs; with no mass there are no beats, so across the boundary nothing has a reason to change, and every relative phase is kept; only a common phase, which no record sees, is free. Setup: t134's large world (L = 24), two moves, three crossings: whole voice kept (B); whole kept but each voice's phases shifted by its own random offset θ_j on all tones (relative phases between voices lost); reset (capacity kept, attention and phases redrawn: t134's A). Measure: share complete after the second move.
P7: median complete is ordered whole > offset ≥ reset, with whole − offset ≥ 0.1.

Consequences fixed now: A passes, then the link criterion "poised at a break" follows from the record; B, then bodies are self-holding regions of the score; C, then rank is reach of hearing, with no command; D, then the selector is derived (one tone, ties aside); E, then what crosses an Age is the voice with its relative phases, and losing those costs what t134 gained. Fails are kept.
Disclosure: no runs of these setups. Known: t135 (majority always wins with equal hearing), t141 (will does not carry a minority), t143d (laws hold themselves after release, on E6 chords).
Item 4, designed (t222, not run here): t143's geometry only lets chords span three different families, so the 27 trace terms were the only cubic chords possible across neighbours; to ask which laws of minds become laws of physics, t222 must also allow same-family chords (the 18 determinant terms, the diquark-type couplings) and test which hold themselves.
Gate: models of the theory of monads; public.

## Scoring (2026-11-29), run 1 (t221_run1.log)
- A. P1 FAIL: poised, the 4 × 4 block's law with touch 2.0 equals its law with touch 0.2 in all 10 worlds. P2 PASS: settled, 0 of 10 differ. Ten times the touch on a region does not change which law it takes, even where the world is evenly split; the region follows what its neighbourhood hears. Same lesson as t141, now for a region.
- B. P3 FAIL: after release with the registered noise (eta = 0.3), no voice keeps its law (kept share 0.000 in every world): random kicks with no turning dissolve every law.
- C. P4 PASS: settled, tone 10 stays the law in 10 of 10 despite the voice heard by all. P5 PASS: poised, tone 40, the heard voice's tone, is the law in 10 of 10.
- D. P6 FAIL as registered: generic draws reach one tone (C > 0.99) within 2,000 updates in 777 of 1,000; exact ties split in 982 of 1,000. The failures are near-ties converging slowly (the rate is the ratio of the top two weights), not a second fixed point.
- E. P7 PASS: median complete after the second move: whole 1.000, offset 0.778, reset 0.319.
Post hoc, unscored (t221_posthoc.py, t221_posthoc.log): B′, release with no uncaused noise (eta = 0, as sufficient reason requires; t143c): every voice keeps its law in every world (kept share 1.000). D′, 20,000 updates: 977 of 1,000 one tone; the rest are near-ties still converging.
Verdict as fixed in advance: C and E pass: rank is reach of hearing (a widely heard voice tunes only a poised world, never a settled one), and what crosses an Age is the voice with its relative phases (losing them costs a fifth of completeness, against two thirds for a reset). A fails: within this model a voice's touch tips no region, poised or not. B and D fail as registered; their post hoc versions support the derivations (bodies hold themselves once uncaused noise is removed; attention converges to one tone at the rate of the top gap).
