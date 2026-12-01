# PREDICTIONS t262: what picks points or commas on the full Selmer plane (p = 1 mod 9)
Written and pushed before the code runs. Context: record §434 (Yang-Mills and BSD on one plane).

Prior knowledge, disclosed:
- t252: for p = 1 mod 9 the 3-Selmer plane of x^3 + y^3 = p z^3 over Q(w) is always the full 9.
- t253 (47 primes p = 1 mod 9 below 2000): L(1) = 0 for 22 (rank 2), nonzero for 25 (Sha 3-part 9). Neither "2 is a cube mod p" nor "3 is a cube mod p" decides it.
- Derived before registering (no data): with pi = a + b w primary (a = 2 mod 3, b = 0 mod 3), p = 1 mod 9 gives (w/pi)_3 = (-1/pi)_3 = 1 and 3 = -w^2 lambda^2, so (lambda/pi)_3 = 1 exactly when 3 is a cube mod p. The lambda-symbol is therefore already refuted by t253 and is not registered. Also (pibar/pi)_3 = (n/pi)_3 with b = 3n, a symbol not yet tested.

Candidate from the plane: the mirror symbol s(p) = (pibar/pi)_3, the cubic residue of the other hand modulo the first.
- P1: s(p) decides the 47 known primes exactly: L(1) = 0 on one value set of s and nonzero on the other, with no exceptions.
- P2: (only if P1 passes) the rule is s(p) = 1 exactly when L(1) = 0 (rank 2).
- P3: the same rule holds on the new primes p = 1 mod 9 between 2000 and 3000, whose L-values are computed in this run for the first time.
Lean: P1 true, since s is the plane's own symbol for the two hands. If P1 fails, the choice is not a cubic symbol of pi alone, and the next place to look is the Cassels-Tate pairing itself (second descent).
