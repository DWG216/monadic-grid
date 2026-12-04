# PREDICTIONS t299: antiparallel vortex tubes, the front where blow-up was sought
Written and pushed before the code runs. From t298: Taylor-Green Euler moves its front by 0.88 per golden step (exponent 0.27); shell and tree models 0.64-0.66 (exponent 0.9); viscous damping phi^(-2) = 0.382 per golden step (exponent 2).
Run: pseudo-spectral 3D Euler, 2/3 dealiasing, RK4, at 96^3 and 128^3. Initial data: two antiparallel Gaussian vortex tubes along x (core 0.4, circulation +1 and -1, centres 1.0 apart in y), each displaced toward the other by 0.4 cos x; vorticity projected to divergence-free, velocity by Biot-Savart. Arrival t*(K) = time (interpolated in log fraction between steps, the fix for t298's P2 flaw) at which the energy above K first reaches 1e-6 of the total, for K = phi^(m/2), m = 10 to 15 (11.1 to 36.8; 96^3 to m = 14).
Prior knowledge (disclosed): Kerr (1993) reported evidence of finite-time singularity for antiparallel tubes; later, better resolved work (Hou and Li 2006, and others) found growth without blow-up. I have not computed these arrival times.
Ratios are quoted per golden step (the product of two successive half-step ratios).
- P1: the tubes' front is steeper than Taylor-Green's: the mean per-golden-step ratio at 128^3 is below 0.88.
- P2: it is still slower than viscous damping: the mean per-golden-step ratio is above 0.382.
- P3: 96^3 and 128^3 agree to 2% on t*(K) for m = 10 to 13.
- P4: energy conserved to 1e-4 relative at 128^3 up to the last arrival.
Standing: computed.
