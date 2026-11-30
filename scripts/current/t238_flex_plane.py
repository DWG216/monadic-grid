"""t238 (exact checks; the polynomial identity checked at 500 random complex points, numpy only): the grid's cubic det A + det B + det C - tr(ABC) on a plane of circulant matrices is the Hesse pencil; its 9 flexes are moved by shift and clock matrices inside SU(3); those act on a family's tone plane as its translations, the law lines being the orbits of turning both indices together (+) or oppositely (-)."""
import itertools, numpy as np
rng = np.random.default_rng(238); W = np.exp(2j*np.pi/3)
def circ(x, y, z): return np.array([[x, y, z], [z, x, y], [y, z, x]])
err = 0.0
for _ in range(500):
    a, b, c, s, u = rng.normal(size=5) + 1j*rng.normal(size=5)
    A = circ(a, b, c); B = s*A; C = u*A
    cub = np.linalg.det(A) + np.linalg.det(B) + np.linalg.det(C) - np.trace(A @ B @ C)
    al = [a + b + c, a + W*b + W**2*c, a + W**2*b + W*c]
    target = (1 + s**3 + u**3)*al[0]*al[1]*al[2] - s*u*(al[0]**3 + al[1]**3 + al[2]**3)
    err = max(err, abs(cub - target)/max(1, abs(target)))
print('cubic on the circulant plane = (1 + s^3 + u^3) a0 a1 a2 - s u (a0^3 + a1^3 + a2^3): largest relative gap over 500 points', err)
print('so in eigen-coordinates it is the Hesse cubic a0^3 + a1^3 + a2^3 - 3 t a0 a1 a2 with 3t = (1 + s^3 + u^3)/(s u): every t is reached')
# shift and clock in SU(3)
S = np.roll(np.eye(3), 1, 0); D = np.diag([1, W, W**2])
print('shift and clock have determinant 1:', np.isclose(np.linalg.det(S), 1), np.isclose(np.linalg.det(D), 1), ' D S = w S D:', np.allclose(D @ S, W*S @ D))
# on a family's tones E_cl (unit matrix at (c,l)), g A h^-1 with g = S^x, h = S^y translates (c,l) by (x,y)
def E(cc, ll): M = np.zeros((3, 3)); M[cc, ll] = 1; return M
ok = all(np.allclose(np.linalg.matrix_power(S, x) @ E(cc, ll) @ np.linalg.matrix_power(S, -y), E((cc + x) % 3, (ll + y) % 3)) for cc, ll, x, y in itertools.product(range(3), repeat=4))
print('shifts on both SU(3) indices translate the tone plane by (x, y):', ok)
orb_plus = {frozenset(((cc + k) % 3, (ll + k) % 3) for k in range(3)) for cc in range(3) for ll in range(3)}
orb_minus = {frozenset(((cc + k) % 3, (ll - k) % 3) for k in range(3)) for cc in range(3) for ll in range(3)}
evenp = {frozenset((i, p[i]) for i in range(3)) for p in itertools.permutations(range(3)) if round(np.linalg.det(np.eye(3)[list(p)])) == 1}
oddp = {frozenset((i, p[i]) for i in range(3)) for p in itertools.permutations(range(3)) if round(np.linalg.det(np.eye(3)[list(p)])) == -1}
print('+ laws (even) = orbits of shifting both indices together:', orb_plus == evenp, '; - laws (odd) = orbits of shifting them oppositely:', orb_minus == oddp)
print('clocks: g = D^x, h = D^y multiply tone (c,l) by w^(x c - y l), a phase linear in the tone: the discrete place phases w . x')
# the flexes in eigen-coordinates and the operations that move them, realised by SU(3) x SU(3) on the circulant plane
F = np.array([[0, 1, -1], [0, 1, -W], [0, 1, -W**2], [-1, 0, 1], [-W, 0, 1], [-W**2, 0, 1], [1, -1, 0], [1, -W, 0], [1, -W**2, 0]], complex)
Finv = np.array([[1, 1, 1], [1, W, W**2], [1, W**2, W]])/3                  # eigenvalues to (a, b, c)
def to_circ(al): x, y, z = Finv.conj().T.conj() @ al if False else np.linalg.solve(np.array([[1, 1, 1], [1, W, W**2], [1, W**2, W]]), al); return circ(x, y, z)
def eig(Am): x, y, z = Am[0]; return np.array([x + y + z, x + W*y + W**2*z, x + W**2*y + W*z])
def which(al):
    for j, f in enumerate(F):
        if np.isclose(abs(np.vdot(f, al))**2, np.vdot(f, f).real*np.vdot(al, al).real): return j
    return None
D = np.diag([1, W, W**2]); S = np.roll(np.eye(3), 1, 0)
ops = {'(S, 1): left shift': lambda Am: S @ Am, '(D, D): clock on both': lambda Am: D @ Am @ np.linalg.inv(D)}
for name, op in ops.items():
    perm = []
    for f in F:
        Bm = op(to_circ(f)); circ_ok = np.allclose(Bm, circ(*Bm[0])); perm.append(which(eig(Bm)) if circ_ok else None)
    print(name, 'keeps the circulant plane and permutes the 9 flexes:', None not in perm and sorted(perm) == list(range(9)), perm)
# duality between the tone plane's translations and the flex plane's moves: pairing <(x,y),(c,l)> = x c - y l mod 3
Dir = [(0, 1), (1, 0), (1, 1), (1, 2)]
def ann(d): return next(e for e in Dir if all(((x*d[0] - y*d[1]) % 3 == 0) for (x, y) in [((k*e[0]) % 3, (k*e[1]) % 3) for k in range(3)]))
print('Fourier pairing sends directions to their annihilators:', {d: ann(d) for d in Dir}, '(rows (0,1) and columns (1,0) are labels; (1,1), (1,2) are laws)')
