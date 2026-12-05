"""t321: the plane <w, pi pibar^2> localised at inert primes d of Q(w) (d = 2 mod 3, F(d^2) = Z[w]/(d)): which line each d sees (cube test in F(d^2)*)."""
def isprime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
def mul(x, y, q): a, b = x; c, d = y; return ((a*c - b*d) % q, (a*d + b*c - b*d) % q)
def pw(x, k, q):
    r = (1, 0)
    while k:
        if k & 1: r = mul(r, x, q)
        x = mul(x, x, q); k >>= 1
    return r
def find_pi(p):
    for a in range(-400, 401):
        for b in range(-400, 401):
            if a*a - a*b + b*b == p: return (a, b)
def is_cube(x, d): return pw(x, (d*d - 1)//3, d) == (1, 0)
rows = []
for p in (19, 37, 73, 127):
    a, b = find_pi(p); pi = (a, b); pib = (a - b, -b)
    g = mul(pi, mul(pib, pib, 10**12), 10**12)
    ds = [d for d in range(5, 3000) if isprime(d) and d % 3 == 2][:200]
    seen = {'w only': 0, 'pi line only': 0, 'both': 0, 'neither': 0}
    by9 = {}; agree = []
    for d in ds:
        sw = not is_cube((0, 1), d); sp = not is_cube((g[0] % d, g[1] % d), d)
        chi_p_d = pow(d, (p - 1)//3, p) != 1
        agree.append(sp == chi_p_d)
        key = 'both' if sw and sp else 'w only' if sw else 'pi line only' if sp else 'neither'
        seen[key] += 1
        by9.setdefault(d % 9, set()).add(sw)
    print(f'p {p}: d = 2 mod 3 below 3000 (first 200): {seen}; w visible by d mod 9: {dict(sorted((k, sorted(v)) for k, v in by9.items()))}; pi-line visible iff d not a cube mod p: {sum(agree)}/{len(agree)}', flush=True)
