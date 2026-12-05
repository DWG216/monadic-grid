import sys
src=open('t326_first_layer.py').read().split('rule = set(')[0]
exec(src)
def v3(n):
    if n==0: return 99
    k=0
    while n%3==0: n//=3; k+=1
    return k
cls={}
for l in open('t325_run.log'):
    f=l.split()
    if f and f[0].isdigit(): cls[int(f[0])]=('L0' if f[1]=='1' else ('deep' if f[3]=='9' else 'plain'))
qs=[q for q in PR if 5<q<3000]
for p in [19,37,73,109,127,163,181,199,307,4987,5527,6121,7507,8317]:
    vals=[]
    for q in qs:
        if q==p: continue
        a=a_q(q,p) if q%3==1 else 0
        vals.append((v3(a-1-q), q))
    m=min(vals)
    vals2=[v3((a_q(q,p) if q%3==1 else 0)-1-q) for q in qs if q!=p]
    import collections
    print(p,cls[p],'min v3(a_q-1-q)',m,'hist',sorted(collections.Counter(vals2).items())[:5],flush=True)
