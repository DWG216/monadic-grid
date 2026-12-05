"""t350: Galois-ring lifts of the p-torsion of Kezuka-Li's model A: Y^2 = X^3 - 4sqrt(-3) X^2 - 16 X - 8 + 8 sqrt(-3)
(good reduction at lambda over K_lambda; reduction Y^2 = X^3 - X + 1), and the class sums of
h(P) = 3 Z^2/16 / (u^6 Z^3/64 - 1), Z = X + 4/sqrt(-3), u^6 = 6 sqrt(-3)/(1 + 3 sqrt(-3))   (so 3 wp^2/(wp^3 - 1) = u^4 h).
Ring: R = (Z[w]/3^K)[t]/(F(t)), F a monic lift of an irreducible of degree n over F3; elements carry lambda-adic exponents."""
import sys, random, math
sys.setrecursionlimit(10000)
exec(open('t349_second_digit.py').read().split("def run(p):")[0])   # GF, primK
K=10; M3=3**K
# ---- Z[w] mod 3^K : pairs (a,b) = a + b w, w^2 = -1 - w
def zm(x,y): a,b=x; c,d=y; return ((a*c-b*d)%M3,(a*d+b*c-b*d)%M3)
def za(x,y): return ((x[0]+y[0])%M3,(x[1]+y[1])%M3)
def zs(x,y): return ((x[0]-y[0])%M3,(x[1]-y[1])%M3)
LAM=(1,M3-1); LAMBAR=(2,1)   # 1 - w ; 1 - w^2 = 2 + w
SQ3=(1,2)                    # sqrt(-3) = 1 + 2w
def zv(x):                   # lambda-valuation of a + b w (mod 3^K, capped)
    a,b=x
    if a%M3==0 and b%M3==0: return 2*K
    n=(a*a-a*b+b*b); k=0
    # valuation via repeated division by lambda
    v=0; y=x
    while v<2*K:
        q=zdiv_lam(y)
        if q is None: return v
        y=q; v+=1
    return v
