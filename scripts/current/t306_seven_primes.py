"""t306: the last 7 primes of the cube-sum rule below 100000: ellrank with rising effort and several seeds (rented machine, PARI via cypari2)."""
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
P = [32833, 35353, 42283, 66457, 72253, 75169, 86131]
found = {}; t0 = time.time()
for p in P:
    E = pari(f'ellinit([0,0,0,0,-432*{p}^2])'); best = None
    for effort in (1, 2, 3, 4, 5):
        for seed in range(1, 6):
            pari.setrand(1000*effort + seed)
            r = pari.ellrank(E, effort)
            lo, hi = int(r[0]), int(r[1])
            if lo >= 2:
                pts = pari.ellsaturation(E, r[3], 200)
                hs = [round(float(pari.ellheight(E, Q)), 3) for Q in pts]
                best = (effort, seed, lo, hi, hs, [str(Q) for Q in pts]); break
        if best: break
    found[p] = best
    print(f'p {p}: ' + (f'rank 2 proved (effort {best[0]}, seed {best[1]}), lower {best[2]}, upper {best[3]}, heights {best[4]}, points {best[5]}' if best else 'not proved up to effort 5'), f'  {time.time() - t0:.0f} s', flush=True)
n = sum(1 for v in found.values() if v)
print(f'proved {n} of {len(P)}')
print('SCORES  P1', n >= 5, ' P2', n == 7, ' P3', all((v is None) or v[2] == 2 for v in found.values()))
