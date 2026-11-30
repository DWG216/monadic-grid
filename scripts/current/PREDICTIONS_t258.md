# t258: SU(3) flux sectors, the Yang-Mills group (pre-registered 2026-11-30)

Method: SU(3) Wilson action, Cabibbo-Marinari heat bath (Creutz SU(2) sampling), code su3_lattice.py (validated: <P> = 0.5947 +- 0.0006 at beta 6.0, L = 8, literature 0.5937; 0.5593 at beta 5.7, L = 4, a small-volume value). Twist by thermodynamic integration over one L^2 stack of plaquettes (factor (1 - lam) + lam e^{2 pi i/3}), 12 Gauss-Legendre points, 1000 measured sweeps after 200, beta = 5.7 (lattice spacing about 0.17 fm), L = 6, 8, 10 (boxes about 1.0, 1.4, 1.7 fm), 16 processes on the Ohio c7i.4xlarge, hard stop 3 hours. R formulas as in t255.
Prior knowledge, disclosed: t255 to t257 (the Z3 pattern); a local smoke test at L = 4 with 200 sweeps gave R_e = 0.32, R_m = 0.25, R_d = 0.22 with large errors (a 0.7 fm box is too small to confine). SU(3) confines in large boxes (string tension about (440 MeV)^2).

- P1 (control): the mean plaquette at L = 10 is within 0.01 of 0.549.
- P2 (control): R(magnetic) rises with L from 6 to 10 and exceeds 0.7 at L = 10.
- P3 (control): R(electric) falls with L from 6 to 10 and is below 0.2 at L = 10.
- P4 (real, the aether): R(dyonic) at L = 10 is below 0.2: the laws are suppressed with the electric label, as in Z3 confinement.
- P5 (real): R(dyonic) <= R(electric) + 0.05 at L = 10 (a law carries electric flux, so costs at least as much).
