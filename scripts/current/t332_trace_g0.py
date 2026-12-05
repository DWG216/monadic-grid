import sys; sys.path.insert(0,'.')
from t332_voices import *
getcontext().prec=40
for p in [19,37,109,127,163,181,199,271,307,379,397,433,487,541,577]:
    V,b=voices(p,N=6)
    G0=V[0]+V[1]+V[2]; R2=V[0]+W*W*V[1]+W*V[2]
    s=float(D(p)**(D(1)/3))
    print(p, 'G0', G0, '|G0|', round(float(G0.abs()),8), '|R2|/p^(1/3)', round(float(R2.abs())/s,6), '|R2|*p^(1/3)', round(float(R2.abs())*s,6)); sys.stdout.flush()
