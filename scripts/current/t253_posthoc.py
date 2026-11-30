"""t253 post hoc (not registered): normalised values 9 L p^(1/3)/Omega0 for p = 1 mod 9 with L(1) != 0, and the zero share by the cubic characters of 2 and 3."""
import math, re
Om0 = math.gamma(1/3)**3/(2*math.pi*math.sqrt(3))
rows = []
for l in open('t253_run1.log'):
    m = re.match(r'p\s+(\d+): L\(1\) = (-?[\d.]+).*2 a cube: (\w+); 3 a cube: (\w+)', l)
    if m: rows.append((int(m.group(1)), float(m.group(2)), m.group(3) == 'True', m.group(4) == 'True'))
for p, L, two, three in rows:
    if abs(L) > 1e-6:
        v = 9*L*p**(1/3)/Om0; n = round(v); j = 0; s = n
        while s % 3 == 0: s //= 3; j += 1
        print(f'p {p}: 9R = {v:.6f} = 3^{j} * {s}')
from collections import Counter
c = Counter(); z = Counter()
for p, L, two, three in rows: c[(two, three)] += 1; z[(two, three)] += abs(L) < 1e-6
for key in sorted(c): print('2 cube, 3 cube =', key, ': zeros', z[key], 'of', c[key])
