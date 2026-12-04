# POST HOC (not registered): the 'split' rule (juxtaposing two Hodge words) is not one of Shioda's operations as far as I can source it.
# Rerun with only the sourced operations: the cone over a pair (a, m - a), Lefschetz on surfaces (4-words), and the join (inductive structure).
src = open('t293_glue.py').read().split('out = {}')[0]
src = src.replace("if hodge(A) and hodge(B) and reached(A) and reached(B): return 'split'", "pass")
exec(src)
for m, k in [(21, 6), (27, 6), (33, 6), (51, 6), (51, 8), (44, 8)]:
    W = [tuple(sorted(map(int, l.split()))) for l in open(f't293_m{m}_k{k}.txt')]
    res = run(m, W); nr = [w for w, r in res if not r]
    kinds = {}
    for w, r in res: kinds[r if isinstance(r, str) or r is None else r[0]] = kinds.get(r if isinstance(r, str) or r is None else r[0], 0) + 1
    print(f'm {m} k {k}: pairless Hodge words {len(W)}, not reached {len(nr)}, by kind {kinds}')
