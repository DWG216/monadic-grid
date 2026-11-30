# t248: the cube-sum problem on the aether (pre-registered 2026-11-30)

Prior knowledge, disclosed: Burungale and Tian (arXiv 2609.14893, September 2026) prove Sylvester's conjecture (every prime p = 4, 7, 8 mod 9 is a sum of two rational cubes); their key object, the "division boundary", lives in the lambda-torsion E[lambda], lambda = 1 - w, of the CM curve, and the curve X^3 + Y^3 = pZ^3 is 3-isogenous to E_p. It is standard that complex multiplication by w on the Fermat cubic acts on its 3-torsion with (1 - w)^2 = -3w, hence nilpotently mod 3. 17 = (18/7)^3 + (-1/7)^3 is in their introduction. I have not computed any of the items below.

Setting: the 9 flexes of x^3 + y^3 + z^3 = 0 are the aether plane (t238). W = the CM automorphism (x, y, z) to (x, y, wz). T = the Witten counting step of t246, [[1,1],[0,1]], which fixes the electric label and cycles magnetic, dyonic (1,1), dyonic (1,2).

- P1 (exact): W permutes the 9 flexes as an affine map of AG(2,3) of order 3 that fixes exactly 3 flexes (the line z = 0) and whose linear part L satisfies (L - 1)^2 = 0, L != 1 (a transvection).
- P2 (exact): L is conjugate in SL(2,3) to T or to T^-1, i.e. under the aether dictionary W is the counting step: it fixes one direction and cycles the other three, which are one label and both laws.
- P3 (exact): the fixed direction of W is the direction of the coordinate triangle xyz = 0 (the three lines x = 0, y = 0, z = 0 are parallel in the plane).
- P4 (exact): for the twist X^3 + Y^3 = pZ^3 (p = 17), the Galois element sending p^(1/3) to w p^(1/3) (over Q(w)) permutes its 9 flexes by the same permutation as W, under the labelling of flexes by (which coordinate is zero, which cube root).
- P5 (computed): a direct search a^3 + b^3 = p c^3 with |a|, |b|, c <= 3000 finds a representation for at least 5 of the 6 primes 7, 13, 17, 31, 43, 53 (all = 4, 7, 8 mod 9), and finds none for the primes 2, 5, 11, 23, 29, 41 (= 2, 5 mod 9; none can exist).
Reading registered in advance: if P1 to P4 hold, the cube-sum problem's descent operator (1 - w) is the aether's counting step, and the twist by p is that step acting through Galois; the division boundary lives on the fixed line of the counting step, the electric label in the t246 dictionary.

## Scoring (2026-11-30), t248_run1.log
- P1 PASS: W is affine on the plane, order 3, fixes exactly the three flexes on z = 0, linear part L = [[2,1],[2,0]] with (L - 1)^2 = 0 and L != 1.
- P2 PASS: L has determinant 1 and is conjugate in SL(2,3) to T (not to T^-1).
- P3 PASS: the lines x = 0, y = 0, z = 0 are three parallel lines of the plane, and W fixes exactly their direction.
- P4 FAIL as worded: the Galois element p^(1/3) to w p^(1/3) acts on the twisted flexes as W^-1, not W (same fixed line, inverse step); the other generator (to w^2 p^(1/3)) gives W. The registration fixed the generator, so it fails.
- P5 FAIL as worded, premise error: the search found all six primes 4, 7, 8 mod 9 (7, 13, 17, 31, 43, 53; 53 needs 1872^3 - 1819^3 = 53 * 217^3), and none of 5, 11, 23, 29, 41, but it found 2 = 1^3 + 1^3. Sylvester's exclusion is for primes p = 2, 5 mod 9 other than 2 (the point comes from torsion); I listed 2 wrongly.
Read off: the descent operator 1 - w of the cube-sum problem is the aether's counting step: it fixes one line (the coordinate triangle direction, where the lambda-torsion and the division boundary live) and cycles the other label and both laws; cubic twisting by p is the same step acting through Galois.
