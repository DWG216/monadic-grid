# PREDICTIONS t201: a held beat in the Sun's cycle

Registered 2026-11-28, committed before t201_held_beat.py is written and before the cycle data are fetched.

Derivation [S].
1. A star's ruling voice hears its own coherent record (§175, §261, §362). Will chooses strength, never direction, so the voice cannot push the cycle anywhere; it can only hold the beat it already has.
2. A held beat is a clock with jitter: each minimum lands at t_n = t_0 + nP + τ_n, with τ_n independent. Cycle lengths are then L_n = P + τ_n − τ_{n−1}, and a short cycle is followed by a long one (catching up). Without a held beat the phase walks: L_n = P + ψ_n, with no memory.
3. The general case mixes both: L_n = P + ψ_n + τ_n − τ_{n−1}. The lag-1 autocorrelation of the lengths is ρ₁ = −σ_τ² / (σ_ψ² + 2σ_τ²), which runs from 0 (pure walk) to −1/2 (pure held beat). Sufficient reason: if a voice holds the beat, the held part should carry at least half the jitter variance, so ρ₁ ≤ −1/4.
4. The cumulative phase drift tells the two apart over the whole record: for a held beat, the residuals of t_n about the best-fit line stay bounded; for a walk they grow as √n. Dicke's ratio measures this (clock tends to 1/2, walk grows as N/15).

Data, fixed now: SILSO (Royal Observatory of Belgium) table of solar cycle minima from the 13-month smoothed sunspot number, cycles 1 to 25 (epochs 1755 to 2019, 25 minima, 24 lengths). Fetched after this file is pushed.
Disclosure: no computation done. Known before registering: Dicke (1978) favoured a clock on the maxima since 1705; Weisshaar, Cameron and Schüssler (2023) reject synchronization at 95% on 28 sunspot cycles. I do not know ρ₁ for the minima.

P1 [M]: ρ₁ < 0, with the 1σ error (1/√24) excluding zero: ρ₁ < −0.20.
P2 [M]: ρ₁ ≤ −1/4 (the held part carries at least half the jitter).
P3 [M]: Dicke's ratio on the 25 minima lies closer to the clock expectation (0.46 at N = 25) than to the walk expectation (1.65 at N = 25), measured on a log scale.
P4 [pending, not scored now]: the same test on stars in the sky other than the Sun, once any has ten or more recorded cycles. Prediction fixed now: the stars whose voices hear more (longer lives, steadier ringing) show ρ₁ nearer −1/2.
Consequence fixed now: P1 to P3 pass, then the Sun's cycle carries a held beat, as a ruling voice would. If they fail, this record does not show one; absence of evidence in 24 cycles is not evidence of absence, and the result is kept as scored.
Gate: statement about nature; public.

## Scoring (2026-11-28), run 1 (t201_run1.log)
Data fetched after registration: SILSO cycle minima, cycles 1 to 25. Mean length 11.035 yr, sd 1.156 yr.
- P1 FAIL: ρ₁ = +0.115 (1σ = 0.204); needed < −0.20. The lengths show no catch-up.
- P2 FAIL: ρ₁ = +0.115; needed ≤ −0.25.
- P3 FAIL: Dicke's ratio = 2.22, against clock 0.46 and walk 1.65; closer to the walk.
- Monte Carlo (20,000 runs, same mean and spread): a pure held beat gives ρ₁ ≥ +0.115 in none of the runs; a walk gives it in 21%.
- P4 pending.
Verdict as fixed in advance: on the minima since 1755 this record does not show a held beat; the phase walks. Kept as scored. Noted, not used: Dicke worked on maxima back to 1705; cycle 4 (13.6 yr) is where a lost cycle has been argued. Neither changes the score. What remains open is P4, and whether a ruling voice's hearing shows in some other feature than the phase of minima.
