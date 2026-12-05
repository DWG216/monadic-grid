import sys; sys.path.insert(0,'.')
from t332_voices import *
getcontext().prec=50
def eis(z):
    b=2*z.im/S3; a=z.re+b/2
    return (int(a.to_integral_value()), int(b.to_integral_value()))
def mul(x,y): a,b=x; c,d=y; return (a*c-b*d, a*d+b*c-b*d)
def norm(x): a,b=x; return a*a-a*b+b*b
def divx(x,y):  # exact x/y in Z[w] or None
    a,b=y; yb=(a-b,-b); n=norm(y); t=mul(x,yb)
    return (t[0]//n, t[1]//n) if t[0]%n==0 and t[1]%n==0 else None
def vl(x):
    if x==(0,0): return 99
    k=0
    while True:
        q=divx(x,(1,-1))
        if q is None: return k
        x=q; k+=1
for p in [int(x) for x in sys.argv[1:]]:
    V,b=voices(p)
    G0=eis(V[0]+V[1]+V[2]); Rc=V[0]+W*V[1]+W*W*V[2]; R2c=V[0]+W*W*V[1]+W*V[2]
    A=eis(Rc*Rc*Rc); B=eis(R2c*R2c*R2c); P=eis(Rc*R2c)
    s3=(1,2)  # sqrt(-3) = 1 + 2w
    qA=divx(A,(81*1,81*2)); qB=divx(B,(81,162)); qP=divx(P,(27,0))
    c2=divx((mul(G0,G0)[0]-P[0], mul(G0,G0)[1]-P[1]),(3,0))
    G3=mul(G0,mul(G0,G0)); PG=mul(P,G0)
    num=(G3[0]-3*PG[0]+A[0]+B[0], G3[1]-3*PG[1]+A[1]+B[1]); c3=divx(num,(27,0))
    print(p,'G0',G0,'vl',vl(G0),'| A/81s3',qA,'N',norm(qA) if qA else None,'| B/81s3',qB,'N',norm(qB) if qB else None,'| P/27',qP,'N',norm(qP) if qP else None,'| c2',c2,'vl',vl(c2) if c2 else None,'| c3',c3,'vl',vl(c3) if c3 else None); sys.stdout.flush()
