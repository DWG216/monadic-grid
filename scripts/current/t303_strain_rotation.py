"""t303: antiparallel tubes at 192^3: strain against rotation (Q, R), the strain side, local drive -3R against the pressure term tr(A P~) in the high-vorticity region."""
import numpy as np, time
try:
    import scipy.fft as F; kw = dict(workers=-1)
except Exception:
    import numpy.fft as F; kw = {}
phi = (1 + 5**0.5)/2
ms = list(range(10, 19)); Ks = [phi**(m/2) for m in ms]
N = 192; tmax = 4.0; G = 3.0; s = 0.35; ax = (0, 1, 2)
x = np.arange(N)*2*np.pi/N; X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
y1 = np.pi - 0.5 + 0.4*np.cos(X); y2 = np.pi + 0.5 - 0.4*np.cos(X)
def g(dy, dz):
    dy = (dy + np.pi) % (2*np.pi) - np.pi; dz = (dz + np.pi) % (2*np.pi) - np.pi
    return G*np.exp(-(dy**2 + dz**2)/(2*s**2))/(2*np.pi*s**2)
g1 = g(Y - y1, Z - np.pi); g2 = g(Y - y2, Z - np.pi)
w = np.stack([g1 - g2, -0.4*np.sin(X)*g1 - 0.4*np.sin(X)*g2, 0*X]); del g1, g2, y1, y2, Y, Z
k1 = np.fft.fftfreq(N, 1/N); kz = np.fft.rfftfreq(N, 1/N)
KX, KY, KZ = np.meshgrid(k1, k1, kz, indexing='ij'); K2 = KX**2 + KY**2 + KZ**2; Kmag = np.sqrt(K2); K2s = np.where(K2 == 0, 1, K2)
kc = N/3; mask = (abs(KX) < kc) & (abs(KY) < kc) & (abs(KZ) < kc)
wgt = np.where(KZ == 0, 1.0, 2.0); wgt = np.where(KZ == N//2, 1.0, wgt)
fw = lambda c: F.rfftn(c, axes=ax, **kw); bw = lambda c: F.irfftn(c, s=(N, N, N), axes=ax, **kw)
wh = np.stack([fw(c) for c in w]); del w
d = (KX*wh[0] + KY*wh[1] + KZ*wh[2])/K2s; wh = np.stack([wh[0] - KX*d, wh[1] - KY*d, wh[2] - KZ*d])
uh = 1j*np.stack([KY*wh[2] - KZ*wh[1], KZ*wh[0] - KX*wh[2], KX*wh[1] - KY*wh[0]])/K2s*mask; del wh, d
def proj(vh):
    d = (KX*vh[0] + KY*vh[1] + KZ*vh[2])/K2s
    return np.stack([vh[0] - KX*d, vh[1] - KY*d, vh[2] - KZ*d])
def curl(uh): return 1j*np.stack([KY*uh[2] - KZ*uh[1], KZ*uh[0] - KX*uh[2], KX*uh[1] - KY*uh[0]])
def rhs(uh, want_w=False):
    uu = np.stack([bw(c) for c in uh]); ww = np.stack([bw(c) for c in curl(uh)])
    cr = np.stack([uu[1]*ww[2] - uu[2]*ww[1], uu[2]*ww[0] - uu[0]*ww[2], uu[0]*ww[1] - uu[1]*ww[0]])
    out = proj(np.stack([fw(c) for c in cr])*mask)
    return (out, np.sqrt((ww**2).sum(0)).max(), abs(uu).max()) if want_w else out

tailm = Kmag > 0.8*kc
def energy(uh):
    e = 0.5*np.sum(abs(uh)**2, 0)*wgt; return e.sum()/N**6, e[tailm].sum()/e.sum()
KV = [KX, KY, KZ]
def diag(uh, t):
    A = np.empty((3, 3, N, N, N))
    for i in range(3):
        for j in range(3): A[i, j] = bw(1j*KV[j]*uh[i])
    S = 0.5*(A + A.transpose(1, 0, 2, 3, 4)); W = 0.5*(A - A.transpose(1, 0, 2, 3, 4))
    s2 = (S**2).sum((0, 1)); w2 = (W**2).sum((0, 1))
    Q = 0.5*(w2 - s2)
    A2 = np.einsum('ij...,jk...->ik...', A, A)
    R = -np.einsum('ij...,ji...->...', A2, A)/3.0
    Qh = fw(Q); ph = -2*Qh/K2s; ph[0, 0, 0] = 0
    P = np.empty((3, 3, N, N, N))
    for i in range(3):
        for j in range(i, 3):
            P[i, j] = bw(-KV[i]*KV[j]*ph); P[j, i] = P[i, j]
    tr = (P[0, 0] + P[1, 1] + P[2, 2])/3
    for i in range(3): P[i, i] -= tr
    trAP = np.einsum('ij...,ji...->...', A, P)
    vort = np.stack([A[2, 1] - A[1, 2], A[0, 2] - A[2, 0], A[1, 0] - A[0, 1]]); wm = np.sqrt((vort**2).sum(0))
    hv = wm > 0.5*wm.max()
    side = float(np.mean((Q[hv] < 0) & (R[hv] > 0))); sf = float(np.mean(s2[hv]/(s2[hv] + w2[hv])))
    drive = float(np.mean(-3*R[hv])); press = float(np.mean(trAP[hv]))
    print(f'DIAG t {t:.3f}  strain-side fraction {side:.3f}  strain fraction {sf:.3f}  drive -3R {drive:.4e}  pressure tr(AP~) {press:.4e}  max vorticity {wm.max():.3f}', flush=True)
    return t, side, sf, drive, press
D = []; t = 0.0; samples = [2.0, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0]; t0 = time.time(); E0, _ = energy(uh)
while samples:
    k1_, wm, um = rhs(uh, True); dt = min(0.3*(2*np.pi/N)/max(um, 0.1), 0.02)
    k2_ = rhs(uh + 0.5*dt*k1_); k3_ = rhs(uh + 0.5*dt*k2_); k4_ = rhs(uh + dt*k3_)
    uh = uh + dt/6*(k1_ + 2*k2_ + 2*k3_ + k4_); t += dt
    if t >= samples[0]:
        samples.pop(0); E, ft = energy(uh)
        if ft > 1e-4: print(f'RESOLUTION LOST at t {t:.3f}: tail {ft:.1e}', flush=True); break
        D.append(diag(uh, t)); print(f'   tail {ft:.1e}  energy drift {abs(E - E0)/E0:.1e}  wall {time.time() - t0:.0f} s', flush=True)
E, _ = energy(uh)
turn = min(D, key=lambda d: abs(d[0] - 2.75)); first = D[0]; last = D[-1]
P1 = turn[1] > first[1] and turn[1] > last[1]
P2 = min(D, key=lambda d: abs(d[2] - 0.5)) is last
P3 = all(d[3]*d[4] < 0 for d in D)
P4 = abs(E - E0)/E0 < 1e-6
print(f'last resolved sample t {last[0]:.3f}')
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4)
