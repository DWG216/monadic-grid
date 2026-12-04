# PREDICTIONS t302: the two mirrors through reconnection at 256^3 (rented machine)
Written and pushed before the code runs. From t300-t301: during approach the peak drifts toward the self-dual set (velocity parallel to vorticity) while the front slows; at the turn alignment collapses, the mixed-hand share of the cascade jumps (0.76), and the front speeds up. The 128^3 run was near its resolution limit at t = 2.8.
Run: t300's tubes (circulation 3, core 0.35) at 256^3, inviscid, rented machine (about 3 hours, about $2, confirmed by the user). Diagnostics at t = 0.5, 1.0, 1.5, then every 0.25 from t = 2.0: flux through phi^6 split into same-hand and mixed-hand parts; mean |cos(u, vorticity)| where vorticity exceeds half its maximum; max vorticity; front speed S = d/dt log(fraction of energy above phi^8), from successive samples. Stop at t = 5 or when the energy fraction above 0.8 of the dealiasing cutoff exceeds 1e-4 (resolution lost); only resolved samples are scored.
- P1: over resolved samples from t = 2.0 on, the mixed-hand share and the alignment are anticorrelated (Pearson r below 0).
- P2: among resolved samples from t = 2.25 on, the front speed is largest at or adjacent to the sample of lowest alignment.
- P3: the mixed-hand share is above 50% at every resolved sample with positive flux.
- P4: energy conserved to 1e-4 relative over the resolved run.
Standing: computed.
