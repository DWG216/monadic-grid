"""t308: primes d of the Lean GRH proof's class (d = 9240 q - 1 mod 18480 q): 2-part of d + 1, the golden ratio mod d, cube roots of unity on the circle of F(d^2)."""
def isprime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x*x % n
            if x == n - 1: break
        else: return False
    return True
def v2(n): return (n & -n).bit_length() - 1
P1 = P2 = P3 = True; tot = 0
for q in (1, 2, 3, 4, 5, 7, 12):
    N0 = 18480*q; a = 9240*q - 1; ds = []; d = a
    while len(ds) < 300:
        if isprime(d) and d % 8 == 7: ds.append(d)
        d += N0
    ok1 = all(v2(d + 1) == 3 + v2(q) for d in ds)
    ok2 = all((d + 1) % 5 == 0 and pow(5, (d - 1)//2, d) == 1 for d in ds)
    ok3 = all((d + 1) % 24 == 0 and d % 3 == 2 for d in ds)
    P1 &= ok1; P2 &= ok2; P3 &= ok3; tot += len(ds)
    print(f'q {q}: {len(ds)} primes from {ds[0]}; v2(d+1) = 3 + v2(q) for all: {ok1}; 5 | d+1 and 5 a square mod d: {ok2}; 24 | d+1 and d = 2 mod 3: {ok3}')
print(f'primes checked {tot}')
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
