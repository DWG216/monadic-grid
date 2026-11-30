"""t258: SU(3) 't Hooft flux sectors by thermodynamic integration over the twisted plaquette stack (factor (1 - lam) + lam z, z = e^{2 pi i/3}).
r1 = Z(m=1,k=0)/Z(0,0) (stack in plane (0,1)); r2 = Z(1,1)/Z(0,0) (stacks in (0,1) and (2,3)). R formulas as in t255."""
import numpy as np, sys, time, multiprocessing as mp
import su3_lattice as S
def chain(args):
    L, beta, kind, lam, sweeps, therm, seed = args
    m1 = np.zeros((L,)*4, bool); m1[L-1, L-1, :, :] = True
    m2 = np.zeros((L,)*4, bool); m2[:, :, L-1, L-1] = True
    f = (1 - lam) + lam*S.Z3
    tw = {(0, 1): (m1, f)}
    if kind == 'r2': tw[(2, 3)] = (m2, f)
    lat = S.Lattice(L, beta, seed=seed, twist=tw)
    meas = []; plaqs = []
    for sw in range(sweeps + therm):
        lat.sweep()
        if sw >= therm:
            d = 0.0
            for pl, (mask, _) in tw.items():
                P = lat.plaq(*pl)[mask]
                d += -(beta/3)*np.real(np.trace((S.Z3 - 1)*P, axis1=-2, axis2=-1)).sum()
            meas.append(d)
            if sw % 10 == 0: plaqs.append(lat.mean_plaq())
    m = np.array(meas); nb = 10; blk = m[:len(m)//nb*nb].reshape(nb, -1).mean(1)
    return dict(L=L, beta=beta, kind=kind, lam=lam, mean=float(m.mean()), err=float(blk.std(ddof=1)/np.sqrt(nb)), plaq=float(np.mean(plaqs)))
def gauss(n):
    x, w = np.polynomial.legendre.leggauss(n); return (x + 1)/2, w/2
if __name__ == '__main__':
    Ls = [int(x) for x in sys.argv[1].split(',')]; beta = float(sys.argv[2]); sweeps = int(sys.argv[3]); therm = int(sys.argv[4]); nl = int(sys.argv[5]); procs = int(sys.argv[6])
    lams, wts = gauss(nl)
    jobs = [(L, beta, kind, float(lam), sweeps, therm, 258 + 1000*L + 7*i + (500 if kind == 'r2' else 0)) for L in Ls for kind in ('r1', 'r2') for i, lam in enumerate(lams)]
    jobs.sort(key=lambda j: -j[0]); t0 = time.time()
    with mp.Pool(procs) as pool: res = pool.map(chain, jobs, chunksize=1)
    for L in Ls:
        r = {}
        for kind in ('r1', 'r2'):
            rows = sorted([x for x in res if x['L'] == L and x['kind'] == kind], key=lambda x: x['lam'])
            r[kind] = (-sum(w*x['mean'] for w, x in zip(wts, rows)), float(np.sqrt(sum((w*x['err'])**2 for w, x in zip(wts, rows)))))
        plaq = np.mean([x['plaq'] for x in res if x['L'] == L])
        r1, r2 = np.exp(r['r1'][0]), np.exp(r['r2'][0])
        Re, Rm, Rd = (1 - r1)/(1 + 2*r1), (r1 + 2*r2)/(1 + 2*r1), (r1 - r2)/(1 + 2*r1)
        print(f'RESULT L={L} beta={beta} <P>={plaq:.4f} ln r1={r["r1"][0]:.4f}+-{r["r1"][1]:.4f} ln r2={r["r2"][0]:.4f}+-{r["r2"][1]:.4f} R_e={Re:.4f} R_m={Rm:.4f} R_d={Rd:.4f}', flush=True)
    print('ELAPSED', round(time.time() - t0), 's', flush=True)
