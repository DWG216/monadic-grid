import cmath, math, sys
S3=math.sqrt(3)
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
Z9=cmath.exp(2j*math.pi/9)
for p in [int(a) for a in sys.argv[1:]]:
    b=sqrtm3(p); c=((1-b)//2)%p; wB=(-1-(-c)%p)%p
    # ninth root z mod p with z^3 = wB
    z=next(t for t in range(2,p) if pow(t,3,p)==wB and pow(t,9,p)==1)
    lab={pow(z,k,p):k for k in range(9)}
    tau=complex(-b/2,S3/2); e0=eta(tau/3); U=[0]*9
    for r in range(1,p):
        rr=r
        while rr%6!=1: rr+=p
        U[lab[pow(r,(p-1)//9,p)]]+=theta(rr/p,tau)/e0
    out=[]
    for e in range(9):
        Ne=sum(U[k]*Z9**(e*k) for k in range(9))
        out.append(round(abs(Ne),5))
    print(p,'|N_e| e=0..8:',out,' p^(1/9),p^(2/9),p^(1/3):',round(p**(1/9),4),round(p**(2/9),4),round(p**(1/3),4)); sys.stdout.flush()
