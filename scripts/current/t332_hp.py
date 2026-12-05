from decimal import Decimal as D, getcontext
from fractions import Fraction as F
getcontext().prec=110
def pi_():
    getcontext().prec+=10
    # Machin
    def arctan_inv(x):
        x=D(x); s=D(0); t=1/x; n=1; x2=x*x; sign=1
        while True:
            term=t/n
            if term < D(10)**(-getcontext().prec): break
            s+=sign*term; t/=x2; n+=2; sign=-sign
        return s
    r=4*(4*arctan_inv(5)-arctan_inv(239)); getcontext().prec-=10; return +r
PI=pi_(); S3=D(3).sqrt()
def cossin(frac):  # angle = 2*pi*frac, frac a Fraction
    frac=frac-(frac.numerator//frac.denominator)
    x=2*PI*D(frac.numerator)/D(frac.denominator)
    if x>PI: x-=2*PI
    c=D(1); s=D(0); t=D(1); n=0
    # taylor
    term=D(1); c=D(0); s=D(0); k=0
    while True:
        if k%4==0: c+=term
        elif k%4==1: s+=term
        elif k%4==2: c-=term
        else: s-=term
        k+=1; term=term*x/k
        if abs(term)<D(10)**(-getcontext().prec+2) and k>5: break
    return c,s
class C:
    __slots__=('re','im')
    def __init__(s,re,im=D(0)): s.re=re; s.im=im
    def __add__(a,b): return C(a.re+b.re,a.im+b.im)
    def __sub__(a,b): return C(a.re-b.re,a.im-b.im)
    def __mul__(a,b):
        if not isinstance(b,C): b=C(D(b))
        return C(a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re)
    def __truediv__(a,b):
        n=b.re*b.re+b.im*b.im; return C((a.re*b.re+a.im*b.im)/n,(a.im*b.re-a.re*b.im)/n)
    def __repr__(s): return '(%s %+s i)'%(format(float(s.re),'.6g'),format(float(s.im),'.6g'))
    def abs(s): return (s.re*s.re+s.im*s.im).sqrt()
def expterm(qexp, phase):  # e^{-pi sqrt3 qexp} * e^{2 pi i phase}, qexp Fraction
    mag=(-PI*S3*D(qexp.numerator)/D(qexp.denominator)).exp()
    c,s=cossin(phase); return C(mag*c,mag*s)
W=C(D(-1)/2, S3/2)
def lll(B, delta=F(3,4)):
    import copy
    B=[list(map(int,r)) for r in B]; n=len(B)
    def dot(u,v): return sum(a*b for a,b in zip(u,v))
    def gs(B):
        Bs=[]; mu=[[F(0)]*n for _ in range(n)]
        for i in range(n):
            v=[F(x) for x in B[i]]
            for j in range(i):
                mu[i][j]=F(dot(B[i],Bs[j]))/dot(Bs[j],Bs[j]) if any(Bs[j]) else F(0)
                v=[a-mu[i][j]*b for a,b in zip(v,Bs[j])]
            Bs.append(v)
        return Bs,mu
    Bs,mu=gs(B); k=1
    while k<n:
        for j in range(k-1,-1,-1):
            q=round(mu[k][j])
            if q:
                B[k]=[a-q*b for a,b in zip(B[k],B[j])]; Bs,mu=gs(B)
        if dot(Bs[k],Bs[k]) >= (delta-mu[k][k-1]**2)*dot(Bs[k-1],Bs[k-1]): k+=1
        else:
            B[k],B[k-1]=B[k-1],B[k]; Bs,mu=gs(B); k=max(k-1,1)
    return B
def algdep(z, deg, digits=80):
    Sc=D(10)**digits; pw=[C(D(1))]
    for i in range(deg): pw.append(pw[-1]*z)
    rows=[]
    for i in range(deg+1):
        r=[0]*(deg+1); r[i]=1
        r+= [int((pw[i].re*Sc).to_integral_value()), int((pw[i].im*Sc).to_integral_value())]
        rows.append(r)
    R=lll(rows); return R[0][:deg+1]
