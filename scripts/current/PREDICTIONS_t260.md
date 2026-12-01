# PREDICTIONS t260: SU(3) flux sectors in a larger box (L = 10)
Written and pushed before any L = 10 code runs. Prior knowledge: t258 and t259 (L = 6, 8 at beta 5.7). At L = 8, ln r1 = -0.41 +- 0.18 (2.3 sigma from 0), so R_e = 0.14; at L = 6, ln r1 is consistent with 0.

Run: t258_su3_flux.py, L = 10 (box about 1.7 fm), beta 5.7, 8 Gauss points per kind (16 chains, one per core, one wave), 19000 sweeps after 300 thermalisation. Same machine (c7i.4xlarge, us-east-2). Expected time about 2.7 h, cost about $2.

Sizing: errors at L = 6 and 8 scale about as L^0.5 at fixed total sweeps; 8 points x 19000 sweeps is chosen to give about 0.18 on ln r1 at L = 10.

- P1: error on ln r1 at L = 10 below 0.22.
- P2: R(magnetic) > 0.7.
- P3: R(electric) < 0.2.
- P4: R(dyonic) < 0.2.
- P5: the L = 8 offset is not a growing effect: |ln r1| at L = 10 is below twice its error (consistent with 0).

## Scoring (2026-12-01), t260_aws_results.log (2.3 h on the c7i.4xlarge, about $1.70)
- P1 FAIL: error on ln r1 is 0.26, above 0.22. My sizing was wrong: dropping from 12 to 8 Gauss points cost more than the extra sweeps bought.
- P2 PASS: R(magnetic) = 1.12.
- P3 PASS: R(electric) = 0.13.
- P4 PASS: R(dyonic) = -0.13.
- P5 PASS on the wording: ln r1 = -0.37 +- 0.26, under twice its error (1.4 sigma). But the central value did not move toward 0: L = 8 gave -0.41 +- 0.18, L = 10 gives -0.37 +- 0.26. Their weighted mean is -0.39 +- 0.15 (2.7 sigma). The pass comes from the larger error, not from the offset going away.

Post hoc (not pre-registered): an offset that does not shrink with the box does not look like a physical magnetic cost, which in confinement should fall off quickly with L. A likely cause is the method: near lambda = 1 the twisted ensemble has to move its centre vortex around, and a local heat bath may do that slowly, which would bias the integrand. This is untested. The confined pattern itself (magnetic free, electric and laws suppressed) holds at L = 6, 8, 10.
