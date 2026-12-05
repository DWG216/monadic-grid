exec(open('t359_gross_points.py').read().split("for orient in [0,1]:")[0])
import math
def S(p):
    pi=primary_big(p); x,y=pi
    w=(-x*pow(y,-1,p))%p; e=(p-1)//3
    tm=lambda a:(a[0]+a[1]*w)%p
    R=int(math.isqrt(4*p//3))+2
    tot=[0,0,0]
    for ay in range(-R,R+1):
        for ax in range(-R,R+1):
            if ax%3 or ay%3: continue
            na=ax*ax-ax*ay+ay*ay
            if na>=p: continue
            m=p-na
            for by in range(-R,R+1):
                D=4*m-3*by*by
                if D<0: continue
                s=math.isqrt(D)
                if s*s!=D: continue
                for bx in set([(by+s)//2,(by-s)//2]):
                    if bx*bx-bx*by+by*by!=m: continue
                    if (bx%3,by%3)!=(1,0): continue
                    A=tm((ax,ay)); B=tm((bx,by))
                    if A==0 or B==0: continue
                    c=pow(A*pow(B,-1,p)%p,e,p)
                    tot[0 if c==1 else (1 if c==w else 2)]+=1
    return tot
bad=0
for p,s1,s2 in (fit+test)[:60]:
    t=S(p)
    if not (t[1]==t[2] and t[0]-t[1]==18*s1*s2): bad+=1; print("x",p,t,18*s1*s2)
print("canonical form 18 s1 s2 = n0 - n1 over (a,b)=(0,1) mod 3: failures",bad,"of 60")
