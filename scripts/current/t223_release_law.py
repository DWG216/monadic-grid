"""t223: closed-form release law checked against t222 worlds (PREDICTIONS_t223.md). Generated from t222_same_family.py."""
import numpy as np, sys, itertools
from t128_community import nsum
exec(open('t136_e6_resonance.py').read().split('out = {}')[0])           # W, states, idx
dets, traces = set(), set()
for X in 'ABC':
    for perm in itertools.permutations(range(3)): dets.add(frozenset(idx[(X, i, perm[i])] for i in range(3)))
for c_, l_, r_ in itertools.product(range(3), repeat=3): traces.add(frozenset((idx[('A', c_, l_)], idx[('B', l_, r_)], idx[('C', r_, c_)])))
cubic = dets | traces
OFF1 = [(1, 0), (0, 1), (-1, -1)]; OFF2 = [(-1, 0), (0, -1), (1, 1)]              # label +1 and label +2 neighbours
PAIRS = [(d1, d2) for d1 in OFF1 for d2 in OFF2]
SAME1 = [(1, -1), (2, 1), (1, 2)]; SAME2 = [(-1, 1), (-2, -1), (-1, -2)]
PAIRS = PAIRS + [(d1, d2) for d1 in SAME1 for d2 in SAME2]
def roll(X, L, d):
    G = X.reshape((L, L) + X.shape[1:]); return np.roll(np.roll(G, -d[0], 0), -d[1], 1).reshape(X.shape)
def run(seed, rotate=True, L=12, T=600, r=2, eta=0.3, will=0.2, tau=20.0, release=0):
    rng = np.random.default_rng(seed); M = L*L; eps = 1/T; k = 1/tau
    xs, ys = np.meshgrid(np.arange(L), np.arange(L), indexing='ij'); lab = ((xs + ys) % 3).ravel()
    v = rng.normal(size=9); om = W @ v; om = 0.3*om/np.abs(om).max()
    if not rotate: om = np.zeros(27)
    tone = np.array([lab[i]*9 + np.arange(9) for i in range(M)])          # global tone index of each monad's 9 tones
    omm = om[tone]
    a = 10**rng.uniform(-2, 0, M); p = rng.uniform(0.5, 1.5, (M, 9)); p /= p.sum(1, keepdims=True); phi = rng.uniform(0, 2*np.pi, (M, 9))
    Pz = None; Eb = None
    will0 = will
    for t in range(T + release):
        will = will0 if t < T else 0.0
        if t == T:
            Eb0 = Eb.copy(); E0 = np.empty_like(Eb); D = np.empty(Eb.shape)
            for q, (d1, d2) in enumerate(PAIRS):
                pj, pl = roll(phi, L, d1), roll(phi, L, d2); oj, ol = roll(omm, L, d1), roll(omm, L, d2)
                E0[:, q] = np.exp(1j*(phi[:, :, None, None] + pj[:, None, :, None] + pl[:, None, None, :]))
                D[:, q] = omm[:, :, None, None] + oj[:, None, :, None] + ol[:, None, None, :]
        phi = phi + omm + eta*rng.standard_normal((M, 9))
        cf = np.zeros((M, 27), complex); pf = np.zeros((M, 27))
        np.put_along_axis(cf, tone, np.sqrt(p)*np.exp(1j*phi), 1); np.put_along_axis(pf, tone, p, 1)
        z = np.take_along_axis(nsum(cf, L, r), tone, 1); den = np.take_along_axis(nsum(pf, L, r), tone, 1)
        Pz = np.abs(z)**2/den if Pz is None else (1 - k)*Pz + k*np.abs(z)**2/den
        phi = phi + np.minimum(will*a[:, None]*9*p, 1.0)*np.sin(np.angle(z) - phi)
        E = np.empty((M, len(PAIRS), 9, 9, 9), complex); A = np.empty((M, len(PAIRS), 9, 9, 9))
        for q, (d1, d2) in enumerate(PAIRS):
            pj, pl = roll(phi, L, d1), roll(phi, L, d2); qj, ql = roll(p, L, d1), roll(p, L, d2)
            E[:, q] = np.exp(1j*(phi[:, :, None, None] + pj[:, None, :, None] + pl[:, None, None, :]))
            A[:, q] = np.sqrt(p[:, :, None, None]*qj[:, None, :, None]*ql[:, None, None, :])
        Eb = E if Eb is None else (1 - k)*Eb + k*E
        R = np.abs(Eb); psi = np.angle(E)
        g = np.minimum(will*a[:, None, None, None, None]*A*9**1.5, 1.0)*R*np.sin(np.angle(Eb) - psi)/3
        phi = phi + g.sum(axis=(1, 3, 4))
        w3 = R.mean(axis=(1, 3, 4)); w = np.maximum(Pz, w3)
        e = (p*w).sum(1)/w.mean(1); a = np.clip(a*e, 1/T, 1.0)
        p = p*w**a[:, None]; p /= p.sum(1, keepdims=True); p = (1 - eps)*p + eps/9
    n = release; r_ = 1 - k; z = np.exp(1j*D)
    Ep = r_**n*Eb0 + k*E0*z*(z**n - r_**n)/(z - r_)
    Rp = np.abs(Ep)
    def locked_from(RR):
        h = {}
        for q, (d1, d2) in enumerate(PAIRS):
            tj, tl = roll(tone, L, d1), roll(tone, L, d2)
            for i_, a_, b_, c_ in zip(*np.where(RR[:, q] > 0.8)):
                key = frozenset((int(tone[i_, a_]), int(tj[i_, b_]), int(tl[i_, c_]))); h[key] = h.get(key, 0) + 1
        return {kk for kk, nn in h.items() if nn >= 5}
    cub = np.zeros(R.shape, bool)
    for q, (d1, d2) in enumerate(PAIRS):
        tj, tl = roll(tone, L, d1), roll(tone, L, d2)
        for i_ in range(M):
            for a_ in range(9):
                for b_ in range(9):
                    for c_ in range(9):
                        cub[i_, q, a_, b_, c_] = frozenset((int(tone[i_, a_]), int(tj[i_, b_]), int(tl[i_, c_]))) in cubic
    La, Lp = locked_from(R), locked_from(Rp)
    return dict(P1_maxerr=float(np.abs(R - Rp).max()), P2_min_cubic_R=float(R[cub].min()), n_cubic_inst=int(cub.sum()),
                max_cubic_absdelta=float(np.abs(np.angle(np.exp(1j*D[cub]))).max()),
                P3_equal=La == Lp, n_locked=len(La), n_cubic_locked=len([x for x in La if x in cubic]),
                noncubic_locked_absdelta_max=float(max([0.0] + [np.abs(np.angle(np.exp(1j*D[(R > 0.8) & ~cub])))
                    .max()])) , bound_075_over_tau=0.75*k)
if __name__ == '__main__':
    mode, s0, s1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    kw = dict(T=int(sys.argv[4]), tau=float(sys.argv[5]), will=float(sys.argv[6])) if len(sys.argv) > 4 else {}
    if len(sys.argv) > 7: kw['eta'] = float(sys.argv[7])
    if len(sys.argv) > 8: kw['release'] = int(sys.argv[8])
    for s in range(s0, s1): print(mode, s, *([kw] if kw else []), run(s, rotate=(mode == 'rot'), **kw), flush=True)
