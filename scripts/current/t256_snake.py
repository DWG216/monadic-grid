"""t256: 't Hooft twist free energies in 4D Z3 gauge theory by the snake algorithm (de Forcrand, Pepe): Z(twist)/Z(0) = prod_k Z_{k+1}/Z_k,
twisting one stack plaquette at a time; each ratio is <exp(-dS_{k+1})>_k, a single-plaquette observable. r2 continues the snake on the (2,3) stack with the (0,1) stack fully twisted."""
import numpy as np, sys, json, multiprocessing as mp, time
TP = 2*np.pi/3
PLANES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def sh(A, nu, s): return np.roll(A, -s, axis=nu)
def stack_sites(L, pl):
    if pl == (0, 1): return [(L-1, L-1, i, j) for i in range(L) for j in range(L)]
    return [(i, j, L-1, L-1) for i in range(L) for j in range(L)]
def ensemble(args):
    L, beta, plane2, k, sweeps, therm, seed = args
    rng = np.random.default_rng(seed)
    a = np.zeros((4, L, L, L, L), dtype=np.int64)           # cold start (ordered phase)
    W = {pl: np.zeros((L,)*4) for pl in PLANES}
    s1 = stack_sites(L, (0, 1)); s2 = stack_sites(L, (2, 3))
    if not plane2:
        for x in s1[:k]: W[(0, 1)][x] = 1.0
        target = ((0, 1), s1[k])
    else:
        for x in s1: W[(0, 1)][x] = 1.0
        for x in s2[:k]: W[(2, 3)][x] = 1.0
        target = ((2, 3), s2[k])
    def P(mu, nu): return (a[mu] + sh(a[nu], mu, 1) - sh(a[mu], nu, 1) - a[nu]) % 3
    par = np.indices((L,)*4).sum(0) % 2
    meas = []
    for sw in range(sweeps + therm):
        for mu in range(4):
            for p in (0, 1):
                old = a[mu].copy(); E = np.zeros((3,) + (L,)*4)
                for c in range(3):
                    a[mu] = np.where(par == p, c, old); tot = np.zeros((L,)*4)
                    for nu in range(4):
                        if nu == mu: continue
                        pl = (mu, nu) if mu < nu else (nu, mu)
                        A = -beta*np.cos(TP*(P(*pl) + W[pl]))
                        tot += A + np.roll(A, 1, axis=nu)
                    E[c] = tot
                w = np.exp(-(E - E.min(0))); cum = np.cumsum(w, 0); u = rng.random((L,)*4)*cum[-1]
                a[mu] = np.where(par == p, (u > cum[0]).astype(int) + (u > cum[1]).astype(int), old)
        if sw >= therm:
            pl, x = target; Pv = P(*pl)[x] + W[pl][x]
            dS = -beta*(np.cos(TP*(Pv + 1)) - np.cos(TP*Pv))
            meas.append(np.exp(-dS))
    m = np.array(meas); nb = 10; blk = m[:len(m)//nb*nb].reshape(nb, -1).mean(1)
    mean = m.mean(); err = blk.std(ddof=1)/np.sqrt(nb)
    return dict(L=L, beta=beta, plane2=plane2, k=k, lnratio=float(np.log(mean)), err=float(err/mean))
if __name__ == '__main__':
    Ls = [int(x) for x in sys.argv[1].split(',')]; beta = float(sys.argv[2]); sweeps = int(sys.argv[3]); therm = int(sys.argv[4]); procs = int(sys.argv[5])
    jobs = [(L, beta, p2, k, sweeps, therm, 256 + 100000*L + 1000*p2 + k) for L in Ls for p2 in (0, 1) for k in range(L*L)]
    jobs.sort(key=lambda j: -j[0])
    t0 = time.time()
    with mp.Pool(procs) as pool: res = pool.map(ensemble, jobs, chunksize=1)
    for L in Ls:
        a1 = [r for r in res if r['L'] == L and r['plane2'] == 0]; a2 = [r for r in res if r['L'] == L and r['plane2'] == 1]
        ln1 = sum(r['lnratio'] for r in a1); e1 = np.sqrt(sum(r['err']**2 for r in a1))
        ln21 = sum(r['lnratio'] for r in a2); e21 = np.sqrt(sum(r['err']**2 for r in a2))
        ln2 = ln1 + ln21; e2 = np.sqrt(e1**2 + e21**2)
        r1, r2 = np.exp(ln1), np.exp(ln2)
        Re, Rm, Rd = (1 - r1)/(1 + 2*r1), (r1 + 2*r2)/(1 + 2*r1), (r1 - r2)/(1 + 2*r1)
        print(f'RESULT L={L} beta={beta} ln r1={ln1:.4f}+-{e1:.4f} ln r2={ln2:.4f}+-{e2:.4f} ln r1/L^2={ln1/L**2:.4f} R_e={Re:.6f} R_m={Rm:.3e} R_d={Rd:.3e}', flush=True)
    print('ELAPSED', round(time.time() - t0), 's', flush=True)
