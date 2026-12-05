"""t343: check of §542. Generators of the six primes of Q(zeta9) above p (LLL), the symbols
A=(Pi1/Pi0), B=(Pi2/Pi0), C_k=(Pi'_k/Pi0), D=C1-C0, (pibar/pi)_3, against Sigma(p).  usage: lo hi"""
import sys, math, cmath
LO,HI=int(sys.argv[1]),int(sys.argv[2])
sys.argv=['x','calib','1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
_s3=open('t315_sol3_check.py').read(); exec(_s3[_s3.index('def v3'):_s3.rindex("if __name__ == '__main__':")])
src=open('t337_f3_fit.py').read(); exec(src[src.index('def feats'):src.index('data=')])
from fractions import Fraction as Fr
def red9(c):
    c=list(c)+[0]*(12-len(c))
    for k in range(11,5,-1):
        a=c[k]
        if a: c[k]=0; c[k-3]-=a; c[k-6]-=a
    return c[:6]
def sig4(y):  # zeta -> zeta^4 (fixes w = zeta^3? zeta^12 = zeta^3 yes)
    c=[0]*40
    for i,a in enumerate(y): c[(4*i)%9]+=a
    return red9(c[:9])
def conj(y):  # zeta -> zeta^-1 = zeta^8
    c=[0]*9
    for i,a in enumerate(y): c[(8*i)%9]+=a
    return red9(c)
def ev(y,x,p): return sum(a*pow(x,i,p) for i,a in enumerate(y))%p
def normC(y):
    n=1
    for k in (1,2,4,5,7,8):
        z=cmath.exp(2j*math.pi*k/9); n*=sum(a*z**i for i,a in enumerate(y))
    return round(n.real)
def lll9(B,delta=Fr(3,4)):
    B=[list(r) for r in B]; n=len(B)
    def dot(u,v): return sum(a*b for a,b in zip(u,v))
    def gs():
        Bs=[];mu=[[Fr(0)]*n for _ in range(n)]
        for i in range(n):
            v=[Fr(x) for x in B[i]]
            for j in range(i):
                mu[i][j]=Fr(dot(B[i],Bs[j]))/dot(Bs[j],Bs[j]); v=[a-mu[i][j]*b for a,b in zip(v,Bs[j])]
            Bs.append(v)
        return Bs,mu
    Bs,mu=gs();k=1
    while k<n:
        for j in range(k-1,-1,-1):
            q=round(mu[k][j])
            if q: B[k]=[a-q*b for a,b in zip(B[k],B[j])]; Bs,mu=gs()
        if dot(Bs[k],Bs[k])>=(delta-mu[k][k-1]**2)*dot(Bs[k-1],Bs[k-1]): k+=1
        else: B[k],B[k-1]=B[k-1],B[k]; Bs,mu=gs(); k=max(k-1,1)
    return B
def prime_gen(p,x):  # generator of the prime zeta -> x mod p
    rows=[[p,0,0,0,0,0]]+[[(-pow(x,i,p))%p if t==0 else (1 if t==i else 0) for t in range(6)] for i in range(1,6)]
    R=lll9(rows)
    for r in R:
        if abs(normC(r))==p and ev(r,x,p)==0: return r
    for a in R:
        for b in R:
            r=[u+v for u,v in zip(a,b)]
            if abs(normC(r))==p and ev(r,x,p)==0: return r
def primK(p):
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
                if a%3==1 and a*a-a*b+b*b==p: return (a,b)
def isprime9(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
for p in [q for q in range(LO,HI) if q%9==1 and isprime9(q)]:
    a,b=primK(p); A_,B_=a,b; w=(-A_*pow(B_,-1,p))%p
    e=lambda v:[1,w,w*w%p].index(pow(v%p,(p-1)//3,p))
    F=feats(p,1-a,-b); Sg=(2*F['al1']+F['al2']+F['p3_0']+2*F['p3_1'])%3
    roots=[r for r in range(p) if (r**3-3*r+1)%p==0]
    pi=find_pi(p); S0=next(S for S in roots if (pi[0]+pi[1]*S+pi[2]*S*S)%p==0)
    zs=[t for t in range(2,p) if pow(t,9,p)==1 and pow(t,3,p)!=1]
    z0=next(t for t in zs if pow(t,3,p)==w and (t+pow(t,-1,p))%p==S0)     # Pi_0: above pi, over P0
    zp=pow(z0,-1,p)                                                        # Pi'_0: above pibar, over P0
    P0=prime_gen(p,z0); Pp0=prime_gen(p,zp)
    Pi=[P0,sig4(P0),sig4(sig4(P0))]; Pp=[Pp0,sig4(Pp0),sig4(sig4(Pp0))]
    sym=lambda y:e(ev(y,z0,p))      # symbol at Pi_0
    A=sym(Pi[1]); Bq=sym(Pi[2]); C=[sym(Pp[k]) if k else None for k in range(3)]
    # C_0 = (Pi'_0/Pi_0): Pi'_0 is a unit at Pi_0
    C[0]=sym(Pp[0])
    D=(C[1]-C[0])%3; pbp=e((a-b) - b*0) if False else None
    pib=(a+b*w*w)%p  # pibar = a + b w^2 evaluated mod Pi_0 (w -> w)
    pb=e(pib)
    print(p,'Sigma',Sg,'A',A,'B',Bq,'A-B',(A-Bq)%3,'C',C,'D',D,'(pibar/pi)',pb,'Sigma-D-pb',(Sg-D-pb)%3,'p%27',p%27,'coset',F['coset'],flush=True)
