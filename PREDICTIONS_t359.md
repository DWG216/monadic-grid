# PREDICTIONS t359 (registered before running) — 2026-12-05
Record §582-§583. Explicit Gross-point (Waldspurger) form of the theta element for C_p : x^3 + y^3 = p, p = 1 mod 9, in B = (-1, -3)_Q with maximal order O = Z[w] + Z[w] j (j^2 = -1).

Formula: P_p(chi) = sum over alpha = a + b j in O with N(alpha) = |a|^2 + |b|^2 = p and b != 0 of chi(label(alpha)) phi(class of alpha mod 3O under left multiplication by the 12 units of O), where label(alpha) = a b^{-1} mod pi and chi = cubic residue symbol mod pi (pi primary, pi | p).

Fit set: the 47 primes of t337_run.log. Test set: the 137 primes of t338_amps.log (disjoint).
Procedure: solve the linear system for the Hermitian matrix Phi on residue-orbit classes, sum Phi[r,r'] N_r(p) conj(N_r'(p)) = (s1 s2)^2, on the fit set (least squares), with labels oriented as a b^{-1} and, separately, as a bbar^{-1}. Choose the orientation with the smaller fit residual.

P1 (main): with that orientation, the fitted Phi reproduces (s1 s2)^2 on all 137 test primes, with relative error < 1e-6 (exact integers).
P2: the fitted Phi has numerical rank 1 (second eigenvalue < 1e-6 of the first), i.e. a genuine phi exists.
Fail of P1 at level mod 3 means the 3-adic level of R is deeper (mod lambda^3 or mod 9); that is recorded as a fail, not adjusted after the fact.
