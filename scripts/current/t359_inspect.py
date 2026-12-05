exec(open('t359_gross_points.py').read().split("for orient in [0,1]:")[0])
import numpy as np
for p,s1,s2 in fit[:12]:
    N=gross(p,0)
    S=N.sum()
    nz=N/ (N[np.argmax(abs(N))] if abs(N).max()>0 else 1)
    print(p,s1,s2, "S=",np.round(S,6), "|S|^2/(s1s2)^2=", (abs(S)**2/(s1*s2)**2 if s1*s2 else None), "N ratios", np.round(nz,3))
