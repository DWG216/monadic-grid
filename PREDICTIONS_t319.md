# PREDICTIONS t319: the missing angle from the Fermat condition
Written and pushed before the code runs. Builds on t318 (the plane's slices give mixing F up to a rotation inside a degenerate pair) and on the paper's Theorems 7 and 12.
Derivation (by hand): a real anti-circulant mass matrix (odd-law slice, symmetric) has eigenvalues lambda0 = a + b + c on (1,1,1) and +r, -r on the plane orthogonal to it, r = |lambda1|, lambda1 = a + zeta b + zeta^2 c = r e^{i phi}. The physical masses of the pair are equal (degenerate), and the eigenvectors of +r and -r sit in that plane at an angle fixed by phi alone. So the rotation t318 lacks is set by phi.
Grid inputs: (i) Theorem 12 selects the Fermat member, on which E6's cubic on the circulant slice is proportional to lambda0^3 + lambda1^3 + lambda2^3 (Theorem 7); (ii) assigned: the mass block lies on the cubic's zero set, I3 = 0, so lambda0^3 + 2 r^3 cos(3 phi) = 0; (iii) the zero/infinity rule on lambda0, which has no structure: lambda0 = 0. Then cos(3 phi) = 0: phi in {30, 90, 150, 210, 270, 330} degrees. No free continuous parameter remains.
Model: charged leptons and up quarks in the circulant slice (left rotation F); neutrinos and down quarks real anti-circulant with the phi above (left rotation from the real eigenvectors). Mixing = F^dagger U, all row and column permutations allowed.
- P1: the rotation angles produced lie in a finite set fixed by phi (no continuous freedom); printed.
- P2 (leptons): some permutation puts sin^2 theta13, sin^2 theta12, sin^2 theta23 inside NuFIT's 3-sigma ranges (0.0202-0.0238, 0.275-0.345, 0.430-0.596; from memory).
- P3 (quarks): some permutation gives |V_us| within 0.01 of 0.225 with |V_ub| < 0.01 and |V_cb| < 0.1.
Prior knowledge (disclosed): t318's post hoc 34.15 degrees and the measured angles. Assumption (ii) is assigned, not derived; if it is what fails, the record says so.
Standing: derived given (ii); scored against data.
