# t251: L-values of the cube-sum curves and the hidden commas (pre-registered 2026-11-30)

Setting. E_p: X^3 + Y^3 = pZ^3. a_q from point counts mod q (a_q = 0 for q = 2 mod 3 and for q = 3, p); L(E_p, 1) from the rapidly convergent series sum a_n/n (exp(-2 pi n t/sqrt N) + eps exp(-2 pi n/(t sqrt N))), with N and eps chosen as the pair that makes the value independent of t. R(p) = L(E_p, 1) p^(1/3) / Omega0, Omega0 = Gamma(1/3)^3/(2 pi sqrt3). Primes 5 <= p < 400.
Prior knowledge, disclosed: Zagier and Kramarz (1987) computed L(1, E_m) for cube sums and found the normalised values are integers times squares (the analytic Sha); the conductor is 27p^2, or 9p^2 when p = +-1 mod 9, and the root number is -1 exactly for p = 4, 7, 8 mod 9. I have not computed any value.

- P1 (control): for every p, exactly one pair (N in {9p^2, 27p^2}, eps in {+1, -1}) makes L(1) independent of t (spread < 1e-8 over t in {1, 1.1, 1.25}), and it is the pair above.
- P2 (control): L(E_p, 1) = 0 to 1e-8 for all p = 4, 7, 8 mod 9.
- P3 (real): for every p = 1, 2, 5 mod 9 with L(1) != 0, 9 R(p) is within 1e-6 of an integer.
- P4 (real): writing that integer as 3^j s with 3 not dividing s, s is a perfect square every time (the commas come in square counts).
- P5 (real): for p = 1 mod 9, L(1) = 0 exactly when p is a sum of two rational cubes found by a direct search with |a|, |b|, c <= 300 (rank 2 under BSD); otherwise L(1) != 0.
Reading registered in advance: s is the order of the hidden commas (Sha) up to the 3-part; a square count is the commas pairing off, the two hands meeting.
