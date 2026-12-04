# PREDICTIONS t291: how long are the yes-certificates for cube sums?
Written and pushed before the run. A rational point on x^3 + y^3 = p is a yes-certificate; its size is set by its height. For the rank-2 primes p = 1 mod 9 below 100000 found by PARI (t268, t277), compute generators (ellrank, then ellsaturation if needed) and canonical heights (ellheight) and the regulator, on the rented machine.
- P1: the fitted slope of log(regulator) against log p is below 1 (regulators grow slower than p).
- P2: for at least 90% of these primes the smaller generator's canonical height is below 2 log p (yes-certificates of size polynomial in log p, so short).
- P3: the no-certificate (L-series with about 7.6 sqrt(27) p terms) is longer than the yes-certificate's digit count for every prime (by computation of both sizes).
Standing: computed.
