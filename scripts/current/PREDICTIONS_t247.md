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
