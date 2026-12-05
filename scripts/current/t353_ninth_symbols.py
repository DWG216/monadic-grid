"""t352: write-up (a) as a finite-field computation.
At a prime P above pi (w -> wP = -a/b mod p), A: y^2 = 4x^3 - 1 mod p; R0 a point of order p of A~ over F_(p^m) (the image of A[pibar]);
T(p) = sum over c2 = 1..p-1 of k(c2) * e(x([c2]R0) - 1) mod 3, k(c2) the cube index of c2 mod pibar (base wB), e the cube class in F_(p^m) (base wP).
Compared with D, Sigma, Sigma - D, coset from t344_all.log."""
import sys, math, random
random.seed(5)
def primK(p):
    B=int(2*math.sqrt(p/3))+2
    for b in range(-B,B+1):
        if b%3: continue
        D=4*p-3*b*b
        if D<0: continue
        s=math.isqrt(D)
        if s*s!=D: continue
        for a2 in (b+s,b-s):
            if a2%2==0:
                a=a2//2
                if a%3==1 and a*a-a*b+b*b==p: return a,b
class Fq:
    def __init__(s,p,m):
        s.p=p; s.m=m
        while True:
            f=[random.randrange(p) for _ in range(m)]+[1]
            if s._irred(f): s.f=f; break
    def red(s,c):
        p,m,f=s.p,s.m,s.f; c=list(c)
        for k in range(len(c)-1,m-1,-1):
            a=c[k]%p
            if a:
                for i in range(m): c[k-m+i]=(c[k-m+i]-a*f[i])%p
            c[k]=0
        c=[x%p for x in c[:m]]; return tuple(c+[0]*(m-len(c)))
    def mul(s,x,y):
        c=[0]*(2*s.m)
        for i,a in enumerate(x):
            if a:
                for j,b in enumerate(y):
                    if b: c[i+j]+=a*b
        return s.red(c)
    def add(s,x,y): return tuple((a+b)%s.p for a,b in zip(x,y))
    def sub(s,x,y): return tuple((a-b)%s.p for a,b in zip(x,y))
    def sc(s,k,x): return tuple((k*a)%s.p for a in x)
    def one(s): return tuple([1]+[0]*(s.m-1))
    def zero(s): return tuple([0]*s.m)
    def pw(s,x,e):
        r=s.one()
        while e:
            if e&1: r=s.mul(r,x)
            x=s.mul(x,x); e>>=1
        return r
    def inv(s,x): return s.pw(x,s.p**s.m-2)
    def _irred(s,f):
        s.f=f; m=len(f)-1; s.m=m; p=s.p
        # x^(p^m) = x and gcd(x^(p^(m/r)) - x, f) = 1 for prime r | m : use simple check via order of x
        x=tuple([0,1]+[0]*(m-2)) if m>1 else (0,)
        def polygcd(a,b):
            def strip(v):
                v=[t%p for t in v]
                while v and v[-1]==0: v.pop()
                return v
            a=strip(list(a)); b=strip(list(b))
            while b:
                inv=pow(b[-1],-1,p)
                while len(a)>=len(b) and a:
                    c=(a[-1]*inv)%p; sh=len(a)-len(b)
                    for i in range(len(b)): a[sh+i]=(a[sh+i]-c*b[i])%p
                    a=strip(a)
                a,b=b,a
            return a
        if s.pw(x,p**m)!=x: return False
        for r in [q for q in range(2,m+1) if m%q==0 and all(q%d for d in range(2,q))]:
            y=s.pw(x,p**(m//r)); g=polygcd(f,[(y[i]-(1 if i==1 else 0))%p for i in range(m)])
            if len(g)>1: return False
        return True
def run(p):
    a,b=primK(p); wP=(-a*pow(b,-1,p))%p; wB=(-1-wP)%p
    tr=(2*a-b)%p
    m=next(k for k in range(1,p) if pow(tr,k,p)==1)
    # a_p of y^2 = 4x^3 - 1 over F_p by counting
    sq=[0]*p
    for y in range(p): sq[y*y%p]+=1
    cnt=1+sum(sq[(4*x*x*x-1)%p] for x in range(p)); ap=p+1-cnt
    s0,s1_=2,ap
    for _ in range(m-1): s0,s1_=s1_,ap*s1_-p*s0
    N=p**m+1-s1_
    F=Fq(p,m); q=p**m
    def ec_add(P1,P2):
        if P1 is None: return P2
        if P2 is None: return P1
        (x1,y1),(x2,y2)=P1,P2
        if x1==x2:
            if F.add(y1,y2)==F.zero(): return None
            l=F.mul(F.sc(12,F.mul(x1,x1)),F.inv(F.sc(2,y1)))
        else: l=F.mul(F.sub(y2,y1),F.inv(F.sub(x2,x1)))
        # y^2 = 4x^3 - 1 : x3 = l^2/4 - x1 - x2
        i4=pow(4,-1,p)
        x3=F.sub(F.sub(F.sc(i4,F.mul(l,l)),x1),x2); y3=F.sub(F.mul(l,F.sub(x1,x3)),y1); return (x3,y3)
    def ec_mul(k,P1):
        R=None
        while k:
            if k&1: R=ec_add(R,P1)
            P1=ec_add(P1,P1); k>>=1
        return R
    def fsqrt(v):
        if v==F.zero(): return v
        if F.pw(v,(q-1)//2)!=F.one(): return None
        Q=q-1; S=0
        while Q%2==0: Q//=2; S+=1
        while True:
            z=tuple(random.randrange(p) for _ in range(m))
            if z!=F.zero() and F.pw(z,(q-1)//2)!=F.one(): break
        M=S; c=F.pw(z,Q); t=F.pw(v,Q); R=F.pw(v,(Q+1)//2)
        while t!=F.one():
            i=0; tt=t
            while tt!=F.one(): tt=F.mul(tt,tt); i+=1
            bb=c
            for _ in range(M-i-1): bb=F.mul(bb,bb)
            M=i; c=F.mul(bb,bb); t=F.mul(t,c); R=F.mul(R,bb)
        return R
    v=0; NN=N
    while NN%p==0: NN//=p; v+=1
    while True:
        x=tuple(random.randrange(p) for _ in range(m))
        y=fsqrt(F.sub(F.sc(4,F.pw(x,3)),F.one()))
        if y is None: continue
        Pt=ec_mul(NN,(x,y))
        if Pt is None: continue
        while ec_mul(p,Pt) is not None: Pt=ec_mul(p,Pt)
        break
    e3=(q-1)//3; e9=(q-1)//9
    cubesP={1:0,wP:1,wP*wP%p:2}
    zP=next(t for t in range(2,p) if pow(t,3,p)==wP and pow(t,9,p)==1); zB=next(t for t in range(2,p) if pow(t,3,p)==wB and pow(t,9,p)==1)
    ninP={pow(zP,j,p):j for j in range(9)}; ninB={pow(zB,j,p):j for j in range(9)}
    T=0; T9a=0; T9b=0; R=None; ones=0
    for c2 in range(1,p):
        R=ec_add(R,Pt)
        f=F.sub(R[0],F.one())
        val=F.pw(f,e3)
        assert all(t==0 for t in val[1:])
        e=cubesP[val[0]]
        k=[1,wB,wB*wB%p].index(pow(c2,(p-1)//3,p))
        T=(T+k*e)%3
        v9=F.pw(f,e9); E9=ninP[v9[0]]
        k9=ninB[pow(c2,(p-1)//9,p)]
        T9a=(T9a+k*E9)%9; T9b=(T9b+k9*E9)%9
    return dict(m=m,ap=ap,T=T,T9a=T9a,T9b=T9b)
if __name__=='__main__':
    info={}
    for l in open('t344_all.log'):
        f=l.split(); info[int(f[0])]=dict(Sg=int(f[2]),AB=int(f[4]),D=int(f[6]),X=int(f[8]),cos=int(l.split()[-1]))
    for p in [int(x) for x in sys.argv[1:]]:
        r=run(p); i=info.get(p,{})
        print(p,'m',r['m'],'T',r['T'],'T9a',r['T9a'],'T9b',r['T9b'],'D',i.get('D'),'Sigma',i.get('Sg'),'Sigma-D',i.get('X'),'A-B',i.get('AB'),'coset',i.get('cos'),flush=True)
