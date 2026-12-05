import math, collections
from fractions import Fraction
rows=[]
for fn in ('t337_run.log','t338_amps.log'):
    for l in open(fn):
        f=l.replace('(',' ').replace(')',' ').replace(',',' ').split()
        rows.append((int(f[0]),f[1],int(f[3]),int(f[5]),int(f[9]),int(f[10])))
# polynomial arithmetic in Z[x]/(Phi9), Phi9 = x^6+x^3+1 ; represent as list of 6 ints
def red(c):
    c=list(c)+[0]*(12-len(c))
    for k in range(11,5,-1):
        a=c[k]
        if a: c[k]=0; c[k-3]-=a; c[k-6]-=a
    return c[:6]
def pmul(a,b):
    c=[0]*12
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): c[i+j]+=x*y
    return red(c)
def jac(p,z):
    # index table: ninth-power class of x via x^((p-1)/9) = z^k
    pw={pow(z,k,p):k for k in range(9)}
    e=(p-1)//9; c=[0]*9
    for x in range(2,p):
        k=(pw[pow(x,e,p)]+pw[pow((1-x)%p,e,p)])%9; c[k]+=1
    return red(c)
# residue mod mu^m, mu = 1 - zeta: substitute zeta = 1 - mu, expand, reduce coefficients mod (mu^m) using that 3 = unit*mu^6
def to_mu(a,m):
    # returns tuple of coefficients of mu^0..mu^{m-1} after expressing in Z[mu]/(Phi9(1-mu)); crude: work in Z[mu] mod ideal via exact poly then mod 3^ceil(m/6)
    # Phi9(1-mu) is Eisenstein in mu: mu^6 = 3*u(mu); use reduction by the monic poly in mu
    # build poly P(mu)=Phi9(1-mu)
    from math import comb
    P=[0]*7
    for k,coef in ((6,1),(3,1),(0,1)):
        for i in range(k+1): P[i]+=coef*comb(k,i)*(-1)**i
    # a(zeta)=sum a_k (1-mu)^k
    A=[0]*12
    for k,ak in enumerate(a):
        for i in range(k+1): A[i]+=ak*comb(k,i)*(-1)**i
    # reduce A modulo P (monic deg 6, leading coef P[6]=1)
    for k in range(11,5,-1):
        q=A[k]
        if q:
            for i in range(7): A[k-6+i]-=q*P[i]
    A=A[:6]
    M=3**(m//6+1)
    return tuple(x%M for x in A)
for m in (6,9,12):
    tab=collections.defaultdict(set)
    for p,cl,s1,s2,ga,gb in rows:
        A,B=1-ga,-gb; w=(-A*pow(B,-1,p))%p
        z=min(t for t in range(2,p) if pow(t,3,p)==w)
        J=jac(p,z)
        tab[to_mu(J,m)].add(s1%3)
    amb=sum(1 for v in tab.values() if len(v)>1)
    print('m',m,'keys',len(tab),'ambiguous keys',amb)
