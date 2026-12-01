# PREDICTIONS t264: the finest grain redone (beta 6.0, L = 10)
Written and pushed before the run. Prior knowledge: t263 (beta 5.7 L 6 and 5.85 L 8 valid: R_m 0.85, 0.86; R_e -0.03, 0.12; R_d 0.09, 0.01; binned errors on ln r1 0.19, 0.30); its beta 6.0, L = 11 point is void (odd-L checkerboard bug, now refused by the code).
Run: t263_grains.py with (L, beta) = (10, 6.0), box about 0.93 fm at spacing about 0.093 fm; 8 Gauss points, r1 and r2; hot starts; 1000 + 10000 sweeps; binning errors. Same machine, about 1.5 h, about $1.10.
- P1: R(magnetic) > 0.7.
- P2: R(electric) < 0.2.
- P3: R(dyonic, the laws) < 0.2.
- P4: binned error on ln r1 below 0.4.
- P5: R(electric) at beta 6.0 is at most R(electric) at beta 5.7 plus 0.15 (that is, at most 0.12).
- P6: the mean plaquette is within 0.006 of 0.5937 (the bug check; the twisted stack lowers it by a few thousandths).

## Scoring (2026-12-01), t264_aws_results.log (83 minutes, about $1.00)
- P1 PASS: R(magnetic) = 1.20.
- P2 PASS: R(electric) = 0.05.
- P3 PASS: R(laws) = -0.12.
- P4 PASS: binned error on ln r1 = 0.29.
- P5 PASS: R(electric) 0.05 <= 0.12.
- P6 PASS: plaquette 0.5921, 0.0016 below 0.5937 (the twisted stack accounts for about that).
With t263: at spacings 0.17, 0.12 and 0.09 fm, box held near 1.0 fm, the magnetic label is free (0.85, 0.86, 1.20), the electric label suppressed (-0.03, 0.12, 0.05) and the laws suppressed (0.09, 0.01, -0.12). The confined pattern holds across a factor of two in grain.
