"""t304: antiparallel tubes at 128^3: Loschmidt echo (time reversal) from T = 1.5 to 3.0 with a 1e-8 perturbation at the flip."""
import numpy as np, time
try:
    import scipy.fft as F; kw = dict(workers=-1)
except Exception:
    import numpy.fft as F; kw = {}
phi = (1 + 5**0.5)/2
ms = list(range(10, 19)); Ks = [phi**(m/2) for m in ms]
N = 128; tmax = 3.0; G = 3.0; s = 0.35; ax = (0, 1, 2)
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

def step(uh, dt):
    k1_ = rhs(uh); k2_ = rhs(uh + 0.5*dt*k1_); k3_ = rhs(uh + 0.5*dt*k2_); k4_ = rhs(uh + dt*k3_)
    return uh + dt/6*(k1_ + 2*k2_ + 2*k3_ + k4_)
nrm = lambda vh: np.sqrt(np.sum(abs(vh)**2*wgt))
u0 = uh.copy(); dt = 0.004; Ts = [1.5, 2.0, 2.5, 2.75, 3.0]; nT = [int(round(T/dt)) for T in Ts]
saved = {}; t0 = time.time(); n = 0
while n < nT[-1]:
    uh = step(uh, dt); n += 1
    if n in nT: saved[n] = uh.copy(); print(f'saved T = {n*dt:.3f}, wall {time.time() - t0:.0f} s', flush=True)
rng = np.random.default_rng(304)
pert = np.stack([fw(rng.standard_normal((N, N, N))) for _ in range(3)]); pert = proj(pert)*mask
def echo(n, eps):
    vh = -saved[n] + eps*nrm(saved[n])*pert/nrm(pert)
    for _ in range(n): vh = step(vh, dt)
    return nrm(-vh - u0)/nrm(u0)
e0 = echo(nT[0], 0.0); print(f'unperturbed echo from T = 1.5: relative error {e0:.2e}', flush=True)
A = []
for T, n in zip(Ts, nT):
    err = echo(n, 1e-8); A.append(err/1e-8)
    print(f'T = {T}: returned error {err:.3e}, amplification {err/1e-8:.3e}, wall {time.time() - t0:.0f} s', flush=True)
lA = np.log(A)
g1 = (lA[2] - lA[0])/(2.5 - 1.5); g2 = (lA[4] - lA[2])/(3.0 - 2.5)
print(f'growth rate of log A: [1.5, 2.5] {g1:.3f} per unit time, [2.5, 3.0] {g2:.3f}')
P1 = all(A[i+1] > A[i] for i in range(len(A) - 1)); P2 = g2 > g1; P3 = e0 < 1e-6
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
