# PREDICTIONS t275: what the polynomial variable x is, and the fate of the cusp claim
Written and pushed before the code runs. Derivation (§452): t274 makes eta = F^(1/2) g_0 with g_0 = V_0 = 1, so F = eta^2, and the V_{n-1} coefficient (Zagier's E4/F^4 term) is proportional to x, so x is proportional to E4/eta^8 = j^(1/3) (Weber's gamma_2). Fixing 8 x^3 - 1 to vanish where d x/d tau does (j = 1728) gives x = j^(1/3)/24, so 8x^3 - 1 = (j - 1728)/1728. Consequence: the roots of 8x^3 - 1 are the three points over j = 1728 (the order-2 elliptic points, tau = i and its images), and x = infinity is the cusp. §450's statement that they are cusps of X(3) is then false and is withdrawn.
Test: Maass-Shimura Taylor coefficients c_n = delta^n eta(tau0) at tau0 = i (x = 12/24 = 1/2) and tau0 = 2i (j = 66^3, x = 66/24 = 11/4), scale-free ratios against V_n(x0):
- P1: at tau0 = i: c_2 c_0/c_1^2 = 25/9 and c_3 c_0^2/c_1^3 = 299/27 (20 digits).
- P2: at tau0 = 2i: c_2 c_0/c_1^2 = 12107/11979 and c_3 c_0^2/c_1^3 = 49373651/47832147 (20 digits).
- P3: at tau0 = rho the same code reproduces t274 (-38, 856).
