import numpy as np, re, sys
from collections import defaultdict
# Z[w] elements (x,y) = x + y w, w^2 = -1 - w
def mul(a,b):
    x1,y1=a; x2,y2=b
    return (x1*x2 - y1*y2, x1*y2 + y1*x2 - y1*y2)
def conj(a): x,y=a; return (x-y,-y)
def norm(a): x,y=a; return x*x-x*y+y*y
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def qmul(A,B):
    a,b=A; c,d=B
    return (sub(mul(a,c),mul(b,conj(d))), (lambda u,v:(u[0]+v[0],u[1]+v[1]))(mul(a,d),mul(b,conj(c))))
U6=[(1,0),(0,1),(-1,-1),(-1,0),(0,-1),(1,1)]
UNITS=[((u),(0,0)) for u in U6]+[((0,0),u) for u in U6]
def red3(A): return tuple(v%3 for v in A[0]+A[1])
# orbit classes of (O/3)^2 under left unit multiplication
allres=[((x,y),(z,t)) for x in range(3) for y in range(3) for z in range(3) for t in range(3)]
cls={}; reps=[]
for r in allres:
    k=red3(r)
    if k in cls: continue
    orb={red3(qmul(u,r)) for u in UNITS}
    idx=len(reps); reps.append(k)
    for o in orb: cls[o]=idx
NC=len(reps)
def primary(p):
    for x in range(-200,201):
        for y in range(-200,201):
            if x*x-x*y+y*y==p and (x%3==2 and y%3==0): return (x,y)
    return None
def primary_big(p):
    # solve via w root
    import math
    R=int(math.isqrt(4*p//3))+2
    for y in range(-R,R+1):
        D=4*p-3*y*y
        if D<0: continue
        s=math.isqrt(D)
        if s*s!=D: continue
        for x in [(y+s)//2,(y-s)//2]:
            if x*x-x*y+y*y==p:
                for (u) in U6:
                    z=mul(u,(x,y))
                    if z[0]%3==2 and z[1]%3==0: return z
    return None
def gross(p, orient):
    pi=primary_big(p)
    x,y=pi
    # w mod p with x + y w = 0
    w=(-x*pow(y,-1,p))%p
    assert (w*w+w+1)%p==0
    e=(p-1)//3
    w3=pow(w,1,p)
    def tomodp(a): return (a[0]+a[1]*w)%p
    # norms dict
    import math
    R=int(math.isqrt(4*p//3))+2
    bynorm=defaultdict(list)
    for yy in range(-R,R+1):
        for xx in range(-R,R+1):
            n=xx*xx-xx*yy+yy*yy
            if n<=p: bynorm[n].append((xx,yy))
    N=np.zeros(NC,dtype=complex)
    om=np.exp(2j*np.pi/3)
    for n,lst in bynorm.items():
        m=p-n
        if m<=0 or m not in bynorm: continue
        for a in lst:
            for b in bynorm[m]:
                bb = b if orient==0 else conj(b)
                if tomodp(bb)==0 or tomodp(a)==0: continue
                r=(tomodp(a)*pow(tomodp(bb),-1,p))%p
                c=pow(r,e,p)
                k=0 if c==1 else (1 if c==w%p else 2)
                N[cls[red3((a,b))]]+=om**k
    return N
def load(fn):
    out=[]
    for line in open(fn):
        m=re.match(r'(\d+)\s+\S+\s+s1\s+(-?\d+)\s+s2\s+(-?\d+)',line)
        if m: out.append((int(m.group(1)),int(m.group(2)),int(m.group(3))))
    return out
fit=load('t337_run.log'); test=load('t338_amps.log')
print("classes",NC,"fit",len(fit),"test",len(test))
def design(data,orient):
    rows=[];tgt=[]
    for p,s1,s2 in data:
        N=gross(p,orient)
        M=np.outer(N,N.conj())
        # Hermitian unknown Phi: parametrize real sym part and imag antisym part
        row=[]
        for i in range(NC):
            for j in range(i,NC):
                if i==j: row.append(M[i,i].real)
                else:
                    row.append(2*M[i,j].real)   # Re Phi_ij
                    row.append(-2*M[i,j].imag)  # Im Phi_ij  (Phi_ij*conj? sign convention)
        rows.append(row); tgt.append(float((s1*s2)**2))
    return np.array(rows),np.array(tgt)
def unpack(v):
    Phi=np.zeros((NC,NC),dtype=complex); k=0
    for i in range(NC):
        for j in range(i,NC):
            if i==j: Phi[i,i]=v[k];k+=1
            else: Phi[i,j]=v[k]+1j*v[k+1]; Phi[j,i]=np.conj(Phi[i,j]); k+=2
    return Phi
for orient in [0,1]:
    A,t=design(fit,orient)
    v,res,rk,sv=np.linalg.lstsq(A,t,rcond=None)
    fr=np.max(np.abs(A@v-t))
    At,tt=design(test,orient)
    pred=At@v
    rel=np.max(np.abs(pred-tt)/np.maximum(tt,1))
    ev=np.linalg.eigvalsh(unpack(v))
    print(f"orient {orient}: rank {rk}/{A.shape[1]} fit maxerr {fr:.3e} test max rel err {rel:.3e} eig {np.round(ev[::-1][:4],4)}")
