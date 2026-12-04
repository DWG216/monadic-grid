# PREDICTIONS t300: antiparallel tubes through reconnection, 256^3 on the rented machine
Written and pushed before the code runs. From t299: weak tubes (circulation 1) at 128^3 moved the Euler front by 1.13 per golden step up to t = 6.8, before reconnection. Viscous damping: 0.382 per golden step. Taylor-Green: 0.88. Shell models: 0.65.
Run: same code as t299 at 256^3 (scipy FFT with 16 workers), tubes three times stronger (circulation 3, core 0.35, centres 1.0 apart, displacement 0.4 cos x), inviscid, to t = 15 or until the energy above phi^9 (76) arrives. Arrival interpolated in log fraction, K = phi^(m/2), m = 10 to 18. Maximum vorticity printed every 0.5 time units.
Prior knowledge (disclosed): Kerr (1993) reported singular-looking growth near reconnection; later resolved studies (Hou and Li 2006; Kerr 2013 and others) found strong but non-singular growth. I have not computed golden-shell arrival times through reconnection.
- P1: every per-golden-step ratio (product of two successive half-step ratios) stays above the viscous 0.382: the front never approaches the viscous rate.
- P2: the smallest per-golden-step ratio is below Taylor-Green's 0.88: reconnection steepens the front at some stage, unlike t299's approach phase.
- P3: the maximum vorticity grows by less than a factor 20 from t = 0 to the last arrival.
- P4: energy conserved to 1e-4 relative.
Standing: computed (one grid; resolution judged by the dealiased spectrum's tail at the end, reported).
