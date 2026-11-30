# PREDICTIONS t260: SU(3) flux sectors in a larger box (L = 10)
Written and pushed before any L = 10 code runs. Prior knowledge: t258 and t259 (L = 6, 8 at beta 5.7). At L = 8, ln r1 = -0.41 +- 0.18 (2.3 sigma from 0), so R_e = 0.14; at L = 6, ln r1 is consistent with 0.

Run: t258_su3_flux.py, L = 10 (box about 1.7 fm), beta 5.7, 8 Gauss points per kind (16 chains, one per core, one wave), 19000 sweeps after 300 thermalisation. Same machine (c7i.4xlarge, us-east-2). Expected time about 2.7 h, cost about $2.

Sizing: errors at L = 6 and 8 scale about as L^0.5 at fixed total sweeps; 8 points x 19000 sweeps is chosen to give about 0.18 on ln r1 at L = 10.

- P1: error on ln r1 at L = 10 below 0.22.
- P2: R(magnetic) > 0.7.
- P3: R(electric) < 0.2.
- P4: R(dyonic) < 0.2.
- P5: the L = 8 offset is not a growing effect: |ln r1| at L = 10 is below twice its error (consistent with 0).
