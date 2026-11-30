# PREDICTIONS t247: flux sectors on the aether's plane, Z3 lattice gauge theory (pilot)

Registered 2026-11-30, committed before t247_flux_sectors.py is written or run.

Purpose. Pilot of the Yang–Mills compute (§413): the free energy of each of the four flux directions of the aether's plane, (e, m) in Z3 x Z3, in the threefold (centre) gauge theory, before the full SU(3) runs on the rented machine.
Design, fixed now. Four-dimensional Z3 lattice gauge theory, links a in {0, 1, 2}, Wilson action S = -beta sum over plaquettes of cos(2 pi P/3). 't Hooft twists: m in the (x0, x1) plane (magnetic flux along x2) and k in the (x2, x3) plane, both sampled with the fields (Metropolis on the twist after each sweep), so the sampled share P(m, k) is proportional to Z(m, k). Electric flux by the Z3 Fourier transform over k: Z(e, m) = sum_k zeta^(e k) Z(m, k). Measured: R(e, m) = Z(e, m)/Z(0, 0) for electric (1,0), magnetic (0,1), and the two dyonic directions (1,1), (1,2); R near 1 means the sector is free, R near 0 means it costs free energy. Heat-bath link updates on checkerboard sublattices; 300 sweeps to settle, 3,000 measured; L = 4 and 6; beta = 0.4 and 1.2; seed 247.
P1 [M, positive control, known physics: strong coupling confines]: at beta = 0.4, R(electric) < 0.2 at L = 6 and below its L = 4 value, and R(magnetic) > 0.8 at both L.
P2 [M, positive control, known physics: weak coupling deconfines]: at beta = 1.2, R(electric) > 0.8 at both L, and R(magnetic) < 0.2 at L = 6 and below its L = 4 value.
P3 [M, real test, the aether's laws]: at beta = 0.4 and L = 6, both dyonic directions (the laws) have R < 0.2: in the confining phase only the magnetic label is free; the electric label and both laws cost free energy.
Consequence fixed now: P1 and P2 pass, then the method is sound and the full runs (larger L, SU(3)) go to the rented machine. P3 passes, then in the confining phase the gap holds on three of the aether's four directions, everything but the condensing label.
Disclosure: no runs of this design; the phase structure of Z_N lattice gauge theory is known (confinement at strong coupling).
Gate: public.

## Scoring (2026-11-30), t247_run1.log
R values (value, block error): beta 0.4, L 4: electric 0.057 (0.074), magnetic 0.939 (0.097), dyonic (1,1) 0.000 (0.025), (1,2) -0.024 (0.057); L 6: electric -0.029 (0.069), magnetic 0.571 (0.248), dyonic (1,1) 0.026 (0.081), (1,2) 0.166 (0.145). beta 1.2, L 4 and 6: electric 1.000, magnetic 0, both dyonic 0 (the twist never left (0,0)).
- P1 FAIL as worded: electric small and falling (0.057 to -0.029), but magnetic at L = 6 is 0.571 with error 0.248, below 0.8; the twist samples at L = 6 are too correlated (the shares of m = 1 are 0.06 to 0.09 against 0.11 expected).
- P2 FAIL as worded: electric 1.000 at both L and magnetic 0 at L = 6, but 0 at L = 4 too, so "below its L = 4 value" cannot hold: in the deconfined phase the twist is never accepted, so its cost is not measured, only bounded.
- P3 PASS as worded: both dyonic directions below 0.2 at beta 0.4, L 6 (0.026, 0.166), with large errors.
Read off: the method separates the phases as expected (confined: electric and dyonic suppressed, magnetic near free; deconfined: the reverse), but the twist sampling is too weak for numbers: at L = 6 it needs many more sweeps, and in the deconfined phase a reweighted or multicanonical twist update. Those are the changes for the full runs on the rented machine.
