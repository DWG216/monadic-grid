# t250: Millington's two Aethers on a golden shell model of Navier-Stokes (pre-registered 2026-11-30)

Setting. The Sabra shell model (L'vov et al. 1998) of the Navier-Stokes cascade: du_n/dt = i(a k_{n+1} u_{n+2} u*_{n+1} + b k_n u_{n+1} u*_{n-1} - c k_{n-1} u_{n-1} u_{n-2}) - nu k_n^2 u_n, no forcing. Golden shells k_n = phi^n, so k_n + k_{n+1} = k_{n+2}: the triad rule of the cascade is Fibonacci's recursion. Inviscid quadratic invariants: energy sum |u_n|^2 (a + b + c = 0) and a second one, sum z^n |u_n|^2 with z = a/c.
Millington's laminar (advancing) and turbulent (reversing) Aethers, put on this model:
- 3D type: a = 1, b = -1/phi^2, c = -1/phi, z = -phi = psi^(-1): the second invariant (helicity) weights the shells by the reversing Binet mode, signs alternating.
- 2D type: a = 1, b = -(1 + 1/phi^2), c = 1/phi^2, z = phi^2 = k_n^2: the second invariant (enstrophy) weights them by the advancing mode squared, all positive.
Prior knowledge, disclosed: viscous Sabra is globally regular (Constantin, Levant, Titi); real 2D Navier-Stokes is globally regular because enstrophy is conserved and positive; 3D has only helicity, which is not sign-definite. I have not run this model.

Runs: 26 shells, nu = 1e-7, unforced, energy initially in shells 0-3 (seed 250), t in [0, 40], scipy RK45 rtol 1e-9.
- P1 (exact, inviscid check nu = 0, t in [0, 2]): both types conserve energy and their own second invariant to relative 1e-6.
- P2 (computed): 2D type: enstrophy sum k_n^2 |u_n|^2 never exceeds its initial value (ratio <= 1.0001).
- P3 (real): 3D type: enstrophy peaks above 100 times its initial value.
- P4 (real): the energy-weighted mean shell index rises in the 3D type (forward cascade) and falls in the 2D type (inverse cascade) between t = 0 and the 3D enstrophy peak.
- P5 (real, Millington): in the 3D type at the enstrophy peak, the helicity carried by shells above 10 sums to less than 10% of the energy-weighted helicity scale sum phi^n |u_n|^2 there: the reversing strand's alternating signs cancel where the energy has gone, so it holds nothing back.
Reading registered in advance: smoothness in 2D is the advancing strand's positive invariant; in 3D the only second invariant is the reversing strand's, which cancels itself in the small scales. The unforced question is whether anything beyond the two invariants holds the advancing cascade.

## Scoring (2026-11-30), t250_run1.log; post hoc t250_posthoc.log
- P1 FAIL as worded: energy conserved in both types (drift 2e-9, 1e-11), 2D enstrophy conserved (2e-11), but the 3D helicity drift was 1.9e-4 at the registered tolerance. Post hoc (labelled): the drift falls to 2e-6 at rtol 1e-13 and is 3e-11 of the scale sum: integration error amplified by the weights phi^25, not a broken invariant. H(0) = -sqrt5 exactly for the initial data.
- P2 PASS: 2D enstrophy never above its initial value.
- P3 PASS: 3D enstrophy peaks at 1.6e7 times its initial value at t = 1.99. Caveat: at the peak the spectrum is flat to the last shell (no dissipative fall-off), so 26 shells under-resolve nu = 1e-7; the peak value is set by truncation.
- P4 PASS: mean shell 1.50 to 4.48 in 3D (forward), 1.50 to 0.94 in 2D (inverse).
- P5 FAIL: the helicity in shells above 10 is 0.159 of the scale sum, not below 0.1; the reversing strand cancels itself only partly in the small scales.
Read off: on golden shells the cascade's triad rule is Fibonacci's recursion; the 2D model's second invariant is the advancing strand squared (k_n^2, positive), which pins the energy to large scales and keeps the run smooth; the 3D model's is the reversing strand (-phi)^n = psi^(-n), signed, and the energy runs forward by seven orders of enstrophy in two time units. The reversing strand cancels much of itself where the energy goes, but not to the registered 10%.
