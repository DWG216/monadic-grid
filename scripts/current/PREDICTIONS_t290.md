# PREDICTIONS t290: dimers on the torus by four twisted Pfaffians (the Z2 twist plane)
Written and pushed before the code runs. Prior knowledge: Kasteleyn (1961): perfect matchings of a planar graph = |Pf| of a Kasteleyn-oriented skew matrix; on the torus, a combination of four Pfaffians, one per choice of periodic or antiperiodic boundary in each direction.
Run: L x M square-lattice tori, L, M even in {2, 4, 6}, with at least one of them 4 or more; brute-force count of perfect matchings; the four Pfaffians Pf_ab (a, b in {0, 1}: twist of the horizontal and vertical boundary).
- P1: on every torus the count equals (s_00 Pf_00 + s_01 Pf_01 + s_10 Pf_10 + s_11 Pf_11)/2 with exactly one sign opposite to the other three, and the same sign pattern on all tori (up to the overall sign convention of each Pfaffian, fixed by taking Pf_ab of a fixed orientation).
- P2: no single Pfaffian (in absolute value) equals the count on any torus with L, M >= 4: the torus needs the twist plane.
Standing: computed (a known theorem in grid terms).
