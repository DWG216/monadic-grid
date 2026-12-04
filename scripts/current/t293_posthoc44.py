# POST HOC sanity check (not registered): the literature (arXiv 2609.27301) names X_44^6 the smallest open case.
# If the gluing closure reaches every pairless Hodge 8-word for m = 44, the closure is stronger than what is known and rule (i) as I stated it is suspect.
exec(open('t293_glue.py').read().split('out = {}')[0])
W = [tuple(sorted(map(int, l.split()))) for l in open('t293_m44_k8.txt')]
res = run(44, W); nr = [w for w, r in res if not r]
print('m 44 k 8: pairless Hodge words', len(W), ' not reached', len(nr))
for w in nr[:20]: print('  ', w)
