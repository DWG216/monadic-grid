"""t230: t225's dynamics from the Singularity with every voice distinct by eps (PREDICTIONS_t230.md)."""
import numpy as np, sys
from t227_t229_bodies import place_fit, null95
def run(seed, eps, M=150):
    src = open('t225_partners.py').read().split("if __name__")[0]
    a0 = "    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))\n"
    assert a0 in src
    src = src.replace(a0, "    kk = np.arange(M)//3; d = np.sin(2*np.pi*(kk[:, None] + 1)*(np.arange(9)[None] + 1)/451)\n"
                          "    a = np.full(M, 0.1); p = (1 + EPS*d)/9; p /= p.sum(1, keepdims=True); phi = np.zeros((M, 9))\n")
    src = src.replace("    hits = {}\n", "    OUT.append((phi.copy(), p.copy(), fam.copy(), tone.copy()))\n    hits = {}\n", 1)
    ns = {'__file__': 't225_partners.py', 'OUT': [], 'EPS': eps}; exec(src, ns); r = ns['run'](seed, M=M)
    phi, p, fam, tone = ns['OUT'][0]
    dp = max(float(np.abs(p[fam == f] - p[fam == f][0]).max()) for f in range(3))
    x = np.zeros((M, 27), complex); x[np.arange(M)[:, None], tone] = np.sqrt(p)*np.exp(1j*phi); S = x.sum(0)
    return dict(eps=eps, diff_p=dp, C_med=round(float(np.median((p**2).sum(1))), 4), F_all=round(float(place_fit(S[None])[0]), 4),
                null95=round(null95(S), 4), n_cubic_locked=r['n_cubic_locked'])
if __name__ == '__main__':
    for s in range(int(sys.argv[1]), int(sys.argv[2])):
        for e in (0.0, 1e-6): print(s, run(s, e), flush=True)
