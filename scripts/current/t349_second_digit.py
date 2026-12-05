"""t349: second-digit class sums on the reduction Y^2 = X^3 - X + 1 over F_(3^n).
S2_ij = sum over c in the joint cube class (i,j) of Y([c]P)^2, P a generator of A~[p] as O/p-module, [w](X,Y) = (X+1,Y)."""
import sys, random, math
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
class GF:
    def __init__(s,n):
        s.n=n
        while True:
            f=[random.randrange(3) for _ in range(n)]+[1]
            if s.irreducible(f): s.f=f; break
    def red(s,a):
        a=list(a); n=s.n
        for k in range(len(a)-1,n-1,-1):
            c=a[k]%3
            if c:
                for i in range(n+1): a[k-n+i]=(a[k-n+i]-c*s.f[i])%3
        a=[x%3 for x in a[:n]]; a+= [0]*(n-len(a)); return tuple(a)
    def mul(s,a,b):
        c=[0]*(2*s.n)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y: c[i+j]+=x*y
        return s.red(c)
    def add(s,a,b): return tuple((x+y)%3 for x,y in zip(a,b))
    def sub(s,a,b): return tuple((x-y)%3 for x,y in zip(a,b))
    def pw(s,a,e):
        r=s.one(); 
        while e:
            if e&1: r=s.mul(r,a)
            a=s.mul(a,a); e>>=1
        return r
    def one(s): return tuple([1]+[0]*(s.n-1))
    def zero(s): return tuple([0]*s.n)
    def inv(s,a):
        # extended Euclid in F3[x]
        def strip(v):
            v=[x%3 for x in v]
            while v and v[-1]==0: v.pop()
            return v
        r0=strip(list(s.f)); r1=strip(list(a)); t0=[]; t1=[1]
        while r1:
            q=[0]*(max(len(r0)-len(r1)+1,1)); r=r0[:]
            inv_lead=1 if r1[-1]==1 else 2
            while len(r)>=len(r1) and r:
                c=(r[-1]*inv_lead)%3; sh=len(r)-len(r1); q[sh]=c
                for i in range(len(r1)): r[sh+i]=(r[sh+i]-c*r1[i])%3
                r=strip(r)
            # t2 = t0 - q t1
            prod=[0]*(len(q)+len(t1))
            for i,x in enumerate(q):
                for j,y in enumerate(t1): prod[i+j]+=x*y
            t2=[(x-y)%3 for x,y in zip(t0+[0]*len(prod),prod+[0]*len(t0))]
            r0,r1,t0,t1=r1,r,t1,strip(t2)
        c=1 if r0[0]==1 else 2   # r0 is a nonzero constant
        return s.red([(x*c)%3 for x in t0])
    def irreducible(s,f):
        # Ben-Or style: f irreducible iff gcd(x^(3^i)-x, f)=1 for i<=n/2 ; quick check via rabin
        n=len(f)-1; s.n=n; s.f=f
        x=tuple([0,1]+[0]*(n-2)) if n>1 else (0,)
        def polygcd(a,b):
            a=[v%3 for v in a]; b=[v%3 for v in b]
            def strip(v):
                while v and v[-1]==0: v.pop()
                return v
            a=strip(a); b=strip(b)
            while b:
                while len(a)>=len(b) and a:
                    c=(a[-1]*(1 if b[-1]==1 else 2))%3
                    sh=len(a)-len(b)
                    for i in range(len(b)): a[sh+i]=(a[sh+i]-c*b[i])%3
                    a=strip(a)
                a,b=b,a
            return a
        xp=x
        for i in range(1,n//2+1):
            xp=s.pw(xp,3)
            g=polygcd(list(f),[ (xp[k]-(1 if k==1 else 0))%3 for k in range(n)])
            if len(g)>1: return False
        return True
def run(p):
    a,b=primK(p); wP=(-a*pow(b,-1,p))%p; wB=(-1-wP)%p
    m=next(k for k in range(1,4*p) if pow(-3,k,p)==1); n=2*m
    F=GF(n); q=3**n; N=q+1-2*(-3)**m
    O=None
    def eadd(P,Q):
        if P is None: return Q
        if Q is None: return P
        x1,y1=P; x2,y2=Q
        if x1==x2:
            if F.add(y1,y2)==F.zero(): return None
            l=F.mul(F.sub(F.mul((0,)*0 or F.mul(x1,x1),(0,)*0 or tuple([0]*F.n)) if False else F.sub(F.mul(F.mul(x1,x1),tuple([0]*F.n)),F.one()),F.one()),F.inv(F.add(y1,y1))) if False else F.mul(F.sub(tuple([0]*F.n),F.one()),F.inv(F.add(y1,y1)))  # dy/dx = (3x^2-1)/(2y) = -1/(2y) in char 3
        else:
            l=F.mul(F.sub(y2,y1),F.inv(F.sub(x2,x1)))
        x3=F.sub(F.sub(F.mul(l,l),x1),x2); y3=F.sub(F.mul(l,F.sub(x1,x3)),y1); return (x3,y3)
    def emul(k,P):
        R=None
        while k:
            if k&1: R=eadd(R,P)
            P=eadd(P,P); k>>=1
        return R
    def rhs(x): return F.add(F.sub(F.mul(F.mul(x,x),x),x),F.one())
    def sqrt(v):
        if v==F.zero(): return v
        if F.pw(v,(q-1)//2)!=F.one(): return None
        # q = 3^n with n even: q = 1 mod 4 ; use Cipolla-like via random: Tonelli-Shanks
        Q=q-1; S=0
        while Q%2==0: Q//=2; S+=1
        while True:
            z=tuple(random.randrange(3) for _ in range(F.n))
            if z!=F.zero() and F.pw(z,(q-1)//2)!=F.one(): break
        M=S; c=F.pw(z,Q); t=F.pw(v,Q); R=F.pw(v,(Q+1)//2)
        while t!=F.one():
            i=0; tt=t
            while tt!=F.one(): tt=F.mul(tt,tt); i+=1
            bb=c
            for _ in range(M-i-1): bb=F.mul(bb,bb)
            M=i; c=F.mul(bb,bb); t=F.mul(t,c); R=F.mul(R,bb)
        return R
    def wact(P): return None if P is None else (F.add(P[0],F.one()),P[1])
    cof=N//(p*p)
    while True:
        x=tuple(random.randrange(3) for _ in range(F.n)); y=sqrt(rhs(x))
        if y is None: continue
        P=emul(cof,(x,y))
        if P is None or emul(p,P) is not None: continue
        # generic: P not in a pi- or pibar-eigenline: check wP not a scalar multiple of P
        Wp=wact(P); mults={}
        R=None
        ok=True
        for k in range(p):
            if R==Wp: ok=False; break
            R=eadd(R,P)
        if ok: break
    XP=[None]; R=None
    multP=[None]; multW=[None]; R1=None; R2=None
    for k in range(1,p): R1=eadd(R1,P); multP.append(R1); R2=eadd(R2,Wp); multW.append(R2)
    S=[[F.zero()]*3 for _ in range(3)]; cnt=[[0]*3 for _ in range(3)]
    for xx in range(p):
        for yy in range(p):
            c1=(xx+yy*wP)%p; c2=(xx+yy*wB)%p
            if c1==0 or c2==0: continue
            i=[1,wP,wP*wP%p].index(pow(c1,(p-1)//3,p)); j=[1,wB,wB*wB%p].index(pow(c2,(p-1)//3,p))
            Q=eadd(multP[xx] if xx else None, multW[yy] if yy else None)
            S[i][j]=F.add(S[i][j],F.mul(Q[1],Q[1])); cnt[i][j]+=1
    return n,S,cnt,F
if __name__=='__main__':
    random.seed(7)
    for p in [int(x) for x in sys.argv[1:]]:
        n,S,cnt,F=run(p)
        Z=F.zero()
        print(p,'n',n,'class sizes',cnt[0][0],'zero pattern',[[int(S[i][j]!=Z) for j in range(3)] for i in range(3)],flush=True)
        base=S[0][0]
        print('  differences from S00 zero?',[[S[i][j]==base for j in range(3)] for i in range(3)],flush=True)
