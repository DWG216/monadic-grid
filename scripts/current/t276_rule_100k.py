"""t276: V_{(p-1)/3}(0) mod p for all primes p = 1 mod 9 below 100000; compare with t266's certified cube sums."""
import numpy as np, time, sys
src = open('t266_sieve.py').read().split("print('certified primes")[0]
exec(src)                                  # defines cert, res (t266 sieve, about 1 s)
cert1 = set(res[1])
def V0(N, p):
    # coefficients of V_n mod p truncated to degree N - n + 1
    a = np.zeros(N + 4, np.int64); b = np.zeros(N + 4, np.int64); b[0] = 1
    for k in range(N):
        L = N - k + 2                      # degrees needed for V_{k+1}: <= N - (k+1); keep a margin
        d = np.zeros(N + 4, np.int64)
        idx = np.arange(1, L + 2, dtype=np.int64)
        db = (b[1:L + 2]*idx) % p           # V_k' coefficients, degree 0..L
        d[:L + 1] -= db
        d[3:L + 1] += 8*db[:L - 2]
        d[2:L + 1] -= ((16*k + 3) % p)*b[:L - 1]
        d[1:L + 1] -= ((4*k*(2*k - 1)) % p)*a[:L]
        d %= p; d[L + 1:] = 0
        a, b = b, d
    return int(b[0])
t0 = time.time()
PR = [p for p in range(10, 100000) if sv[p] and p % 9 == 1]
div = {}
for p in PR:
    div[p] = V0((p - 1)//3, p) == 0
    print(f'p {p}: divides {div[p]}', flush=True)
s = open('t268_aws_results.log').read().split('above):\n')[1].split('\nNote')[0]
R = dict(map(int, x.split(':')) for x in s.split())
for p in (10531, 15319, 15859, 19891): R[p] = 0
miss = sorted(p for p in cert1 if not div[p])
P1 = not miss
P2 = all(div[p] == (R[p] == 2) for p in R)
band = [p for p in PR if 50000 <= p < 100000]; sh = sum(div[p] for p in band)/len(band)
for a in range(0, 100000, 10000):
    v = [p for p in PR if a <= p < a + 10000]; print(f'{a}-{a+10000}: {sum(div[p] for p in v)} of {len(v)} divide')
print('primes', len(PR), ' divide', sum(div.values()), ' proved non-cube-sums', len(PR) - sum(div.values()), ' t266 certified missing from rule:', miss)
print('share 50000-100000:', round(sh, 3))
print('SCORES  P1', P1, ' P2', P2, ' P3', sh < 0.29)
print('ELAPSED', round(time.time() - t0), 's')
