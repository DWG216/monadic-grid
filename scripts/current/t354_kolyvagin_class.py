"""t354: the Kolyvagin derivative class kappa_p = prod over c of u(c)^k(c), u(c) = x(c R) - 1 on A: y^2 = 4x^3 - 1,
k(c) = cube index of chi(c) = chi_pi(c) chi_pibar(c). Its cube symbols at auxiliary primes Q = 1 mod 3p (where A[p] is rational over F_l)
determine kappa_p in the S-unit cube classes <w, lambda, pi, pibar> (S = {lambda, pi, pibar}): kappa = w^a lambda^b pi^c pibar^d mod cubes."""
import sys, math, random
random.seed(11)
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
def isp(n):
    if n<2: return False
    if n%2==0: return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
def aux_primes(p,count):
    out=[]; M=3*p
    for r in range(1,400):
        for x in range(-r,r+1):
            for y in (-r,r) if abs(x)<r else range(-r,r+1):
                A=1+M*x; B=M*y; l=A*A-A*B+B*B
                if l>3 and isp(l) and l not in [o[0] for o in out]: out.append((l,A,B))
                if len(out)>=count: return out
    return out
def run(p,nQ=8):
    a,b=primK(p); wP=(-a*pow(b,-1,p))%p; wB=(-1-wP)%p
    def cidx(v,w,mod): return [1,w,w*w%mod].index(pow(v%mod,(mod-1)//3,mod))
    kcl={}
    for x in range(p):
        for y in range(p):
            c1=(x+y*wP)%p; c2=(x+y*wB)%p
            if c1 and c2: kcl[(x,y)]=(cidx(c1,wP,p)+cidx(c2,wB,p))%3
    rows=[]
    for (l,A,B) in aux_primes(p,nQ):
        z=(-A*pow(B,-1,l))%l          # w mod Q (Q = A + B w)
        def e(v): return [1,z,z*z%l].index(pow(v%l,(l-1)//3,l))
        # curve y^2 = 4x^3 - 1 over F_l
        def add(P1,P2):
            if P1 is None: return P2
            if P2 is None: return P1
            (x1,y1),(x2,y2)=P1,P2
            if x1==x2:
                if (y1+y2)%l==0: return None
                lam=12*x1*x1*pow(2*y1,-1,l)%l
            else: lam=(y2-y1)*pow(x2-x1,-1,l)%l
            x3=(lam*lam*pow(4,-1,l)-x1-x2)%l; return (x3,(lam*(x1-x3)-y1)%l)
        def mul(k,P1):
            R=None
            while k:
                if k&1: R=add(R,P1)
                P1=add(P1,P1); k>>=1
            return R
        sq={}
        cnt=1
        for xx in range(l):
            v=(4*xx*xx*xx-1)%l
            if v==0: cnt+=1
            elif pow(v,(l-1)//2,l)==1: cnt+=2
        if cnt%(p*p): continue
        cof=cnt
        while cof%p==0: cof//=p
        def sqrtl(v):
            v%=l
            if v==0: return 0
            if pow(v,(l-1)//2,l)!=1: return None
            # Tonelli
            Q=l-1; S=0
            while Q%2==0: Q//=2; S+=1
            zz=2
            while pow(zz,(l-1)//2,l)==1: zz+=1
            M=S; c=pow(zz,Q,l); t=pow(v,Q,l); R=pow(v,(Q+1)//2,l)
            while t!=1:
                i=0; tt=t
                while tt!=1: tt=tt*tt%l; i+=1
                bb=pow(c,1<<(M-i-1),l); M=i; c=bb*bb%l; t=t*c%l; R=R*bb%l
            return R
        found=None
        for zeta in (z, z*z%l):          # orientation of [w]: x -> zeta x
            for _ in range(200):
                xx=random.randrange(l); yy=sqrtl(4*xx**3-1)
                if yy is None: continue
                P1=mul(cof,(xx,yy))
                if P1 is None: continue
                while mul(p,P1) is not None: P1=mul(p,P1)
                W1=((zeta*P1[0])%l,P1[1])
                # generic: W1 not in Z/p * P1
                R=None; ok=True
                for _k in range(p):
                    R=add(R,P1)
                    if R==W1: ok=False; break
                if ok: found=(P1,W1,zeta); break
            if found: break
        if not found: continue
        P1,W1,zeta=found
        mP=[None]; mW=[None]; R1=None; R2=None
        for k in range(1,p): R1=add(R1,P1); mP.append(R1); R2=add(R2,W1); mW.append(R2)
        E=0
        for (x,y),k in kcl.items():
            Pt=add(mP[x] if x else None, mW[y] if y else None)
            E=(E+k*e(Pt[0]-1))%3
        piQ=(a+b*z)%l; pibQ=(a+b*z*z)%l
        rows.append((l,E,[e(z),e(1-z),e(piQ),e(pibQ)]))
    # solve E = a e(w) + b e(lam) + c e(pi) + d e(pibar) mod 3
    import itertools
    sols=[v for v in itertools.product(range(3),repeat=4) if all((sum(vi*fi for vi,fi in zip(v,f))-E)%3==0 for _,E,f in rows)]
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
        print(p,cls.get(p),'s1',s1.get(p),'aux',[(r[0],r[1]) for r in rows],'kappa = w^a lam^b pi^c pibar^d, (a,b,c,d) in',sols,flush=True)
