import sys; sys.path.insert(0,'/home/claude/monadic-grid/scripts/current')
from t332_hp import *
from t332_voices import sqrtmod_m3
getcontext().prec=70
def zeta9pow(k):
    c,s=cossin(F(k%9,9)); return C(c,s)
Z=[zeta9pow(k) for k in range(9)]
def subvoices(p,N=14):
    b=sqrtmod_m3(p); c=((1-b)//2)%p; wB=(-1-(-c)%p)%p
    z=next(t for t in range(2,p) if pow(t,3,p)==wB and pow(t,9,p)==1)
    lab={pow(z,k,p):k for k in range(9)}
    et=C(D(0))
    for n in range(-N,N+1):
        m=6*n+1; t=expterm(F(m*m,72),F(-b*m*m,144)); et=et+t if n%2==0 else et-t
    U=[C(D(0)) for _ in range(9)]
    for r in range(1,p):
        rr=r
        while rr%6!=1: rr+=p
        th=C(D(0))
        for n in range(-N,N+1):
            m=6*p*n+6*rr-p; t=expterm(F(m*m,72*p*p),F(-b*m*m,144*p*p)); th=th+t if n%2==0 else th-t
        k=lab[pow(r,(p-1)//9,p)]; U[k]=U[k]+th/et
    return U
def recog(zv, deg=6, digits=55, extra=True):
    # find integers a_0..a_5, m with sum a_i zeta^i - m z = 0
    Sc=D(10)**digits; rows=[]
    vecs=[Z[i] for i in range(deg)]+[C(D(0))-zv]
    n=len(vecs)
    for i,v in enumerate(vecs):
        r=[0]*n; r[i]=1; r+=[int((v.re*Sc).to_integral_value()),int((v.im*Sc).to_integral_value())]; rows.append(r)
    R=lll(rows); best=R[0]
    return best[:n], abs(best[-1])+abs(best[-2])
if __name__=='__main__':
    p=int(sys.argv[1]); U=subvoices(p)
    Nn=[sum((U[k]*Z[(e*k)%9] for k in range(9)),C(D(0))) for e in range(9)]
    import pickle; pickle.dump([(str(x.re),str(x.im)) for x in Nn],open('N%d.pkl'%p,'wb'))
    print(p,[x for x in Nn])
