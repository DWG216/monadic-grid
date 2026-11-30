"""t242 post hoc (labelled): why some keys form no regions under chord unison. Partner structure and place of smaller groups."""
import numpy as np, sys
from t227_t229_bodies import place_fit, null95
def state(seed, M=159):
    s2 = open('t225_partners.py').read().split("if __name__")[0]
    a0 = "    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))\n"
    w0 = "        w3 = R.mean(2); w = np.maximum(Pz, w3)\n"; r0 = "        R = np.abs(Eb); aE = np.angle(Eb)\n"
    s2 = s2.replace(a0, "    kk = np.arange(M)//3; a = np.full(M, 0.1); p = np.full((M, 9), 1/9); phi = 2*np.pi*kk[:, None]*(np.arange(9)[None] + 1)/(M//3)\n")
    s2 = s2.replace(w0, w0 + "        w = w*np.clip(1 - (q @ full(p))[I2, tone], 0, 1)\n")
    s2 = s2.replace(r0, r0 + "        aE = np.broadcast_to(np.angle((R*Eb).sum((1, 2)))[:, None, None], aE.shape)\n")
    s2 = s2.replace("    hits = {}\n", "    OUT.append((phi.copy(), p.copy(), q.copy(), fam.copy(), tone.copy(), a.copy(), om.copy()))\n    hits = {}\n", 1)
    n2 = {'__file__': 't225_partners.py', 'OUT': []}; exec(s2, n2); n2['run'](seed, M=M); return n2['OUT'][0]
for seed in [int(x) for x in sys.argv[1:]]:
    phi, p, q, fam, tone, a, om = state(seed); M = len(p)
    top = q.argmax(1); indeg = np.bincount(top, minlength=M); Neff = np.exp(-(q*np.log(np.maximum(q, 1e-300))).sum(1))
    recip = float(np.mean(top[top] == np.arange(M))); groups = [h for h in range(M) if indeg[h] >= 5]
    x = np.zeros((M, 27), complex); x[np.arange(M)[:, None], tone] = np.sqrt(p)*np.exp(1j*phi)
    small = []
    for h in groups:
        mem = sorted(set(np.nonzero(top == h)[0]) | {h}); Sg = x[mem].sum(0)
        small.append((len(mem), round(float(place_fit(Sg[None])[0]), 3), round(null95(Sg), 3)))
    print(seed, dict(C_med=round(float(np.median((p**2).sum(1))), 3), partners_med=round(float(np.median(Neff)), 2), top_indeg=sorted(indeg)[-5:],
          reciprocal=round(recip, 3), groups5=len(groups), placed5=sum(g[1] > g[2] for g in small), small=small[:6],
          cap_med=round(float(np.median(a)), 3), key_spread=round(float(np.std(om)), 3)), flush=True)
