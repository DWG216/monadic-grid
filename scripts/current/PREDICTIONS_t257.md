# t257: the discrete theta of Z3 gauge theory frees a law (pre-registered 2026-11-30)

Setting. Pure Z3 lattice gauge theory has no continuous theta; its theta is discrete, p = 0, 1, 2 (theta = 2 pi p), weighting the twist sectors by exp(2 pi i p m k / 3) (the fractional topological charge m k / 3). Then Z_p(e, m) = sum_k zeta^{(e - p m) k} Z(m, k), so R_p(e, m) = R_0(e - p m, m): the counting step T applied p times (t246). Data: t255 (confined, L = 6 to 12) and t256 (deconfined).
Prior knowledge, disclosed: this is the Witten effect in its Z_N form (theta shifts electric charge by p m); the identity in P1 follows from the definition; P2 to P4 apply it to measured numbers.

- P1 (exact): R_p(e, m) = R_0(e - p m mod 3, m) for every sector and p (checked symbolically on the 9 sectors).
- P2 (computed, confined, every L from 6 to 12): at p = 1 the only sector with R > 0.9 is the law (e, m) = (1, 1), and at p = 2 it is (2, 1) (projectively the other law direction (1, 2)); the magnetic label (0, 1) has R < 0.1 at p = 1, 2.
- P3 (computed, deconfined, every L): R_p = R_0 for every p and sector to 1e-12 (only m = 0 sectors carry weight there, and they do not feel p).
- P4 (the aether): the sector freed at p = 1 is the image of the magnetic label under T, on the law diagonal of the aether plane (t246: T sends magnetic to dyonic (1,1) to dyonic (1,2) and back).
Reading registered in advance: in confinement, turning the discrete theta by one step frees a law in place of the magnetic label; the counting step is what frees a law.

## Scoring (2026-11-30), t257_run1.log
- P1 FAIL: with the registered weight exp(+2 pi i p m k/3) the identity is R_p(e, m) = R_0(e + p m, m), not e - p m: a sign error in the registration (the opposite orientation of the fractional charge gives e - p m).
- P2 FAIL as worded: at p = 1 the free sectors are (2, 1) and (1, 2), at p = 2 they are (1, 1) and (2, 2), at every L from 6 to 12, with the magnetic label at R = 0.016, 0.017, -0.001, -0.035. Two errors in the wording: the sign (p = 1 and p = 2 swapped) and counting points rather than directions ((e, m) and (2e, 2m) are the same flux direction, as (0, 1) and (0, 2) are at p = 0).
- P3 PASS: deconfined, R(1, 0) = 1.000000 and every sector unchanged at p = 1, 2.
- P4 FAIL as worded: T sends the magnetic label to (1, 1), but the sector freed at p = 1 (with this sign) is the direction (2, 1) = (1, 2), the image under T^-1; p = 2 frees the T image.
Read off: in confinement each step of the discrete theta frees one law direction in place of the magnetic label, and the two steps free the two law directions; the electric label stays confined throughout, and deconfinement ignores theta. Up to the orientation convention, the discrete theta acts as the counting step: the counting step is what frees a law. The registered predictions failed on a sign and on counting points instead of directions, not on the physics.
