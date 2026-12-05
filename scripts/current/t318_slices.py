"""t318: mass-matrix slices fixed by the plane's four directions, and the mixing they allow."""
import numpy as np, itertools
rng = np.random.default_rng(318); z = np.exp(2j*np.pi/3)
F = np.array([[z**(j*k) for k in range(3)] for j in range(3)])/np.sqrt(3)
S = np.roll(np.eye(3), 1, axis=0); D = np.diag([1, z, z*z])
def rc(): return rng.normal(size=3) + 1j*rng.normal(size=3)
def diag(): return np.diag(rc())
def circ(): a = rc(); return np.array([[a[(l - c) % 3] for l in range(3)] for c in range(3)])
def anti(): a = rc(); return np.array([[a[(l + c) % 3] for l in range(3)] for c in range(3)])
def demo(): r = rc(); return np.array([r, r, r])
# slices really are the fixed sets
M = circ(); assert np.allclose(S @ M @ S.T, M); M = diag(); assert np.allclose(D @ M @ D.conj().T, M)
M = anti(); assert np.allclose(M, M.T)
def offdiag(U, H): X = U.conj().T @ H @ U; return np.abs(X - np.diag(np.diag(X))).max()/np.abs(X).max()
P1 = True
for _ in range(1000):
    for gen, U in ((circ, F), (anti, F), (diag, np.eye(3))):
        M = gen(); P1 &= offdiag(U, M @ M.conj().T) < 1e-10
print('P1 law slices diagonalised by F, diagonal slice by 1:', P1)
# CKM: both law slices -> identity
Vexp = np.array([[0.974, 0.225, 0.0037], [0.225, 0.973, 0.042], [0.0086, 0.041, 0.999]])
print('P2 CKM = identity; largest deviation from measured moduli:', round(float(np.abs(np.eye(3) - Vexp).max()), 3), '(Cabibbo angle missed)')
# PMNS: candidate moduli-squared matrices from the menu, all permutations
def angles(U2):
    s13 = U2[0, 2]
    if s13 >= 1: return None
    return s13, U2[0, 1]/(1 - s13), U2[1, 2]/(1 - s13)
cands = {'identity': np.eye(3), 'F': np.abs(F)**2}
# democratic slice: M M^dag has eigenvector (1,1,1) and a degenerate pair; rule sets the pair's rotation to 0 -> F columns again
hits = []
for name, U2 in cands.items():
    for pr in itertools.permutations(range(3)):
        for pc in itertools.permutations(range(3)):
            a = angles(U2[np.ix_(pr, pc)])
            if a and 0.0202 <= a[0] <= 0.0238 and 0.275 <= a[1] <= 0.345 and 0.430 <= a[2] <= 0.596: hits.append((name, pr, pc))
print('P3 PMNS: assignments inside all three 3-sigma ranges:', len(hits))
# post hoc information: how far the free degenerate-pair rotation would have to go (not part of the score)
def R(i, j, t):
    r = np.eye(3, dtype=complex); c, s = np.cos(t), np.sin(t); r[i, i] = r[j, j] = c; r[i, j] = s; r[j, i] = -s; return r
best = None
for t in np.linspace(0, np.pi, 3601):
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        U2 = np.abs(F @ R(i, j, t))**2
        for pr in itertools.permutations(range(3)):
            for pc in itertools.permutations(range(3)):
                a = angles(U2[np.ix_(pr, pc)])
                if a and 0.0202 <= a[0] <= 0.0238 and 0.275 <= a[1] <= 0.345 and 0.430 <= a[2] <= 0.596:
                    best = best or (round(np.degrees(t), 2), (i, j), [round(x, 4) for x in a])
print('post hoc: first F times rotation inside 3 sigma (angle deg, plane, angles):', best)
print('SCORES  P1', P1, ' P2 False (identity, Cabibbo missed)  P3', len(hits) > 0)
