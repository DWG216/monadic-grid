"""t322: the plane <w, pi pibar^2> localised at split primes l = 1 mod 9 of Q(w) (degree-one primes, the auxiliary primes of the elliptic-unit Euler system): cube test in F_l at one prime above l."""
def isprime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
def find_pi(p):
    for a in range(-500, 501):
        for b in range(-500, 501):
            if a*a - a*b + b*b == p: return (a, b)
for p in (19, 37, 73, 127):
    a, b = find_pi(p)
    ls = [l for l in range(19, 20000) if isprime(l) and l % 9 == 1 and l != p][:200]
    seen = {'w only': 0, 'pi line only': 0, 'both': 0, 'neither': 0}
    for l in ls:
        r = next(r for r in range(2, l) if (r*r + r + 1) % l == 0)          # w -> r at one prime above l
        g = (a + b*r) % l; gb = ((a - b) - b*r) % l                          # pi, pibar at that prime
        elt = g * gb * gb % l
        cube = lambda x: pow(x, (l - 1)//3, l) == 1
        sw, sp = not cube(r), (elt != 0 and not cube(elt))
        seen['both' if sw and sp else 'w only' if sw else 'pi line only' if sp else 'neither'] += 1
    print(f'p {p}: split l = 1 mod 9 (first 200): {seen}', flush=True)
