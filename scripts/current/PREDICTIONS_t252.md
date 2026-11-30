# t252: the cube-sum descent over Q(w) (pre-registered 2026-11-30)

Setting. E_B: y^2 = x^3 - 432p^2 (isomorphic to X^3 + Y^3 = pZ^3), with the 3-isogeny from E_A: y^2 = x^3 + 16p^2 (t249). The other descent map sends (x, y) to y - 12p sqrt(-3) in K*/K*^3, K = Q(w), landing in elements of norm a rational cube supported on the primes over 2, 3, p. In K = Q(w) (class number 1, units +-w^k, -1 a cube) the candidates are: <w> when p = 2 mod 3 (p and 2 inert, lambda = 1 - w has norm 3), and <w, pi pibar^2> when p = 1 mod 3, p = pi pibar. For alpha a candidate, write alpha (s + t w)^3 = A(s, t) + B(s, t) w; the torsor is C_alpha: B(s, t) + 24p z^3 = 0. S'(p) = the candidates with C_alpha locally solvable at 2, 3, p and at every prime below 60 (Hensel-certified tree search); s' = dim over F3.
Prior knowledge, disclosed: t249 (rational side = torsion only, s = 1) and t251 (analytic ranks: 0 for p = 2, 5 mod 9; 1 for 4, 7, 8; for p = 1 mod 9: 2 for the seven cube sums, 0 for the other five). With s = 1, 3^(r+1) = |E_B/phi E_A| |E_A/phihat E_B| gives s' = r + dim Sha[phi]. I have not computed S'(p) for any p.

- P1 (control): w and pi pibar^2 give integral binary cubic forms B; the torsor for alpha = 1 has the visible point (s, t, z) = (1, 0, 0) and passes every local test.
- P2 (real): s' equals the analytic rank of t251 for every prime 5 <= p < 400 (Sha[phi] trivial throughout).
- P3 (real, the aether): for p = 2 mod 3, w lies in S'(p) exactly when p = 8 mod 9: the unit of the counting step carries the rank.
- P4 (real): for p = 4, 7 mod 9 (p = 1 mod 3, rank 1), S'(p) has order 3, and its generator is never w itself.
Reading registered in advance: the rank of x^3 + y^3 = p lives on the Q(w) side; where p is inert it is carried by w, the counting step's unit.

## Scoring (2026-11-30), t252_run1.log + t252_run1b.log (76 primes, 5 <= p < 400)
Implementation note: the first launch used (pi pibar^2)^2 without reducing mod cubes, so its p-adic test for that class was not run on a cube-free form (groups came out unclosed); it was stopped after p = 71, kept as t252_run0_aborted.log, and the candidates were replaced by cube-free representatives w^i pi^j pibar^(2j mod 3) before the scored run. The run hit its time limit after p = 367; the last five primes were run separately (t252_run1b.log). Every S'(p) is closed under products.
- P1 PASS: alpha = 1 passes every local test for every p.
- P2 FAIL: s' equals the analytic rank for 71 of 76 primes; the five exceptions are exactly the primes = 1 mod 9 with L(1) != 0 (73, 109, 181, 199, 307), where s' = 2 but the rank is 0.
- P3 PASS: for p = 2 mod 3, w lies in S'(p) exactly when p = 8 mod 9 (every 8 mod 9 prime yes; every 2, 5 mod 9 prime no).
- P4 PASS: for p = 4, 7 mod 9, S'(p) has order 3 and its generator always involves pi pibar^2 (never w alone).
Read off (post hoc, labelled): the five P2 exceptions are where Sha[phi] has order 9. t251 found 9 L p^(1/3)/Omega0 = 3^4 for exactly these primes against 3^2 elsewhere: the extra 3^2 on the analytic side is the order-9 Sha found here on the descent side. The two sides agree on all 76 primes. Correction to t251's scoring note: the count is 76 primes (5 <= p < 400), not 78.
