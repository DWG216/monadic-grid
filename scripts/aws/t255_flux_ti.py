"""t255: Z3 lattice gauge theory in 4D, 't Hooft flux sector ratios by thermodynamic integration over twisted plaquettes (de Forcrand style).
r1 = Z(m=1,k=0)/Z(0,0) (twist in plane (0,1)); r2 = Z(1,1)/Z(0,0) (twists in planes (0,1) and (2,3)).
R(electric) = (1 - r1)/(1 + 2 r1), R(magnetic) = (r1 + 2 r2)/(1 + 2 r1), R(dyonic) = (r1 - r2)/(1 + 2 r1)
(using the lattice symmetries Z(1,0) = Z(0,1) = Z(2,0) and Z(1,1) = Z(1,2) = Z(2,1) = Z(2,2))."""
import numpy as np, sys, json, itertools, multiprocessing as mp, time
TP = 2*np.pi/3
PLANES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def sh(A, nu, s): return np.roll(A, -s, axis=nu)
def chain(args):
    L, beta, kind, lam, sweeps, therm, seed = args
    rng = np.random.default_rng(seed)
    a = rng.integers(0, 3, size=(4, L, L, L, L))
    # weights: for each plane a mask of twisted plaquettes (stack) and the twist m
    stack = {pl: np.zeros((L,)*4, bool) for pl in PLANES}
    stack[(0, 1)][L-1, L-1, :, :] = True
    if kind == 'r2': stack[(2, 3)][:, :, L-1, L-1] = True
    def P(mu, nu): return (a[mu] + sh(a[nu], mu, 1) - sh(a[mu], nu, 1) - a[nu]) % 3
    def pl_action(Pv, S):
        # -beta [ (1 - lam S) cos(TP P) + lam S cos(TP (P+1)) ]
        return -beta*((1 - lam*S)*np.cos(TP*Pv) + lam*S*np.cos(TP*(Pv + 1)))
    par = (np.indices((L,)*4).sum(0) % 2)
    meas = []
    for sw in range(sweeps + therm):
        for mu in range(4):
            for p in (0, 1):
                old = a[mu].copy(); E = np.zeros((3,) + (L,)*4)
                for c in range(3):
                    a[mu] = np.where(par == p, c, old)
                    tot = np.zeros((L,)*4)
                    for nu in range(4):
                        if nu == mu: continue
                        pl = (mu, nu) if mu < nu else (nu, mu)
                        S = stack[pl].astype(float)
                        Pv = P(*pl)
                        A = pl_action(Pv, S)
                        # plaquettes containing link (mu at x): the plane plaquette at x and at x - nu
                        tot += A + np.roll(A, 1, axis=nu)
                    E[c] = tot
                w = np.exp(-(E - E.min(0)))
                cum = np.cumsum(w, 0); u = rng.random((L,)*4)*cum[-1]
                new = (u > cum[0]).astype(int) + (u > cum[1]).astype(int)
                a[mu] = np.where(par == p, new, old)
        if sw >= therm:
            dS = 0.0
            for pl in PLANES:
                if stack[pl].any():
                    Pv = P(*pl)[stack[pl]]
                    dS += -beta*np.sum(np.cos(TP*(Pv + 1)) - np.cos(TP*Pv))
            meas.append(dS)
    m = np.array(meas); nb = 10; blk = m[:len(m)//nb*nb].reshape(nb, -1).mean(1)
    return dict(L=L, beta=beta, kind=kind, lam=lam, mean=float(m.mean()), err=float(blk.std(ddof=1)/np.sqrt(nb)))
def gauss(n):
    x, w = np.polynomial.legendre.leggauss(n); return (x + 1)/2, w/2
if __name__ == '__main__':
    Ls = [int(x) for x in sys.argv[1].split(',')]; sweeps = int(sys.argv[2]); therm = int(sys.argv[3]); nl = int(sys.argv[4]); procs = int(sys.argv[5])
    lams, wts = gauss(nl)
    jobs = [(L, beta, kind, float(lam), sweeps, therm, 255 + 1000*L + int(beta*10) + 7*i + (500 if kind == 'r2' else 0))
            for L in Ls for beta in (0.4, 1.2) for kind in ('r1', 'r2') for i, lam in enumerate(lams)]
    jobs.sort(key=lambda j: -j[0])
    t0 = time.time()
    with mp.Pool(procs) as pool: res = pool.map(chain, jobs, chunksize=1)
    out = {}
    for L in Ls:
        for beta in (0.4, 1.2):
            r = {}
            for kind in ('r1', 'r2'):
                rows = sorted([x for x in res if x['L'] == L and x['beta'] == beta and x['kind'] == kind], key=lambda x: x['lam'])
                lnr = -sum(w*x['mean'] for w, x in zip(wts, rows)); err = np.sqrt(sum((w*x['err'])**2 for w, x in zip(wts, rows)))
                r[kind] = (lnr, err)
            r1, r2 = np.exp(r['r1'][0]), np.exp(r['r2'][0])
            Re, Rm, Rd = (1 - r1)/(1 + 2*r1), (r1 + 2*r2)/(1 + 2*r1), (r1 - r2)/(1 + 2*r1)
            out[f'{L}_{beta}'] = dict(ln_r1=r['r1'], ln_r2=r['r2'], R_electric=Re, R_magnetic=Rm, R_dyonic=Rd)
            print(f'RESULT L={L} beta={beta} ln r1={r["r1"][0]:.4f}+-{r["r1"][1]:.4f} ln r2={r["r2"][0]:.4f}+-{r["r2"][1]:.4f} R_e={Re:.4f} R_m={Rm:.4f} R_d={Rd:.4f}', flush=True)
    print('ELAPSED', round(time.time() - t0), 's')
    print('JSON', json.dumps(out))
