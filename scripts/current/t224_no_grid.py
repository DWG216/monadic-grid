"""t224: t222's world with no grid; every voice hears the one record by shared tones (PREDICTIONS_t224.md)."""
import numpy as np, sys, itertools
exec(open('t136_e6_resonance.py').read().split('out = {}')[0])           # W, states, idx
dets, traces = set(), set()
for X in 'ABC':
    for perm in itertools.permutations(range(3)): dets.add(frozenset(idx[(X, i, perm[i])] for i in range(3)))
for c_, l_, r_ in itertools.product(range(3), repeat=3): traces.add(frozenset((idx[('A', c_, l_)], idx[('B', l_, r_)], idx[('C', r_, c_)])))
cubic = dets | traces
TR = np.array(list(itertools.combinations(range(27), 3)))                 # 2925 chords of distinct tones
NC = len(TR); iscub = np.array([frozenset(t) in cubic for t in TR])
# for each tone: the chords containing it and the two partner tones
CH = [[] for _ in range(27)]
for t, (a, b, c) in enumerate(TR):
    CH[a].append((t, b, c)); CH[b].append((t, a, c)); CH[c].append((t, a, b))
CHt = np.array([[x[0] for x in CH[f]] for f in range(27)]); CHb = np.array([[x[1] for x in CH[f]] for f in range(27)]); CHc = np.array([[x[2] for x in CH[f]] for f in range(27)])
def run(seed, M=144, T=600, tau=100.0, will=0.2, eta=0.0, release=300):
    rng = np.random.default_rng(seed); eps = 1/T; k = 1/tau
    v = rng.normal(size=9); om = W @ v; om = 0.3*om/np.abs(om).max()
    fam = np.arange(M) % 3; tone = fam[:, None]*9 + np.arange(9)          # global tone index of each voice's 9 tones
    omm = om[tone]
    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))
    Pz = None; Eb = None; will0 = will
    def tone_sums(phi, p):
        S = np.zeros(27, complex); D = np.zeros(27); N = np.zeros(27)
        np.add.at(S, tone.ravel(), (np.sqrt(p)*np.exp(1j*phi)).ravel()); np.add.at(D, tone.ravel(), p.ravel()); np.add.at(N, tone.ravel(), 1)
        return S, D, N
    for t in range(T + release):
        will = will0 if t < T else 0.0
        if t == T:
            S, D, N = tone_sums(phi, p); u = S/np.maximum(np.abs(S), 1e-300)
            Eb0 = Eb.copy(); C0 = u[TR[:, 0]]*u[TR[:, 1]]*u[TR[:, 2]]; Dl = om[TR].sum(1)
        phi = phi + omm + eta*rng.standard_normal((M, 9))
        S, D, N = tone_sums(phi, p)
        Pt = np.abs(S)**2/D; Pz = Pt if Pz is None else (1 - k)*Pz + k*Pt
        phi = phi + np.minimum(will*a[:, None]*9*p, 1.0)*np.sin(np.angle(S)[tone] - phi)
        S, D, N = tone_sums(phi, p); u = S/np.maximum(np.abs(S), 1e-300); Pm = D/N
        C = u[TR[:, 0]]*u[TR[:, 1]]*u[TR[:, 2]]
        Eb = C if Eb is None else (1 - k)*Eb + k*C
        R = np.abs(Eb)
        th = np.angle(Eb)[CHt] - np.angle(u)[CHb] - np.angle(u)[CHc]          # (27, 351) target phase for each tone in each chord
        tgt = th[tone]; Rt = R[CHt][tone]; Aq = np.sqrt(Pm[CHb]*Pm[CHc])[tone]   # (M, 9, 351)
        g = np.minimum(will*a[:, None, None]*np.sqrt(p)[:, :, None]*Aq*9**1.5, 1.0)*Rt*np.sin(tgt - phi[:, :, None])/3
        phi = phi + g.sum(2)
        w3 = R[CHt].mean(1)[tone]; w = np.maximum(Pz[tone], w3)
        e = (p*w).sum(1)/w.mean(1); a = np.clip(a*e, 1/T, 1.0)
        p = p*w**a[:, None]; p /= p.sum(1, keepdims=True); p = (1 - eps)*p + eps/9
    n = release; r_ = 1 - k; z = np.exp(1j*Dl)
    Rp = np.abs(r_**n*Eb0 + k*C0*z*(z**n - r_**n)/(z - r_))
    La, Lp = set(np.where(R > 0.8)[0]), set(np.where(Rp > 0.8)[0])
    pf = np.zeros((M, 27)); np.put_along_axis(pf, tone, p, 1); h = np.sqrt(pf) @ np.sqrt(pf).T
    cross = max(h[i, j] for i in range(M) for j in range(M) if fam[i] != fam[j])
    return dict(C_med=round(float(np.median((p**2).sum(1))), 3), P1_maxerr=float(np.abs(R - Rp).max()),
                n_cubic_locked=int(sum(iscub[list(La)])), min_cubic_R=round(float(R[iscub].min()), 3),
                n_noncubic_locked=len(La) - int(sum(iscub[list(La)])), sets_equal=La == Lp,
                h_cross_max=float(cross), h_distinct_within=len(np.unique(np.round(h[fam[:, None] == fam[None]], 2))))
if __name__ == '__main__':
    s0, s1 = int(sys.argv[1]), int(sys.argv[2])
    for s in range(s0, s1): print(s, run(s), flush=True)
