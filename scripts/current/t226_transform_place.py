"""t226: place read from the transform: fit each voice's 3x3 phase matrix as alpha_x - beta_y (PREDICTIONS_t226.md). Worlds from t225_partners.py."""
import numpy as np, sys
TWO = 2*np.pi
def wrap(x): return (x + np.pi) % TWO - np.pi
def fit(Phi, starts=16, iters=40, seed=0):
    """Phi: (N, 3, 3) phases. Returns F (N,), alpha (N,3), beta (N,3) maximising |sum e^{i(Phi - alpha_x + beta_y)}|/9."""
    rng = np.random.default_rng(seed); N = len(Phi); E = np.exp(1j*Phi)
    bestF = np.full(N, -1.0); bestA = np.zeros((N, 3)); bestB = np.zeros((N, 3))
    for s in range(starts):
        beta = rng.uniform(0, TWO, (N, 3)) if s else np.zeros((N, 3))
        for _ in range(iters):
            alpha = np.angle((E*np.exp(1j*beta)[:, None, :]).sum(2))
            beta = -np.angle((E*np.exp(-1j*alpha)[:, :, None]).sum(1))
        F = np.abs((E*np.exp(-1j*alpha)[:, :, None]*np.exp(1j*beta)[:, None, :]).sum((1, 2)))/9
        better = F > bestF + 1e-12
        bestF[better], bestA[better], bestB[better] = F[better], alpha[better], beta[better]
    return bestF, bestA, bestB
def coords(A, B):
    return np.concatenate([wrap(A[:, 1:] - A[:, :1]), wrap(B[:, 1:] - B[:, :1])], 1)    # point on the 4-torus
def corr_dim(X):
    D = np.sqrt((wrap(X[:, None] - X[None])**2).sum(2)); d = D[np.triu_indices(len(X), 1)]
    rs = np.logspace(-3, np.log10(np.pi*2), 200); C = np.array([(d < r).mean() for r in rs])
    sel = (C >= 0.02) & (C <= 0.3)
    if sel.sum() < 3: return None
    return float(np.polyfit(np.log(rs[sel]), np.log(C[sel]), 1)[0])
def planted(k, n=100, seed=1):
    rng = np.random.default_rng(seed); X = np.zeros((n, 4)); X[:, :k] = rng.uniform(-np.pi, np.pi, (n, k))
    A = np.concatenate([np.zeros((n, 1)), X[:, :2]], 1); Bt = np.concatenate([np.zeros((n, 1)), X[:, 2:]], 1)
    return A[:, :, None] - Bt[:, None, :]
def controls():
    out = {}
    for k in (1, 2, 3):
        F, A, B = fit(planted(k)); out[f'planted_{k}'] = dict(F_min=round(float(F.min()), 6), D=round(corr_dim(coords(A, B)), 2))
    rng = np.random.default_rng(7); R = rng.uniform(0, TWO, (2000, 3, 3)); Fn, An, Bn = fit(R)
    out['null_F95'] = round(float(np.quantile(Fn, 0.95)), 3); out['null_F50'] = round(float(np.median(Fn)), 3)
    out['D_null'] = round(float(np.mean([corr_dim(coords(*fit(np.random.default_rng(100 + j).uniform(0, TWO, (100, 3, 3)))[1:])) for j in range(5)])), 2)
    return out
def world(seed):
    src = open('t225_partners.py').read().split("if __name__")[0]
    src = src.replace("        if t == T:\n", "")                                  # no-op guard (t225 has no such line)
    src = src.replace("        will = will0 if t < T else 0.0\n",
                      "        will = will0 if t < T else 0.0\n        if t == T: PH0.append(phi.copy())\n")
    src = src.replace("    hits = {}\n", "    PH1.append(phi.copy()); FAMS.append(fam.copy())\n    hits = {}\n", 1)
    ns = {'__file__': 't225_partners.py', 'PH0': [], 'PH1': [], 'FAMS': []}; exec(src, ns)
    r = ns['run'](seed); ph0, ph1, fam = ns['PH0'][0], ns['PH1'][0], ns['FAMS'][0]
    res = dict(C_med=r['C_med']); Fs = []; dims = []; rig = []
    for f in range(3):
        sel = fam == f
        F0, A0, B0 = fit(ph0[sel].reshape(-1, 3, 3)); F1, A1, B1 = fit(ph1[sel].reshape(-1, 3, 3))
        X0, X1 = coords(A0, B0), coords(A1, B1); Dl = wrap(X1 - X0)
        rel = np.abs(wrap(Dl[:, None] - Dl[None])).max(2)[np.triu_indices(sel.sum(), 1)]
        rig.append(float((rel < 1e-6).mean())); Fs.append(F1); dims.append(corr_dim(X1))
    res.update(F_med=round(float(np.median(np.concatenate(Fs))), 3), dims=[None if d is None else round(d, 2) for d in dims],
               rigid_share=[round(x, 4) for x in rig])
    return res
if __name__ == '__main__':
    if sys.argv[1] == 'controls': print('controls', controls(), flush=True)
    else:
        for s in range(int(sys.argv[1]), int(sys.argv[2])): print(s, world(s), flush=True)
