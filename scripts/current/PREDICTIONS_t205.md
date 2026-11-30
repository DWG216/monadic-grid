# PREDICTIONS t205: balanced chords on Fermat fourfolds; where the known bodies stop

Registered 2026-11-29, committed before t205_fermat_chords.py is written or run.

Context (§368). From the ground: a Hodge class is a rational, phase-blind count (exact); sufficient reason asks that each has a reason, ending in bodies (open premise). On Fermat varieties this is computable.

Setup [exact, standard: Shioda]. X = Fermat hypersurface x₀^d + … + x_(n+1)^d = 0, n even. Its primitive middle cohomology splits into characters a = (a₀, …, a_(n+1)), 1 ≤ a_i ≤ d − 1, Σ a_i ≡ 0 mod d. For t coprime to d write |ta| = Σ (t a_i mod d). The character is a rational Hodge class (a chord balanced under every twist) iff |ta| = (n/2 + 1) d for every such t. Call this set B_d^n.
Known bodies, fixed now:
- a pair block (a_i, a_j) with a_i + a_j = d (from linear subspaces; B_d^0);
- a four-block in B_d^2 (algebraic on Fermat surfaces by the Lefschetz (1,1) theorem);
and products of these (Shioda's inductive structure). A chord in B_d^4 is reached by known bodies if its six entries split into three pair blocks, or one pair block plus one four-block in B_d^2.

P0 [M, validation]: Picard numbers of Fermat surfaces, ρ = 1 + |B_d^2|: 7, 20, 37, 86 for d = 3, 4, 5, 6.
P1 [M, strong form]: for every d from 3 to 24, every chord in B_d^4 is reached by known bodies.
P2 [report]: for each d, |B_d^4| and the number of chords not reached; the prime factors of the d where any occur.
Consequence fixed now: P1 passes, then for these degrees every balanced chord's chain of reasons ends in bodies already known (the §368 premise holds here). P1 fails, then the chords not reached are listed: they are exactly where the premise needs bodies not yet built here. That is a fail of the strong form only; it does not decide the Hodge conjecture, since other cycles may exist (as constructed by Aoki and others).
Disclosure: no computation done. Recalled before registering, possibly imprecise: Picard numbers 7, 20, 37, 86 (used in P0); Shioda's results that the Hodge conjecture holds for Fermat varieties of prime degree and degree 4; that classes not reached by pairs exist for some composite d (Aoki); and two 2026 preprints seen today in a search (Fermat fourfolds of odd degree up to 199; "residual gap classes" in even degree up to 250). So P1 is expected to fail for some even d. This is a census more than a test of the grid; it maps where the premise of §368 must be met.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t205_run1.log)
- P0 PASS: ρ = 7, 20, 37, 86 for d = 3, 4, 5, 6.
- P1 FAIL as registered: chords not reached by pairs or pair + four-block occur for d = 6, 8, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24 (all composite; none for prime d, d = 4 or d = 9). Example d = 6: (1, 1, 4, 4, 4, 4).
- P2 (report): counts per d in the log; the d with gaps have a prime factor 2, 3 or 5 shared with another factor (d composite, d ≠ 4, 9).
Design fault, recorded: the registered list of known bodies omitted Shioda's inductive structure in its 3 + 3 form (the rational map from X_d² × X_d² to X_d⁴: a six-chord S + T with S + (u) and T + (d − u) both in B_d², so algebraic by Lefschetz on each factor). This is a standard construction, known before registering; leaving it out was an error, not a choice.
Post hoc, unscored: with the 3 + 3 form added, every chord in B_d⁴ is reached for every d from 3 to 24. Not new mathematics; it reproduces what the inductive structure gives in this range.
Verdict: P1's fail stands as scored. What the run shows: for Fermat fourfolds up to degree 24, every twist-balanced chord's reason ends in bodies already known (pairs and surface classes): consistent with the §368 premise, not a derivation of it.
