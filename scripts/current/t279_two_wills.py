"""t279: two wills, one shared interval (model)."""
import numpy as np
rng = np.random.default_rng(279); N, T, RUNS = 8, 100, 400
def run(gR, gL):
    sR = rng.choice([-1, 1], (RUNS, T)); sL = rng.choice([-1, 1], (RUNS, T))
    x = gR*sR + gL*sL + rng.choice([-1, 1], (RUNS, T, N)).sum(2)
    def owns(s):
        a = s - s.mean(1, keepdims=True); b = x - x.mean(1, keepdims=True)
        r = (a*b).sum(1)/np.sqrt((a*a).sum(1)*(b*b).sum(1)); return r*np.sqrt(T) > 3
    oR, oL = owns(sR), owns(sL)
    return {'neither': (~oR & ~oL).mean(), 'R only': (oR & ~oL).mean(), 'L only': (~oR & oL).mean(), 'both': (oR & oL).mean()}
gs = np.round(np.arange(0, 3.01, 0.25), 2); best = {k: 0 for k in ('neither', 'R only', 'L only', 'both')}
grid = {}
for gR in gs:
    for gL in gs:
        r = run(gR, gL); grid[(gR, gL)] = r
        for k in best: best[k] = max(best[k], r[k])
print('max probability of each regime:', {k: round(v, 3) for k, v in best.items()})
P2 = True
for gR in (0, 1, 2, 3):
    fine = np.arange(0, 4.01, 0.05)
    pL = [run(gR, gL)['L only'] + run(gR, gL)['both'] for gL in fine]   # two draws, averaged below
    pL = [(run(gR, g)['L only'] + run(gR, g)['both']) for g in fine]
    gstar = fine[np.argmax(np.array(pL) >= 0.5)]; pred = 3.2*np.sqrt((N + gR**2)/T)
    print(f'g_R = {gR}: L threshold {gstar:.2f}, predicted {pred:.2f}, ratio {gstar/pred:.2f}')
    P2 &= 0.8 <= gstar/pred <= 1.2
b = run(2, 2)['both']; print('both own at g_R = g_L = 2:', round(b, 3))
print('regime map (rows g_R, cols g_L; n neither, R, L, B both; majority):')
for gR in gs[::2]:
    print(f'g_R {gR:4.2f}: ' + ' '.join({'neither': 'n', 'R only': 'R', 'L only': 'L', 'both': 'B'}[max(grid[(gR, gL)], key=grid[(gR, gL)].get)] for gL in gs[::2]))
print('SCORES  P1', all(v > 0.9 for v in best.values()), ' P2', P2, ' P3', b > 0.9)
