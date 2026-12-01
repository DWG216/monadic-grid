# PREDICTIONS t263: SU(3) flux sectors at three grains, box held near 1.0 fm
Written and pushed before the run. Prior knowledge: t258 to t261 (beta 5.7, L = 6, 8, 10: magnetic free, electric and laws suppressed; quoted errors were too small by about 1.8, fixed here by binning). Smoke test at L = 4 with 30 sweeps only, to check the code (numbers meaningless).
Purpose: the first look at the continuum direction. The grain shrinks (lattice spacing about 0.17, 0.12, 0.09 fm) while the box stays about 1.0 fm.
Run: t263_grains.py, (L, beta) = (6, 5.7), (8, 5.85), (11, 6.0); 8 Gauss points, r1 and r2; hot starts; 1000 thermalisation sweeps and 10000 measured per chain; binning errors. Rented c7i.4xlarge, us-east-2, about 3 hours, about $2.20.
- P1: R(magnetic) > 0.7 at all three grains.
- P2: R(electric) < 0.2 at all three grains.
- P3: R(dyonic, the laws) < 0.2 at all three grains.
- P4: binned error on ln r1 below 0.3 at all three grains.
- P5: the electric label does not come free as the grain shrinks: R(electric) at beta 6.0 is at most R(electric) at beta 5.7 plus 0.15.

## Scoring (2026-12-01), t263_aws_results.log (2.9 h, about $2.10)
- P1 FAIL: R(magnetic) = 0.85, 0.86, 0.53; the finest grain (beta 6.0, L = 11) is below 0.7.
- P2 PASS: R(electric) = -0.03, 0.12, -0.08.
- P3 FAIL: R(laws) = 0.09, 0.01, 0.28; the finest grain is above 0.2.
- P4 FAIL: binned errors on ln r1 = 0.19, 0.30, 0.36; the finest grain is above 0.3.
- P5 PASS: R(electric) does not rise as the grain shrinks (-0.08 at beta 6.0 against -0.03 at 5.7).
Read off: the electric label stays suppressed at all three grains. The finest grain's R(magnetic) and R(laws) are set by ln r2 = -1.20 +- 0.61 (2 sigma from 0) with the largest errors of the run, so at beta 6.0 the magnetic/law split is not resolved: statistics-limited (P4 fails there).
Post hoc concern, labelled: the mean plaquettes (0.5437, 0.5724, 0.5823) sit 1 to 2% below the standard values (about 0.549, 0.575, 0.594), most at beta 6.0, although t258 reproduced 0.5947 at beta 6.0, L = 8 from a cold start. The twisted stack is too small to account for this (0.14% of plaquettes at L = 11). Possible incomplete thermalisation from hot starts at L = 11 or a fault in the hot start; the beta 6.0 numbers are not interpreted until the plaquette is checked (per-chain plaquettes, cold against hot, at L = 11).

## Post hoc finding (2026-12-01): the beta 6.0 point is void
The plaquette concern traced to a bug: su3_lattice.py updates links in a two-colour checkerboard, which is valid only for even L on a periodic lattice; with odd L, sites across the boundary share a colour and are updated together. Check (scratch /tmp/plaqcheck3.py, beta 6.0, cold start, 300 sweeps): L = 5 gives 0.5689, L = 6 gives 0.5955, L = 7 gives 0.5783 (standard 0.594). Hot starts are fine (L = 6: 0.5952 cold, 0.5955 hot). So the L = 11 numbers are void, and P1, P3, P4 at beta 6.0 are scored against a faulty run, not against the physics. Every earlier SU(3) run used even L (t258 to t261) and is unaffected. Fix: Lattice now refuses odd L. Redo at beta 6.0 with even L (L = 10, box about 0.93 fm).
