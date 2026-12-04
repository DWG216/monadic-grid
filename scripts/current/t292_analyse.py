# t292 analysis: split pairless Hodge 8-words into two Hodge 4-words; test order-3 cosets.
import itertools, math
U=[t for t in range(1,51) if math.gcd(t,51)==1]
def hodge(w,k): return all(sum((t*x)%51 for x in w)==51*k for t in U)
W=[tuple(map(int,l.split())) for l in open('t292_pairless.txt')]
nosplit=[]
for w in W:
    ok=False
    for idx in itertools.combinations(range(8),4):
        if 0 not in idx: continue
        A=[w[i] for i in idx]; B=[w[i] for i in range(8) if i not in idx]
        if hodge(A,2) and hodge(B,2): ok=True; break
    if not ok: nosplit.append(w)
def coset(w):
    s=set(w); return any({a,(a+17)%51,(a+34)%51}<=s and a%17 for a in s)
orbits=set(tuple(sorted((t*x)%51 for x in w)) for w in nosplit for t in [1])
reps=set(min(tuple(sorted((t*x)%51 for x in w)) for t in U) for w in nosplit)
print('pairless',len(W),'unsplit',len(nosplit),'unit orbits',len(reps))
for r in sorted(reps): print(r,'coset' if coset(r) else 'no coset', 'gcd-17 letters',[x for x in r if x%17==0],'gcd-3',[x for x in r if x%3==0])
P1=len(W)>0; P2=len(nosplit)==0; P3=all(coset(w) for w in nosplit)
print('SCORES P1',P1,'P2',P2,'P3',P3 if nosplit else 'vacuous')
