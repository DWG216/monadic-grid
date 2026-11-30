# t249: the 3-isogeny Selmer group of the cube-sum curve (pre-registered 2026-11-30)

Setting. E_p: y^2 = x^3 + 16p^2 (Burungale and Tian's E_p rescaled) has the rational 3-torsion (0, +-4p), the kernel of a 3-isogeny to the cube-sum curve X^3 + Y^3 = pZ^3. Descent map (x, y) to y - 4p in Q*/Q*^3. Its torsors are the diagonal cubics C_u: u s^3 - u^2 t^3 + 8p r^3 = 0. S(p) = the set of u in <2, 3, p> mod cubes with C_u locally solvable at 2, 3, p (other primes have good reduction and the reals always have points); s = dim over F3. Local test: exact valuation rules away from 3 (distinct valuations mod 3: insoluble; one coefficient divisible: a cubic-residue condition), and at 3 a search mod 3^7 with a Hensel certificate.
Prior knowledge, disclosed: 3-descent bounds rank E_p by 0 for p = 2, 5 mod 9, by 1 for p = 4, 7, 8 mod 9, by 2 for p = 1 mod 9 (Selmer, Satge); I do not know how this splits between the two isogeny Selmer groups, and I have not computed S(p) for any p.

- P1 (control): u = p and p^2 lie in S(p) for every p (image of the torsion), and S(p) is closed under products.
- P2 (control): no u with a factor 2 (not a cube) lies in S(p): 2 is a prime of good reduction for the cube-sum curve.
- P3 (real): s = 1 for every prime p = 2, 5 mod 9 with 5 <= p < 400.
- P4 (real): for p = 4, 7, 8 mod 9 below 400, s takes a single value within each of the three classes.
- P5 (real): for p = 1 mod 9 below 400, s = 2 exactly when 3 is a cube mod p, and s = 1 otherwise.
Reading registered in advance: any u beyond <p> is a power of 3 times a power of p; the extra Selmer class, where there is one, is carried by 3, the aether's characteristic.

## Scoring (2026-11-30), t249_run1.log (78 primes, 5 <= p < 400)
- P1 PASS: u = p, p^2 in S(p) for all p; S(p) closed under products.
- P2 PASS: no factor 2 survives.
- P3 PASS: s = 1 for all 28 primes = 2, 5 mod 9.
- P4 PASS: s = 1 in every class 4, 7, 8 mod 9 (36 primes).
- P5 FAIL: s = 1 for all 12 primes = 1 mod 9, whether or not 3 is a cube mod p.
- The registered reading fails: no u carrying 3 (or 2) ever survives. Post hoc, the reason is structural and exact: C_u has coefficients u, u^2, 8p, so for u = 2^i 3^j p^k with i or j nonzero the valuations at 2 or 3 are (i, 2i, 0) or (j, 2j, 0) mod 3, pairwise distinct, so C_u has no 2-adic or 3-adic point. Hence S(p) = <p> for every prime p: P3 and P4 pass for this reason, not by arithmetic of p.
Read off: on the rational side the Selmer group is only the torsion image, for every p. Every rank (1 for p = 4, 7, 8 mod 9 by Burungale and Tian, up to 2 for p = 1 mod 9) is carried by the dual isogeny, whose descent lands in Q(w)*/Q(w)*^3: the field of the Fermat cubic's complex multiplication, where the counting step acts (t248). The cube-sum problem's arithmetic is entirely on the counting step's side.
