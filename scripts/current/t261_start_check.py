"""t261: start-dependence check of the t258 integrand for r1 (single twisted stack in plane (0,1)).
Same lattice, action and observable as t258; each lambda point is run from a cold start (all links 1, as in t258-t260)
and from a hot start (random SU(3) links). Reports per-point integrands, first/second-half drift, and ln r1 per start."""
import numpy as np, sys, time, multiprocessing as mp
import su3_lattice as S
def chain(args):
    L, beta, lam, sweeps, therm, seed, start = args
    m1 = np.zeros((L,)*4, bool); m1[L-1, L-1, :, :] = True
    f = (1 - lam) + lam*S.Z3
    tw = {(0, 1): (m1, f)}
    lat = S.Lattice(L, beta, seed=seed, twist=tw)
    if start == 'hot':
        g = lat.rng.normal(size=lat.U.shape) + 1j*lat.rng.normal(size=lat.U.shape)
        lat.U = S.reunit(g)
    meas = []
    for sw in range(sweeps + therm):
        lat.sweep()
        if sw >= therm:
            P = lat.plaq(0, 1)[m1]
            meas.append(-(beta/3)*np.real(np.trace((S.Z3 - 1)*P, axis1=-2, axis2=-1)).sum())
    m = np.array(meas); nb = 10; blk = m[:len(m)//nb*nb].reshape(nb, -1).mean(1)
    h1, h2 = blk[:nb//2], blk[nb//2:]
    se = lambda b: float(b.std(ddof=1)/np.sqrt(len(b)))
    return dict(lam=lam, start=start, mean=float(m.mean()), err=se(blk), h1=float(h1.mean()), e1=se(h1), h2=float(h2.mean()), e2=se(h2), plaq=float(lat.mean_plaq()))
def gauss(n):
    x, w = np.polynomial.legendre.leggauss(n); return (x + 1)/2, w/2
if __name__ == '__main__':
    L = int(sys.argv[1]); beta = float(sys.argv[2]); sweeps = int(sys.argv[3]); therm = int(sys.argv[4]); nl = int(sys.argv[5]); procs = int(sys.argv[6])
    lams, wts = gauss(nl)
    jobs = [(L, beta, float(lam), sweeps, therm, 261 + 1000*L + 7*i + (500 if st == 'hot' else 0), st) for st in ('cold', 'hot') for i, lam in enumerate(lams)]
    t0 = time.time()
    with mp.Pool(procs) as pool: res = pool.map(chain, jobs, chunksize=1)
    for x in sorted(res, key=lambda x: (x['lam'], x['start'])):
        print(f"POINT lam={x['lam']:.4f} {x['start']:4s} dS={x['mean']:.4f}+-{x['err']:.4f} half1={x['h1']:.4f}+-{x['e1']:.4f} half2={x['h2']:.4f}+-{x['e2']:.4f} <P>={x['plaq']:.4f}", flush=True)
    for st in ('cold', 'hot'):
        rows = sorted([x for x in res if x['start'] == st], key=lambda x: x['lam'])
        v = -sum(w*x['mean'] for w, x in zip(wts, rows)); e = float(np.sqrt(sum((w*x['err'])**2 for w, x in zip(wts, rows))))
        print(f"RESULT L={L} beta={beta} start={st} ln r1={v:.4f}+-{e:.4f}", flush=True)
    print('ELAPSED', round(time.time() - t0), 's', flush=True)
