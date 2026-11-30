"""t257: discrete theta p in Z3 gauge theory applied to measured twist ratios (t255 confined, t256 deconfined)."""
import numpy as np, re, itertools
z = np.exp(2j*np.pi/3)
def sectors(r1, r2, p):
    Zmk = lambda m, k: 1.0 if (m, k) == (0, 0) else (r1 if (m == 0 or k == 0) else r2)
    Z = {(e, m): sum(z**(e*k)*np.exp(2j*np.pi*p*m*k/3)*Zmk(m, k) for k in range(3)) for e in range(3) for m in range(3)}
    return {s: (Z[s]/Z[(0, 0)]).real for s in Z}, {s: abs((Z[s]/Z[(0, 0)]).imag) for s in Z}
# P1 symbolically on random ratios
rng = np.random.default_rng(257); ok = True
for _ in range(50):
    r1, r2 = rng.random(2)
    R0, _ = sectors(r1, r2, 0)
    for p in (1, 2):
        Rp, im = sectors(r1, r2, p)
        ok &= all(abs(Rp[(e, m)] - R0[((e - p*m) % 3, m)]) < 1e-12 and im[(e, m)] < 1e-12 for e in range(3) for m in range(3))
print('P1 R_p(e,m) = R_0(e - p m, m) on 50 random ratio pairs:', ok)
conf = {}
for f in ('t255_local_results.log', 't255_aws_results.log'):
    for l in open(f):
        m = re.search(r'L=(\d+) beta=0.4: ln r1 = (-?[\d.]+).*ln r2 = (-?[\d.]+)', l) or re.search(r'RESULT L=(\d+) beta=0.4 ln r1=(-?[\d.]+)\+-[\d.]+ ln r2=(-?[\d.]+)', l)
        if m: conf[int(m.group(1))] = (np.exp(float(m.group(2))), np.exp(float(m.group(3))))
dec = {}
for f in ('t256_local.log', 't256_aws_results.log'):
    for l in open(f):
        m = re.search(r'RESULT L=(\d+) beta=1.2 ln r1=(-?[\d.]+)\+-[\d.]+ ln r2=(-?[\d.]+)', l)
        if m: dec[int(m.group(1))] = (np.exp(float(m.group(2))), np.exp(float(m.group(3))))
P2 = True
for L in sorted(conf):
    for p in (0, 1, 2):
        R, _ = sectors(*conf[L], p)
        free = [s for s in R if s != (0, 0) and R[s] > 0.9]
        print(f'confined L={L} p={p}: free sectors {free}; R(0,1) = {R[(0,1)]:.3f}, R(1,1) = {R[(1,1)]:.3f}, R(2,1) = {R[(2,1)]:.3f}, R(1,0) = {R[(1,0)]:.3f}')
        if p == 1: P2 &= free == [(1, 1)] and R[(0, 1)] < 0.1
        if p == 2: P2 &= free == [(2, 1)] and R[(0, 1)] < 0.1
P3 = True
for L in sorted(dec):
    R0, _ = sectors(*dec[L], 0)
    for p in (1, 2):
        Rp, _ = sectors(*dec[L], p); P3 &= all(abs(Rp[s] - R0[s]) < 1e-12 for s in R0)
    print(f'deconfined L={L}: R(1,0) = {R0[(1,0)]:.6f} at every p: {P3}')
T = np.array([[1, 1], [0, 1]]); mag = np.array([0, 1])   # (e, m) column; T adds m to e
img = tuple((T @ mag) % 3)
P4 = img == (1, 1)
print('T applied to the magnetic label (0,1) gives', img)
print('SCORES  P1', ok, ' P2', P2, ' P3', P3, ' P4', P4)
