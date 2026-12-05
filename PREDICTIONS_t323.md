# PREDICTIONS t323: does a ninth-power symbol from the counting step's field decide the plane?
Written and pushed before the code runs. Context (§513): the counting step's line chi_9 is heard only at lambda; its natural lift is cbrt(w) = zeta_9, so its pairing with the prime's line could carry a ninth-power residue symbol at pi. t271 tested only cubic residues of 2, 3, 5, 7 (none decides).
Data: the 1592 primes p = 1 mod 9 below 100000; rank 2 exactly for the 482 that divide V_{(p-1)/3}(0) (t276; 481 with explicit points).
Symbols at pi (a prime of Z[w] over p, the one with pi = 2 mod 3 normalisation): s_w = w^((p-1)/9) (equivalently p mod 27), s_3 = 3^((p-1)/9) mod p, s_lambda = lambda^((p-1)/9) mod pi.
- P1: the rank-2 share is the same (within 0.05 of the overall 0.30) for each value of s_w (p mod 27 in {1, 10, 19}).
- P2: the same for each value of s_3 (3 a ninth power or not, by class).
- P3: the same for each value of s_lambda.
Prior: I expect all three to pass (no local symbol decides, as with t271); a failure would mean the counting step's lift carries part of the pairing.
