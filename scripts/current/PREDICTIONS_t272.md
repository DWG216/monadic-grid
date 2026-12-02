# PREDICTIONS t272: the choosing rule as a closed form in p
Written and pushed before the code runs. Prior knowledge: Rodriguez Villegas and Zagier (1995; Cohen, Number Theory I, p. 378; OEIS A166243/A166246) give polynomials V_n(x): V_{-1} = 0, V_0 = 1, V_{n+1} = (8x^3 - 1) V_n' - (16n + 3) x^2 V_n - 4n(2n - 1) x V_{n-1}, and state that for p = 1 mod 9, L(E_p, 1) = 0 exactly when p divides V_{(p-1)/3}(0). Not yet checked by us.
Our side (t265, t268-t270, §439, §446): on the plane <chi_9, chi_p> the Cassels-Tate pairing is zero exactly when rank is 2 (all four lines carry points) and non-degenerate exactly when rank is 0 (the whole plane is commas). So if the criterion holds, the pairing <chi_9, chi_p> vanishes exactly when p divides V_{(p-1)/3}(0): a closed form in p for the choosing rule.
Run: V_n mod p by the recurrence, for all 372 primes p = 1 mod 9 below 20000; compare with the proved ranks.
- P1: V_1 = -3x^2 and V_2 = 2x + 9x^4 (code check).
- P2: for all 372 primes, p divides V_{(p-1)/3}(0) exactly when rank is 2 (129 primes); no exceptions.
