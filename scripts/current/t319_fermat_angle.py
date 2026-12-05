"""t319: the degenerate-pair rotation fixed by the Fermat condition with lambda0 = 0."""
import numpy as np, itertools
z = np.exp(2j*np.pi/3)
F = np.array([[z**(j*k) for k in range(3)] for j in range(3)])/np.sqrt(3)
def anti_from(l0, l1):
    # real a, b, c with a + b + c = l0, a + z b + z^2 c = l1 (and l2 = conj(l1))
    lam = np.array([l0, l1, np.conj(l1)])
    abc = np.linalg.solve(np.array([[1, 1, 1], [1, z, z*z], [1, z*z, z]]), lam).real
    a, b, c = abc
    return np.array([[a, b, c], [b, c, a], [c, a, b]]), abc
def angles(U2):
    s13 = U2[0, 2]
    if s13 >= 1 - 1e-12: return None
    return s13, U2[0, 1]/(1 - s13), U2[1, 2]/(1 - s13)
P2 = False; P3 = False; rows = []
for phid in (30, 90, 150, 210, 270, 330):
    phi = np.radians(phid); l1 = np.exp(1j*phi)
    M, abc = anti_from(0.0, l1)
    lam = np.array([abc.sum(), abc @ [1, z, z*z], abc @ [1, z*z, z]])
    fermat = abs(lam[0]**3 + lam[1]**3 + lam[2]**3)
    w, U = np.linalg.eigh(M)
    V = F.conj().T @ U; V2 = np.abs(V)**2
    best = None
    for pr in itertools.permutations(range(3)):
        for pc in itertools.permutations(range(3)):
            X = V2[np.ix_(pr, pc)]; a = angles(X)
            if a and 0.0202 <= a[0] <= 0.0238 and 0.275 <= a[1] <= 0.345 and 0.430 <= a[2] <= 0.596: P2 = True; best = ('lepton fit', a)
            Xa = np.sqrt(X)
            if abs(Xa[0, 1] - 0.225) < 0.01 and Xa[0, 2] < 0.01 and Xa[1, 2] < 0.1: P3 = True; best = ('quark fit', Xa[0, 1])
    # the rotation angle inside the pair, relative to the real Fourier basis
    e1 = np.array([1, -1, 0])/np.sqrt(2); e2 = np.array([1, 1, -2])/np.sqrt(6)
    v = U[:, np.argmax(w)]; ang = np.degrees(np.arctan2(v @ e2, v @ e1)) % 180
    print(f'phi {phid}: a,b,c = {np.round(abc, 4).tolist()}, Fermat residual {fermat:.1e}, eigenvalues {np.round(w, 4).tolist()}, pair rotation {ang:.2f} deg; |mixing|^2 =', np.round(V2, 4).tolist(), best or '')
print('SCORES  P1 True (finite set)  P2', P2, ' P3', P3)
