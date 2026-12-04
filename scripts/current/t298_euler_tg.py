"""t298: 3D Euler, Taylor-Green, pseudo-spectral; arrival times of energy above golden wavenumbers."""
import numpy as np, time
phi = (1 + 5**0.5)/2
Ks = [phi**n for n in range(3, 8)]
def run(N, tmax=8.0):
    x = np.arange(N)*2*np.pi/N; X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
    u = np.stack([np.sin(X)*np.cos(Y)*np.cos(Z), -np.cos(X)*np.sin(Y)*np.cos(Z), 0*X])
    k1 = np.fft.fftfreq(N, 1/N); kz = np.fft.rfftfreq(N, 1/N)
    KX, KY, KZ = np.meshgrid(k1, k1, kz, indexing='ij'); K2 = KX**2 + KY**2 + KZ**2; Kmag = np.sqrt(K2); K2s = np.where(K2 == 0, 1, K2)
    kc = N/3; mask = (abs(KX) < kc) & (abs(KY) < kc) & (abs(KZ) < kc)
    wgt = np.where(KZ == 0, 1.0, 2.0); wgt = np.where((KZ == N//2), 1.0, wgt)
    uh = np.stack([np.fft.rfftn(c) for c in u])
    def proj(vh):
        d = (KX*vh[0] + KY*vh[1] + KZ*vh[2])/K2s
        return np.stack([vh[0] - KX*d, vh[1] - KY*d, vh[2] - KZ*d])
    def rhs(uh):
        wh = 1j*np.stack([KY*uh[2] - KZ*uh[1], KZ*uh[0] - KX*uh[2], KX*uh[1] - KY*uh[0]])
        uu = np.stack([np.fft.irfftn(c, s=(N, N, N)) for c in uh]); ww = np.stack([np.fft.irfftn(c, s=(N, N, N)) for c in wh])
        cr = np.stack([uu[1]*ww[2] - uu[2]*ww[1], uu[2]*ww[0] - uu[0]*ww[2], uu[0]*ww[1] - uu[1]*ww[0]])
        return proj(np.stack([np.fft.rfftn(c) for c in cr])*mask)
    def spec(uh):
        e = 0.5*np.sum(abs(uh)**2, 0)*wgt/N**6
        return e.sum(), [e[Kmag > K].sum() for K in Ks]
    E0, _ = spec(uh); t = 0.0; dt = 0.25*2*np.pi/N/1.0; arr = [None]*len(Ks); t0 = time.time(); drift = 0
    while t < tmax and arr[-1] is None:
        k1_ = rhs(uh); k2_ = rhs(uh + 0.5*dt*k1_); k3_ = rhs(uh + 0.5*dt*k2_); k4_ = rhs(uh + dt*k3_)
        uh = uh + dt/6*(k1_ + 2*k2_ + 2*k3_ + k4_); t += dt
        E, ab = spec(uh); drift = abs(E - E0)/E0
        for i, a in enumerate(ab):
            if arr[i] is None and a/E > 1e-6: arr[i] = t
    print(f'N = {N}: arrivals', [None if a is None else round(a, 4) for a in arr], f' energy drift {drift:.1e}, steps {int(round(t/dt))}, {time.time() - t0:.0f} s', flush=True)
    return arr, drift
a64, d64 = run(64); a96, d96 = run(96)
inc = np.diff(a96); rat = inc[1:]/inc[:-1]
print('96^3 increments per golden step', np.round(inc, 4).tolist(), ' ratios', np.round(rat, 3).tolist())
P1 = bool(np.all(rat >= 0.8))
P2 = all(abs(a64[i] - a96[i])/a96[i] < 0.02 for i in range(4))
P3 = d96 < 1e-4
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
