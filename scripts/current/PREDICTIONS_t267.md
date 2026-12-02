# PREDICTIONS t267: the Z3 BF count at theta = pi, exactly
Written and pushed before the code runs. Context: §435 (time reversal at theta = 0 fixes the electric and magnetic lines; at theta = pi it fixes the electric line and the law (1,1)), Gaiotto-Kapustin-Komargodski-Seiberg section 2.3 (odd N: no anomaly at theta = pi, but no single counterterm keeps time reversal at theta = 0 and theta = pi together).
Model: the Z3 two-form (BF) gauge field B in H^2(M; Z3) with the theta term weight w^(2 p q(B)), q(B) = the cup square of B and 2 = 1/2 mod 3; theta = 2 pi p, so theta = pi is p = 1/2 = 2 (mod 3). Partition function Z_p(M) = sum over B. Manifolds: the four-torus (even form, 3 hyperbolic planes) and CP^2 (odd form, q(x) = x^2). Time reversal sends p to -p (complex conjugation of Z).
- P1: on the four-torus, Z_0 = 729 and Z_1 = Z_2 = 27 (real): the torus does not see time reversal.
- P2: on CP^2, Z_1 and Z_2 are complex conjugates, purely imaginary (plus or minus i sqrt 3), so the theory at theta = pi (p = 2) is not time-reversal invariant by itself.
- P3: time reversal composed with one counting step (p to p + 1) maps p = 2 to itself only in the combination fixed by GKKS; concretely, the map p to -p + 1 has the fixed point p = 2 (mod 3), and p to -p has the fixed point p = 0, so no p is fixed by both.

## Scoring (2026-12-01), t267_run1.log
- P1 PASS: Z(T^4) = 729 at p = 0 and 27 at p = 1, 2, all real.
- P2 PASS: Z(CP^2) = -i sqrt 3 at p = 1 and +i sqrt 3 at p = 2: complex conjugates, so the theta = pi theory (p = 2) is carried to p = 1 by time reversal and is not invariant by itself.
- P3 PASS, but note: it follows from the maps as I wrote them (time reversal p to -p; with a counting step p to -p + 1), so it checks consistency with GKKS rather than testing anything new.
Read off: on the plane, theta = pi is p = 1/2 = 2 mod 3, two counting steps; time reversal keeps p = 0, time reversal with one counting step keeps p = 2, and nothing keeps both. The odd manifold CP^2 is what sees it: its count is i sqrt 3 at theta = pi and -i sqrt 3 after time reversal.
