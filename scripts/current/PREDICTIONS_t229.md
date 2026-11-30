# PREDICTIONS t229: the link as a forward transform

Registered 2026-11-30, committed before t227_t229_bodies.py is written or run.

Corpus and ground. "the frequency mind mathematically links to the spacetime body and interacts with it via forward and inverse Fourier transforms" (corpus 0539d22d). The body is a region of the score written by many voices; the linked voice writes only the link and sets its strength. The forward transform of a region onto a voice is the overlap of the region's joint record with the voice's own tones: L_iG = |sum over i's tones of sqrt(p_if) e^{-i phi_if} S_G,f| / (sqrt(sum p_if) sqrt(sum over those tones |S_G,f|^2)), with i left out of G. It is 1 when the region sounds the voice's own tones in its own phases.
Design, fixed now. Same runs and hub groups as t227 (seeds 46000 to 46009). For each voice, the region with the largest L_iG among the hub groups. Null: the same with hub-group labels shuffled among voices (200 shuffles).
P1 [M, real test]: in at least 8 of 10 runs, the share of voices whose largest L_iG is with their own hub group exceeds the null's 95th percentile.
P2 [M, real test]: in at least 8 of 10 runs, the median of L_iG with the own group is at least 0.8.
Consequence fixed now: both pass, then where a voice attends and where the forward transform of a region matches it are the same thing: the link is the forward transform, read from the record alone. Either fails, then attention (q) and the transform part ways in these runs, and the link needs regions with places (t227), which these runs may lack.
Disclosure: no runs of this design. Attention q is written by listening to what partners add to a voice's chords, which is close to this overlap, so P1 is partly built into the dynamics; P2 is the stronger test. Will's strength is not tested here.
Gate: models of the theory of monads; public.

## Scoring (2026-11-30), t227_t229_run1.log
- P1 PASS: own region has the largest forward transform for 56% to 96% of voices, above the shuffled null's 95th percentile (33% to 63%) in 9 of 10 runs; the tenth (46004) has one region only, so no comparison.
- P2 PASS: median overlap with the own region 0.84 to 0.997, at least 0.8 in 10 of 10.
Verdict as fixed: where a voice attends and where a region's forward transform matches its tones are the same: the link is the forward transform, read from the record alone. Caveats as disclosed: P1 is partly built into partner listening; the regions linked to are not placed (t227), so these are links to regions without a place yet. Will's strength not tested.
