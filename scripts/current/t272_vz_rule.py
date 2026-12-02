"""t272: p | V_{(p-1)/3}(0) (Rodriguez Villegas-Zagier) against the proved ranks of x^3 + y^3 = p, p = 1 mod 9 < 20000."""
import numpy as np, time
def V(n, mod=None):
    a, b = np.zeros(1, object), np.array([1], object)        # V_{-1}, V_0 (exact) or int64 mod p
    if mod: a, b = a.astype(np.int64), b.astype(np.int64)
    for k in range(n):
        d = np.zeros(len(b) + 3, a.dtype)
        db = b[1:]*np.arange(1, len(b), dtype=a.dtype) if len(b) > 1 else np.zeros(0, a.dtype)
        if mod: db %= mod
        d[3:3 + len(db)] += 8*db; d[:len(db)] -= db
        c1 = (16*k + 3) % mod if mod else 16*k + 3; c2 = (4*k*(2*k - 1)) % mod if mod else 4*k*(2*k - 1)
        d[2:2 + len(b)] -= c1*b
        d[1:1 + len(a)] -= c2*a
        if mod: d %= mod
        while len(d) > 1 and d[-1] == 0: d = d[:-1]
        a, b = b, d
    return b
print('V_1', list(V(1)), ' V_2', list(V(2)))
P1 = list(V(1)) == [0, 0, -3] and list(V(2)) == [0, 2, 0, 0, 9]
s = open('t268_aws_results.log').read().split('above):\n')[1].split('\nNote')[0]
R = dict(map(int, x.split(':')) for x in s.split())
for p in (10531, 15319, 15859, 19891): R[p] = 0
t0 = time.time(); bad = []
for p in sorted(R):
    v0 = int(V((p - 1)//3, p)[0]) % p
    if (v0 == 0) != (R[p] == 2): bad.append((p, R[p], v0))
    print(f'p {p}: V(0) mod p = {v0}, rank {R[p]}', flush=True)
print('exceptions:', bad)
print('SCORES  P1', P1, ' P2', not bad)
print('ELAPSED', round(time.time() - t0), 's')
