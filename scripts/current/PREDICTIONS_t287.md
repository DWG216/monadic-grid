# PREDICTIONS t287: the cost of quantum advantage is the negativity on the aether's plane
Written and pushed before the code runs. Prior knowledge (stated): Gottesman-Knill; Veitch, Mari, Eisert (odd d, non-negative Wigner functions are efficiently simulable); Pashayan, Wallman, Bartlett (2015): a negativity-weighted Monte Carlo estimate of an outcome probability costs about M^2/eps^2 samples, M the total negativity (sum of |W|). The Strange state (|1> - |2>)/sqrt 2 has W = -1/3 at the origin and 1/6 elsewhere (t284, private; here recomputed).
Setup: t Strange states on t qutrits; a fixed random Clifford circuit (Fourier, symmetric phase gate, SUM), each gate acting on the plane F3^(2t) as an affine symplectic map found numerically; Z measurement of qutrit 1. Estimator: sample a point from |W_in|/M, push it through the circuit's point map, return sign times M times the measurement indicator.
- P1: sum |W| of the Strange state is exactly 5/3 (mana log(5/3) per copy).
- P2: the single-sample standard deviation of the estimator grows with t at the rate of M: the fitted slope of log(sd) against t over t = 2 to 8 is log(5/3) = 0.511 within 10%.
- P3: for t = 1 to 6 the estimator mean (10^6 samples) agrees with the exact probability from the state vector within 4 standard errors.
- P4: with t stabilizer states (|0>) in place of Strange states, the estimator has no sign and its sd stays below 1 for all t (efficient, the P side of the line).
Standing of results: computed (theorems known; the measurement is ours).
