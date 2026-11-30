"""t235: exclusion (fermionic blocking 1 - n) within regions, from the balanced zero (PREDICTIONS_t235.md)."""
import numpy as np, sys
from t227_t229_bodies import place_fit, null95
def run(seed, excl, M=159):
    src = open('t225_partners.py').read().split("if __name__")[0]
    a0 = "    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))\n"
    w0 = "        w3 = R.mean(2); w = np.maximum(Pz, w3)\n"
    assert a0 in src and w0 in src
    src = src.replace(a0, "    kk = np.arange(M)//3; a = np.full(M, 0.1); p = np.full((M, 9), 1/9); phi = 2*np.pi*kk[:, None]*(np.arange(9)[None] + 1)/(M//3)\n")
    src = src.replace(w0, w0 + "        if EXCL: w = w*np.clip(1 - (q @ full(p))[I2, tone], 0, 1)\n")
    src = src.replace("    hits = {}\n", "    OUT.append((phi.copy(), p.copy(), q.copy(), fam.copy(), tone.copy()))\n    hits = {}\n", 1)
    ns = {'__file__': 't225_partners.py', 'OUT': [], 'EXCL': excl}; exec(src, ns); ns['run'](seed, M=M)
    phi, p, q, fam, tone = ns['OUT'][0]
    x = np.zeros((M, 27), complex); x[np.arange(M)[:, None], tone] = np.sqrt(p)*np.exp(1j*phi)
    foc = tone[np.arange(M), p.argmax(1)]; top = q.argmax(1); hubs = [h for h in range(M) if (top == h).sum() >= 10]
    regs = []
    for h in hubs:
        mem = sorted(set(np.nonzero(top == h)[0]) | {h}); Sg = x[mem].sum(0)
        regs.append((len(mem), len(set(foc[mem])), round(float(place_fit(Sg[None])[0]), 3), round(null95(Sg), 3)))
    return dict(excl=excl, C_med=round(float(np.median((p**2).sum(1))), 3), regions=regs,
                cover_med=float(np.median([r[1] for r in regs])) if regs else None, placed=sum(r[2] > r[3] for r in regs))
if __name__ == '__main__':
    for s in range(int(sys.argv[1]), int(sys.argv[2])):
        for e in (False, True): print(s, run(s, e), flush=True)
