"""t269: t265's 3-covering search for the four primes t268's 2-descent left open, |s|, |t| <= 1500."""
import numpy as np, sys, time
sys.argv = sys.argv[:1]
import importlib.util
src = open(__file__.replace('t269_open_four.py', 't265_certify.py')).read().split('zero = {}')[0].replace('SB = 400', 'SB = 1500')
exec(src)
t0 = time.time(); res = {}
for p in (10531, 15319, 15859, 19891):
    pi = find_pi(p); found = {}
    for name, (i, j) in LINES.items():
        r = search(p, i, j, pi)
        if r: found[name] = r
    res[p] = found
    print(f'p {p}:', ', '.join(f'{k} (s, t, z) = {v[:3]}' for k, v in found.items()) or 'no points', flush=True)
n2 = sum(len(f) >= 2 for f in res.values())
print('certified rank 2:', n2, 'of 4')
print('SCORES  P1', n2 >= 3, ' P2', not any(len(f) == 1 for f in res.values()))
print('ELAPSED', round(time.time() - t0), 's')
