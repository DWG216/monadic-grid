"""t225: partners written by the voices by listening; dimension of their pattern (PREDICTIONS_t225.md)."""
import numpy as np, sys, itertools
exec(open('t136_e6_resonance.py').read().split('out = {}')[0])           # W, states, idx
dets, traces = set(), set()
for X in 'ABC':
    for perm in itertools.permutations(range(3)): dets.add(frozenset(idx[(X, i, perm[i])] for i in range(3)))
for c_, l_, r_ in itertools.product(range(3), repeat=3): traces.add(frozenset((idx[('A', c_, l_)], idx[('B', l_, r_)], idx[('C', r_, c_)])))
cubic = dets | traces
TR = list(itertools.combinations(range(27), 3))
CH = [[] for _ in range(27)]
for (a, b, c) in TR:
    CH[a].append((b, c)); CH[b].append((a, c)); CH[c].append((a, b))
CHb = np.array([[x[0] for x in CH[f]] for f in range(27)]); CHc = np.array([[x[1] for x in CH[f]] for f in range(27)])
def spectral_dim(q, M):
    s = q + q.T; d = s.sum(1); A = s/np.sqrt(d[:, None]*d[None])
    lam, V = np.linalg.eigh(A); V2 = V**2
    ts, Ps = [], []
    for t in range(2, 1001):
        P = float((V2*lam**t).sum(1).mean())
        if P <= 5/M: break
        ts.append(t); Ps.append(P)
    if len(ts) < 3: return None, len(ts)
    sl = np.polyfit(np.log(ts), np.log(Ps), 1)[0]; return float(-2*sl), len(ts)
def run(seed, M=300, T=600, tau=100.0, will=0.2, eta=0.0, release=300):
    rng = np.random.default_rng(seed); eps = 1/T; k = 1/tau
    v = rng.normal(size=9); om = W @ v; om = 0.3*om/np.abs(om).max()
    fam = np.arange(M) % 3; tone = fam[:, None]*9 + np.arange(9); omm = om[tone]
    B = CHb[tone]; Cc = CHc[tone]; I3 = np.arange(M)[:, None, None]; I2 = np.arange(M)[:, None]
    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))
    off = 1 - np.eye(M); q = off/(M - 1)
    Pz = None; Eb = None; will0 = will
    def full(z):
        X = np.zeros((M, 27), z.dtype); X[I2, tone] = z; return X
    for t in range(T + release):
        will = will0 if t < T else 0.0
        phi = phi + omm + eta*rng.standard_normal((M, 9))
        x = full(np.sqrt(p)*np.exp(1j*phi)); Z = q @ x; Pq = q @ full(p)
        Neff = np.exp(-(q*np.log(np.maximum(q, 1e-300))).sum(1))
        zz = x[I2, tone] + Neff[:, None]*Z[I2, tone]; den = p + Neff[:, None]*Pq[I2, tone]
        Pt = np.abs(zz)**2/den; Pz = Pt if Pz is None else (1 - k)*Pz + k*Pt
        phi = phi + np.minimum(will*a[:, None]*9*p, 1.0)*np.sin(np.angle(Z[I2, tone]) - phi)
        x = full(np.sqrt(p)*np.exp(1j*phi)); Z = q @ x
        u = Z/np.maximum(np.abs(Z), 1e-300); au = np.angle(u)
        ub, uc = u[I3, B], u[I3, Cc]
        C = np.exp(1j*phi)[:, :, None]*ub*uc
        Eb = C if Eb is None else (1 - k)*Eb + k*C
        R = np.abs(Eb); aE = np.angle(Eb)
        tgt = aE - au[I3, B] - au[I3, Cc]
        Aq = np.sqrt(Pq[I3, B]*Pq[I3, Cc])
        g = np.minimum(will*a[:, None, None]*np.sqrt(p)[:, :, None]*Aq*9**1.5, 1.0)*R*np.sin(tgt - phi[:, :, None])/3
        phi = phi + g.sum(2)
        # partner gain: the phase each partner tone should have, weighted by chord coherence, plus unison at own tones
        tb = R*np.exp(1j*(aE - phi[:, :, None] - au[I3, Cc])); tc = R*np.exp(1j*(aE - phi[:, :, None] - au[I3, B]))
        H = np.zeros(M*27, complex); base = (np.arange(M)*27)[:, None, None]
        for tt, ii in ((tb, B), (tc, Cc)):
            fl = (base + ii).ravel(); H += np.bincount(fl, tt.real.ravel(), M*27) + 1j*np.bincount(fl, tt.imag.ravel(), M*27)
        H = H.reshape(M, 27); H[I2, tone] += np.sqrt(p)*np.exp(1j*phi)
        x = full(np.sqrt(p)*np.exp(1j*phi))
        G = (H @ x.conj().T).real*off
        wq = np.maximum(1e-3, 1 + G/np.maximum(np.abs(G).sum(1, keepdims=True)/(M - 1), 1e-300))
        q = q*wq**a[:, None]*off; q /= q.sum(1, keepdims=True); q = (1 - eps)*q + eps*off/(M - 1)
        w3 = R.mean(2); w = np.maximum(Pz, w3)
        e = (p*w).sum(1)/w.mean(1); a = np.clip(a*e, 1/T, 1.0)
        p = p*w**a[:, None]; p /= p.sum(1, keepdims=True); p = (1 - eps)*p + eps/9
    hits = {}
    ii, mm, cc = np.where(R > 0.8)
    for i_, m_, c_ in zip(ii, mm, cc):
        key = frozenset((int(tone[i_, m_]), int(B[i_, m_, c_]), int(Cc[i_, m_, c_]))); hits.setdefault(key, set()).add(int(i_))
    locked = [kk for kk, s in hits.items() if len(s) >= 5]
    Neff = np.exp(-(q*np.log(np.maximum(q, 1e-300))).sum(1))
    ds, npts = spectral_dim(q, M)
    return dict(C_med=round(float(np.median((p**2).sum(1))), 3), partners_med=round(float(np.median(Neff)), 1),
                n_cubic_locked=sum(1 for kk in locked if kk in cubic), n_noncubic_locked=sum(1 for kk in locked if kk not in cubic),
                d_s=None if ds is None else round(ds, 2), d_s_points=npts,
                same_family_partner_share=round(float((q*(fam[:, None] == fam[None])).sum(1).mean()), 3))
if __name__ == '__main__':
    s0, s1 = int(sys.argv[1]), int(sys.argv[2])
    for s in range(s0, s1): print(s, run(s), flush=True)
