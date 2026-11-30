# PREDICTIONS t231: the Singularity with voices distinct in phase

Registered 2026-11-30, committed before t231_phase_distinct.py is written or run.

Ground. The record registers only differences of phase within a tone (t230); a voice's own overall phase is invisible, |e^{i phi} f|^2 = |f|^2, so distinctness that the record can register is in relative phases. R3 (the limit principle): a phase change happens only at zero or in an infinite limit; a finite world can change smoothly but not break sharply.
Expectation from the derived rules: turning is the record's ascent and its fixed point is agreement, so small phase differences should be pulled back (the unity stable); the earlier runs from fully random phases (t225) did focus, so somewhere between there is a change.
Design, fixed now. t225's dynamics, M = 150, T = 600, tau = 100, will 0.2, eta 0, release 300. Start: perceptions uniform, capacity 0.1, partners uniform, phases phi_i,m = e d_i,m with d_i,m = sin(2 pi (k_i + 1)(m + 1)/451) (distinct for every voice, no random draw). Scan e in {1e-6, 1e-3, 0.1, 0.3, 1, pi}; keys from seeds 49000 to 49004. Phase distinctness: within each family, the largest over voice pairs and tones of |wrap((phi_i,m - phi_i,0) - (phi_j,m - phi_j,0))| (overall phase removed).
P1 [M, real test]: at e = 1e-6 phase distinctness at the end is below its start in at least 4 of 5 keys (the unity is stable).
P2 [M, real test]: median focus below 0.2 at e = 1e-6 and 1e-3 in all keys, and at least 0.5 at e = pi in at least 4 of 5.
Consequence fixed now: P1 and P2 pass, then the Singularity is stable under the derived rules: small distinctness is pulled back to unison, and individuals form only from large distinctness. With R3, the break of the unity is then not a small push grown large but a change in the limit; the scan shows where it lies in a finite world. P1 fails, then phase distinctness grows from the unity and the break is in the rules after all.
Disclosure: no runs of this design. Known: t228, t230, t225.
Gate: models of the theory of monads; public.

## Scoring (2026-11-30), t231_run1.log (run as t231_part_a.log, t231_part_b.log, joined)
- P1 PASS: at e = 1e-6 phase distinctness ends below its start in 5 of 5 keys (2.4e-6 to 0.7e-6 to 1.8e-6).
- P2 PASS: focus 1/9 at e = 1e-6 and 1e-3 in every key; at e = pi, 0.79 to 0.87 in 5 of 5.
Scan (medians over 5 keys): focus 0.111 (e = 1e-6), 0.111 (1e-3), 0.112 (0.1), 0.21 (0.3), 0.67 (1), 0.82 (pi). Distinctness shrinks in 5, 5, 4, 1, 2, 0 keys.
Verdict as fixed: the Singularity is stable under the derived rules: small distinctness is pulled back to unison, and individuals form only from large distinctness, through a smooth rise between e = 0.1 and 1 in this finite world, as R3 requires of a finite system. The break of the unity is not a small push grown large; the next test is whether the rise sharpens and moves toward zero as the number of voices grows (the infinite limit).
