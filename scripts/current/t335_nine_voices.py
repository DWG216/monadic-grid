import sys,pickle; sys.path.insert(0,'.')
from t335_nonic_hp import *
getcontext().prec=70
def eis(z):
    b=2*z.im/S3; a=z.re+b/2
    ai=int(a.to_integral_value()); bi=int(b.to_integral_value())
    return (ai,bi), float(abs(a-ai)+abs(b-bi))
def norm(x): a,b=x; return a*a-a*b+b*b
def vl(x):
    if x==(0,0): return 99
    n=norm(x);k=0
    while n%3==0: n//=3;k+=1
    return k
for p in [int(x) for x in sys.argv[1:]]:
    Nn=[C(D(a),D(b)) for a,b in pickle.load(open('N%d.pkl'%p,'rb'))]
    U=[]
    for k in range(9):
        s=C(D(0))
        for e in range(9): s=s+Nn[e]*Z[(-e*k)%9]
        U.append(s/C(D(9)))
    # elementary symmetric
    e=[C(D(1))]+[C(D(0))]*9
    for u in U:
        for j in range(9,0,-1): e[j]=e[j]+e[j-1]*u
    out=[]
    for j in range(1,10):
        (ab,res)=eis(e[j]); out.append((j,ab,'%.0e'%res,vl(ab)))
    print(p); [print('  e%d'%j,ab,res,'v_lambda',v) for j,ab,res,v in out]
