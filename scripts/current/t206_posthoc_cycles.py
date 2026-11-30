"""t206 post hoc, unscored: do the chords not reached contain a full equal-step cycle a, a + d/m, ..., a + (m-1) d/m?"""
import sys; sys.path.insert(0,'.')
import importlib.util
spec=importlib.util.spec_from_file_location("m","t206_fermat_joins.py")
src=open("t206_fermat_joins.py").read().split("b1 = run(")[0]
ns={}; exec(src,ns)
def coset(ms,d):
    s=set(ms); out=[]
    for m in range(2,7):
        if d%m: continue
        st=d//m
        for a in range(1,st+1):
            prog=[a+k*st for k in range(m)]
            if all(ms.count(x)>=1 for x in prog): out.append((m,a))
    return out
for d in (25,32,33,35,36):
    bal,reached=ns['make'](d)
    B=[ms for ms in ns['chords'](d,6) if bal(ms)]
    miss=[ms for ms in B if not reached(ms)]
    withc=[ms for ms in miss if coset(ms,d)]
    print(d, len(miss), "multisets; containing a full step-(d/m) cycle:", len(withc), "e.g.", [(ms,coset(ms,d)) for ms in miss[:2]])
