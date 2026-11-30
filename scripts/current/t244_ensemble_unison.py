"""t244: t243 at starting capacity 0.1, voice chord unison against ensemble unison (PREDICTIONS_t244.md). Generated from t243_ensembles.py."""
import numpy as np, sys
from t227_t229_bodies import place_fit, null95
def run(seed, ens, cap0=0.1, M=159, uni=True):
    src = open('t225_partners.py').read().split("if __name__")[0]
    a0 = "    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))\n"
    w0 = "        w3 = R.mean(2); w = np.maximum(Pz, w3)\n"
    r0 = "        R = np.abs(Eb); aE = np.angle(Eb)\n"
    for s in (a0, w0, r0): assert s in src
    src = src.replace(a0, "    kk = np.arange(M)//3; a = np.full(M, A0); p = np.full((M, 9), 1/9); phi = 2*np.pi*kk[:, None]*(np.arange(9)[None] + 1)/(M//3)\n")
    src = src.replace(w0, w0 + "        w = w*np.clip(1 - (q @ full(p))[I2, tone], 0, 1)\n")
    src = src.replace(r0, r0 + "        if UNI:\n            Zc = (R*Eb).sum((1, 2))\n            if ENS: Zc = Zc + q @ Zc\n            aE = np.broadcast_to(np.angle(Zc)[:, None, None], aE.shape)\n")
    src = src.replace("    hits = {}\n", "    OUT.append((phi.copy(), p.copy(), q.copy(), fam.copy(), tone.copy()))\n    hits = {}\n", 1)
    ns = {'__file__': 't225_partners.py', 'OUT': [], 'UNI': uni, 'A0': cap0, 'ENS': ens}; exec(src, ns); ns['run'](seed, M=M)
    phi, p, q, fam, tone = ns['OUT'][0]
    x = np.zeros((M, 27), complex); x[np.arange(M)[:, None], tone] = np.sqrt(p)*np.exp(1j*phi)
    foc = tone[np.arange(M), p.argmax(1)]; top = q.argmax(1); indeg = np.bincount(top, minlength=M); hubs = [h for h in range(M) if indeg[h] + 1 >= 27]
    regs = []
    for h in hubs:
        mem = sorted(set(np.nonzero(top == h)[0]) | {h}); Sg = x[mem].sum(0)
        regs.append((len(mem), len(set(foc[mem])), round(float(place_fit(Sg[None])[0]), 3), round(null95(Sg), 3)))
    return dict(ens=ens, largest=int(indeg.max()) + 1, C_med=round(float(np.median((p**2).sum(1))), 3), regions=regs, placed=sum(r[2] > r[3] for r in regs),
                margin_med=round(float(np.median([r[2] - r[3] for r in regs])), 3) if regs else None)
if __name__ == '__main__':
    for s in range(int(sys.argv[1]), int(sys.argv[2])):
        for e in (False, True): print(s, run(s, e), flush=True)
