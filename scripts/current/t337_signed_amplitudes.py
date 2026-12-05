"""t337 (exploratory): signed amplitudes (s1, s2) at every p = 1 mod 9 below a bound, double precision, theta sums with N = 14.
s1 = R/(-3 sqrt(-3) x^2), s2 = R2/(3 sqrt(-3) x), x the cube root of pi = 1 - G0 making both real."""
import cmath, math, sys
S3=math.sqrt(3); W=cmath.exp(2j*math.pi/3); SM3=1j*S3
def theta(rp,z,N=14): return sum((-1)**n*cmath.exp(1j*math.pi*(n+rp-1/6)**2*z) for n in range(-N,N+1))
def eta(z,N=30): return sum((-1)**n*cmath.exp(2j*math.pi*z*(6*n+1)**2/24) for n in range(-N,N+1))
def sqrtm3(p):
    M=12*p*p
    for x in range(p):
        if (x*x+3)%p==0: break
    b=x
    for _ in range(4): b=(b-(b*b+3)*pow(2*b,-1,p*p))%(p*p)
    for c in range(0,M,p*p):
        for bb in (b+c,-b+c):
            bb%=M
            if (bb*bb+3)%M==0: return bb
cls={}
for l in open('t325_run.log'):
    f=l.split()
    if f and f[0].isdigit(): cls[int(f[0])]=('L0' if f[1]=='1' else ('deep' if f[3]=='9' else 'plain'))
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for p in sorted(cls):
    if not lo<=p<=hi: continue
    b=sqrtm3(p); c=((1-b)//2)%p; wB=(-1-(-c)%p)%p; cubes={pow(wB,j,p):j for j in range(3)}
    tau=complex(-b/2,S3/2); e0=eta(tau/3); V=[0j,0j,0j]
    for r in range(1,p):
        rr=r
        while rr%6!=1: rr+=p
        V[cubes[pow(r,(p-1)//3,p)]]+=theta(rr/p,tau)/e0
    G0=sum(V); R=V[0]+W*V[1]+W*W*V[2]; R2=V[0]+W*W*V[1]+W*V[2]; pi=1-G0
    best=None
    for m in range(3):
        x=pi**(1/3)*W**m
        a=R/(-3*SM3*x*x); bb=R2/(3*SM3*x)
        err=abs(a.imag)+abs(bb.imag)+abs(a.real-round(a.real))+abs(bb.real-round(bb.real))
        if best is None or err<best[0]: best=(err,round(a.real),round(bb.real))
    gi=(round(G0.real+G0.imag/S3), round(2*G0.imag/S3))  # G0 = a + b w
    print(p,cls[p],'s1',best[1],'s2',best[2],'err','%.1e'%best[0],'G0',gi,flush=True)
