"""t291: yes-certificate sizes for the rank-2 cube sums p = 1 mod 9 below 100000 (runs on the rented machine, PARI via cypari2).
E_p: y^2 = x^3 - 432 p^2 (isomorphic over Q to x^3 + y^3 = p). Generators from ellrank, saturated, LLL-reduced on the height form.
Heights are PARI's canonical heights (PARI's normalization, the one used in its BSD routines)."""
import cypari2, time, math
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
P = [p for p in range(19, 100000, 18) if pari.isprime(p)]
t0 = time.time(); rows = []; skipped = []
for p in P:
    E = pari(f'ellinit([0,0,0,0,-432*{p}^2])')
    r = pari.ellrank(E)
    lo, hi, pts = int(r[0]), int(r[1]), r[3]
    if hi < 2: continue
    if lo != 2 or len(pts) < 2: skipped.append(p); continue
    pts = pari.ellsaturation(E, pts, 200)
    G = pari.ellheightmatrix(E, pts); U = pari.qflllgram(G)
    gens = []
    for j in range(2):
        Q = [0]
        for i in range(2):
            c = int(U[i][j])
            if c: Q = pari.elladd(E, Q, pari.ellmul(E, pts[i], c))
        gens.append(Q)
    hs = sorted(float(pari.ellheight(E, Q)) for Q in gens)
    reg = float(pari.matdet(pari.ellheightmatrix(E, gens)))
    digits = sum(len(str(abs(int(pari.numerator(c))))) + len(str(int(pari.denominator(c)))) for Q in gens for c in Q)
    nocert = 7.6*math.sqrt(27)*p
    rows.append((p, reg, hs[0], hs[1], digits, nocert))
    print(f'p {p} reg {reg:.4f} h {hs[0]:.4f} {hs[1]:.4f} digits {digits} nocert_terms {nocert:.0f}', flush=True)
n = len(rows)
X = [math.log(r[0]) for r in rows]; Y = [math.log(r[1]) for r in rows]
mx, my = sum(X)/n, sum(Y)/n
slope = sum((x-mx)*(y-my) for x, y in zip(X, Y))/sum((x-mx)**2 for x in X)
share = sum(r[2] < 2*math.log(r[0]) for r in rows)/n
P3 = all(r[5] > r[4] for r in rows)
print('rank-2 primes', n, ' skipped (rank 2 not proved by ellrank)', skipped)
print(f'slope log reg vs log p {slope:.3f}; share h_min < 2 log p {share:.3f}; max digits {max(r[4] for r in rows)}')
print('SCORES  P1', slope < 1, ' P2', share >= 0.9, ' P3', P3)
print('ELAPSED', round(time.time() - t0), 's')
