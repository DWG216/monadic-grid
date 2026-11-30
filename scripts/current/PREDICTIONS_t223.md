# PREDICTIONS t223: step 8 derived (why only the cubic holds itself)

Registered 2026-11-29, committed before t223_release_law.py is written or run.

Derivation (made before any code). In the t143/t222 dynamics, once the will is zero every turning term is multiplied by min(0, 1) = 0, and with eta = 0 each phase advances by its own frequency alone: phi(t+1) = phi(t) + omega. Listening and capacity still change p and a, but neither enters the phase. For a chord (tones a, b, c on three sites) the relative phase Phi = phi_a + phi_b + phi_c therefore advances by delta = omega_a + omega_b + omega_c each beat, and its record average Eb (rate k = 1/tau) after n beats of release is

Eb(T+n) = (1 - k)^n Eb(T) + k e^{i Phi(T)} sum_{s=1..n} (1 - k)^{n-s} e^{i s delta},

with limit |Eb| = k / sqrt(k^2 + 4(1 - k) sin^2(delta/2)). This is 1 exactly when delta is a multiple of 2 pi. With omega = W v (each tone's frequency is its weight read in the key v), delta = (w_a + w_b + w_c) . v, which vanishes for every key exactly when the weights sum to zero, that is (t136, exact) exactly for the 45 terms of the cubic. Every other chord drifts for all keys off a set of hyperplanes, and its limit falls to 0 as the window grows. For a cubic chord |Eb(T+n)| >= 1 - 2(1 - k)^n whatever its state at release, so it passes the lock line 0.8 within ln(10) tau beats (230 at tau = 100). A non-cubic chord holds at the lock line only while |sin(delta/2)| < 0.375 k / sqrt(1 - k), about |delta| < 0.75/tau (the rule read off after t143d, now derived).

Design: t222's geometry and settings (T = 600, tau = 100, will 0.2, eta = 0, release 300), seeds 44000 to 44002. At the start of release save Eb and Phi for every chord instance and compute delta from omega; at the end compare.
P1 [M]: for every chord instance in all three worlds, the final |Eb| equals the closed form above to within 1e-9.
P2 [M]: every cubic instance (trace and determinant) ends with |Eb| >= 1 - 2(0.99)^300 = 0.902.
P3 [M]: in each world the set of chords counted as locked (R > 0.8 on at least 5 sites) equals exactly the set predicted from the closed form.
Consequence fixed now: all pass, then step 8 is derived (checked by t223), not only computed: once no one turns, a chord's phase relation is fixed for every key exactly when it is a term of the cubic, and the non-cubic survivors of t143d and t222 are chords drifting slower than the window resolves.
Disclosure: the formula was derived tonight after seeing t143d and t222 (both registered and scored earlier). The derivation assumes eta = 0, the case run in t143d and t222; with eta > 0 every phase wanders and no chord holds exactly.
Gate: models of the theory of monads; public.

## Scoring (2026-11-29), run 1 (t223_run1.log)
- P1 PASS: largest gap between the model's final |Eb| and the closed form, over all chord instances in three worlds: 1.1e-12, 1.1e-12, 1.7e-12.
- P2 PASS: smallest final |Eb| over the 81,648 cubic instances per world: 0.924, 0.926, 0.924 (bound 0.902). Their detuning is 0 to 6e-17 in every world.
- P3 PASS: the locked set equals the predicted set in all three worlds (57, 81, 93 chords, of them all 45 cubic; the locked counts match t222's for the same seeds).
Read off: the non-cubic chords still locked after 300 beats have |delta| up to 0.0089, above the limit's 0.0075 = 0.75/tau, because 300 beats is not yet the limit: they are still decaying from the will's hold, at the rate the formula gives.
Verdict as fixed in advance: step 8 is derived and checked. Once no one turns, a chord's phase relation is fixed for every key exactly when it is a term of the cubic.
