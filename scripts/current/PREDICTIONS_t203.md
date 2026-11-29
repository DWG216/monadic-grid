# PREDICTIONS t203: mutual locking of stars that share a sky

Registered 2026-11-28, committed before t203_locking.py is written and before the literature search for the sample.

Context. t201 (no held beat) and t202 (no phrase pulse in the rests) failed. §363 separates hearing from command: command would impose a clock; hearing predicts that voices which can hear each other fall into step. This tests that.

Derivation [S].
1. Two stars bound in one system share most of their record: the same birth cloud, the same age, each other's light and pull for billions of years. Each voice hears the other more than any third.
2. Hearing locks by tuning, not by order: the two cycles settle on a simple ratio, as two players settle on a common pulse. Simple means p:q with p, q ≤ 3, so the ratio of the longer to the shorter cycle is near 1, 3/2, 2 or 3.
3. Without hearing, the ratio falls anywhere; the two stars differ in mass, and each dynamo sets its own period.

Sample, fixed now: every binary or multiple system in which activity cycles have been published for two components, found by literature search after this file is pushed. For each component the first published primary cycle period with its error is used; if no error is quoted, 10%. Systems are listed in the log with their sources.
Window: a ratio counts as locked if it lies within its combined 1σ fractional error (at least 3%) of 1, 3/2, 2 or 3. Chance: the probability of the same window under a ratio log-uniform on [1, 4], computed per pair.

P1 [M]: the number of locked pairs exceeds chance at p < 0.05 (Poisson-binomial from the per-pair chances).
P2 [M]: at least half the pairs are locked.
Disclosure: no computation done. Recalled before registering, possibly wrong: 61 Cyg A ≈ 7.3 yr and B ≈ 11.7 yr (ratio ≈ 1.6); α Cen A ≈ 19 yr and B ≈ 8 yr (ratio ≈ 2.4). These two alone would not pass. The sample may be too small to pass at all; that is accepted in advance.
Consequence fixed now: P1 passes, then stars in one system tune to each other, hearing without command. P1 fails, then this sample does not show it; kept as scored.
Gate: statement about nature; public.

## Scoring (2026-11-28), run 1 (t203_run1.log)
Sample found after registration (four systems): 61 Cyg A/B 7.3 / 11.7 yr (Baliunas et al. 1995); α Cen A/B 12–15 yr (Robrade et al. 2012) / ~9 yr (Ayres 2009); ζ Ret ~4.2 yr (Flores et al. 2021) / ~10 yr (Flores et al. 2018); Gl 375 A/B ~800 d in both, in phase (Díaz et al. 2007).
- Ratios: 1.60, 1.50, 2.38, 1.00. Locked: 61 Cyg (near 3/2), α Cen (3/2), Gl 375 (1:1). Not locked: ζ Ret.
- P1 FAIL: 3 locked against 2.71 expected by chance, p = 0.61.
- P2 PASS: 3 of 4.
Verdict as fixed in advance: P1 fails; this sample does not show locking beyond chance. Kept as scored.
Design fault, recorded: with 10% default errors the windows cover two thirds of the ratio range, so chance alone locks most pairs; the test had almost no power. That was knowable at registration and was missed. P2 passing means little for the same reason.
Noted, not counted: later α Cen values (A ~19 yr, B 8.1 yr, Ayres 2014) give 2.35, not locked. Gl 375 is a 1.9-day pair, tidally coupled, where a shared cycle has an ordinary cause.
What a test with power needs: cycle periods to a few percent, which needs several cycles per star; only the Sun has that now.
