"""t278: two voices in one monad; when does the spacetime voice own the frequency voice's interval? (model)"""
import numpy as np
rng = np.random.default_rng(278)
def own_prob(g, N, T, runs=400):
    s = rng.choice([-1, 1], size=(runs, T))                        # L's will: strength only
    ext = rng.choice([-1, 1], size=(runs, T, N)).sum(axis=2) if N else np.zeros((runs, T))
    x = np.zeros((runs, T)); x[:, 1:] = g*s[:, :-1]; x += ext       # interval heard by L
    a, b = s[:, :-1], x[:, 1:]
    a = a - a.mean(1, keepdims=True); b = b - b.mean(1, keepdims=True)
    r = (a*b).sum(1)/np.sqrt((a*a).sum(1)*(b*b).sum(1) + 1e-12)
    return float((r*np.sqrt(T - 1) > 3).mean())
def gstar(N, T):
    gs = np.linspace(0, 6, 121); p = np.array([own_prob(g, N, T) for g in gs])
    return gs[np.argmax(p >= 0.5)], gs, p
res = {}
for N, T in ((4, 100), (8, 100), (16, 100), (8, 400)):
    g0, gs, p = gstar(N, T); res[(N, T)] = (g0, gs, p)
    lo = p[gs <= 0.5*g0].max(); hi = p[gs >= 2*g0].min() if (gs >= 2*g0).any() else p[-1]
    print(f'N = {N:2d}, T = {T}: g* = {g0:.2f}  (sqrt(N/T) = {np.sqrt(N/T):.3f}; ratio {g0/np.sqrt(N/T):.2f}); own prob at g*/2 {lo:.2f}, at 2 g* {hi:.2f}')
p0 = own_prob(0, 8, 100, runs=4000)
P1 = all(res[k][2][res[k][1] <= 0.5*res[k][0]].max() < 0.1 and res[k][2][res[k][1] >= 2*res[k][0]].min() > 0.9 for k in res)
rN = res[(16, 100)][0]/res[(8, 100)][0]; rT = res[(8, 100)][0]/res[(8, 400)][0]
print(f'g*(N 16)/g*(N 8) = {rN:.2f}; g*(T 100)/g*(T 400) = {rT:.2f}; false alarm at g = 0: {p0:.4f}')
print('SCORES  P1', P1, ' P2', 1.2 <= rN <= 1.7 and 1.6 <= rT <= 2.5, ' P3', p0 < 0.01)
