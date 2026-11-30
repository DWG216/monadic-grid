"""t212: residual chords written by a cubic Delsarte fourfold (PREDICTIONS_t212.md)."""
import json
import math
import os
from fractions import Fraction
from itertools import combinations_with_replacement

here = os.path.dirname(os.path.abspath(__file__))


def blocks_partitions(n):
    """Multisets of blocks (type, size) covering n variables."""
    types = [("F", 1)] + [("C", k) for k in range(2, n + 1)] + [("L", k) for k in range(2, n + 1)]
    out = []

    def rec(i, left, cur):
        if left == 0:
            out.append(list(cur))
            return
        for j in range(i, len(types)):
            t, k = types[j]
            if k <= left:
                cur.append((t, k))
                rec(j, left - k, cur)
                cur.pop()

    rec(0, n, [])
    return out


def matrix(blocks):
    n = sum(k for _, k in blocks)
    A = [[0] * n for _ in range(n)]
    s = 0
    for t, k in blocks:
        idx = list(range(s, s + k))
        for r, i in enumerate(idx):
            if t == "F":
                A[i][i] = 3
            elif t == "C":
                if r < k - 1:
                    A[i][i] = 2
                    A[i][idx[r + 1]] = 1
                else:
                    A[i][i] = 3
            else:
                A[i][i] = 2
                A[i][idx[(r + 1) % k]] = 1
        s += k
    return A


def inverse(A):
    n = len(A)
    M = [[Fraction(x) for x in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [row[n:] for row in M]


def lcm_den(Ai):
    l = 1
    for row in Ai:
        for x in row:
            l = l * x.denominator // math.gcd(l, x.denominator)
    return l


def balanced(a, d):
    if sum(a) % d:
        return False
    U = [t for t in range(1, d) if math.gcd(t, d) == 1]
    return all(sum((t * x) % d for x in a) == (len(a) // 2) * d for t in U)


monos = []
for c in combinations_with_replacement(range(6), 3):
    mu = [0] * 6
    for i in c:
        mu[i] += 1
    monos.append(mu)

written = {}
for blocks in blocks_partitions(6):
    A = matrix(blocks)
    Ai = inverse(A)
    dA = lcm_den(Ai)
    for d in (33, 36, 39, 42, 45, 48):
        if d % dA:
            continue
        B = [[int(x * d) for x in row] for row in Ai]
        for mu in monos:
            v = [m + 1 for m in mu]
            for conv in ("row", "col"):
                if conv == "row":
                    a = [sum(v[i] * B[i][j] for i in range(6)) for j in range(6)]
                else:
                    a = [sum(B[i][j] * v[j] for j in range(6)) for i in range(6)]
                if all(1 <= x <= d - 1 for x in a) and balanced(a, d):
                    U = [t for t in range(1, d) if math.gcd(t, d) == 1]
                    for t in U:
                        written.setdefault(d, {}).setdefault(tuple(sorted((t * x) % d for x in a)),
                                                             (tuple(b for b in blocks), conv, tuple(mu)))

fk = tuple(sorted([19, 7, 13, 10, 28, 22]))
p1 = fk in written.get(33, {})
print("P1", "PASS" if p1 else "FAIL", "(Favero-Kelly character reproduced at d = 33)",
      written.get(33, {}).get(fk))
p2 = True
p3 = True
for d in (33, 36, 39, 42, 45, 48):
    left = [tuple(x) for x in json.load(open(os.path.join(here, f"t209_residuals_{d}.json")))]
    hit = [ms for ms in left if ms in written.get(d, {})]
    print(f"d = {d}: residual {len(left)}, written by a cubic {len(hit)}; cubic-written balanced chords at d: "
          f"{len(written.get(d, {}))}" + (f"; e.g. {hit[0]} by {written[d][hit[0]]}" if hit else ""))
    if d in (33, 36, 48):
        p2 &= len(hit) == len(left)
    else:
        p3 &= len(hit) == 0
print("P2", "PASS" if p2 else "FAIL", "(all residual chords at 33, 36, 48 written by a cubic)")
print("P3", "PASS" if p3 else "FAIL", "(none at 39, 42, 45)")
