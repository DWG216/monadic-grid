"""t310: two independent points for the last six rule primes, searching E: y^2 = x^3 - 432 p^2 and its 3-isogenous curve E': y^2 = x^3 + 16 p^2 (rented machine, PARI via cypari2)."""
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
P = [32203, 49339, 56773, 68743, 75169, 86131]
def count(E, pts):
    best = min(len(pts), 1)
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if float(pari.matdet(pari.ellheightmatrix(E, [pts[i], pts[j]]))) > 1e-6:
                for k in range(j + 1, len(pts)):
                    if float(pari.matdet(pari.ellheightmatrix(E, [pts[i], pts[j], pts[k]]))) > 1e-6: return 3
                best = 2
    return best
res = {}; t0 = time.time()
for p in P:
    out = {}
    for name, coeffs, efforts, seeds in (("E'", f'[0,0,0,0,16*{p}^2]', range(0, 7), range(1, 11)), ("E", f'[0,0,0,0,-432*{p}^2]', range(6, 9), range(1, 6))):
        E = pari(f'ellinit({coeffs})'); pool = []; got = 0; ts = time.time()
        for effort in efforts:
            for seed in seeds:
                pari.setrand(1000*effort + seed)
                try: r = pari.ellrank(E, effort)
                except Exception as e: print(f'p {p} {name} effort {effort}: {e}', flush=True); continue
                for Q in r[3]:
                    if all(str(Q) != str(R) for R in pool): pool.append(Q)
                got = count(E, pool)
                if got >= 2 or time.time() - ts > 300: break
            if got >= 2 or time.time() - ts > 300: break
        hs = [round(float(pari.ellheight(E, Q)), 3) for Q in pool[:4]]
        out[name] = (got, hs, [str(Q) for Q in pool[:3]])
        print(f'p {p} on {name}: independent points {got}, heights {hs}, points {[str(Q) for Q in pool[:3]]}  ({time.time() - ts:.0f} s)', flush=True)
        if got >= 2: break
    res[p] = max(v[0] for v in out.values())
two = [p for p in P if res[p] >= 2]
print(f'two points: {len(two)} of {len(P)} {two}; total {time.time() - t0:.0f} s')
print('SCORES  P1', len(two) >= 4, ' P2', len(two) == 6, ' P3', all(v < 3 for v in res.values()))
