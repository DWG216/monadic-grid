"""t357: SECOND-ORDER (ninth-power) Kolyvagin class. Weights = ninth-power index of the joint character psi9 (psi9^3 = chi); symbols e9 at Q with l = 1 mod 9.
(based on t356) read kappa_p = w^a lam^b pi^c pibar^d (mod cubes) from auxiliary primes Q built by CRT to be primitive ninth roots of unity
mod pi and mod pibar (so Q is not a cube mod pi or pibar), with A[p] over F_(l^r), r = 18 (covers the order of psi(Q) mod p)."""
import sys, math, random, itertools
random.seed(17)
exec(open('t352_stickelberger_T.py').read().split("def run(p):")[0])   # primK, Fq
def isp(n):
    if n<2: return False
    for d in (2,3,5,7,11,13):
        if n%d==0: return n==d
    d=17
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
def aux_candidates(p,wP,wB,want):
    z9=[t for t in range(2,p) if pow(t,9,p)==1 and pow(t,3,p)!=1]
    out=[]
    for u1 in z9:
        for u2 in z9:
            # x + y wP = u1, x + y wB = u2 mod p
            y=(u1-u2)*pow((wP-wB)%p,-1,p)%p; x=(u1-y*wP)%p
            for s in range(-6,7):
                for t in range(-6,7):
                    A=x+p*s; B=y+p*t; l=A*A-A*B+B*B
                    if l>3 and l%3==1 and l<3*10**6 and isp(l): out.append((l,A,B))
    random.shuffle(out)
    # one candidate per (u1,u2) pattern first
    return out[:want]
def run(p,nQ=6,r=18):
    a,b=primK(p); wP=(-a*pow(b,-1,p))%p; wB=(-1-wP)%p
    zP=next(t for t in range(2,p) if pow(t,3,p)==wP and pow(t,9,p)==1); zB=next(t for t in range(2,p) if pow(t,3,p)==wB and pow(t,9,p)==1)
    nP={pow(zP,j,p):j for j in range(9)}; nB={pow(zB,j,p):j for j in range(9)}
    kcl={}
    for x in range(p):
        for y in range(p):
            c1=(x+y*wP)%p; c2=(x+y*wB)%p
            if c1 and c2: kcl[(x,y)]=(nP[pow(c1,(p-1)//9,p)]+nB[pow(c2,(p-1)//9,p)])%9
    rows=[]; used=set()
    for (l,A,B) in aux_candidates(p,wP,wB,400):
        if l in used or l%9!=1: continue
        used.add(l)
        z=(-A*pow(B,-1,l))%l
        Z9=next(t for t in range(2,l) if pow(t,3,l)==z and pow(t,9,l)==1); n9={pow(Z9,j,l):j for j in range(9)}
        e1=lambda v:n9[pow(v%l,(l-1)//9,l)]
        fS=[e1(z),e1(1-z),e1(a+b*z),e1(a+b*z*z)]
        if any(r_[2][2:]==fS[2:] for r_ in rows) and len(rows)<4: continue
        F=Fq(l,r); q=l**r; oneF=F.one(); zF=tuple([z]+[0]*(r-1))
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
        def rand_pt():
            while True:
                xx=tuple(random.randrange(l) for _ in range(r)); yy=fsqrt(F.sub(F.sc(4,F.pw(xx,3)),oneF))
                if yy is not None: return (xx,yy)
        # trace of Frobenius over F_l: one of tr(eps Q), eps in mu6
        cands=[]
        for (ea,eb) in [(1,0),(0,1),(-1,-1),(-1,0),(0,-1),(1,1)]:
            ga=ea*A-eb*B; gb=ea*B+eb*A-eb*B   # eps*Q in a + b w
            at=2*ga-gb; s0,s1_=2,at
            for _ in range(r-1): s0,s1_=s1_,at*s1_-l*s0
            cands.append(q+1-s1_)
        Pr=rand_pt(); N=next((n for n in cands if mul(n,Pr) is None),None)
        if N is None or N%(p*p): continue
        cof=N
        while cof%p==0: cof//=p
        found=None
        for zeta in (zF, F.mul(zF,zF)):
            for _ in range(60):
                P1=mul(cof,rand_pt())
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
        e3=(q-1)//9; cub=n9
        mP=[None]; mW=[None]; R1=None; R2=None
        for k in range(1,p): R1=add(R1,P1); mP.append(R1); R2=add(R2,W1); mW.append(R2)
        E=0
        for (x,y),k in kcl.items():
            Pt=add(mP[x] if x else None, mW[y] if y else None)
            v=F.pw(F.sub(Pt[0],oneF),e3); E=(E+k*cub[v[0]])%9
        rows.append((l,E,fS)); print('   Q',l,'E',E,'S-unit symbols',fS,flush=True)
        if len(rows)>=nQ: break
    sols=[v for v in itertools.product(range(9),repeat=4) if all((sum(vi*fi for vi,fi in zip(v,f))-E)%9==0 for _,E,f in rows)]
    return rows,sols
if __name__=='__main__':
    for p in [int(x) for x in sys.argv[1:]]:
        rows,sols=run(p)
        print(p,'(a,b,c,d) in',sols,flush=True)
