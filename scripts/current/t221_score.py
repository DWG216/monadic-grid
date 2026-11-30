"""t221: The Score, items 1, 2, 3, 5, 6 (PREDICTIONS_t221.md). Usage: t221_score.py A|B|C|D|E"""
import sys
import numpy as np
from t128_community import nsum

L, N, T, R = 24, 64, 600, 2
K1, K2 = 10, 40
SEEDS = range(22100, 22110)


def age(rng, a, p, phi, will, T=T, eta=0.3, broadcast=None):
    M = L * L
    eps = 1 / T
    for _ in range(T):
        phi = phi + eta * rng.standard_normal((M, N))
        c = np.sqrt(p) * np.exp(1j * phi)
        z = nsum(c, L, R)
        den = nsum(p, L, R)
        if broadcast is not None:
            k, amp = broadcast
            z[:, k] = z[:, k] + amp * (2 * R + 1) ** 2 / (2 * R + 1) * np.exp(1j * 0.0)
            den[:, k] = den[:, k] + amp
        phi = phi + np.minimum(will[:, None] * a[:, None] * N * p, 1.0) * np.sin(np.angle(z) - phi)
        w = np.abs(z) ** 2 / den
        e = (p * w).sum(1) / w.mean(1)
        a = np.clip(a * e, 1 / T, 1.0)
        p = p * w ** a[:, None]
        p /= p.sum(1, keepdims=True)
        p = (1 - eps) * p + eps / N
    return a, p, phi


def laws(p, phi):
    M = L * L
    order = np.abs(nsum(np.exp(1j * phi), L, R)) / (2 * R + 1) ** 2
    top = p.argmax(1)
    held = order[np.arange(M), top] > 0.8
    return top, held


def start(rng, f):
    M = L * L
    maj = rng.random(M) < f
    a = np.full(M, 0.5)
    p = np.full((M, N), 0.5 / (N - 1))
    p[maj, K1] = 0.5
    p[~maj, K2] = 0.5
    phi = rng.uniform(0, 2 * np.pi, (M, N))
    phi[maj, K1] = 0.3 * rng.standard_normal(maj.sum())
    phi[~maj, K2] = 1.7 + 0.3 * rng.standard_normal((~maj).sum())
    return a, p, phi


def world_law(p, phi):
    top, held = laws(p, phi)
    ids, cnt = np.unique(top[held], return_counts=True)
    return int(ids[cnt.argmax()]) if len(ids) else -1


block = np.zeros((L, L), bool)
block[10:14, 10:14] = True
block = block.ravel()


def partA():
    for f, name in ((0.5, "poised"), (0.9, "settled")):
        diff = 0
        for s in SEEDS:
            out = []
            for tb in (0.2, 2.0):
                rng = np.random.default_rng(s)
                a, p, phi = start(rng, f)
                will = np.full(L * L, 0.2)
                will[block] = tb
                a, p, phi = age(rng, a, p, phi, will)
                top, held = laws(p, phi)
                vals, cnt = np.unique(top[block], return_counts=True)
                out.append(int(vals[cnt.argmax()]))
            diff += out[0] != out[1]
            print(f"A {name} seed {s}: block law with touch 0.2 = {out[0]}, with touch 2.0 = {out[1]}", flush=True)
        print(f"A {name}: differs in {diff} of 10")


def partB():
    shares = []
    for s in SEEDS:
        rng = np.random.default_rng(s)
        a, p, phi = start(rng, 0.5)
        a, p, phi = age(rng, a, p, phi, np.full(L * L, 0.2))
        top0, held0 = laws(p, phi)
        a, p, phi = age(rng, a, p, phi, np.zeros(L * L))
        top1, held1 = laws(p, phi)
        sh = float(((top0 == top1) & held0 & held1).sum() / max(held0.sum(), 1))
        shares.append(sh)
        print(f"B seed {s}: held before {held0.mean():.3f}, kept after release {sh:.3f}", flush=True)
    print("B min kept share", round(min(shares), 3))


def partC():
    for f, name in ((0.75, "settled"), (0.5, "poised")):
        wins = {K1: 0, K2: 0}
        for s in SEEDS:
            rng = np.random.default_rng(s)
            a, p, phi = start(rng, f)
            a, p, phi = age(rng, a, p, phi, np.full(L * L, 0.2), broadcast=(K2, 0.5))
            lw = world_law(p, phi)
            wins[lw] = wins.get(lw, 0) + 1
            print(f"C {name} seed {s}: law {lw}", flush=True)
        print(f"C {name}: tone 10 in {wins.get(K1, 0)}, tone 40 in {wins.get(K2, 0)} of 10")


def partD():
    rng = np.random.default_rng(22150)
    one = split = 0
    for i in range(1000):
        w = rng.uniform(0.5, 1.5, N)
        p = np.full(N, 1 / N)
        for _ in range(2000):
            p = p * w
            p /= p.sum()
        one += (p ** 2).sum() > 0.99
        w2 = w.copy()
        j = int(np.argsort(w)[-2])
        w2[j] = w2.max()
        p = np.full(N, 1 / N)
        for _ in range(2000):
            p = p * w2
            p /= p.sum()
        split += 0.49 < (p ** 2).sum() < 0.51
    print(f"D generic one tone {one} of 1000; tied maxima split {split} of 1000")


def partE():
    from t134_community_ages import age as age134
    res = {"whole": [], "offset": [], "reset": []}
    for s in SEEDS:
        for v in res:
            rng = np.random.default_rng(s)
            M = L * L
            a = 10 ** rng.uniform(-2, 0, M)
            p = rng.uniform(0.5, 1.5, (M, N))
            p /= p.sum(1, keepdims=True)
            phi = rng.uniform(0, 2 * np.pi, (M, N))
            a, p, phi, K, comp = age134(rng, L, a, p, phi)
            if v == "reset":
                p = rng.uniform(0.5, 1.5, (M, N))
                p /= p.sum(1, keepdims=True)
                phi = rng.uniform(0, 2 * np.pi, (M, N))
            else:
                perm = rng.permutation(M)
                a, p, phi = a[perm], p[perm], phi[perm]
                if v == "offset":
                    phi = phi + rng.uniform(0, 2 * np.pi, (M, 1))
            a, p, phi, K, comp = age134(rng, L, a, p, phi)
            res[v].append(comp)
            print(f"E {v} seed {s}: complete after move 2 = {comp:.3f}", flush=True)
    print("E medians", {k: round(float(np.median(v)), 3) for k, v in res.items()})


{"A": partA, "B": partB, "C": partC, "D": partD, "E": partE}[sys.argv[1]]()
