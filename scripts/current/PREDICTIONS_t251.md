# t251: L-values of the cube-sum curves and the hidden commas (pre-registered 2026-11-30)

Setting. E_p: X^3 + Y^3 = pZ^3. a_q from point counts mod q (a_q = 0 for q = 2 mod 3 and for q = 3, p); L(E_p, 1) from the rapidly convergent series sum a_n/n (exp(-2 pi n t/sqrt N) + eps exp(-2 pi n/(t sqrt N))), with N and eps chosen as the pair that makes the value independent of t. R(p) = L(E_p, 1) p^(1/3) / Omega0, Omega0 = Gamma(1/3)^3/(2 pi sqrt3). Primes 5 <= p < 400.
Prior knowledge, disclosed: Zagier and Kramarz (1987) computed L(1, E_m) for cube sums and found the normalised values are integers times squares (the analytic Sha); the conductor is 27p^2, or 9p^2 when p = +-1 mod 9, and the root number is -1 exactly for p = 4, 7, 8 mod 9. I have not computed any value.

- P1 (control): for every p, exactly one pair (N in {9p^2, 27p^2}, eps in {+1, -1}) makes L(1) independent of t (spread < 1e-8 over t in {1, 1.1, 1.25}), and it is the pair above.
- P2 (control): L(E_p, 1) = 0 to 1e-8 for all p = 4, 7, 8 mod 9.
- P3 (real): for every p = 1, 2, 5 mod 9 with L(1) != 0, 9 R(p) is within 1e-6 of an integer.
- P4 (real): writing that integer as 3^j s with 3 not dividing s, s is a perfect square every time (the commas come in square counts).
- P5 (real): for p = 1 mod 9, L(1) = 0 exactly when p is a sum of two rational cubes found by a direct search with |a|, |b|, c <= 300 (rank 2 under BSD); otherwise L(1) != 0.
Reading registered in advance: s is the order of the hidden commas (Sha) up to the 3-part; a square count is the commas pairing off, the two hands meeting.

## Scoring (2026-11-30), t251_run1.log (78 primes, 5 <= p < 400)
- P1 FAIL: two parts of my prior were wrong. The conductor that fits is 9p^2 for p = 2, 7 mod 9 and 27p^2 for p = 1, 4, 5, 8 mod 9 (not +-1 mod 9). And where L(1) = 0 both conductors fit, so the pair is not unique there. The root numbers are as registered (-1 exactly for 4, 7, 8 mod 9).
- P2 PASS: L(1) = 0 for all 36 primes = 4, 7, 8 mod 9.
- P3 PASS: 9R(p) is within 1e-8 of an integer for all 33 primes with L(1) != 0.
- P4 FAIL as worded: 9R = 3^j s with s in {1, 4} for p = 1, 5 mod 9 but s in {2, 8} for p = 2 mod 9. Post hoc (labelled): after a factor 2 that appears exactly in class 2 mod 9 (the class whose conductor drops to 9p^2), every square part is 1 or 4. The 3-exponent is j = 4 in class 1 and j = 2 in classes 2 and 5.
- P5 PASS: for the 12 primes = 1 mod 9, L(1) = 0 exactly for the 7 that are cube sums (19, 37, 127, 163, 271, 379, 397; analytic rank 2 under BSD); the other 5 have 9R = 81.
Read off: the analytic side matches the descent side. Where the root number is -1 the value vanishes (rank 1, Burungale and Tian); for p = 1 mod 9 the value vanishes exactly on the cube sums (rank 2). Where it does not vanish, the hidden commas come as 1 or 4 = 2^2, a square every time once the class-2 factor is removed.
