"""t228: t225's dynamics started from the Singularity: identical voices, uniform perceptions, all phases 0 (PREDICTIONS_t228.md)."""
import numpy as np, sys
from t227_t229_bodies import place_fit
def run(seed, M=150):
    src = open('t225_partners.py').read().split("if __name__")[0]
    a0 = "    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))\n"
    assert a0 in src
    src = src.replace(a0, "    a = np.full(M, 0.1); p = np.full((M, 9), 1/9); phi = np.zeros((M, 9))\n")
    src = src.replace("    hits = {}\n", "    OUT.append((phi.copy(), p.copy(), a.copy(), fam.copy(), tone.copy()))\n    hits = {}\n", 1)
    ns = {'__file__': 't225_partners.py', 'OUT': []}; exec(src, ns); r = ns['run'](seed, M=M)
    phi, p, a, fam, tone = ns['OUT'][0]
    def spread(X): return max(float(np.abs(np.angle(np.exp(1j*(X[fam == f] - X[fam == f][0])))).max()) if X is phi else float(np.abs(X[fam == f] - X[fam == f][0]).max()) for f in range(3))
    x = np.zeros((M, 27), complex); x[np.arange(M)[:, None], tone] = np.sqrt(p)*np.exp(1j*phi)
    F = float(place_fit(x.sum(0, keepdims=True))[0])
    return dict(diff_phi=spread(phi), diff_p=spread(p), diff_a=spread(a), C_med=float(np.median((p**2).sum(1))), F_all=round(F, 6),
                n_cubic_locked=r['n_cubic_locked'])
if __name__ == '__main__':
    for s in range(int(sys.argv[1]), int(sys.argv[2])): print(s, run(s), flush=True)
