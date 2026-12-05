"""t340: piece II of Theorem B. gamma = (t - sigma t)(sigma s + 1) / ((t - sigma^2 t)(s + 1)) is a cube in L = Q(zeta9)^+.
Prints the cube root of num * den^2 (= gamma * den^3) and checks it exactly."""
import sys, math, numpy as np
sys.argv=['x','calib','1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
vsub=lambda x,y: tuple(a-b for a,b in zip(x,y)); vadd=lambda x,y: tuple(a+b for a,b in zip(x,y))
s_=(0,1,0); one_=(1,0,0); t_=(3,0,-1)
ss=sigma(s_); st=sigma(t_); sst=sigma(st)
num=mul(vsub(t_,st),vadd(ss,one_)); den=mul(vsub(t_,sst),vadd(s_,one_))
x=mul(num,mul(den,den))
r=[math.copysign(abs(v)**(1/3),v) for v in emb(x)]
V=np.array([[1,e,e*e] for e in EMB]); c=np.linalg.solve(V,r); g=tuple(int(round(v)) for v in c)
print('t - sigma t =',vsub(t_,st),' t - sigma^2 t =',vsub(t_,sst))
print('num =',num,'N =',norm(num),'; den =',den,'N =',norm(den))
print('num*den^2 =',x,'= g^3 with g =',g,':',pw(g,3)==x)
