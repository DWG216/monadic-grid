# t258: SU(3) flux sectors, the Yang-Mills group (pre-registered 2026-11-30)

Method: SU(3) Wilson action, Cabibbo-Marinari heat bath (Creutz SU(2) sampling), code su3_lattice.py (validated: <P> = 0.5947 +- 0.0006 at beta 6.0, L = 8, literature 0.5937; 0.5593 at beta 5.7, L = 4, a small-volume value). Twist by thermodynamic integration over one L^2 stack of plaquettes (factor (1 - lam) + lam e^{2 pi i/3}), 12 Gauss-Legendre points, 1000 measured sweeps after 200, beta = 5.7 (lattice spacing about 0.17 fm), L = 6, 8, 10 (boxes about 1.0, 1.4, 1.7 fm), 16 processes on the Ohio c7i.4xlarge, hard stop 3 hours. R formulas as in t255.
Prior knowledge, disclosed: t255 to t257 (the Z3 pattern); a local smoke test at L = 4 with 200 sweeps gave R_e = 0.32, R_m = 0.25, R_d = 0.22 with large errors (a 0.7 fm box is too small to confine). SU(3) confines in large boxes (string tension about (440 MeV)^2).

- P1 (control): the mean plaquette at L = 10 is within 0.01 of 0.549.
- P2 (control): R(magnetic) rises with L from 6 to 10 and exceeds 0.7 at L = 10.
- P3 (control): R(electric) falls with L from 6 to 10 and is below 0.2 at L = 10.
- P4 (real, the aether): R(dyonic) at L = 10 is below 0.2: the laws are suppressed with the electric label, as in Z3 confinement.
- P5 (real): R(dyonic) <= R(electric) + 0.05 at L = 10 (a law carries electric flux, so costs at least as much).

## Scoring (2026-11-30), t258_aws_results.log (21 minutes on the c7i.4xlarge)
The statistics were too low: ln r1 and ln r2 carry errors of 0.4 to 0.9 (from a twist observable summed over L^2 plaquettes with 1000 sweeps), which propagate to errors of about 0.3 to 0.8 on the R values. Every number below is consistent with the confined pattern (ln r1 = ln r2 = 0) within 2 sigma, and also with much else.
- P1 PASS: mean plaquette at L = 10 is 0.5470 (within 0.01 of 0.549; the twisted ensembles lower it slightly).
- P2 FAIL: R(magnetic) = 1.75, 0.51, 0.48 at L = 6, 8, 10 does not rise and is below 0.7 at L = 10 (errors about 0.5).
- P3 FAIL as worded: R(electric) = -0.08, -0.04, -0.17 is below 0.2 but does not fall monotonically (errors about 0.3).
- P4 FAIL: R(dyonic) = 0.35 at L = 10, above 0.2 (error about 0.4).
- P5 FAIL: R(dyonic) = 0.35 > R(electric) + 0.05 = -0.12 (within errors).
Read off: inconclusive by statistics, not by method failure: ln r1 is consistent with 0 (magnetic twist free, as confinement requires) at all three sizes; ln r2 = -1.3 and -1.6 at L = 8, 10 are 1.7 to 1.9 sigma from 0. The SU(3) measurement needs about 20 times the statistics, or the snake (single-plaquette ratios, far smaller variance), before the laws can be compared with the labels.
Cost: about 24 minutes of c7i.4xlarge (about $0.30).
