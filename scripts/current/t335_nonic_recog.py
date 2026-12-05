import sys,pickle; sys.path.insert(0,'.')
from t335_nonic_hp import *
def prim(p):
    import math
    B=int(2*math.sqrt(p/3))+2
    for b in range(-B,B+1):
        if b%3: continue
        Dd=4*p-3*b*b
        if Dd<0: continue
        s=math.isqrt(Dd)
        if s*s!=Dd: continue
        for a2 in (b+s,b-s):
            if a2%2==0:
                a=a2//2
                if a%3==1 and a*a-a*b+b*b==p: yield (a,b)
for p in [int(x) for x in sys.argv[1:]]:
    Nn=[C(D(a),D(b)) for a,b in pickle.load(open('N%d.pkl'%p,'rb'))]
    G0=Nn[0]; # pi = 1 - G0
    pi=C(D(1))-G0
    print(p,'pi',pi)
    for a in (1,2,4):
        q=Nn[a]*Nn[9-a]/pi
        print(' N%d N%d/pi'%(a,9-a), recog(q))
    for a,b in ((1,1),(1,2),(2,2),(1,4),(2,5)):
        if Nn[a+b].abs()>D(10)**-20:
            q=Nn[a]*Nn[b]/Nn[a+b]/pi
            print(' N%d N%d/(N%d pi)'%(a,b,a+b), recog(q))
