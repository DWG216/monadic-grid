# t255: Z3 flux sectors by thermodynamic integration, rented machine (pre-registered 2026-11-30)

Method (replaces t247's twist Metropolis, which failed to sample): Z3 Wilson action -beta sum cos(2 pi P/3) in four dimensions; the twisted plaquettes (one stack of L^2 in plane (0,1); for r2 also one in plane (2,3)) are interpolated by lambda in [0, 1], and ln r = -integral <dS/dlambda> d lambda (12-point Gauss-Legendre, one chain per point, 3000 measured sweeps after 500). Using the lattice symmetries, R(electric) = (1 - r1)/(1 + 2 r1), R(magnetic) = (r1 + 2 r2)/(1 + 2 r1), R(dyonic) = (r1 - r2)/(1 + 2 r1). L = 6, 8, 10, 12; beta = 0.4 (confined in t247) and 1.2 (deconfined). One c7i.8xlarge, 32 processes, hard stop at 6 hours. Script scripts/current/t255_flux_ti.py.
Prior knowledge, disclosed: t247's pilot (phases separate; sampling failed); a local smoke test at L = 4 with 60 sweeps gave R_e = 0.005, R_m = 1.06 at beta 0.4 and R_e = 0.92, R_m = 0.027 at beta 1.2. The symmetry reduction makes the two dyonic directions equal by construction, so "laws" here means the dyonic sector as a whole.

- P1 (control, confined, beta 0.4): R(electric) < 0.1 at L = 12 and R(magnetic) > 0.9 at every L >= 8.
- P2 (control, deconfined, beta 1.2): R(magnetic) < 0.1 at every L >= 8 and falls with L; R(electric) > 0.9 at every L >= 8.
- P3 (real): in the confined phase R(dyonic) < 0.1 at L = 12 and its magnitude falls with L from 6 to 12.
- P4 (real, the aether): in the confined phase at L = 12 the dyonic sector costs like a label: |R(dyonic)| <= 2 |R(electric)| + 0.01 (the laws are suppressed at least as strongly as the electric label, not freed like the magnetic one).
- P5 (real): in the deconfined phase, ln r2 / ln r1 lies between 1.6 and 2.4 at L = 12 (two independent twists cost about twice one).

## Scoring (2026-11-30), t255_local_results.log (L = 6, 8 here) and t255_aws_results.log (L = 8, 10, 12, c7i.4xlarge in us-east-2, 30 min)
Reproducibility: the L = 8 chains run here and on AWS (same seeds) give identical numbers.
Ran in us-east-2 with 16 cores (the account's guardrail allows that region only), not one 32-core machine in us-east-1; the registered settings were otherwise unchanged.
- P1 PASS: confined, R(electric) at L = 12 is 0.018 (< 0.1); R(magnetic) = 0.973, 1.003, 1.053 at L = 8, 10, 12 (> 0.9).
- P2 FAIL: deconfined, R(magnetic) = 0.334 at L = 8. The beta = 1.2 numbers are erratic (ln r1 = -1.02, +0.007, +20.5, -116.7 at L = 6, 8, 10, 12; a positive ln r1 is impossible for a twist cost): the lambda integration is not reversible in the ordered phase (the twisted sheet cannot move by local updates, so each chain sits in whichever sector it fell into). This is a method failure, not a measurement.
- P3 FAIL as worded: R(dyonic) at L = 12 is -0.035 (< 0.1), but |R(dyonic)| = 0.016, 0.018, 0.0005, 0.035 at L = 6 to 12 does not fall monotonically; all are zero within errors (about 0.02 to 0.05).
- P4 PASS: |R(dyonic)| = 0.035 <= 2 |R(electric)| + 0.01 = 0.045 at L = 12.
- P5 FAIL: ln r2 / ln r1 = 0.55 at L = 12 (unreliable, as under P2).
Read off: the confined phase is measured cleanly at every size from 6 to 12: the magnetic label is free (R = 1 within errors), and the electric label and the laws are both suppressed to zero within errors. In confinement the laws cost what the electric label costs. The deconfined phase needs a different method (replica exchange across lambda, or the snake algorithm of de Forcrand) before it can be scored.
Cost: about 35 minutes of c7i.4xlarge (about $0.45).
