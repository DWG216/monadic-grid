"""t312: checks of derivation R (Lean GRH circle and splitting) and derivation S (shell-model quadratic invariants)."""
import numpy as np
N = 10**6
sv = np.ones(N, bool); sv[:2] = False
for i in range(2, int(N**0.5) + 1):
    if sv[i]: sv[i*i::i] = False
P = np.nonzero(sv)[0]
def kron2(a):
    a %= 8; return 1 if a in (1, 7) else -1
P1 = all((kron2(-int(d)) == 1) == ((d + 1) % 8 == 0) for d in P if d % 4 == 3)
P2 = True
for l in (3, 5, 7, 11):
    for d in P:
        d = int(d)
        if d != l and (d + 1) % l == 0 and pow((-d) % l, (l - 1)//2, l) != 1: P2 = False
print('R: primes below 10^6:', len(P), ' P1', P1, ' P2', P2)
phi = (1 + 5**0.5)/2
sets = {'3D': (1.0, -1/phi**2, -1/phi), '2D': (1.0, -(1 + 1/phi**2), 1/phi**2)}
P3 = True
for name, (a, b, c) in sets.items():
    Nn = 20; M = np.zeros((Nn - 2, Nn))
    for n in range(Nn - 2): M[n, n], M[n, n+1], M[n, n+2] = a, b, c
    s = np.linalg.svd(M, compute_uv=False); null = Nn - np.sum(s > 1e-10)
    z = a/c; basis = np.array([np.ones(Nn), z**np.arange(Nn)]).T
    res = np.max(abs(M @ basis))
    print(f'S: {name} nullspace dimension {null}, z = a/c = {z:.6f}, residual of basis {res:.1e}')
    P3 &= null == 2 and res < 1e-6
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
