import sys; sys.path.insert(0,'.')
from t332_hp import *
def sqrtmod_m3(p):
    for x in range(p):
        if (x*x+3)%p==0: break
    b=x
    for _ in range(4): b=(b-(b*b+3)*pow(2*b,-1,p*p))%(p*p)
    M=12*p*p
    for c in range(0,M,p*p):
        for bb in (b+c,-b+c):
            bb%=M
            if (bb*bb+3)%M==0: return bb
def voices(p, N=14):
    b=sqrtmod_m3(p); c=((1-b)//2)%p; wP=(-c)%p; wB=(-1-wP)%p
    cubes={pow(wB,j,p):j for j in range(3)}
    # eta(tau/3) = sum (-1)^n exp(2 pi i (tau/3) m^2/24), m=6n+1: tau=(-b+i sqrt3)/2
    et=C(D(0))
    for n in range(-N,N+1):
        m=6*n+1; t=expterm(F(m*m,72), F(-b*m*m,144))
        et = et+t if n%2==0 else et-t
    V=[C(D(0)) for _ in range(3)]
    for r in range(1,p):
        rr=r
        while rr%6!=1: rr+=p
        th=C(D(0))
        for n in range(-N,N+1):
            m=6*p*n+6*rr-p   # x = m/(6p); exp(pi i x^2 tau) = e^{-pi sqrt3 m^2/(72p^2)} e^{2 pi i (-b m^2/(144 p^2))}
            t=expterm(F(m*m,72*p*p), F(-b*m*m,144*p*p))
            th = th+t if n%2==0 else th-t
        j=cubes[pow(r,(p-1)//3,p)]
        V[j]=V[j]+th/et
    return V,b
if __name__=='__main__':
    p=int(sys.argv[1]); V,b=voices(p)
    G0=V[0]+V[1]+V[2]; R=V[0]+W*V[1]+W*W*V[2]; R2=V[0]+W*W*V[1]+W*V[2]
    print(p,'b',b,'V',V,'G0',G0,'R',R,'R2',R2)
    for name,z in (('G0',G0),('V0',V[0]),('R^3',R*R*R)):
        for d in (2,3,6):
            print(name,d,algdep(z,d)); sys.stdout.flush()
