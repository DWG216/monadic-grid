# POST HOC (not registered): t273 with a_q = 0 for q = 2 mod 3. Bug found: brute() adds 3 points at infinity always, but z = 0 gives 3 points only for q = 1 mod 3 (1 point for q = 2 mod 3), so a_q came out -2 instead of 0.
"""t273: V_n(w x) = w^(2n) V_n(x) for the Rodriguez Villegas-Zagier polynomials; V_n(0) = 0 unless 3 | n; root number -1 for p = 4, 7, 8 mod 9 (numeric check)."""
import math, numpy as np, time
t0 = time.time()
def Vs(N):
    a, b = [0], [1]; out = [b]
    for k in range(N):
        db = [i*b[i] for i in range(1, len(b))]
        d = [0]*(len(b) + 3)
        for i, c in enumerate(db): d[i + 3] += 8*c; d[i] -= c
        for i, c in enumerate(b): d[i + 2] -= (16*k + 3)*c
        for i, c in enumerate(a): d[i + 1] -= 4*k*(2*k - 1)*c
        while len(d) > 1 and d[-1] == 0: d.pop()
        a, b = b, d; out.append(b)
    return out
V = Vs(90)
P1 = all(c == 0 or k % 3 == (2*n) % 3 for n, v in enumerate(V) for k, c in enumerate(v))
print('P1 monomial support k = 2n mod 3 for n <= 90:', P1)
# V_n(0) only needs the low coefficients; track exactly up to degree 6 via the same recurrence truncated (the recurrence lowers degree by at most 1 per step through -V_n', so coefficient k of V_{n+1} needs coefficients up to k+1 of V_n): keep degree <= D - n
D = 310
a, b = [0]*(D + 2), [1] + [0]*(D + 1); zero_ok = True; nonzero_ok = True; first = []
for k in range(300):
    d = [0]*(D + 2)
    for i in range(D + 1):
        bp = (i + 1)*b[i + 1] if i + 1 <= D else 0
        val = -bp
        if i >= 3: val += 8*(i - 2)*b[i - 2]
        if i >= 2: val -= (16*k + 3)*b[i - 2]
        if i >= 1: val -= 4*k*(2*k - 1)*a[i - 1]
        d[i] = val
    a, b = b, d; n = k + 1
    if n % 3: zero_ok &= b[0] == 0
    else:
        nonzero_ok &= b[0] != 0
        if len(first) < 5: first.append((n, b[0]))
print('V_n(0) for n = 3, 6, ..., 15:', first)
P2 = zero_ok and nonzero_ok
print('P2 V_n(0) = 0 iff 3 does not divide n, n <= 300:', P2, '(zero part', zero_ok, ', nonzero part', nonzero_ok, ')')
# P3: numeric sign of the functional equation for the first ten primes p = 4, 7, 8 mod 9
def isprime(n): return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
def brute(q, p):
    x = np.arange(q, dtype=np.int64); cnt = np.bincount((x*x % q)*x % q, minlength=q); v = np.arange(q)
    return q + 1 - (int(np.dot(cnt, cnt[(p % q - v) % q])) + 3)
PS = [p for p in range(5, 2000) if isprime(p) and p % 9 in (4, 7, 8)]
signs = []
for p in PS[:10]:
    best = None
    for N in (27*p*p, 9*p*p, 243*p*p, 81*p*p):
        sN = math.sqrt(N); n = int(8*sN) + 10
        pr = [q for q in range(2, n + 1) if isprime(q)]
        A = {q: (0 if q in (3, p) or q % 3 == 2 else brute(q, p)) for q in pr}
        a_ = np.zeros(n + 1); a_[1] = 1
        for m in range(2, n + 1):
            q = next(q for q in pr if m % q == 0); r = m; pk = 1
            while r % q == 0: r //= q; pk *= q
            if r > 1: a_[m] = a_[pk]*a_[r]
            elif q in (3, p): a_[m] = A[q] if m == q else 0
            else: a_[m] = A[q]*a_[m//q] - (q*a_[m//(q*q)] if m >= q*q else 0)
        k = np.arange(1, n + 1)
        for w in (1, -1):
            f = lambda t: float(np.sum(a_[1:]/k*(np.exp(-2*math.pi*k*t/sN) + w*np.exp(-2*math.pi*k/(t*sN)))))
            sp = abs(f(1.0) - f(1.3))
            if best is None or sp < best[0]: best = (sp, w, N//(p*p), f(1.0))
    signs.append((p, best[1], best[2], round(best[0], 12)))
    print(f'p {p} (mod 9 = {p % 9}): sign {best[1]:+d}, conductor {best[2]} p^2, t-spread {best[0]:.1e}, L(1) = {best[3]:.6f}', flush=True)
P3 = all(s[1] == -1 for s in signs)
print('SCORES  P1', P1, ' P2', P2, ' P3', P3)
print('ELAPSED', round(time.time() - t0), 's')
