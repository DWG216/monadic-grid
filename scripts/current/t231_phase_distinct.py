"""t231: t225's dynamics from the unity with voices distinct in relative phase, scanning the size e (PREDICTIONS_t231.md)."""
import numpy as np, sys
def wrap(x): return (x + np.pi) % (2*np.pi) - np.pi
def distinct(phi, fam):
    rel = wrap(phi - phi[:, :1]); return max(float(np.abs(wrap(rel[fam == f][:, None] - rel[fam == f][None])).max()) for f in range(3))
def run(seed, e, M=150):
    src = open('t225_partners.py').read().split("if __name__")[0]
    a0 = "    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))\n"
    assert a0 in src
    src = src.replace(a0, "    kk = np.arange(M)//3; d = np.sin(2*np.pi*(kk[:, None] + 1)*(np.arange(9)[None] + 1)/451)\n"
                          "    a = np.full(M, 0.1); p = np.full((M, 9), 1/9); phi = E*d; START.append(phi.copy())\n")
    src = src.replace("    hits = {}\n", "    OUT.append((phi.copy(), p.copy(), fam.copy()))\n    hits = {}\n", 1)
    ns = {'__file__': 't225_partners.py', 'OUT': [], 'START': [], 'E': e}; exec(src, ns); r = ns['run'](seed, M=M)
    phi, p, fam = ns['OUT'][0]; d0 = distinct(ns['START'][0], fam)
    return dict(e=e, distinct_start=float(d0), distinct_end=distinct(phi, fam), C_med=round(float(np.median((p**2).sum(1))), 4), n_cubic_locked=r['n_cubic_locked'])
if __name__ == '__main__':
    es = [float(x) for x in sys.argv[3].split(',')]
    for s in range(int(sys.argv[1]), int(sys.argv[2])):
        for e in es: print(s, run(s, e), flush=True)
