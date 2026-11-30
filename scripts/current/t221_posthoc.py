"""t221 post hoc, unscored: (B') release with no uncaused noise (eta = 0, as sufficient reason requires, t143c);
(D') the selector with 20,000 updates instead of 2,000."""
import sys, numpy as np
sys.argv = ["x", "B"]
src = open("t221_score.py").read().split('{"A": partA')[0]
exec(src)
shares = []
for s in SEEDS:
    rng = np.random.default_rng(s)
    a, p, phi = start(rng, 0.5)
    a, p, phi = age(rng, a, p, phi, np.full(L * L, 0.2))
    top0, held0 = laws(p, phi)
    a, p, phi = age(rng, a, p, phi, np.zeros(L * L), eta=0.0)
    top1, held1 = laws(p, phi)
    sh = float(((top0 == top1) & held0 & held1).sum() / max(held0.sum(), 1)); shares.append(sh)
    print(f"B' seed {s}: kept after release (eta 0) {sh:.3f}", flush=True)
print("B' min kept share", round(min(shares), 3))
rng = np.random.default_rng(22150); one = 0
for i in range(1000):
    w = rng.uniform(0.5, 1.5, N); p = np.full(N, 1 / N)
    for _ in range(20):
        p = p * w ** 1000; p /= p.sum()
    one += (p ** 2).sum() > 0.99
print(f"D' generic one tone after 20,000 updates: {one} of 1000")
