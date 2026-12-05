"""t331 (exploratory, post hoc): the square root of the L-value as a cube-class resolvent.
Voices V_j = sum over r in (Z/p)^x with chi_pibar(r)=w^j of theta_{r,1/6}(tau)/eta(tau/3), r taken = 1 mod 6,
tau = (-b+sqrt(-3))/2, b^2 = -3 mod 12p^2 (Rodriguez-Villegas-Zagier / Rosu theta quotients).
Prints |V0 + w^e V1 + w^2e V2| p^(-1/3)/sqrt3 for e = 0,1,2 and |V_j| p^(-1/3)."""
import cmath, math
S3=math.sqrt(3); W=cmath.exp(2j*math.pi/3)
def theta(rp, z, N=6):
    # sum_n (-1)^n exp(pi i (n + rp - 1/6)^2 z)
    s=0
    for n in range(-N,N+1):
        x=n+rp-1/6.0
        s+=(-1)**n*cmath.exp(1j*math.pi*x*x*z)
    return s
def eta(z):
    q=cmath.exp(2j*math.pi*z); s=0
    for n in range(-30,31):
        m=6*n+1; s+=(-1)**n*cmath.exp(2j*math.pi*z*m*m/24)
    return s
def sqrtmod_m3(p):
    # b with b^2 = -3 mod 12 p^2, b odd
    for x in range(p):
        if (x*x+3)%p==0: break
    b=x
    for _ in range(3):  # Hensel to p^2
        b=(b-(b*b+3)*pow(2*b,-1,p*p))%(p*p)
    out=[]
    M=12*p*p
    for c in range(0,M,p*p):
        for bb in (b+c, -b+c):
            bb%=M
            if (bb*bb+3)%M==0: out.append(bb)
    return sorted(set(out))
def cubechar(r,p,g):
    e=pow(r,(p-1)//3,p); 
    for j in range(3):
        if e==pow(g,j*(p-1)//3,p): return j
def prim(p):
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in set(f for f in range(2,p) if (p-1)%f==0 and all(f%d for d in range(2,int(f**.5)+1)))): return g
import sys
data=[]
for line in open('t329_run.log'):
    k,p=line.split()[:2]; data.append((k,int(p)))
for k,p in data:
    b=sqrtmod_m3(p)[0]; c=((1-b)//2)%p
    wP=(-c)%p          # image of w mod the prime P dividing tau
    wB=(-1-wP)%p       # image of w mod the other prime (pi-bar)
    assert (wB*wB+wB+1)%p==0
    tau=complex(-b/2,S3/2); e0=eta(tau/3)
    V=[0,0,0]
    cubes={pow(wB,j,p):j for j in range(3)}
    for r in range(1,p):
        rr=r
        while rr%6!=1: rr+=p
        V[cubes[pow(r,(p-1)//3,p)]]+=theta(rr/p,tau)/e0
    s=p**(-1/3)
    a=[abs(sum(V[j]*W**(e*j) for j in range(3)))*s/S3 for e in range(3)]
    print(k,p,'amp/sqrt3 e=0,1,2:',[round(x,4) for x in a],' |V_j|p^-1/3:',[round(abs(v)*s,4) for v in V]); sys.stdout.flush()
