# t253: what decides rank 2 against hidden commas for p = 1 mod 9 (pre-registered 2026-11-30)

Setting. For p = 1 mod 9 the Q(w)-side Selmer group is the full 9 (t252): rank 2 (L(1) = 0) on the cube sums, Sha[phi] of order 9 (L(1) != 0) otherwise. In-sample below 400: rank 2 at 19, 37, 127, 163, 271, 379, 397; hidden commas at 73, 109, 181, 199, 307.
Method. a_q for X^3 + Y^3 = pZ^3 from the cubic Jacobi sum: for q = 1 mod 3, a_q = -2 Re(chibar(p) J(chi, chi)) (derived from counting cube classes; a_q = 0 for q = 2 mod 3 and for q = 3, p). L(1) by the t251 series with N = 27p^2, eps = +1. Out of sample: all primes p = 1 mod 9 with 400 < p < 2000.
Prior knowledge, disclosed: from t249's log I have already seen that "3 is a cube mod p" does not separate the two groups (it holds at 73, 271, 307 and fails at the rest), so I do not register it. I have not computed whether 2 is a cube mod any of these p, nor any L-value above 400.

- P1 (control): the Jacobi formula matches direct point counts for every q < 500 at p = 19 and p = 73.
- P2 (control): the new L-values agree with t251 to 1e-8 for every p < 400.
- P3 (real, in-sample): L(1) = 0 exactly when 2 is a cube mod p (Gauss: p = x^2 + 27y^2), on all 12 primes below 400.
- P4 (real, out-of-sample): whatever P3 finds, the same statement holds on every p = 1 mod 9 in (400, 2000).
- P5 (real): the share of p = 1 mod 9 in (400, 2000) with L(1) = 0 lies between 0.3 and 0.8.
Reading registered in advance: if P3 and P4 hold, the split between a second rational point and order-9 hidden commas is set by the prime 2, the other hand's prime, in the aether's degree 3.

## Scoring (2026-11-30), t253_run1.log; post hoc t253_posthoc.log
- P1 PASS: the Jacobi-sum formula matches direct point counts for every q < 500 at p = 19 and 73.
- P2 PASS: L-values agree with t251 to 1e-8 below 400 (t-independence to 3e-15 throughout).
- P3 FAIL: "2 is a cube mod p" does not decide the split (in-sample it neither matches nor anti-matches).
- P4 NOT APPLICABLE as registered (no in-sample law survived); out of sample "zero iff 2 a cube" also fails.
- P5 PASS: 15 of 35 primes = 1 mod 9 in (400, 2000) have L(1) = 0 (share 0.429).
Post hoc (labelled): by the cubic characters of 2 and 3 the zero counts are 11/21, 4/13, 6/11, 1/2: no character of 2 or 3 decides it. But every p = 1 mod 9 with L(1) != 0 (25 of 47 below 2000) has 9R = 3^4 times 1 or 4: the 3-part of the hidden commas is 9 every time, never 1. With t252's full Selmer group of 9, for p = 1 mod 9 the curve has either two independent points or order-9 hidden commas, nothing between: the descent's two dimensions are always filled, by points or by commas.
