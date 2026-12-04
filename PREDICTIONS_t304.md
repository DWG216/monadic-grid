# PREDICTIONS t304: the time-reversal mirror (Loschmidt echo) across the tube turn
Written and pushed before the code runs. Euler is exactly time-reversible: run to T, flip u to -u, run for T more, and the initial state returns. A tiny perturbation added at the flip is amplified on the way back; the amplification A(T) = (returned error)/(perturbation) measures how sensitive the flow up to time T is. From t300-t303: the turn window t 2.5-3.0 is where the hands meet, the flow leaves the self-dual set and the pressure brake lets go.
Run: t300's tubes at 128^3, local; states saved at T = 1.5, 2.0, 2.5, 2.75, 3.0; from each, flip with a random divergence-free perturbation of relative size 1e-8 (same seed) and integrate back for T; also one unperturbed echo from T = 1.5.
Prior knowledge (disclosed): Loschmidt echoes in Euler and Navier-Stokes are standard probes of sensitivity; I have not measured them across reconnection.
- P1: A(T) increases with T at every step.
- P2: the growth rate of log A per unit T is larger on [2.5, 3.0] than on [1.5, 2.5].
- P3: the unperturbed echo from T = 1.5 returns the initial velocity to relative error below 1e-6 (the code is reversible to that precision).
Standing: computed (128^3 is near its limit at T = 3.0, stated).
