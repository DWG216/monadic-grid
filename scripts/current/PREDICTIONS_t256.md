# t256: the deconfined phase by the snake algorithm (pre-registered 2026-11-30)

Method: de Forcrand and Pepe's snake: Z(twist)/Z(0) is the product over the L^2 stack plaquettes of Z_{k+1}/Z_k = <exp(-dS_{k+1})>_k, twisting one plaquette at a time (a single-plaquette observable in each ensemble, so no sector has to be crossed); r2 continues the snake through the (2,3) stack with the (0,1) stack fully twisted. Z3 Wilson action, beta = 1.2, cold start, 1000 measured sweeps after 200 per ensemble. L = 6 here; L = 8, 10, 12 on the stopped c7i.4xlarge in us-east-2 (16 processes, hard stop 3 hours). R formulas as in t255.
Prior knowledge, disclosed: t255 (confined phase clean; deconfined integration failed); a smoke test at L = 4 with 200 sweeps gave ln r1 = -28.73, ln r2 = -57.53, ln r1 / L^2 = -1.795 (close to the bare plaquette cost 1.5 beta = 1.8).

- P1 (control): ln r1 < 0 at every L and |ln r1| grows with L.
- P2 (control): R(magnetic) < 0.1 and R(electric) > 0.9 at every L >= 6.
- P3 (real): ln r2 / ln r1 lies in [1.9, 2.1] at L = 12 (two independent twists cost twice one).
- P4 (real): ln r1 / L^2 lies in [-1.8, -1.2] at every L, and its values at L = 8 and 12 differ by less than 10% (an area law: the twist costs a tension times the area).
- P5 (real, the aether): in the deconfined phase the laws are suppressed at least as strongly as the magnetic label: |R(dyonic)| <= R(magnetic) at L = 12.
