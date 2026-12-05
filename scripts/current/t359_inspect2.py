exec(open('t359_gross_points.py').read().split("for orient in [0,1]:")[0])
import numpy as np
A,t=design(fit,0)
nzc=[k for k in range(A.shape[1]) if np.abs(A[:,k]).max()>1e-9]
print("nonzero columns",nzc)
for p,s1,s2 in fit[:15]:
    N=gross(p,0)
    print(p,s1,s2,(s1*s2)**2,[round(abs(x)**2,4) for x in N])
