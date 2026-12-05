"""t323 post hoc (labelled): implementation fix: the w symbol has order 3, so its label is k // 3, not k % 3 (the registered run put every prime in one bin). Plus a chi-squared check of the lambda bins."""
from collections import Counter, defaultdict
def isprime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
rule = set(int(x) for x in open('/tmp/rule482.txt').read().split())
ps = [p for p in range(19, 100000) if p % 9 == 1 and isprime(p)]
def find_pi(p):
    for a in range(-400, 401):
        for b in range(-400, 401):
            if a*a - a*b + b*b == p: return a, b
stats = {k: defaultdict(lambda: [0, 0]) for k in ('w', '3', 'lambda')}
for p in ps:
    a, b = find_pi(p)
    r = next(r for r in range(2, p) if (r*r + r + 1) % p == 0)
    # choose the root r so that pi = a + b w vanishes: w -> r with a + b r = 0 mod p
    if (a + b*r) % p != 0: r = (p - 1 - r) % p
    assert (a + b*r) % p == 0
    e = (p - 1)//9
    sw = pow(r, e, p); s3 = pow(3, e, p); sl = pow((1 - r) % p, e, p)
    # canonical labels: exponent k with value = g^k for a fixed primitive 9th root (use powers of sw-independent generator)
    g = next(x for x in range(2, p) if pow(x, (p-1)//3, p) != 1 and pow(x, (p-1)//9 * 3, p) != 1)
    z = pow(g, e, p)
    lab = lambda v: next(k for k in range(9) if pow(z, k, p) == v)
    rk2 = p in rule
    for key, v in (('w', sw), ('3', s3), ('lambda', sl)):
        L = lab(v) // 3 if key == 'w' else lab(v)
        stats[key][L][0] += 1; stats[key][L][1] += rk2
tot = len(ps); share = len([p for p in ps if p in rule]) / tot
print(f'primes {tot}, rank 2 {len([p for p in ps if p in rule])}, share {share:.3f}')
res = {}
for key in ('w', '3', 'lambda'):
    rows = sorted(stats[key].items())
    ok = all(abs(r2/n - share) <= 0.05 for _, (n, r2) in rows if n >= 30)
    res[key] = ok
    print(key, [(k, n, round(r2/n, 3)) for k, (n, r2) in rows], 'within 0.05:', ok)
print('SCORES  P1', res['w'], ' P2', res['3'], ' P3', res['lambda'])
for key in ('w', '3', 'lambda'):
    chi = sum((r2 - n*share)**2/(n*share*(1-share)) for _, (n, r2) in stats[key].items())
    print(key, 'chi-squared', round(chi, 2), 'on', len(stats[key]) - 1, 'degrees of freedom')
