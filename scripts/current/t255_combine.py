"""Combine t255 chains (jsonl) into ln r1, ln r2 and R values per (L, beta)."""
import json, sys, numpy as np
from t255_flux_ti import gauss
lams, wts = gauss(12)
rows = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else 't255_chains.jsonl')]
out = {}
for L in sorted({r['L'] for r in rows}):
    for beta in (0.4, 1.2):
        rr = {}
        for kind in ('r1', 'r2'):
            c = sorted([r for r in rows if r['L'] == L and r['beta'] == beta and r['kind'] == kind], key=lambda x: x['lam'])
            if len(c) != 12: rr = None; break
            rr[kind] = (-sum(w*x['mean'] for w, x in zip(wts, c)), float(np.sqrt(sum((w*x['err'])**2 for w, x in zip(wts, c)))))
        if not rr: continue
        r1, r2 = np.exp(rr['r1'][0]), np.exp(rr['r2'][0])
        Re, Rm, Rd = (1 - r1)/(1 + 2*r1), (r1 + 2*r2)/(1 + 2*r1), (r1 - r2)/(1 + 2*r1)
        out[(L, beta)] = (rr, Re, Rm, Rd)
        print(f'L={L} beta={beta}: ln r1 = {rr["r1"][0]:.4f} +- {rr["r1"][1]:.4f}, ln r2 = {rr["r2"][0]:.4f} +- {rr["r2"][1]:.4f}; R_e = {Re:.4f}, R_m = {Rm:.4f}, R_d = {Rd:.4f}')
