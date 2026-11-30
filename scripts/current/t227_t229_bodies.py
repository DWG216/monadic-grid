"""t227 (place of a group's joint record) and t229 (the link as a forward transform). PREDICTIONS_t227.md, PREDICTIONS_t229.md. Runs from t225_partners.py."""
import numpy as np, sys, itertools
TWO = 2*np.pi
# tone f: list of (parameter, sign). Params: alpha1 0-2, alpha2 3-5, alpha3 6-8, family constants 9-11.
TERMS = []
for c, l in itertools.product(range(3), repeat=2): TERMS.append([(c, 1), (3 + l, -1), (9, 1)])          # A(c,l)
for l, r in itertools.product(range(3), repeat=2): TERMS.append([(3 + l, 1), (6 + r, -1), (10, 1)])     # B(l,r)
for r, c in itertools.product(range(3), repeat=2): TERMS.append([(6 + r, 1), (c, -1), (11, 1)])        # C(r,c)
S_OF = np.zeros((27, 12))
for f, tl in enumerate(TERMS):
    for j, s in tl: S_OF[f, j] = s
def theta(P): return P @ S_OF.T
def place_fit(S, starts=16, iters=60, seed=0):
    """S: (N, 27) complex joint records. Returns F (N,)."""
    rng = np.random.default_rng(seed); m = np.abs(S); psi = np.angle(S); N = len(S); best = np.full(N, -2.0)
    for st in range(starts):
        P = np.zeros((N, 12)) if st == 0 else rng.uniform(0, TWO, (N, 12))
        for _ in range(iters):
            for j in range(12):
                fs = np.nonzero(S_OF[:, j])[0]; sg = S_OF[fs, j]
                rest = theta(P)[:, fs] - sg*P[:, j:j + 1]
                z = m[:, fs]*np.exp(1j*(psi[:, fs] - rest))
                P[:, j] = np.angle(np.where(sg > 0, z, z.conj()).sum(1))
        F = (m*np.cos(psi - theta(P))).sum(1)/np.maximum(m.sum(1), 1e-300)
        best = np.maximum(best, F)
    return best
def trace_chord_spread(S):
    ph = np.array([np.angle(S[:, c*3 + l]*S[:, 9 + l*3 + r]*S[:, 18 + r*3 + c]) for c, l, r in itertools.product(range(3), repeat=3)]).T
    return 1 - np.abs(np.exp(1j*ph).mean(1))                      # circular spread, 0 when all 27 agree
def null95(S, draws=500, seed=0):
    rng = np.random.default_rng(seed); m = np.abs(S)
    R = m[None]*np.exp(1j*rng.uniform(0, TWO, (draws, 27))); return float(np.quantile(place_fit(R, starts=8), 0.95))
def check_p1():
    rng = np.random.default_rng(5); N = 1000
    P = rng.uniform(0, TWO, (N, 12)); m = rng.uniform(0.2, 1.0, (N, 27)); Sp = m*np.exp(1j*theta(P))
    Sr = m*np.exp(1j*rng.uniform(0, TWO, (N, 27)))
    Fp, Fr = place_fit(Sp), place_fit(Sr)
    return dict(planted_F_min=float(Fp.min()), planted_spread_max=float(trace_chord_spread(Sp).max()),
                random_F_max=float(Fr.max()), random_spread_min=float(trace_chord_spread(Sr).min()))
def run_state(seed):
    src = open('t225_partners.py').read().split("if __name__")[0]
    src = src.replace("    hits = {}\n", "    OUT.append((phi.copy(), p.copy(), q.copy(), fam.copy(), tone.copy()))\n    hits = {}\n", 1)
    ns = {'__file__': 't225_partners.py', 'OUT': []}; exec(src, ns); ns['run'](seed); return ns['OUT'][0]
def bodies(seed):
    phi, p, q, fam, tone = run_state(seed); M = len(p)
    x = np.zeros((M, 27), complex); x[np.arange(M)[:, None], tone] = np.sqrt(p)*np.exp(1j*phi)
    top = q.argmax(1); hubs = [h for h in range(M) if (top == h).sum() >= 10]
    memb = {h: np.array(sorted(set(np.nonzero(top == h)[0]) | {h})) for h in hubs}
    # t227
    S_all = x.sum(0, keepdims=True); F_all = float(place_fit(S_all)[0]); n_all = null95(S_all[0])
    hubF = []
    for h in hubs:
        Sg = x[memb[h]].sum(0, keepdims=True); hubF.append((h, len(memb[h]), round(float(place_fit(Sg)[0]), 3), round(null95(Sg[0]), 3)))
    # t229
    def overlaps(members):
        L = np.full((M, len(hubs)), np.nan)
        for gi, h in enumerate(hubs):
            mem = members[h]; Sg = x[mem].sum(0)
            for i in range(M):
                Sgi = Sg - (x[i] if i in set(mem) else 0); s = Sgi[tone[i]]
                L[i, gi] = np.abs((np.sqrt(p[i])*np.exp(-1j*phi[i])*s).sum())/max(np.sqrt((np.abs(s)**2).sum()), 1e-300)
        return L
    own = np.array([hubs.index(top[i]) if top[i] in hubs else -1 for i in range(M)]); has = own >= 0
    L = overlaps(memb); share = float((L[has].argmax(1) == own[has]).mean()) if has.any() and len(hubs) > 1 else None
    own_med = float(np.median(L[has, own[has]])) if has.any() else None
    rng = np.random.default_rng(seed); nulls = []
    if share is not None:
        for _ in range(200):
            tp = rng.permutation(top); mb = {h: np.array(sorted(set(np.nonzero(tp == h)[0]) | {h})) for h in hubs}
            ow = np.array([hubs.index(tp[i]) if tp[i] in hubs else -1 for i in range(M)]); hs = ow >= 0
            Ls = overlaps(mb); nulls.append(float((Ls[hs].argmax(1) == ow[hs]).mean()))
    return dict(t227_F_all=round(F_all, 3), t227_null95_all=round(n_all, 3), t227_hubs=hubF,
                t229_n_groups=len(hubs), t229_share=None if share is None else round(share, 3),
                t229_null95=None if not nulls else round(float(np.quantile(nulls, 0.95)), 3),
                t229_own_median=None if own_med is None else round(own_med, 3), voices_with_group=int(has.sum()))
if __name__ == '__main__':
    if sys.argv[1] == 'check': print('P1', check_p1(), flush=True)
    else:
        for s in range(int(sys.argv[1]), int(sys.argv[2])): print(s, bodies(s), flush=True)
