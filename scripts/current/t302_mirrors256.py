"""t302: antiparallel tubes at 256^3 through reconnection: helical flux split through phi^6, velocity-vorticity alignment at high vorticity, front speed above phi^8; stops when resolution is lost."""
import numpy as np, time
try:
    import scipy.fft as F; kw = dict(workers=-1)
except Exception:
    import numpy.fft as F; kw = {}
phi = (1 + 5**0.5)/2
ms = list(range(10, 19)); Ks = [phi**(m/2) for m in ms]
N = 256; tmax = 5.0; G = 3.0; s = 0.35; ax = (0, 1, 2)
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

Kn = np.where(Kmag == 0, 1, Kmag); KF = phi**6; inside = (Kmag <= KF)
def hand(vh, sgn): return 0.5*(vh + sgn*curl(vh)/Kn)
def B(ah, bh):
    aa = np.stack([bw(c) for c in ah]); ww = np.stack([bw(c) for c in curl(bh)])
    cr = np.stack([aa[1]*ww[2] - aa[2]*ww[1], aa[2]*ww[0] - aa[0]*ww[2], aa[0]*ww[1] - aa[1]*ww[0]])
    return proj(np.stack([fw(c) for c in cr])*mask)
def flux(uh, Xh): return -float(np.sum((np.real(np.sum(np.conj(uh)*Xh, 0))*wgt)[inside]))/N**6
def diag(uh, t):
    tot = flux(uh, B(uh, uh)); homo = 0.0
    for sg in (1, -1):
        us = hand(uh, sg); homo += flux(uh, hand(B(us, us), sg))
    uu = np.stack([bw(c) for c in uh]); ww = np.stack([bw(c) for c in curl(uh)])
    wm = np.sqrt((ww**2).sum(0)); um = np.sqrt((uu**2).sum(0)); sel_ = wm > 0.5*wm.max()
    cosv = np.abs((uu*ww).sum(0))[sel_]/(um[sel_]*wm[sel_] + 1e-30)
    print(f'DIAG t {t:.3f}  flux through phi^6 {tot:.4e}  homochiral {homo:.4e}  heterochiral {tot - homo:.4e}  hetero share {(tot - homo)/tot if tot else float("nan"):.3f}  homo share {homo/tot if tot else float("nan"):.3f}  mean|cos(u,w)| at high vorticity {cosv.mean():.4f}  max vorticity {wm.max():.3f}', flush=True)
    return t, tot, homo, cosv.mean(), wm.max()

up8 = Kmag > phi**8; tailm = Kmag > 0.8*kc
def frac(uh):
    e = 0.5*np.sum(abs(uh)**2, 0)*wgt; return e[up8].sum()/e.sum(), e[tailm].sum()/e.sum(), e.sum()/N**6
D = []; FR = []; t = 0.0; samples = [0.5, 1.0, 1.5] + [2.0 + 0.25*j for j in range(13)]; t0 = time.time()
_, _, E0 = frac(uh); resolved = True
while t < tmax and samples:
    k1_, wm, um = rhs(uh, True); dt = min(0.3*(2*np.pi/N)/max(um, 0.1), 0.02)
    k2_ = rhs(uh + 0.5*dt*k1_); k3_ = rhs(uh + 0.5*dt*k2_); k4_ = rhs(uh + dt*k3_)
    uh = uh + dt/6*(k1_ + 2*k2_ + 2*k3_ + k4_); t += dt
    if t >= samples[0]:
        samples.pop(0); f8, ft, E = frac(uh)
        if ft > 1e-4:
            print(f'RESOLUTION LOST at t {t:.3f}: tail fraction {ft:.1e}', flush=True); break
        d = diag(uh, t); D.append(d); FR.append((t, f8))
        print(f'   tail {ft:.1e}  fraction above phi^8 {f8:.3e}  energy drift {abs(E - E0)/E0:.1e}  wall {time.time() - t0:.0f} s', flush=True)
S = [(FR[i][0], (np.log(FR[i][1]) - np.log(FR[i-1][1]))/(FR[i][0] - FR[i-1][0])) for i in range(1, len(FR)) if FR[i-1][1] > 0 and FR[i][1] > 0]
print('front speed d/dt log(fraction above phi^8):', [(round(a, 3), round(b, 3)) for a, b in S])
late = [d for d in D if d[0] >= 1.99 and d[1] > 0]
het = np.array([(d[1] - d[2])/d[1] for d in late]); al = np.array([d[3] for d in late])
r = float(np.corrcoef(het, al)[0, 1]) if len(late) > 2 else float('nan')
P1 = r < 0
Sl = [(a, b) for a, b in S if a >= 2.24]; Dl = [d for d in D if d[0] >= 2.24]
if Sl and Dl:
    imin = int(np.argmin([d[3] for d in Dl])); tmin = Dl[imin][0]; ts = [d[0] for d in Dl]
    tbest = max(Sl, key=lambda x: x[1])[0]; jb = int(np.argmin([abs(x - tbest) for x in ts]))
    P2 = abs(jb - imin) <= 1
else: P2 = False
P3 = all((d[1] - d[2])/d[1] > 0.5 for d in D if d[1] > 0)
P4 = abs(frac(uh)[2] - E0)/E0 < 1e-4
print(f'mixed-hand share against alignment from t = 2: r = {r:.3f}; samples {len(D)}; last t {t:.3f}')
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4)
