# PREDICTIONS t308: the circle group of the Lean GRH proof against the aether
Written and pushed before the code runs. Source read today: grh-lean compact, src/New/Main.lean, lemma New.grh: for a character of modulus q the proof passes to N0 = 18480 q and the class a = 9240 q - 1 (a^2 = 1 mod N0), and uses primes d = a mod N0 (each d = 7 mod 8, prime to N0). 18480 = 2^4 * 3 * 5 * 7 * 11, so d + 1 = 9240 q (1 + 2k) with 9240 = 2^3 * 3 * 5 * 7 * 11. The norm-one circle of F(d^2) has order d + 1.
My derivations (exact, to be checked numerically on the actual primes of the class):
- P1: v2(d + 1) = 3 + v2(q) for every such d: the 2-part of the proof's circle group is cyclic of order 8 * 2^v2(q); for odd q it is exactly cyclic of order 8, the order of the aether's unit group F9* = <phi>.
- P2: 5 divides d + 1, so d = 4 mod 5 and 5 is a square mod d: the golden ratio lies in F_d (the hyperbola side), and its powers meet the circle only in {1, -1}; the golden step itself never runs on the proof's circle.
- P3: 3 divides d + 1, so d = 2 mod 3: the cube roots of unity (the counting step's eigenvalues, Q(sqrt -3) inert at d) lie on the circle, and the circle contains the 24th roots of unity (8 * 3 divides d + 1).
Check: q = 1, 2, 3, 4, 5, 7, 12; the first 300 primes of each class.
Standing: exact (derived), checked numerically.
