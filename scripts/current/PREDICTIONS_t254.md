# t254: does the reversing strand's small-scale share shrink with resolution? (pre-registered 2026-11-30)

Setting: t250's golden Sabra shell model, 3D type (second invariant weights (-phi)^n, the reversing strand), unforced, same initial data (seed 250). Resolution study: N = 22, 26, 30 shells with nu chosen so the Kolmogorov shell sits 4 shells below the top: nu = phi^(-4(N-4)/3) (k_d ~ nu^(-3/4) = phi^(N-4)). Measure at the enstrophy peak: f = |H_hi| / S_hi with H_hi = sum over n > 10 of (-phi)^n |u_n|^2 and S_hi = sum over n > 10 of phi^n |u_n|^2 (t250's P5 quantity; t250 gave 0.159 at N = 26, nu = 1e-7, under-resolved).
Prior knowledge, disclosed: t250's single value 0.159; Sabra 3D helicity is known to cascade forward alongside energy (Ditlevsen and Giuliani). I have not run these resolutions.

- P1 (control): energy decays monotonically in every run (viscous, unforced); the peak spectrum falls by at least 10^2 from its maximum to the top shell (resolved).
- P2 (real): f decreases with resolution: f(22) > f(26) > f(30).
- P3 (real): f(30) < 0.10 (the 10% registered in t250 is reached once resolved).
Reading registered in advance: if P2 and P3 hold, the reversing strand cancels itself in the small scales more completely the more scales there are: its invariant holds back nothing where the cascade goes, which is why 3D has no positive second invariant to cap it.
