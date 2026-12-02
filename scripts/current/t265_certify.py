"""t265: certify points (rank 2) or commas (Sha) for x^3 + y^3 = p, p = 1 mod 9, p < 3000.
Selmer classes alpha = w^i (pi pibar^2)^j over Q(w) (t252); covering B_alpha(s, t) + 24 p z^3 = 0; exhaustive integer search |s|, |t| <= SB."""
import numpy as np, sys, time
sys.argv = sys.argv[:1]
SB = 400
def mul(x, y):
    a, b = x; c, d = y
    return (a*c - b*d, a*d + b*c - b*d)
def pw(x, n):
    r = (1, 0)
    for _ in range(n): r = mul(r, x)
    return r
def conj(x): a, b = x; return (a - b, -b)
def binary_B(alpha):
    u = [(1, 0), (0, 1)]
    def pmul(P, Q):
        R = [(0, 0)]*(len(P) + len(Q) - 1)
        for i, x in enumerate(P):
            for j, y in enumerate(Q):
                z = mul(x, y); R[i+j] = (R[i+j][0] + z[0], R[i+j][1] + z[1])
        return R
    u3 = pmul(pmul(u, u), u)
    return [mul(alpha, c)[1] for c in u3]
def find_pi(p):
    R = int(2*p**0.5) + 3
    for a in range(-R, R):
        for b in range(-R, R):
            if a*a - a*b + b*b == p: return (a, b)
LINES = {'w': (1, 0), 'pi pibar^2': (0, 1), 'w pi pibar^2': (1, 1), 'w^2 pi pibar^2': (2, 1)}
s, t = np.meshgrid(np.arange(-SB, SB + 1, dtype=np.int64), np.arange(-SB, SB + 1, dtype=np.int64), indexing='ij')
s = s.ravel(); t = t.ravel(); keep = (np.abs(s) + np.abs(t)) > 0; s = s[keep]; t = t[keep]
box = np.maximum(np.abs(s), np.abs(t))
def search(p, i, j, pi):
    al = mul(pw((0, 1), i), mul(pw(pi, j), pw(conj(pi), (2*j) % 3)))
    b = [int(x) for x in binary_B(al)]
    B = b[0]*s**3 + b[1]*s*s*t + b[2]*s*t*t + b[3]*t**3
    m = (B % (24*p) == 0) & (B != 0)
    if not m.any(): return None
    c = -(B[m] // (24*p)); z = np.rint(np.cbrt(c.astype(float))).astype(np.int64)
    ok = z**3 == c
    if not ok.any(): return None
    idx = np.argmin(np.where(ok, box[m], 10**9))
    S_, T_, Z_ = int(s[m][idx]), int(t[m][idx]), int(z[idx])
    assert b[0]*S_**3 + b[1]*S_*S_*T_ + b[2]*S_*T_*T_ + b[3]*T_**3 + 24*p*Z_**3 == 0   # exact check in Python integers
    return (S_, T_, Z_, int(box[m][idx]))
zero = {}
for log in ('t262_run1.log',):
    for line in open(log):
        if line.startswith('p ') and 'L(1) = 0:' in line:
            zero[int(line.split()[1].rstrip(':'))] = line.split('L(1) = 0: ')[1].startswith('True')
rows = []; t0 = time.time()
for p in sorted(zero):
    pi = find_pi(p); found = {}
    for name, (i, j) in LINES.items():
        r = search(p, i, j, pi)
        if r: found[name] = r
    rows.append((p, zero[p], found))
    tag = 'points on lines: ' + ', '.join(f'{k} (s, t, z) = {v[:3]}' for k, v in found.items()) if found else 'no points'
    print(f'p {p:4d}: L(1) = 0: {zero[p]}; {tag}', flush=True)
Z = [r for r in rows if r[1]]; NZ = [r for r in rows if not r[1]]
cert = [r for r in Z if len(r[2]) >= 2]
print(f'L(1) = 0: {len(Z)} primes, certified rank 2 (points on two or more lines): {len(cert)}; uncertified: {[r[0] for r in Z if len(r[2]) < 2]}')
print(f'L(1) != 0: {len(NZ)} primes, any point found: {[r[0] for r in NZ if r[2]]}')
one = [r[0] for r in rows if len(r[2]) == 1]
def need(r): return sorted(v[3] for v in r[2].values())[1]
lo = [need(r) for r in cert if r[0] < 1500]; hi = [need(r) for r in cert if r[0] > 1500]
print('box needed for the second line, mean below/above 1500:', round(np.mean(lo), 1) if lo else None, round(np.mean(hi), 1) if hi else None)
print('SCORES  P1', len(cert) >= 24, ' P2', not any(r[2] for r in NZ), ' P3', not one, ' P4', bool(lo and hi and np.mean(hi) > np.mean(lo)))
print('ELAPSED', round(time.time() - t0), 's')
