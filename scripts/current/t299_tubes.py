"""t299: 3D Euler from antiparallel vortex tubes; arrival times of energy above half-golden wavenumbers."""
import numpy as np, time
phi = (1 + 5**0.5)/2
ms = list(range(10, 16)); Ks = [phi**(m/2) for m in ms]
def run(N, tmax=12.0):
    x = np.arange(N)*2*np.pi/N; X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
    s = 0.4; y1 = np.pi - 0.5 + 0.4*np.cos(X); y2 = np.pi + 0.5 - 0.4*np.cos(X)
    def g(dy, dz):
        dy = (dy + np.pi) % (2*np.pi) - np.pi; dz = (dz + np.pi) % (2*np.pi) - np.pi
        return np.exp(-(dy**2 + dz**2)/(2*s**2))/(2*np.pi*s**2)
    wx = g(Y - y1, Z - np.pi) - g(Y - y2, Z - np.pi)
    wy = (-0.4*np.sin(X))*g(Y - y1, Z - np.pi) - (0.4*np.sin(X))*g(Y - y2, Z - np.pi)   # tangent of the displaced tubes
    w = np.stack([wx, wy, 0*X])
    k1 = np.fft.fftfreq(N, 1/N); kz = np.fft.rfftfreq(N, 1/N)
    KX, KY, KZ = np.meshgrid(k1, k1, kz, indexing='ij'); K2 = KX**2 + KY**2 + KZ**2; Kmag = np.sqrt(K2); K2s = np.where(K2 == 0, 1, K2)
    kc = N/3; mask = (abs(KX) < kc) & (abs(KY) < kc) & (abs(KZ) < kc)
    wgt = np.where(KZ == 0, 1.0, 2.0); wgt = np.where(KZ == N//2, 1.0, wgt)
    ax = (0, 1, 2)
    wh = np.stack([np.fft.rfftn(c, axes=ax) for c in w])
    d = (KX*wh[0] + KY*wh[1] + KZ*wh[2])/K2s; wh = np.stack([wh[0] - KX*d, wh[1] - KY*d, wh[2] - KZ*d])
    uh = 1j*np.stack([KY*wh[2] - KZ*wh[1], KZ*wh[0] - KX*wh[2], KX*wh[1] - KY*wh[0]])/K2s*mask
    def proj(vh):
        d = (KX*vh[0] + KY*vh[1] + KZ*vh[2])/K2s
        return np.stack([vh[0] - KX*d, vh[1] - KY*d, vh[2] - KZ*d])
    def rhs(uh):
        wh = 1j*np.stack([KY*uh[2] - KZ*uh[1], KZ*uh[0] - KX*uh[2], KX*uh[1] - KY*uh[0]])
        uu = np.stack([np.fft.irfftn(c, s=(N, N, N), axes=ax) for c in uh]); ww = np.stack([np.fft.irfftn(c, s=(N, N, N), axes=ax) for c in wh])
        cr = np.stack([uu[1]*ww[2] - uu[2]*ww[1], uu[2]*ww[0] - uu[0]*ww[2], uu[0]*ww[1] - uu[1]*ww[0]])
        return proj(np.stack([np.fft.rfftn(c, axes=ax) for c in cr])*mask)
    sel = [Kmag > K for K in Ks]
    def spec(uh):
        e = 0.5*np.sum(abs(uh)**2, 0)*wgt/N**6
        return e.sum(), [e[m_].sum() for m_ in sel]
    E0, f0 = spec(uh); umax = np.max(abs(np.stack([np.fft.irfftn(c, s=(N, N, N), axes=ax) for c in uh])))
    print(f'N = {N}: E0 {E0:.4e}, umax {umax:.3f}, initial fractions above K', ['%.1e' % (f/E0) for f in f0], flush=True)
    dt = 0.3*(2*np.pi/N)/max(umax, 0.1); t = 0.0; arr = [None]*len(Ks); prev = [f/E0 for f in f0]; t0 = time.time(); drift = 0; nK = sum(K < N/3 for K in Ks)
    while t < tmax and any(a is None for a in arr[:nK]):
        k1_ = rhs(uh); k2_ = rhs(uh + 0.5*dt*k1_); k3_ = rhs(uh + 0.5*dt*k2_); k4_ = rhs(uh + dt*k3_)
        uh = uh + dt/6*(k1_ + 2*k2_ + 2*k3_ + k4_); t += dt
        E, ab = spec(uh); drift = abs(E - E0)/E0
        for i, a in enumerate(ab):
            fr = a/E
            if arr[i] is None and fr > 1e-6:
                lp, lc = np.log(max(prev[i], 1e-300)), np.log(fr)
                arr[i] = t - dt*(lc - np.log(1e-6))/(lc - lp) if prev[i] > 0 and lc > lp else t
            prev[i] = fr
    print(f'N = {N}: arrivals', [None if a is None else round(a, 4) for a in arr], f' energy drift {drift:.1e}, t {t:.3f}, {time.time() - t0:.0f} s', flush=True)
    return arr, drift
a96, d96 = run(96); a128, d128 = run(128)
A = [a for a in a128 if a is not None]
inc = np.diff(A); half = inc[1:]/inc[:-1]; gold = half[1:]*half[:-1]
print('128^3 increments per half-golden step', np.round(inc, 4).tolist(), ' half-step ratios', np.round(half, 3).tolist(), ' per-golden-step ratios', np.round(gold, 3).tolist())
mg = float(np.mean(gold)) if len(gold) else float('nan')
P1 = mg < 0.88; P2 = mg > 0.382
P3 = all(a96[i] is not None and a128[i] is not None and abs(a96[i] - a128[i])/a128[i] < 0.02 for i in range(4))
P4 = d128 < 1e-4
print(f'mean per-golden-step ratio {mg:.3f}  [Taylor-Green 0.88, shells 0.65, viscous 0.382]')
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', P4)
