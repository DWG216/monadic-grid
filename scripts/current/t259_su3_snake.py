"""t259: SU(3) twist free energies by the snake algorithm with sub-steps: the stack plaquettes are twisted one at a time, each in n sub-steps of the factor (1 - s/n) + (s/n) z;
each sub-ratio is <exp(-dS)> with dS = -(beta/3)(1/n) Re tr((z - 1) P) on that plaquette. r2 continues through the (2,3) stack with the (0,1) stack fully twisted."""
import numpy as np, sys, time, multiprocessing as mp
import su3_lattice as S
def stack(L, pl):
    return [(L-1, L-1, i, j) for i in range(L) for j in range(L)] if pl == (0, 1) else [(i, j, L-1, L-1) for i in range(L) for j in range(L)]
def ensemble(args):
    L, beta, p2, k, s, n, sweeps, therm, seed = args
    s1, s2 = stack(L, (0, 1)), stack(L, (2, 3))
    F = {(0, 1): np.ones((L,)*4, complex), (2, 3): np.ones((L,)*4, complex)}
    full, part = (s1[:k], s1[k]) if not p2 else (s1, s2[k])
    tpl = (0, 1) if not p2 else (2, 3)
    for x in (s1[:k] if not p2 else s1): F[(0, 1)][x] = S.Z3
    if p2:
        for x in s2[:k]: F[(2, 3)][x] = S.Z3
    F[tpl][part] = (1 - s/n) + (s/n)*S.Z3
    lat = S.Lattice(L, beta, seed=seed)
    for pl in F: lat.T[pl] = F[pl]
    meas = []
    for sw in range(sweeps + therm):
        lat.sweep()
        if sw >= therm:
            P = lat.plaq(*tpl)[part]
            dS = -(beta/3)*(1/n)*np.real(np.trace((S.Z3 - 1)*P))
            meas.append(np.exp(-dS))
    m = np.array(meas); nb = 10; blk = m[:len(m)//nb*nb].reshape(nb, -1).mean(1)
    return dict(L=L, p2=p2, k=k, s=s, ln=float(np.log(m.mean())), err=float(blk.std(ddof=1)/np.sqrt(nb)/m.mean()))
if __name__ == '__main__':
    Ls = [int(x) for x in sys.argv[1].split(',')]; beta = float(sys.argv[2]); n = int(sys.argv[3]); sweeps = int(sys.argv[4]); therm = int(sys.argv[5]); procs = int(sys.argv[6])
    jobs = [(L, beta, p2, k, s, n, sweeps, therm, 259 + 100000*L + 10000*p2 + 10*k + s) for L in Ls for p2 in (0, 1) for k in range(L*L) for s in range(n)]
    jobs.sort(key=lambda j: -j[0]); t0 = time.time()
    with mp.Pool(procs) as pool: res = pool.map(ensemble, jobs, chunksize=1)
    for L in Ls:
        a1 = [r for r in res if r['L'] == L and r['p2'] == 0]; a2 = [r for r in res if r['L'] == L and r['p2'] == 1]
        ln1 = sum(r['ln'] for r in a1); e1 = np.sqrt(sum(r['err']**2 for r in a1))
        ln2 = ln1 + sum(r['ln'] for r in a2); e2 = np.sqrt(e1**2 + sum(r['err']**2 for r in a2))
        r1, r2 = np.exp(ln1), np.exp(ln2)
        Re, Rm, Rd = (1 - r1)/(1 + 2*r1), (r1 + 2*r2)/(1 + 2*r1), (r1 - r2)/(1 + 2*r1)
        print(f'RESULT L={L} beta={beta} ln r1={ln1:.4f}+-{e1:.4f} ln r2={ln2:.4f}+-{e2:.4f} R_e={Re:.4f} R_m={Rm:.4f} R_d={Rd:.4f}', flush=True)
    print('ELAPSED', round(time.time() - t0), 's', flush=True)
