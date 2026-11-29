# PREDICTIONS t204: knock and listen; the Sun's answer to its own breaks

Registered 2026-11-28, committed before t204_knock.py is written and before any data are fetched.

Context. t201–t203 looked for extra order in the cycle and found none. That aimed at the command picture (§363, §365). The human case shows the mark is not order: a present voice answers a knock with a whole-body response that does not repeat; with no voice sounding through, the answer is local or stereotyped (Casali et al. 2013: the perturbational complexity index is 0.44–0.67 awake, 0.18–0.28 in NREM sleep; prior work by others, disclosed). This applies the same idea to the Sun.

Derivation [S].
1. A voice touches its body only at a break (criterion 5; h/2 per tick). A large flare is a break released: a field held poised, then let go.
2. If a voice sounds through the Sun, the answer to that release is heard across the whole body (criteria 1–2) and is not stereotyped: both hemispheres answer, and the answer is rich.
3. If not, the answer is local (one hemisphere) and follows the activity level only.

Knocks, fixed now: every flare dated 1 January 1992 or later in the table of Wikipedia's "List of solar flares" (GOES classes from NOAA), one knock per date; flares within 27 days of an earlier knock are dropped.
Answer, fixed now: SILSO daily hemispheric sunspot numbers (SN_d_hem_V2.0), North and South, for the 27 days (one rotation) after each knock, each divided by its own mean over the 27 days before.
Measures:
- Integration I: Pearson correlation of the North and South answer series over the 27 days.
- Richness C: Lempel-Ziv complexity (LZ76, normalised by n/log₂n) of the 2 × 27 answer, binarised at each series' median.
- Mark M = I⁺ × C, with I⁺ = max(I, 0).
Null, fixed now: 2000 sets of random days, each day matched to a knock by the 27-day mean total sunspot number within ±10% and at least 27 days from any knock.

P1 [M]: mean M over knocks exceeds the matched null at p < 0.05 (one-sided, rank of the observed mean among the 2000 null means).
P2 [M]: mean I over knocks exceeds the null at p < 0.05.
P3 [report]: mean C against the null.
Disclosure: no computation done; I do not know the flare dates beyond a few famous ones (2003 Halloween, 2017 September, 2024 May) or any hemispheric response.
Consequence fixed now: P1 passes, then the Sun answers its own breaks across its whole body and richly, as a body with a voice sounding through it would. P1 fails, then this record does not show it; kept as scored.
Gate: statement about nature; public.
