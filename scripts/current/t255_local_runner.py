"""t255 local runner: runs the registered chains for the given L list on 2 cores, appending each finished chain to t255_chains.jsonl (restartable)."""
import json, sys, os, multiprocessing as mp, numpy as np
from t255_flux_ti import chain, gauss
Ls = [int(x) for x in sys.argv[1].split(',')]; sweeps, therm, nl = 3000, 500, 12
lams, wts = gauss(nl)
jobs = [(L, beta, kind, float(lam), sweeps, therm, 255 + 1000*L + int(beta*10) + 7*i + (500 if kind == 'r2' else 0))
        for L in Ls for beta in (0.4, 1.2) for kind in ('r1', 'r2') for i, lam in enumerate(lams)]
done = set()
if os.path.exists('t255_chains.jsonl'):
    for l in open('t255_chains.jsonl'):
        x = json.loads(l); done.add((x['L'], x['beta'], x['kind'], round(x['lam'], 12)))
todo = [j for j in jobs if (j[0], j[1], j[2], round(j[3], 12)) not in done]
print('todo', len(todo), 'of', len(jobs), flush=True)
with mp.Pool(2) as pool:
    for r in pool.imap_unordered(chain, todo):
        with open('t255_chains.jsonl', 'a') as f: f.write(json.dumps(r) + '\n')
        print('done', r['L'], r['beta'], r['kind'], round(r['lam'], 3), flush=True)
