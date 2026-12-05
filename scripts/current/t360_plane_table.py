exec(open('t359_gross_points.py').read().split("for orient in [0,1]:")[0])
import numpy as np
bad=0
for p,s1,s2 in fit+test:
    N=gross(p,0)
    if abs(N[6]+108*s1*s2)>1e-6 or abs(N[7]+108*s1*s2)>1e-6: bad+=1
print("N6 = N7 = -108 s1 s2 failures:",bad,"of",len(fit+test))
