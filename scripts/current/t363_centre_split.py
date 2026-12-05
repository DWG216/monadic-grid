# exploration (not a registered test): split canonical Gross points by the U2/U3 coordinate (b mod 9, a' mod lambda)
exec(open('t359_gross_points.py').read().split("for orient in [0,1]:")[0])
import math, collections
om=complex(-0.5,3**0.5/2)
def run(p):
    pi=primary_big(p); x,y=pi
    w=(-x*pow(y,-1,p))%p; e=(p-1)//3
    tm=lambda a:(a[0]+a[1]*w)%p
    R=int(math.isqrt(4*p//3))+2
    cells=collections.defaultdict(complex)
    for ay in [t for t in range(-R,R+1) if t%3==0]:
        for ax in [t for t in range(-R,R+1) if t%3==0]:
            na=ax*ax-ax*ay+ay*ay
            if na>=p: continue
            m=p-na
            for by in range(-R,R+1):
                D=4*m-3*by*by
                if D<0: continue
                s=math.isqrt(D)
                if s*s!=D: continue
                for bx in set([(by+s)//2,(by-s)//2]):
                    if bx*bx-bx*by+by*by!=m or (bx%3,by%3)!=(1,0): continue
                    A=tm((ax,ay)); B=tm((bx,by))
                    if A==0 or B==0: continue
                    c=pow(A*pow(B,-1,p)%p,e,p)
                    k=0 if c==1 else (1 if c==w else 2)
                    ap=((ax//3)-(ay//3))%3   # a' mod lambda: x - y mod 3 (lambda = 1 - w, w = 1 mod lambda)
                    key=((bx%9,by%9),ap)
                    cells[key]+=om**k
    return cells
for p,s1,s2 in (fit+test)[:10]:
    c=run(p)
    print(p,"18s1s2",18*s1*s2,{k:(round(v.real,1),round(v.imag,1)) for k,v in sorted(c.items())})
