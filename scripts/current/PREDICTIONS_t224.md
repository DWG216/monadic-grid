# PREDICTIONS t224: hearing by shared tones, no grid (item 1 of the mechanics plan)

Registered 2026-11-29, committed before t224_no_grid.py is written or run.

Why, from the ground. Monads are unextended. The t143 to t223 worlds put voices on a 12 x 12 grid and let each hear only its neighbours: space placed before the voices write it. The record has no place in it. Its cross term between two voices at a shared tone is sqrt(p q) cos(phase difference), so every pair meets in the one record in proportion to the tones it shares.

Design, fixed now. 144 voices, no positions. Each voice holds the 9 tones of one family, family = index mod 3 (still chosen; item 2 removes it). Frequencies omega = W v as before. Each beat: the record at tone f is S_f = sum over voices holding f of sqrt(p) e^{i phi}; every holder hears S_f (unison turning toward arg S_f, as in t143). Chords are all 2,925 triples of distinct tones; a chord's record is the product of the three tones' unit phasors u_a u_b u_c, averaged with rate 1/tau; a voice turns its tone a toward each chord containing a, with the same gain law as t143 (sqrt of the three weights, the mean weight of the other two tones' holders). Listening, capacity growth and the release are t143's. Settings as t222: T = 600, tau = 100, will 0.2, eta = 0, release 300; seeds 45000 to 45009. Locked: R > 0.8.

P0 [M, real test, the climb is new without the grid]: in at least 8 of 10 worlds the median focus sum p^2 is at least 0.9 at the end.
P1 [M, derived consequence, t223's law]: once the will is released every unit phasor u_f advances by omega_f exactly, so each chord's final R equals the closed form of PREDICTIONS_t223 to within 1e-9, for all 2,925 triples in all 10 worlds.
P2 [M, derived consequence]: all 45 cubic chords are locked after release in 10 of 10 worlds, and every locked non-cubic chord is one the closed form predicts.
P3 [M, built-in, stated so it is not mistaken for a finding]: the hearing between voices, h_ij = sum_f sqrt(p_if p_jf), is zero across families and within a family takes only the values set by which tones the two voices focus on. Hearing by shared tones alone gives no distance and no dimension: every voice is equally near every voice it shares a tone with.
Consequence fixed now: P0 to P2 pass, then the laws and their self-holding need no space at all; the grid was scaffolding. With P3, space is not in the hearing: it must be read from the meeting terms of the record (the score), which is the next test (t225). P0 fails, then the climb needs locality the ground has not given, and that is the question.
Disclosure: no runs of this design. Known: t222, t223 (same settings on the grid). The release law is derived (t223), so P1 and P2 check that the derivation carries over; P0 is the open question.
Gate: models of the theory of monads; public.
