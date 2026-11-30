"""t234: t225's dynamics from the balanced zero (PREDICTIONS_t234.md); place measured as in t227."""
import numpy as np, sys
from t227_t229_bodies import place_fit, null95
def run(seed, M=159):
    src = open('t225_partners.py').read().split("if __name__")[0]
    a0 = "    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))\n"
    assert a0 in src
    src = src.replace(a0, "    kk = np.arange(M)//3; a = np.full(M, 0.1); p = np.full((M, 9), 1/9); phi = 2*np.pi*kk[:, None]*(np.arange(9)[None] + 1)/(M//3)\n"
                          "    X0 = np.zeros((M, 27), complex); X0[np.arange(M)[:, None], fam[:, None]*9 + np.arange(9)] = np.exp(1j*phi); START.append(float(np.abs(X0.sum(0)).max()))\n")
    src = src.replace("    hits = {}\n", "    OUT.append((phi.copy(), p.copy(), q.copy(), fam.copy(), tone.copy()))\n    hits = {}\n", 1)
    # fam must exist before the start line: move the start after fam/tone definition
    src = src.replace("    fam = np.arange(M) % 3; tone = fam[:, None]*9 + np.arange(9); omm = om[tone]\n", "")
    src = src.replace("    rng = np.random.default_rng(seed); eps = 1/T; k = 1/tau\n",
                      "    rng = np.random.default_rng(seed); eps = 1/T; k = 1/tau\n    fam = np.arange(M) % 3; tone = fam[:, None]*9 + np.arange(9)\n")
    src = src.replace("    v = rng.normal(size=9); om = W @ v; om = 0.3*om/np.abs(om).max()\n",
                      "    v = rng.normal(size=9); om = W @ v; om = 0.3*om/np.abs(om).max(); omm = om[tone]\n")
    ns = {'__file__': 't225_partners.py', 'OUT': [], 'START': []}; exec(src, ns); ns['run'](seed, M=M)
    phi, p, q, fam, tone = ns['OUT'][0]
    x = np.zeros((M, 27), complex); x[np.arange(M)[:, None], tone] = np.sqrt(p)*np.exp(1j*phi)
    S = x.sum(0); top = q.argmax(1); hubs = [h for h in range(M) if (top == h).sum() >= 10]
    hub = []
    for h in hubs:
        Sg = x[sorted(set(np.nonzero(top == h)[0]) | {h})].sum(0); hub.append((h, int((top == h).sum()) + 1, round(float(place_fit(Sg[None])[0]), 3), round(null95(Sg), 3)))
    return dict(start_max_tone_sum=ns['START'][0], C_med=round(float(np.median((p**2).sum(1))), 3),
                F_all=round(float(place_fit(S[None])[0]), 3), null95_all=round(null95(S), 3), hubs=hub)
if __name__ == '__main__':
    for s in range(int(sys.argv[1]), int(sys.argv[2])): print(s, run(s), flush=True)
