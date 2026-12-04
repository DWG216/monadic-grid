# PREDICTIONS t301: the two mirrors at the turn (helical hands and the self-dual set)
Written and pushed before the code runs. From t300: antiparallel tubes (circulation 3) slow their front during approach and turn (0.94 per golden step) as vorticity grows. Two exact mirrors of the equations: reflection, which exchanges the left- and right-handed helical parts u+ and u- (eigenparts of curl with eigenvalues +|k| and -|k|); and the curl mirror, whose fixed set (u parallel to vorticity, Beltrami) switches the nonlinear term off.
Run: same initial data as t300 at 128^3, inviscid, to t = 2.8, local machine. At t = 0.5, 1.0, ..., 2.5 and at the end: the energy flux through K = phi^6 (17.9) split into homochiral (all three legs one hand: the part of B(u^s, u^s) = u^s x curl u^s projected onto hand s, summed over s) and heterochiral (the rest); and the mean |cos| of the angle between velocity and vorticity over points where |vorticity| exceeds half its maximum.
Prior knowledge (disclosed): helical decompositions (Waleffe 1992) and runs restricted to one hand (Biferale, Musacchio, Toschi 2012) show single-hand dynamics cascade energy backward; mixed-hand triads carry the forward cascade in standard turbulence. I have not computed this for reconnecting tubes or on golden shells.
- P1: at every sample with positive total flux through phi^6, the heterochiral share exceeds 50%.
- P2: the heterochiral share at the final sample exceeds its value at t = 0.5.
- P3: the mean |cos(u, vorticity)| in the high-vorticity region is higher at the final sample than at t = 0.5 (the peak is pushed toward the self-dual set).
- P4: the homochiral share is below 25% at every sample with positive total flux.
Standing: computed.
