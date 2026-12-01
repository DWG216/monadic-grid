# PREDICTIONS t263: SU(3) flux sectors at three grains, box held near 1.0 fm
Written and pushed before the run. Prior knowledge: t258 to t261 (beta 5.7, L = 6, 8, 10: magnetic free, electric and laws suppressed; quoted errors were too small by about 1.8, fixed here by binning). Smoke test at L = 4 with 30 sweeps only, to check the code (numbers meaningless).
Purpose: the first look at the continuum direction. The grain shrinks (lattice spacing about 0.17, 0.12, 0.09 fm) while the box stays about 1.0 fm.
Run: t263_grains.py, (L, beta) = (6, 5.7), (8, 5.85), (11, 6.0); 8 Gauss points, r1 and r2; hot starts; 1000 thermalisation sweeps and 10000 measured per chain; binning errors. Rented c7i.4xlarge, us-east-2, about 3 hours, about $2.20.
- P1: R(magnetic) > 0.7 at all three grains.
- P2: R(electric) < 0.2 at all three grains.
- P3: R(dyonic, the laws) < 0.2 at all three grains.
- P4: binned error on ln r1 below 0.3 at all three grains.
- P5: the electric label does not come free as the grain shrinks: R(electric) at beta 6.0 is at most R(electric) at beta 5.7 plus 0.15.
