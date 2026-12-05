# exploration (not a registered test): split the canonical sum by b mod 9 and a' mod 3
exec(open('t359_gross_points.py').read().split("for orient in [0,1]:")[0])
import math, collections
def parts(p):
    pi=primary_big(p); x,y=pi
    w=(-x*pow(y,-1,p))%p; e=(p-1)//3
    tm=lambda a:(a[0]+a[1]*w)%p
    R=int(math.isqrt(4*p//3))+2
    P=collections.Counter()
    for ay in [t for t in range(-R,R+1) if t%3==0]:
        for ax in range(-R - (R%3),R+1):
            if ax%3: continue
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
                    key=((bx%9,by%9),((ax//3)%3,(ay//3)%3))
                    P[(key,k)]+=1
    return P,pi
for p,s1,s2 in (fit+test)[:8]:
    P,pi=parts(p)
    bk=collections.defaultdict(lambda:[0,0,0])
    for (key,k),v in P.items(): bk[key[0]][k]+=v
    print(p,"18s1s2",18*s1*s2,"pi mod 9",(pi[0]%9,pi[1]%9),{b:(v[0]-v[1],v[1]-v[2]) for b,v in sorted(bk.items())})
