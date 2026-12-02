"""t271: rank (points or commas) of x^3 + y^3 = p, p = 1 mod 9 < 20000, against 'q is a cube mod p' for q = 2, 3, 5, 7."""
import collections
s = open('t268_aws_results.log').read().split('above):\n')[1].split('\nNote')[0]
R = dict(map(int, x.split(':')) for x in s.split())
for p in (10531, 15319, 15859, 19891): R[p] = 0          # t270
Q = (2, 3, 5, 7)
def cube(q, p): return pow(q, (p - 1)//3, p) == 1
P1 = True
for q in Q:
    for c in (True, False):
        n2 = sum(1 for p in R if cube(q, p) == c and R[p] == 2); n0 = sum(1 for p in R if cube(q, p) == c and R[p] == 0)
        print(f'q = {q}, cube = {c}: rank 2: {n2}, rank 0: {n0}, share {n2/(n2+n0):.3f}')
        P1 &= n2 >= 10 and n0 >= 10
cells = collections.defaultdict(lambda: [0, 0])
for p, r in R.items(): cells[tuple(cube(q, p) for q in Q)][r == 2] += 1
P2 = True
for k, (n0, n2) in sorted(cells.items()):
    print('cell', ''.join('C' if x else '.' for x in k), 'rank 0:', n0, 'rank 2:', n2)
    if n0 + n2 >= 10: P2 &= n0 > 0 and n2 > 0
sh = lambda c: sum(R[p] == 2 for p in R if cube(3, p) == c)/sum(1 for p in R if cube(3, p) == c)
print('share when 3 is a cube:', round(sh(True), 3), ' not a cube:', round(sh(False), 3))
print('SCORES  P1', P1, ' P2', P2, ' P3', abs(sh(True) - sh(False)) < 0.15)
