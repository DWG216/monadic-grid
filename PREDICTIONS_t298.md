# PREDICTIONS t298: the real equations' front on golden shells (3D Euler, Taylor-Green)
Written and pushed before the code runs. From t296-t297: in shell and tree models the collapse front's time per golden step shrinks by 0.64-0.66 (exponent near 0.9), finite-time arrival. Exact remark: on golden shells the triangle inequality admits only Fibonacci and isosceles triads, so models on golden shells cannot hold nonlocal triads; the true 3D equations hold all of them.
Run: pseudo-spectral 3D incompressible Euler (inviscid), 2/3 dealiasing, RK4, Taylor-Green initial data, grids 64^3 and 96^3. t*(K) = first time the energy above wavenumber K reaches a fraction 1e-6, for golden K = phi^3 to phi^7 (4.2 to 29).
Prior knowledge (disclosed): Brachet et al. (1983) and later work found the analyticity strip of Taylor-Green Euler decaying exponentially at early times, which makes arrival times grow by a constant per factor in K (ratio near 1), not shrink. I have not computed it on golden shells.
- P1: the increments t*(phi^(n+1)) - t*(phi^n) at 96^3 do not shrink: every ratio of successive increments is at least 0.8 (the real front, at resolved scales, is slower than any shell-model front; no finite-time collapse visible).
- P2: 64^3 and 96^3 agree on t*(K) to 2% for K up to phi^6.
- P3: energy conserved to 1e-4 relative up to the last arrival at 96^3.
Standing: computed.
