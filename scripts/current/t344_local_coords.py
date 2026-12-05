"""t344: finish the check of §542. Local cube-class coordinates in Q3(zeta9) (units mod lambda^10, F3^7),
Pi0 normalized by global units, Pi'_k = conj(sigma^k Pi0); test whether Sigma - D and A - B are F3-affine in Pi0's local coordinates."""
import sys, itertools, math, cmath, collections
LO,HI=int(sys.argv[1]),int(sys.argv[2])
src=open('t343_redei_check.py').read()
head=src.split("for p in [q for q in range(LO,HI)")[0]
sys.argv=['t343',str(LO),str(HI)]
exec(head)
# arithmetic mod lambda^10 via mu = 1 - zeta: represent x in Z[zeta]/(Phi9) as 6 ints; map to mu-poly mod P(mu); key mod (9,9,9,9,3,3)
from math import comb
P=[0]*7
for k in (6,3,0):
    for i in range(k+1): P[i]+=comb(k,i)*(-1)**i
def to_mu(a):
    A=[0]*12
    for k,ak in enumerate(a):
        for i in range(k+1): A[i]+=ak*comb(k,i)*(-1)**i
    for k in range(11,5,-1):
        q=A[k]
        if q:
            for i in range(7): A[k-6+i]-=q*P[i]
    return A[:6]
MODS=(9,9,9,9,3,3)
def keymu(m): return tuple(x%M for x,M in zip(m,MODS))
def mu_mul(x,y):
    c=[0]*12
    for i,a in enumerate(x):
        for j,b in enumerate(y): c[i+j]+=a*b
    for k in range(11,5,-1):
        q=c[k]
        if q:
            for i in range(7): c[k-6+i]-=q*P[i]
    return keymu(c[:6])
units=[k for k in itertools.product(*[range(M) for M in MODS]) if k[0]%3]
cubes={mu_mul(mu_mul(u,u),u) for u in units}
print('#units mod lambda^10',len(units),'#cubes',len(cubes),'classes',len(units)//len(cubes),flush=True)
def ckey(m):
    m=keymu(m); return min(mu_mul(m,c) for c in cubes)
# basis of the class group: greedy
classes={}
gens=[]; table={ckey((1,0,0,0,0,0)):(0,)*0}
cur={ckey((1,0,0,0,0,0)):()}
cands=[to_mu(red9([1 if i==0 else 0 for i in range(6)])) ]
MU=(0,1,0,0,0,0); pool=[]; m=(1,0,0,0,0,0)
for k in range(1,10):
    m=mu_mul(m,MU); pool.append(keymu(tuple(a+(1 if i==0 else 0) for i,a in enumerate(m))))
for k in range(1,10):
    for c in (2,):
        pass
pool=[g for g in pool if g[0]%3]
for g in pool:
    gk=ckey(g)
    if gk in cur: continue
    new={}
    for k,v in cur.items():
        x=k
        for e in range(3):
            new[x]=v+(e,)
            x=ckey(mu_mul(x,g))
    # pad old vectors
    cur=new; gens.append(g)
    if len(cur)==len(units)//len(cubes): break
dim=len(gens); coords={k:tuple(list(v)+[0]*(dim-len(v))) for k,v in cur.items()}
print('local class group dim',dim,'covered',len(coords),flush=True)
def lcoord(x): return coords[ckey(to_mu(x))]
def zmul(a,b):
    c=[0]*12
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return red9(c)
ZETA=[0,1,0,0,0,0]; S_=[0,1,0,0,0,0]; S_=red9([0,1,0,0,0,0,0,0,1])  # s = zeta + zeta^8
SM1=[S_[0]-1]+S_[1:]
UG=[]
for a,b,c in itertools.product(range(3),repeat=3):
    u=[1,0,0,0,0,0]
    for _ in range(a): u=zmul(u,ZETA)
    for _ in range(b): u=zmul(u,S_)
    for _ in range(c): u=zmul(u,SM1)
    UG.append(u)
rows=[]
for p in [q for q in range(LO,HI) if q%9==1 and isprime9(q)]:
    a,b=primK(p); w=(-a*pow(b,-1,p))%p
    e=lambda v:[1,w,w*w%p].index(pow(v%p,(p-1)//3,p))
    F=feats(p,1-a,-b); Sg=(2*F['al1']+F['al2']+F['p3_0']+2*F['p3_1'])%3
    roots=[r for r in range(p) if (r**3-3*r+1)%p==0]
    pi=find_pi(p); S0=next(S for S in roots if (pi[0]+pi[1]*S+pi[2]*S*S)%p==0)
    zs=[t for t in range(2,p) if pow(t,9,p)==1 and pow(t,3,p)!=1]
    z0=next(t for t in zs if pow(t,3,p)==w and (t+pow(t,-1,p))%p==S0)
    P0=prime_gen(p,z0)
    P0=min((zmul(u,P0) for u in UG), key=lambda x: ckey(to_mu(x)))
    piL9=red9([0]*9)
    sv=red9([0,1,0,0,0,0,0,0,1])
    acc=[pi[0],0,0,0,0,0]; acc=[acc[i]+pi[1]*sv[i] for i in range(6)]; s2=zmul(sv,sv); acc=[acc[i]+pi[2]*s2[i] for i in range(6)]
    piL9=acc
    def gal(y,j):
        c=[0]*9
        for i,a in enumerate(y): c[(j*i)%9]+=a
        return red9(c)
    def zdiv(x,y):
        num=x; 
        for j in (2,4,5,7,8): num=zmul(num,gal(y,j))
        N=normC(y)
        assert all(v%N==0 for v in num), 'not divisible'
        return [v//N for v in num]
    Pp0=zdiv(piL9,P0)
    Pi=[P0,sig4(sig4(P0)),sig4(P0)]; Pp=[Pp0,sig4(sig4(Pp0)),sig4(Pp0)]  # sigma = (zeta -> zeta^7) restricts to s -> s^2-2
    sym=lambda y:e(ev(y,z0,p))
    A=sym(Pi[1]); Bq=sym(Pi[2]); C=[sym(x) for x in Pp]; D=(C[1]-C[0])%3
    rows.append((p,Sg,(A-Bq)%3,D,(Sg-D)%3,lcoord(P0),F['coset'])); assert (C[0]+C[1]+C[2])%3==0, ('Csum',C)
    print(p,'Sigma',Sg,'A-B',(A-Bq)%3,'D',D,'Sigma-D',(Sg-D)%3,'loc',lcoord(P0),'coset',F['coset'],flush=True)
def affine_fit(target_idx,extra=False):
    M=[[1]+list(r[5])+([r[6]] if extra else [])+[r[target_idx]] for r in rows]
    n=len(M[0])-1; rk=0
    for c in range(n):
        pr=next((i for i in range(rk,len(M)) if M[i][c]%3),None)
        if pr is None: continue
        M[rk],M[pr]=M[pr],M[rk]; inv=M[rk][c]%3; M[rk]=[(x*inv)%3 for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]%3: M[i]=[(x-M[i][c]*y)%3 for x,y in zip(M[i],M[rk])]
        rk+=1
    return not any(all(x==0 for x in r[:-1]) and r[-1] for r in M), rk
print('A-B affine in local coords:',affine_fit(2))
print('Sigma-D affine in local coords:',affine_fit(4),' with coset:',affine_fit(4,True))
print('Sigma affine in local coords (control):',affine_fit(1),' with coset:',affine_fit(1,True))
print('D affine in local coords (control):',affine_fit(3))
