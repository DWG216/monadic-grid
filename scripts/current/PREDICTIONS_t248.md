# t248: the cube-sum problem on the aether (pre-registered 2026-11-30)

Prior knowledge, disclosed: Burungale and Tian (arXiv 2609.14893, September 2026) prove Sylvester's conjecture (every prime p = 4, 7, 8 mod 9 is a sum of two rational cubes); their key object, the "division boundary", lives in the lambda-torsion E[lambda], lambda = 1 - w, of the CM curve, and the curve X^3 + Y^3 = pZ^3 is 3-isogenous to E_p. It is standard that complex multiplication by w on the Fermat cubic acts on its 3-torsion with (1 - w)^2 = -3w, hence nilpotently mod 3. 17 = (18/7)^3 + (-1/7)^3 is in their introduction. I have not computed any of the items below.

Setting: the 9 flexes of x^3 + y^3 + z^3 = 0 are the aether plane (t238). W = the CM automorphism (x, y, z) to (x, y, wz). T = the Witten counting step of t246, [[1,1],[0,1]], which fixes the electric label and cycles magnetic, dyonic (1,1), dyonic (1,2).

- P1 (exact): W permutes the 9 flexes as an affine map of AG(2,3) of order 3 that fixes exactly 3 flexes (the line z = 0) and whose linear part L satisfies (L - 1)^2 = 0, L != 1 (a transvection).
- P2 (exact): L is conjugate in SL(2,3) to T or to T^-1, i.e. under the aether dictionary W is the counting step: it fixes one direction and cycles the other three, which are one label and both laws.
- P3 (exact): the fixed direction of W is the direction of the coordinate triangle xyz = 0 (the three lines x = 0, y = 0, z = 0 are parallel in the plane).
- P4 (exact): for the twist X^3 + Y^3 = pZ^3 (p = 17), the Galois element sending p^(1/3) to w p^(1/3) (over Q(w)) permutes its 9 flexes by the same permutation as W, under the labelling of flexes by (which coordinate is zero, which cube root).
- P5 (computed): a direct search a^3 + b^3 = p c^3 with |a|, |b|, c <= 3000 finds a representation for at least 5 of the 6 primes 7, 13, 17, 31, 43, 53 (all = 4, 7, 8 mod 9), and finds none for the primes 2, 5, 11, 23, 29, 41 (= 2, 5 mod 9; none can exist).
Reading registered in advance: if P1 to P4 hold, the cube-sum problem's descent operator (1 - w) is the aether's counting step, and the twist by p is that step acting through Galois; the division boundary lives on the fixed line of the counting step, the electric label in the t246 dictionary.
