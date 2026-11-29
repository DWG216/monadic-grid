# PREDICTIONS t198: the phase as a mirror leg, halving by family

Registered 2026-11-28, committed before t198_mirror_leg.py is written or run.

Derivation step [S] (§353 onward). The family circulant's off-diagonal b is symmetric under the hand swap only if real. Let the hand swap be broken by a second leg: the mirror family's, which enters the cycle carrying the counting phase ω = e^{2πi/3} (it is the conjugate representation, its step around the cycle comes with its Z₃ charge). Then b = u + vω, and with r = v/u the chord's phase is tan δ = (√3/2) r / (1 − r/2). Leptons, δ = 2/9: r_ℓ = 0.23078.

Pattern, found post hoc on the Huang–Zhou phases (disclosed): r_d = 0.109(6), r_u = 0.0581(9), against r_ℓ/2 = 0.1154 and r_ℓ/4 = 0.0577, i.e. r = r_ℓ · 2^{1−n} for n = 1, 2, 3. (The same halving law applied to δ itself failed in t190; here it is applied to the mirror leg's weight.) Not derived: why the weight halves with each open third.
Test on data not used for the pattern: the 2024 averages (as t195: up read at v, down at M_Z, Huang–Zhou running ratios, allowances 1% on charm and 0.5% on bottom), phases not computed before this file.

P1 [M]: r_d from the 2024 inputs lies within 2σ of r_ℓ/2 = 0.11539.
P2 [M]: r_u from the 2024 inputs lies within 2σ of r_ℓ/4 = 0.05770.
S1 [report]: the implied δ_d, δ_u.
Consequence fixed now: both pass → the three chord phases follow from one mirror-leg weight, halving with each open third; with the counts, the quark mass ratios have one remaining number, r_ℓ (that is, 2/9). Either fails → the halving in the mirror leg is not the law.
Gate: statement about nature; public.

## Scoring (2026-11-28), run 1 (t198_run1.log)
- P1 FAIL: δ_d = 0.10026 ± 0.00047, r_d = 0.10978 ± 0.00049 against r_ℓ/2 = 0.11540: z = −11.5. The 2024 errors are twelve times smaller than the ones the pattern was seen with.
- P2 PASS: δ_u = 0.05170 ± 0.00031, r_u = 0.05802 ± 0.00034 against r_ℓ/4 = 0.05770: z = +0.9.
Verdict as fixed in advance: the halving in the mirror leg is not the law; the down chord again sits off the simple value (as its meeting share did in t195), while the up chord lands on it.
