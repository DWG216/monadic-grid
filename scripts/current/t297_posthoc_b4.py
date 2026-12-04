# POST HOC (not registered): the b = 4 runs at N = 6-9 were not yet asymptotic (ratios 1.155, 0.847); extend to N = 10, 11, 12 with the same code and seed.
import numpy as np, time
src = open('t297_golden_tree.py').read().split('# P1: exact embedding')[0]
exec(src)
exec('def arrival' + open('t297_golden_tree.py').read().split('def arrival')[1].split('R = {}')[0])
ts = []
for N in (8, 9, 10, 11, 12):
    t0 = time.time(); ta, dr = arrival(N, 4); ts.append(ta)
    print(f'b = 4, N = {N}: t* = {ta:.5f}, drift {dr:.1e}, {time.time() - t0:.0f} s', flush=True)
d = np.diff(ts); print('increments', np.round(d, 5).tolist(), ' per-shell ratios', np.round(d[1:]/d[:-1], 3).tolist())
