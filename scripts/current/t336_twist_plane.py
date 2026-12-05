"""t336 (exploratory): the aether plane of cubic twists C_D, D = 3^a p^b (a, b in Z/3), at p = 1 mod 9.
Values 9 L(C_D, 1) D^(1/3) / Omega0 and their 3-adic valuations; conductor 3^e p^2 by smallest spread (e in 2..6)."""
import sys
src = open('t326_first_layer.py').read().split('rule = set(')[0].replace('NMAX = 400000', 'NMAX = 1300000')
exec(src)
ps = [int(x) for x in sys.argv[1:]]
for p in ps:
    row = []
    for a in range(3):
        for b in (1, 2):
            D = 3**a * p**b
            sp, e, eps, v = L1(D, p)
            val = 9*v*D**(1/3)/Om0
            row.append(((a, b), e, eps, round(val, 3), v3(round(val)) if abs(val) > 0.5 else 'inf', '%.0e' % sp))
    print(p, row, flush=True)
