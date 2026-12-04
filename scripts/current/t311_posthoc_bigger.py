"""t311 POST HOC (not the registered run): bounds raised to 10^7 (the registered search to 3*10^5 took 1 s per prime); the six primes by explicit 2-coverings: ell2cover gives the everywhere locally soluble quartics y^2 = q(x) with maps to E; hyperellratpoints searches them to a large bound; images tested for independence (rented machine, PARI via cypari2)."""
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(8*10**9)
P = [32203, 49339, 56773, 68743, 75169, 86131]
def count(E, pts):
    best = min(len(pts), 1)
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if float(pari.matdet(pari.ellheightmatrix(E, [pts[i], pts[j]]))) > 1e-6: return 2
    return best
done = []; t0 = time.time()
for p in P:
    E = pari(f'ellinit([0,0,0,0,-432*{p}^2])'); ts = time.time()
    pool = []
    for seed in range(1, 9):
        pari.setrand(seed)
        for Q in pari.ellrank(E, 1)[3]:
            if all(str(Q) != str(R) for R in pool): pool.append(Q)
    covers = pari.ell2cover(E)
    print(f'p {p}: {len(covers)} 2-covers; starting points {len(pool)}', flush=True)
    got = count(E, pool)
    for B in (10**6, 3*10**6, 10**7):
        if got >= 2 or time.time() - ts > 1500: break
        for cv in covers:
            q, m = cv[0], cv[1]
            try: pts = pari.hyperellratpoints(q, B)
            except Exception as e: print(f'   bound {B}: {e}', flush=True); continue
            for pt in pts:
                try:
                    Pm = pari.subst(pari.subst(m, 'x', pt[0]), 'y', pt[1])
                    if pari.ellisoncurve(E, Pm) and str(Pm) != '[0]' and all(str(Pm) != str(R) for R in pool): pool.append(Pm)
                except Exception: pass
            got = count(E, pool)
            if got >= 2: break
        print(f'   bound {B}: independent points {got}, pool {len(pool)}, {time.time() - ts:.0f} s', flush=True)
    hs = sorted(round(float(pari.ellheight(E, Q)), 3) for Q in pool)[:6]
    print(f'p {p}: independent points {got}, heights {hs}', flush=True)
    if got >= 2: done.append(p)
print(f'two points: {len(done)} of 6 {done}; total {time.time() - t0:.0f} s')
print('post hoc: two points for', len(done), 'of 6')
