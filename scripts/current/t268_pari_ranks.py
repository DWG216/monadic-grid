"""t268: 2-descent ranks (PARI ellrank) of y^2 = x^3 - 432 p^2 (x^3 + y^3 = p) for p = 1 mod 9, p < 20000. Runs on the rented machine."""
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
P = [p for p in range(2, 20000) if p % 9 == 1 and all(p % d for d in range(2, int(p**0.5) + 1))]
t0 = time.time(); rows = []
for p in P:
    r = pari(f'ellrank(ellinit([0,0,0,0,-432*{p}^2]))')
    lo, hi = int(r[0]), int(r[1]); rows.append((p, lo, hi))
    print(f'p {p}: rank in [{lo}, {hi}]', flush=True)
known2 = {19, 37, 127, 163, 271, 379, 397, 433, 523, 631, 829, 883, 919, 937, 1063, 1171, 1459, 1531, 1567, 1621, 1657, 1801, 2089, 2269, 2539, 2557, 2647, 2791}
P1 = all((lo == hi == 2) == (p in known2) and lo == hi for p, lo, hi in rows if p < 3000)
settled = [(p, lo) for p, lo, hi in rows if lo == hi]
P2 = len(settled) >= 0.9*len(rows)
P3 = all(r in (0, 2) for p, r in settled)
def share(a, b):
    s = [r for p, r in settled if a <= p < b]; return sum(r == 2 for r in s)/max(len(s), 1), len(s)
s1, n1 = share(3000, 10000); s2, n2 = share(10000, 20000)
print(f'primes {len(rows)}, settled {len(settled)}; unsettled: {[(p, lo, hi) for p, lo, hi in rows if lo != hi][:20]}')
print(f'rank-2 share among settled: {s1:.3f} of {n1} (3000-10000), {s2:.3f} of {n2} (10000-20000)')
print('SCORES  P1', P1, ' P2', P2, ' P3', P3, ' P4', s2 < s1)
print('ELAPSED', round(time.time() - t0), 's')
