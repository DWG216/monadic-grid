"""t329 (exploratory, to find the congruence): 9 L(1) n^(1/3)/Omega0 for n = p and n = p^2 at sample primes of the three classes."""
import sys
src = open('t326_first_layer.py').read().split("rule = set(")[0]
exec(src)
rows = [l.split() for l in open('t325_run.log')]
def cls(r): return 'L=0' if r[1] == '1' else ('deep' if int(r[3]) > 0 else 'plain')
pick = {'L=0': [], 'deep': [], 'plain': []}
for r in rows:
    p = int(r[0]); k = cls(r)
    if p < 9000 and len(pick[k]) < 8: pick[k].append(p)
for k, ps in pick.items():
    for p in ps:
        res = []
        for n_tw in (p, p*p):
            spread, aexp, eps, L = L1(n_tw, p)
            res.append((n_tw, aexp, eps, round(9*L*n_tw**(1/3)/Om0, 4), f'{spread:.0e}'))
        print(k, p, res, flush=True)
