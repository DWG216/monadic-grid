exec(open('t359_gross_points.py').read().split("for orient in [0,1]:")[0])
import numpy as np
print("class reps",reps)
bad=0; ratios={}
for p,s1,s2 in fit+test:
    N=gross(p,0)
    for r,c in [(1,216),(6,108),(7,108)]:
        if abs(abs(N[r])**2-(c*s1*s2)**2)>1e-6*max(1,(c*s1*s2)**2): bad+=1; print("FAIL",p,r,abs(N[r]),c*s1*s2)
    if s1*s2:
        z=N[1]/(216*s1*s2); ratios.setdefault(np.round(z,6),[]).append(p%27)
print("total primes",len(fit+test),"failures",bad)
for k,v in ratios.items(): print("N1/(216 s1 s2) =",k,"count",len(v),"p mod 27:",sorted(set(v)))
