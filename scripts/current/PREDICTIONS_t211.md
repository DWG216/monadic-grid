# PREDICTIONS t211: the residual chords as pieces of CM abelian varieties

Registered 2026-11-29, committed before t211_cm_pieces.py is written or run.

Setup [standard: Shioda–Katsura; Weil's Jacobi-sum Hecke characters]. The Fermat curve C_d has a Jacobian that splits, up to isogeny, into CM abelian varieties A_[x,y,z], one for each orbit of triples (x, y, z) with x + y + z ≡ 0 mod d, all nonzero, under multiplication by units and permutation. With m = d / gcd(x, y, z, d) and the triple reduced mod m, A_[x,y,z] has CM by Q(ζ_m), dimension φ(m)/2, and CM type Φ = {t in (Z/m)^* : ⟨tx⟩ + ⟨ty⟩ + ⟨tz⟩ = 1}; it is a power of a simple B of dimension φ(m) / (2|W|), W = {w : wΦ = Φ}. Through the inductive structure, a six-tone chord (a₀, …, a₅) of X_d⁴ is a piece of four curve characters chained by mediators: (a₀, a₁, u₁), (d − u₁, a₂, u₂), (d − u₂, a₃, u₃), (d − u₃, a₄, a₅), with u₁ ≡ −(a₀ + a₁) and so on, all entries nonzero; any ordering of the six tones that makes every entry nonzero gives a chain.

Measures, fixed now, for each residual chord of t209 (d = 33, 36, 39, 42, 45, 48), minimised over orderings:
- D_up: sum of φ(m)/2 over the distinct factors A_[x,y,z] met, plus φ(m)/2 again for each line met twice (a conservative upper bound on the dimension of an abelian variety carrying the class);
- D_low: sum of the simple dimensions φ(m)/(2|W|) over the distinct factors met.
Known theorem used, fixed now: the Hodge conjecture holds for abelian varieties of dimension at most 5 (Markman 2025, with Moonen–Zarhin). A chord with D_up ≤ 5 is covered.

P1 [M]: no residual chord is covered (D_up > 5 for every one).
P2 [M]: at d = 33 and 39 every chord meets a factor with m = 11 or 13 (that is, CM by Q(ζ₁₁) or Q(ζ₁₃), or by Q(ζ₃₃), Q(ζ₃₉)).
P3 [report]: per d, the CM fields Q(ζ_m) met, the minimal D_up and D_low, and how many chords meet a non-primitive CM type (|W| > 1, a degenerate piece).
Consequence fixed now: P1 passes, then the residual chords are not settled by the dimension ≤ 5 theorem with this count, and they form a list of open cases, each stated as a Hodge class on a named product of CM abelian varieties. If some chord is covered, it is algebraic by a known theorem and leaves the list. Fails are kept as scored.
Disclosure: no computation done. Known: Q(ζ₁₁) has degree 10, giving dimension 5 pieces; so P1 at d = 33 is likely, but whether a chain meets only one such piece is not known to me.
Gate: mathematics; public.
