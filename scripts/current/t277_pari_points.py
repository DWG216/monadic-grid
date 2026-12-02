"""t277: PARI ellrank for the 215 primes with L(1) = 0 and no points (t276). Runs on the rented machine."""
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
P = [int(x) for x in open('/opt/t277/open.txt').read().split() if int(x) >= 20000]
t0 = time.time(); rows = []
for p in P:
    r = pari(f'ellrank(ellinit([0,0,0,0,-432*{p}^2]))')
    lo, hi = int(r[0]), int(r[1]); rows.append((p, lo, hi))
    print(f'p {p}: [{lo}, {hi}] t {round(time.time() - t0)}', flush=True)
n2 = sum(lo == 2 for p, lo, hi in rows)
print('primes', len(rows), ' rank 2 proved', n2, ' open', [(p, lo, hi) for p, lo, hi in rows if lo != 2])
print('SCORES  P1', n2 >= 0.8*len(rows), ' P2', not any(hi == 0 for p, lo, hi in rows), ' P3', not any(lo == 1 for p, lo, hi in rows))
print('ELAPSED', round(time.time() - t0), 's')
