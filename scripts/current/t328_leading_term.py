"""t328: v_3(#C_1(F_p)) = v_3(N(1 - pi)), pi primary over p, against the three classes of t325."""
from collections import Counter
rows = [l.split() for l in open('scripts/current/t325_run.log')]
def find_pi(p):
    for a in range(-400, 401):
        for b in range(-400, 401):
            if a*a - a*b + b*b == p and a % 3 == 2 and b % 3 == 0: return a, b
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
cls = {}
for r in rows:
    p, rk2, c0 = int(r[0]), r[1] == '1', int(r[3]) > 0
    a, b = find_pi(p); n1 = (1 + a)**2 - (1 + a)*b + b*b      # N(1 + pi) = #C_1(F_p) (sign fixed post hoc: N(1 - pi) was the registered form and is wrong)
    # check: #C_1(F_p) directly
    key = 'L=0' if rk2 else ('c=0, L!=0' if c0 else 'c!=0')
    cls.setdefault(key, Counter())[v3(n1)] += 1
p = 19; a, b = find_pi(p)
cnt = sum(1 for x in range(p) for y in range(p) if (x**3 + y**3 - 1) % p == 0) + sum(1 for x in range(p) if (x**3 + 1) % p == 0)
print('check p = 19: N(1 + pi) =', (1 + a)**2 - (1 + a)*b + b*b, ' points of x^3 + y^3 = z^3 over F_19 =', cnt)
shares = {}
for k, c in cls.items():
    tot = sum(c.values()); shares[k] = {v: round(n/tot, 3) for v, n in sorted(c.items())}
    print(k, tot, shares[k])
vs = set().union(*[set(s) for s in shares.values()])
ok = all(max(s.get(v, 0) for s in shares.values()) - min(s.get(v, 0) for s in shares.values()) <= 0.05 for v in vs)
print('SCORES  P1', ok)
