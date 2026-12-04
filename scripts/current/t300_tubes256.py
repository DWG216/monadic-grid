"""t300: 3D Euler from antiparallel vortex tubes (circulation 3) at 256^3 through reconnection; arrival times above half-golden wavenumbers; max vorticity."""
import numpy as np, time
try:
    import scipy.fft as F; kw = dict(workers=-1)
except Exception:
    import numpy.fft as F; kw = {}
phi = (1 + 5**0.5)/2
ms = list(range(10, 19)); Ks = [phi**(m/2) for m in ms]
N = 256; tmax = 15.0; G = 3.0; s = 0.35; ax = (0, 1, 2)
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
sel = [Kmag > K for K in Ks]
def spec(uh):
    e = 0.5*np.sum(abs(uh)**2, 0)*wgt/N**6
    return e.sum(), [e[m_].sum() for m_ in sel], e[Kmag > 0.8*kc].sum()
E0, f0, _ = spec(uh); _, w0, umax = rhs(uh, True)
print(f'N {N}: E0 {E0:.5e}, umax {umax:.3f}, max vorticity {w0:.3f}', flush=True)
t = 0.0; arr = [None]*len(Ks); prev = [f/E0 for f in f0]; t0 = time.time(); nextp = 0.5; wmax = w0
while t < tmax and arr[-1] is None:
    k1_, wm, um = rhs(uh, True); wmax = wm
    dt = min(0.3*(2*np.pi/N)/max(um, 0.1), 0.02)
    k2_ = rhs(uh + 0.5*dt*k1_); k3_ = rhs(uh + 0.5*dt*k2_); k4_ = rhs(uh + dt*k3_)
    uh = uh + dt/6*(k1_ + 2*k2_ + 2*k3_ + k4_); t += dt
    E, ab, tail = spec(uh)
    for i, a in enumerate(ab):
        fr = a/E
        if arr[i] is None and fr > 1e-6:
            lp, lc = np.log(max(prev[i], 1e-300)), np.log(fr)
            arr[i] = t - dt*(lc - np.log(1e-6))/(lc - lp) if prev[i] > 0 and lc > lp else t
            print(f'ARRIVAL m {ms[i]} K {Ks[i]:.2f} t* {arr[i]:.4f}  max vorticity {wmax:.3f}', flush=True)
        prev[i] = fr
    if t >= nextp:
        print(f'time {t:.3f}  max vorticity {wmax:.3f}  umax {um:.3f}  dt {dt:.4f}  energy drift {abs(E - E0)/E0:.1e}  tail(>0.8 kc) {tail/E:.1e}  wall {time.time() - t0:.0f} s', flush=True)
        nextp += 0.5
A = [a for a in arr if a is not None]
inc = np.diff(A); half = inc[1:]/inc[:-1]; gold = half[1:]*half[:-1]
print('arrivals', [None if a is None else round(a, 4) for a in arr])
print('increments per half step', np.round(inc, 4).tolist())
print('per-golden-step ratios', np.round(gold, 3).tolist())
P1 = bool(np.all(gold > 0.382)); P2 = bool(len(gold) and gold.min() < 0.88); P3 = wmax/w0 < 20; P4 = abs(E - E0)/E0 < 1e-4
print(f'vorticity growth {wmax/w0:.2f}; final tail(>0.8 kc) {tail/E:.1e}; t {t:.3f}')
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4)