def zdiv_lam(x):             # x / lambda if integral (exact mod 3^(K-1)), else None
    t=zm(x,LAMBAR)           # x * lambdabar = x lambda lambdabar / lambda = 3 x / lambda
    if t[0]%3 or t[1]%3: return None
    return (t[0]//3,t[1]//3)
# ---- ring elements: list of n pairs
class Ring:
    def __init__(s,F):
        s.F=F; s.n=F.n; s.f=[c%3 for c in F.f]  # monic lift with coefficients 0,1,2
    def zero(s): return [(0,0)]*s.n
    def one(s): return [(1,0)]+[(0,0)]*(s.n-1)
    def const(s,z): return [z]+[(0,0)]*(s.n-1)
    def add(s,x,y): return [za(a,b) for a,b in zip(x,y)]
    def sub(s,x,y): return [zs(a,b) for a,b in zip(x,y)]
    def smul(s,z,x): return [zm(z,a) for a in x]
    def mul(s,x,y):
        n=s.n; c=[(0,0)]*(2*n)
        for i,a in enumerate(x):
            if a==(0,0): continue
            for j,b in enumerate(y):
                if b!=(0,0): c[i+j]=za(c[i+j],zm(a,b))
        for k in range(2*n-1,n-1,-1):
            a=c[k]
            if a!=(0,0):
                for i in range(n): 
                    if s.f[i]: c[k-n+i]=zs(c[k-n+i],zm(a,(s.f[i],0)))
                c[k]=(0,0)
        return c[:n]
    def val(s,x): return min(zv(a) for a in x)
    def divlam(s,x,k=1):
        for _ in range(k):
            x=[zdiv_lam(a) for a in x]
            assert all(v is not None for v in x)
        return x
    def residue(s,x):  # to F_(3^n): a + b w mod lambda = a + b
        return tuple(((a+b)%3) for a,b in x)
    def inv_unit(s,x):
        r=s.F.inv(s.residue(x)); y=[(c,0) for c in r]
        two=s.const((2,0))
        for _ in range(2*K+2): y=s.mul(y,s.sub(two,s.mul(x,y)))
        return y
CA2=zm((M3-4,0),SQ3); CA4=(M3-16,0); CA6=za((M3-8,0),zm((8,0),SQ3))
def run(p):
    a,b=primK(p); wP=(-a*pow(b,-1,p))%p; wB=(-1-wP)%p
    m=next(k for k in range(1,4*p) if pow(-3,k,p)==1); n=2*m
    F=GF(n); R=Ring(F); q=3**n; N=q+1-2*(-3)**m
    # reduced curve arithmetic (from t349) to get a generic p-torsion point
    src=open('t349_second_digit.py').read()
    # quick reuse: build reduced point via t349's run internals is heavy; reimplement small
    def eadd(P,Q):
        if P is None: return Q
        if Q is None: return P
        x1,y1=P; x2,y2=Q
        if x1==x2:
            if F.add(y1,y2)==F.zero(): return None
            l=F.mul(F.sub(F.zero(),F.one()),F.inv(F.add(y1,y1)))
        else: l=F.mul(F.sub(y2,y1),F.inv(F.sub(x2,x1)))
        x3=F.sub(F.sub(F.mul(l,l),x1),x2); y3=F.sub(F.mul(l,F.sub(x1,x3)),y1); return (x3,y3)
    def emul(k,P):
        Rr=None
        while k:
            if k&1: Rr=eadd(Rr,P)
            P=eadd(P,P); k>>=1
        return Rr
    def rhs(x): return F.add(F.sub(F.mul(F.mul(x,x),x),x),F.one())
    def fsqrt(v):
        if F.pw(v,(q-1)//2)!=F.one(): return None
        Q=q-1; S=0
        while Q%2==0: Q//=2; S+=1
        while True:
            z=tuple(random.randrange(3) for _ in range(F.n))
            if z!=F.zero() and F.pw(z,(q-1)//2)!=F.one(): break
        Mm=S; c=F.pw(z,Q); t=F.pw(v,Q); Rr=F.pw(v,(Q+1)//2)
        while t!=F.one():
            i=0; tt=t
            while tt!=F.one(): tt=F.mul(tt,tt); i+=1
            bb=c
            for _ in range(Mm-i-1): bb=F.mul(bb,bb)
            Mm=i; c=F.mul(bb,bb); t=F.mul(t,c); Rr=F.mul(Rr,bb)
        return Rr
    cof=N//(p*p)
    while True:
        x=tuple(random.randrange(3) for _ in range(F.n)); y=fsqrt(rhs(x))
        if y is None: continue
        P=emul(cof,(x,y))
        if P is None or emul(p,P) is not None: continue
        Wp=(F.add(P[0],F.one()),P[1]); Rr=None; ok=True
        for k in range(p):
            if Rr==Wp: ok=False; break
            Rr=eadd(Rr,P)
        if ok: break
    # ---- lift: X0 = residue lift, Y by Newton; then torsion lift by fixed-point iteration P <- [1 + N]... use P_t = [N2]^j limit:
    def rhsR(X): 
        X2=R.mul(X,X); return R.add(R.add(R.add(R.mul(X2,X),R.smul(CA2,X2)),R.smul(CA4,X)),R.const(CA6))
    X0=[(c,0) for c in P[0]]; Y0=[(c,0) for c in P[1]]
    half=(pow(2,-1,M3),0)
    for _ in range(2*K+2): Y0=R.smul(half,R.add(Y0,R.mul(rhsR(X0),R.inv_unit(Y0))))
    def add_R(P1,P2):
        x1,y1=P1; x2,y2=P2
        if R.residue(x1)==R.residue(x2):
            l=R.mul(R.add(R.add(R.smul((3,0),R.mul(x1,x1)),R.smul(zm((2,0),CA2),x1)),R.const(CA4)),R.inv_unit(R.smul((2,0),y1)))
        else:
            l=R.mul(R.sub(y2,y1),R.inv_unit(R.sub(x2,x1)))
        x3=R.sub(R.sub(R.sub(R.mul(l,l),R.const(CA2)),x1),x2); y3=R.sub(R.mul(l,R.sub(x1,x3)),y1); return (x3,y3)
    def dbl(P1): return add_R(P1,P1)
    def triple(P1): return add_R(P1,dbl(P1))
    s3=next(k for k in range(1,p) if pow(3,k,p)==1)
    Q=(X0,Y0)
    for it in range(6):
        Qn=Q
        for _ in range(s3): Qn=triple(Qn)
        d=R.val(R.sub(Qn[0],Q[0])); Q=Qn
        if d>=2*K-2: break
    P0=Q
    CW=(4,4)   # X -> w X + 4 + 4w, Y -> Y : the CM automorphism of A
    def wact(P1): return (R.add(R.smul((0,1),P1[0]),R.const(CW)),P1[1])
    chk=R.val(R.sub(R.mul(wact(P0)[1],wact(P0)[1]),rhsR(wact(P0)[0])))
    mult=[None,P0]
    for k in range(2,p): mult.append(add_R(mult[-1],P0))
    # orbit representatives mod mu6: c = x + y w ; units mu6 = +-1, +-w, +-w^2 act on (x,y)
    def mulw(c): x,y=c; return ((-y)%p,(x-y)%p)          # (x + y w) w = -y + (x - y) w
    seen=set(); reps=[]
    for x in range(p):
        for y in range(p):
            c=(x,y)
            if (x+y*wP)%p==0 or (x+y*wB)%p==0 or c in seen: continue
            orb=[c]
            for _ in range(2): orb.append(mulw(orb[-1]))
            orb+= [((-u)%p,(-v)%p) for u,v in orb]
            for o in orb: seen.add(o)
            reps.append(c)
    E_terms=[[[] for _ in range(3)] for _ in range(3)]
    ONE32=za((32,0),zm((96,0),SQ3))
    for (x,y) in reps:
        if x==0: Pc=wact(mult[y])
        elif y==0: Pc=mult[x]
        else: Pc=add_R(mult[x],wact(mult[y]))
        Xc=Pc[0]
        Zp=R.add(R.smul(SQ3,Xc),R.const((4,0)))
        E=R.add(R.mul(R.mul(Zp,Zp),Zp),R.const(ONE32))
        v=R.val(E); u=R.inv_unit(R.divlam(E,v))
        c1=(x+y*wP)%p; c2=(x+y*wB)%p
        i=[1,wP,wP*wP%p].index(pow(c1,(p-1)//3,p)); j=[1,wB,wB*wB%p].index(pow(c2,(p-1)//3,p))
        E_terms[i][j].append((v,u))
    V=max(v for row in E_terms for cell in row for v,_ in cell)
    def lampow(x,k):
        for _ in range(k): x=R.smul(LAM,x)
        return x
    Mij=[[R.zero() for _ in range(3)] for _ in range(3)]   # Mij = lambda^(-V) * value ; true class sum = -192(1+3sqrt-3) * that
    for i in range(3):
        for j in range(3):
            acc=R.zero()
            for v,u in E_terms[i][j]: acc=R.add(acc,lampow(u,V-v))
            Mij[i][j]=acc
    W1=(0,1); W2=(M3-1,M3-1)
    def wpow(e): return [(1,0),W1,W2][e%3]
    A=[[None]*3 for _ in range(3)]
    for aa in range(3):
        for bb in range(3):
            acc=R.zero()
            for i in range(3):
                for j in range(3): acc=R.add(acc,R.smul(wpow(aa*i+bb*j),Mij[i][j]))
            A[aa][bb]=acc
    return dict(p=p,n=n,V=V,chk=chk,cls=[[len(E_terms[i][j]) for j in range(3)] for i in range(3)],
                vM=[[R.val(Mij[i][j]) for j in range(3)] for i in range(3)],
                vA=[[R.val(A[a_][b_]) for b_ in range(3)] for a_ in range(3)],
                Aconst=[[all(c==(0,0) for c in A[a_][b_][1:]) for b_ in range(3)] for a_ in range(3)],
                A=A,M=Mij,R=R)
if __name__=='__main__':
    random.seed(7)
    for pp in [int(x) for x in sys.argv[1:]]:
        out=run(pp)
        print(pp,'n',out['n'],'w-act check',out['chk'],'orbit reps per class',out['cls'],'V',out['V'],flush=True)
        print('  v(M_ij) - offsets:',out['vM'],flush=True)
        print('  v(A_ab):',out['vA'],' A_ab in K_lambda (t-free):',out['Aconst'],flush=True)
        print('  A11 const coeff:',out['A'][1][1][0],' A22:',out['A'][2][2][0],' A12:',out['A'][1][2][0],flush=True)
