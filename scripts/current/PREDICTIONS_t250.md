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
