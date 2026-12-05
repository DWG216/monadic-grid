"""t355: Kolyvagin derivative class kappa_p via auxiliary primes Q with A[p] rational over F_(l^r), r = order of Q in (O/p)^x (small),
so that the cube symbols of pi, pibar at Q are not forced to be trivial. kappa = w^a lam^b pi^c pibar^d mod cubes."""
import sys, math, random, itertools
random.seed(13)
exec(open('t352_stickelberger_T.py').read().split("def run(p):")[0])   # primK, Fq
def isp(n):
    if n<2: return False
    if n%2==0: return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
def ordQ(A,B,p,wP,wB):
    q1=(A+B*wP)%p; q2=(A+B*wB)%p
    if q1==0 or q2==0: return None
    r=1; x1,x2=q1,q2
    while (x1,x2)!=(1,1):
        x1=x1*q1%p; x2=x2*q2%p; r+=1
        if r>12: return None
    return r
def run(p,nQ=10,rmax=6):
    a,b=primK(p); wP=(-a*pow(b,-1,p))%p; wB=(-1-wP)%p
    def cidx(v,w,mod): return [1,w,w*w%mod].index(pow(v%mod,(mod-1)//3,mod))
    kcl={}
    for x in range(p):
        for y in range(p):
            c1=(x+y*wP)%p; c2=(x+y*wB)%p
            if c1 and c2: kcl[(x,y)]=(cidx(c1,wP,p)+cidx(c2,wB,p))%3
    rows=[]; tried=set()
    for (A,B) in sorted(((A,B) for A in range(-400,401) for B in range(-400,401,3) if A%3==1), key=lambda t:t[0]*t[0]-t[0]*t[1]+t[1]*t[1]):
        l=A*A-A*B+B*B
        if l<=3 or l in tried or not isp(l) or l%3!=1: continue
        tried.add(l)
        r=ordQ(A,B,p,wP,wB)
        if r is None or r>rmax or r==1: continue
        z=(-A*pow(B,-1,l))%l
        # symbols of S-units at Q (in F_l)
        e1=lambda v:[1,z,z*z%l].index(pow(v%l,(l-1)//3,l))
        fS=[e1(z),e1(1-z),e1(a+b*z),e1(a+b*z*z)]
        if fS[2]==0 and fS[3]==0: continue
        F=Fq(l,r); q=l**r
        zF=tuple([z]+[0]*(r-1)); oneF=F.one()
        def add(P1,P2):
            if P1 is None: return P2
            if P2 is None: return P1
            (x1,y1),(x2,y2)=P1,P2
            if x1==x2:
                if F.add(y1,y2)==F.zero(): return None
                lam=F.mul(F.sc(12,F.mul(x1,x1)),F.inv(F.sc(2,y1)))
            else: lam=F.mul(F.sub(y2,y1),F.inv(F.sub(x2,x1)))
            x3=F.sub(F.sub(F.sc(pow(4,-1,l),F.mul(lam,lam)),x1),x2); return (x3,F.sub(F.mul(lam,F.sub(x1,x3)),y1))
        def mul(k,P1):
            R=None
            while k:
                if k&1: R=add(R,P1)
                P1=add(P1,P1); k>>=1
            return R
        # order of A(F_q): Frobenius psi(Q) = +-Q or conj; count over F_l then use recurrence
        sqc=[0]*l
        for yy in range(l): sqc[yy*yy%l]+=1
        cnt=1+sum(sqc[(4*xx*xx*xx-1)%l] for xx in range(l)); at=l+1-cnt
        s0,s1_=2,at
        for _ in range(r-1): s0,s1_=s1_,at*s1_-l*s0
        N=q+1-s1_
        if N%(p*p): continue
        cof=N
        while cof%p==0: cof//=p
        def fsqrt(v):
            if v==F.zero(): return v
            if F.pw(v,(q-1)//2)!=oneF: return None
            Qq=q-1; S=0
            while Qq%2==0: Qq//=2; S+=1
            while True:
                zz=tuple(random.randrange(l) for _ in range(r))
                if zz!=F.zero() and F.pw(zz,(q-1)//2)!=oneF: break
            M=S; c=F.pw(zz,Qq); t=F.pw(v,Qq); R=F.pw(v,(Qq+1)//2)
            while t!=oneF:
                i=0; tt=t
                while tt!=oneF: tt=F.mul(tt,tt); i+=1
                bb=c
                for _ in range(M-i-1): bb=F.mul(bb,bb)
                M=i; c=F.mul(bb,bb); t=F.mul(t,c); R=F.mul(R,bb)
            return R
        found=None
        for zeta in (zF, F.mul(zF,zF)):
            for _ in range(100):
                xx=tuple(random.randrange(l) for _ in range(r)); yy=fsqrt(F.sub(F.sc(4,F.pw(xx,3)),oneF))
                if yy is None: continue
                P1=mul(cof,(xx,yy))
                if P1 is None: continue
                while mul(p,P1) is not None: P1=mul(p,P1)
                W1=(F.mul(zeta,P1[0]),P1[1]); R=None; ok=True
                for _k in range(p):
                    R=add(R,P1)
                    if R==W1: ok=False; break
                if ok: found=(P1,W1); break
            if found: break
        if not found: continue
        P1,W1=found
        e3=(q-1)//3; cub={1:0,z:1,z*z%l:2}
        mP=[None]; mW=[None]; R1=None; R2=None
        for k in range(1,p): R1=add(R1,P1); mP.append(R1); R2=add(R2,W1); mW.append(R2)
        E=0
        for (x,y),k in kcl.items():
            Pt=add(mP[x] if x else None, mW[y] if y else None)
            v=F.pw(F.sub(Pt[0],oneF),e3); E=(E+k*cub[v[0]])%3
        rows.append((l,r,E,fS))
        if len(rows)>=nQ: break
    sols=[v for v in itertools.product(range(3),repeat=4) if all((sum(vi*fi for vi,fi in zip(v,f))-E)%3==0 for _,_,E,f in rows)]
    return rows,sols
if __name__=='__main__':
    cls={}; s1={}
    for l in open('t325_run.log'):
        f=l.split()
        if f and f[0].isdigit(): cls[int(f[0])]=('L0' if f[1]=='1' else ('deep' if f[3]=='9' else 'plain'))
    for l in open('t337_run.log'):
        f=l.split(); s1[int(f[0])]=int(f[3])
    for p in [int(x) for x in sys.argv[1:]]:
        rows,sols=run(p)
        print(p,cls.get(p),'s1',s1.get(p),'aux (l,r,E)',[(r[0],r[1],r[2]) for r in rows],'(a,b,c,d) in',sols,flush=True)
