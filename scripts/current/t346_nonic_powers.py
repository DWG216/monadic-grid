import sys,pickle; sys.path.insert(0,'/tmp/hp')
from nonichp import *
getcontext().prec=70
def pw_(z,k):
    r=C(D(1))
    for _ in range(k): r=r*z
    return r
for p in (109,163):
    Nn=[C(D(a),D(b)) for a,b in pickle.load(open('/tmp/hp/N%d.pkl'%p,'rb'))]
    pi=C(D(1))-Nn[0]
    for a in (1,2,4,5,7,8):
        for e in (3,9):
            z=pw_(Nn[a],e)
            vec,res=recog(z,digits=60)
            ok=res<1000
            print(p,'a',a,'N^%d'%e,'in Q(zeta9)?' ,ok, vec if ok else '', 'res',res,flush=True)
