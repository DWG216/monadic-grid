# T(p) = number of canonical Gross points (a=0, b=1 mod 3, a,b != 0 mod pi) vs p and a_p(x^3+y^3=1)
exec(open('t361_canonical.py').read().split("bad=0")[0])
import numpy as np
def ap(p):
    cubes=[0]*p
    for x in range(p): cubes[pow(x,3,p)]+=1
    # affine solutions x^3 + y^3 = 1
    aff=sum(cubes[c]*cubes[(1-c)%p] for c in range(p))
    # points at infinity: x^3 + y^3 = 0 projective: 3 points if p=1 mod 3
    N=aff+3
    return p+1-N
rows=[]
for p,s1,s2 in (fit+test)[:60]:
    t=S(p); T=sum(t); rows.append((p,T,ap(p),t[0]-t[1],18*s1*s2))
A=np.array([[r[0],r[2],1] for r in rows],float); y=np.array([r[1] for r in rows],float)
c,res,_,_=np.linalg.lstsq(A,y,rcond=None)
print("fit T = %.6f p + %.6f a_p + %.6f"%tuple(c), "maxres", np.max(np.abs(A@c-y)))
for r in rows[:12]: print(r)
