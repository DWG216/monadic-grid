"""t247: flux sectors on the aether's plane in 4D Z3 lattice gauge theory (PREDICTIONS_t247.md).
Twists m in the (0,1) plane and k in the (2,3) plane are sampled with the fields; Z(e, m) = sum_k zeta^(e k) Z(m, k)."""
import numpy as np, sys, itertools
TWO_PI_3 = 2*np.pi/3
def sh(A, nu, s): return np.roll(A, -s, axis=nu)                 # value at x + s*nu
def plaq(a, mu, nu, T):                                          # mu < nu, P(x) on the (mu, nu) plaquette at x
    return (a[mu] + sh(a[nu], mu, 1) - sh(a[mu], nu, 1) - a[nu] + T[(mu, nu)]) % 3
def twists(L, m, k):
    T = {(mu, nu): 0 for mu in range(4) for nu in range(mu + 1, 4)}
    t01 = np.zeros((L,)*4, int); t01[L - 1, L - 1, :, :] = m
    t23 = np.zeros((L,)*4, int); t23[:, :, L - 1, L - 1] = k
    T[(0, 1)] = t01; T[(2, 3)] = t23; return T
def run(L, beta, sweeps=3000, therm=300, seed=247):
    rng = np.random.default_rng(seed + 1000*L + int(100*beta))
    a = rng.integers(0, 3, (4,) + (L,)*4); m, k = 0, 0; T = twists(L, m, k)
    par = (np.indices((L,)*4).sum(0) % 2)
    hist = np.zeros((3, 3)); series = []
    for sw in range(therm + sweeps):
        for mu in range(4):
            for p in (0, 1):
                mask = par == p; E = np.zeros((3,) + (L,)*4)
                for c in range(3):
                    A = a.copy(); A[mu] = np.where(mask, c, a[mu])
                    for nu in range(4):
                        if nu == mu: continue
                        lo, hi = min(mu, nu), max(mu, nu)
                        P = plaq(A, lo, hi, T)
                        E[c] += np.cos(TWO_PI_3*P) + np.cos(TWO_PI_3*sh(P, nu, -1))
                w = np.exp(beta*(E - E.max(0)))
                cum = np.cumsum(w, 0)/w.sum(0); r = rng.random((L,)*4)
                new = (r[None] > cum).sum(0)
                a[mu] = np.where(mask, new, a[mu])
        # twist move
        m2, k2 = rng.integers(0, 3), rng.integers(0, 3)
        T2 = twists(L, m2, k2)
        dE = sum(np.cos(TWO_PI_3*plaq(a, *pl, T2)).sum() - np.cos(TWO_PI_3*plaq(a, *pl, T)).sum() for pl in ((0, 1), (2, 3)))
        if rng.random() < np.exp(min(0.0, beta*dE)): m, k, T = m2, k2, T2
        if sw >= therm: hist[m, k] += 1; series.append((m, k))
    return hist, series
def R_values(series, nblocks=10):
    z = np.exp(2j*np.pi/3); S = np.array(series); out = {}
    blocks = np.array_split(S, nblocks)
    def R(H, e, mm):
        num = sum(z**(e*kk)*H[mm, kk] for kk in range(3)); den = H[0].sum()
        return float(np.real(num)/den) if den > 0 else float('nan')
    H = np.zeros((3, 3))
    for mm, kk in S: H[mm, kk] += 1
    for name, (e, mm) in {'electric': (1, 0), 'magnetic': (0, 1), 'dyonic11': (1, 1), 'dyonic12': (1, 2)}.items():
        vals = []
        for b in blocks:
            Hb = np.zeros((3, 3))
            for mm2, kk2 in b: Hb[mm2, kk2] += 1
            vals.append(R(Hb, e, mm))
        out[name] = (round(R(H, e, mm), 3), round(float(np.nanstd(vals)/np.sqrt(nblocks)), 3))
    return out, H
if __name__ == '__main__':
    for L in (4, 6):
        for beta in (0.4, 1.2):
            hist, series = run(L, beta)
            out, H = R_values(series)
            print(L, beta, out, 'shares', np.round(H/H.sum(), 3).tolist(), flush=True)
