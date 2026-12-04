# PREDICTIONS t296: does the cascade reach infinity in finite time? Golden shells, even against odd
Written and pushed before the code runs. From t295: the 2D-type invariant sits on an even power of the golden step (phi^2), the 3D-type on an odd power (phi^5). Zero/infinity rule: a frequency reaches infinity in finite time only with structure behind it.
Measure: inviscid golden Sabra, N shells, energy on shells 0-3 at t = 0 (unit amplitudes, fixed random phases), all others zero. t*(N) = first time the top shell holds a fraction 1e-6 of the energy (infinity if not by t = 60). If t*(N) converges as N grows, the infinite system reaches infinite frequency in finite time (inviscid blow-up); if the increments do not shrink, it does not.
Prior knowledge (disclosed): Kolmogorov scaling makes shell turnover times shrink geometrically in a forward energy cascade, so a finite arrival time is expected for 3D-type inviscid shell models; in 2D-type models energy goes to large scales and the enstrophy cascade has turnover times that do not shrink. I have not run these on golden shells. The link to parity on the plane is mine and is the claim under test only through the dichotomy.
- P1: 3D type, N = 16, 20, 24, 28, 32, 36: the increments t*(N+4) - t*(N) shrink, each ratio of successive increments below 0.8, and t*(36) - t*(32) below a tenth of t*(16).
- P2: 2D type, same N: the increments do not shrink: either some t*(N) is infinite or the mean ratio of successive increments is at least 0.8.
- P3: energy is conserved to 1e-6 relative in every run (integration check).
Standing: computed.
