# t259: SU(3) flux sectors with ten times the statistics (pre-registered 2026-11-30)

Method: as t258 (thermodynamic integration, 12 Gauss-Legendre points, beta 5.7), with 10000 measured sweeps after 300 per chain, L = 6 and 8 only, 16 processes on the Ohio c7i.4xlarge, hard stop 4 hours. Chosen over the snake after a local precision check (record §427). In confinement the physical twist ratios are 1 up to terms of order exp(-sigma L^2) (about e^-11 at L = 8), so the test is whether the measurement resolves ln r1 = ln r2 = 0 well enough to separate the sectors.
Prior knowledge, disclosed: t258 at 1000 sweeps (errors 0.4 to 0.9 on ln r; ln r1 consistent with 0; ln r2 = -1.3 +- 0.7 at L = 8).

- P1 (control, precision): the error on ln r1 at L = 8 is below 0.2.
- P2 (control): R(magnetic) > 0.7 at L = 8.
- P3 (control): R(electric) < 0.2 at L = 8.
- P4 (real, the aether): R(dyonic) < 0.2 at L = 8: the laws are suppressed with the electric label, as in Z3 confinement.
- P5 (real): R(dyonic) <= R(electric) + 0.1 at L = 8.
