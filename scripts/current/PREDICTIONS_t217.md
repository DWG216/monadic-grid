# PREDICTIONS t217: are the six d = 44 orbits Weil classes for the meeting of Q(i) and Q(√−11)?

Registered 2026-11-29, committed before t217_weil44.py is written or run.

Setup [standard]. Q(ζ₄₄) contains the imaginary quadratic fields Q(i) and Q(√−11), and the CM biquadratic field K = Q(i, √−11) (real subfield Q(√11)): the meeting of the two sub-keys. For a CM subfield K, let H_K be the subgroup of (Z/44)^* fixing K. Since K is CM, complex conjugation (the twist −1) is not in H_K: H_K is a sub-key without its own mirror. A Hodge class of Weil type for K is, on characters, one held by H_K (the chord is carried to itself by every twist in H_K). This is the arithmetic shape of Weil classes (t209); whether Markman's secant-sheaf theorem applies depends on further conditions (dimension, signature, discriminant) not checked here.
Derivation [S, §381]: at 44 two sub-keys, from 4 and from 11, each lack the other's mirror; if the six orbits are written at all, sufficient reason points to the field where the two meet, K = Q(i, √−11).
Measures, fixed now, for a representative of each orbit:
- held_K: the chord is invariant as a multiset under multiplication by every t in H_K, for K = Q(i, √−11) (H_K: t ≡ 1 mod 4 and t a square mod 11, of order 5);
- also, as a report, held by H for Q(i) alone (t ≡ 1 mod 4, order 10) and for Q(√−11) alone (t a square mod 11, order 10);
- the CM pieces met: chaining the eight tones into six Fermat-curve characters (t211's method, extended), the conductors m and the smallest total simple dimension D_low.
P1 [M]: all six orbits are held by H_K for K = Q(i, √−11).
P2 [M]: none is held by the subgroup for Q(i) alone or for Q(√−11) alone.
P3 [report]: D_low per orbit and conductors met.
Consequence fixed now: P1 and P2 pass, then the six orbits are Weil-type classes for the meeting field and for neither sub-key alone: the place where secant-sheaf bodies are the known candidates. A fail is kept as scored.
Disclosure: nothing computed on these orbits beyond t215–t216.
Gate: mathematics; public.

## Scoring (2026-11-29), run 1 (t217_run1.log)
H_K for K = Q(i, √−11) is {1, 5, 9, 25, 37} (order 5); −1 is not in it.
- P1 FAIL: no orbit is held by H_K. Forced by counting, and visible before registering: a chord held by a subgroup of order 5 is a union of 5-element orbits and of tones fixed by H_K (multiples of 11); eight tones with a single 33 cannot be such a union. Recorded as a design fault.
- P2 PASS: none is held by the subgroup for Q(i) or for Q(√−11) alone.
- P3 (report): chained into six Fermat-curve characters, the smallest total simple dimension is 21 to 25, with CM by Q(ζ₄₄) and Q(ζ₂₂) (and Q(ζ₄) for one orbit).
Post hoc, unscored (t217_posthoc.py, t217_posthoc.log): with t209's wider criterion (any divisor q of 44), no orbit is held by any sub-key without its mirror. Unlike every fourfold residual (all held in that sense, §373), these six are balanced with no sub-key symmetry at all.
Verdict as fixed in advance: the six orbits are not Weil-type classes for Q(i, √−11) in this arithmetic sense, nor for either quadratic field.
