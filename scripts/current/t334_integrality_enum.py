def mul(x,y): a,b=x; c,d=y; return (a*c-b*d, a*d+b*c-b*d)
def add(*xs): return (sum(x[0] for x in xs), sum(x[1] for x in xs))
def sc(k,x): return (k*x[0],k*x[1])
def norm(x): a,b=x; return a*a-a*b+b*b
def v3n(x):
    if x==(0,0): return 99
    n=norm(x);k=0
    while n%3==0: n//=3;k+=1
    return k
S=(1,2)
G0s={19:(6,3),37:(-3,3),73:(0,-9),109:(6,12),127:(-6,6),163:(12,-3),181:(-3,-15),199:(3,15),271:(-9,9),307:(0,-18),4987:(-78,-57),5527:(-18,63),6121:(-15,69),7507:(-36,-99),8317:(-12,84)}
cls={19:'L0',37:'L0',73:'plain',109:'plain',127:'L0',163:'L0',181:'plain',199:'plain',271:'L0',307:'plain',4987:'deep',5527:'deep',6121:'deep',7507:'deep',8317:'deep'}
for p,g in G0s.items():
    pi=(1-g[0],-g[1]); ok=set()
    for s1 in range(-13,14):
        for s2 in range(-13,14):
            P=sc(27*s1*s2,pi); A=sc(81*s1**3,mul(S,mul(pi,pi))); B=sc(-81*s2**3,mul(S,pi))
            e2n=add(mul(g,g),sc(-1,P))          # 3 e2 ; need e2 divisible by 9 -> v(e2n) >= 2*3... v_lambda(3e2)>= 2+4
            e3n=add(mul(g,mul(g,g)),sc(-3,mul(P,g)),A,B)  # 27 e3 ; need e3/27 integral -> v_lambda >= 6+6
            if v3n(e2n)>=6 and v3n(e3n)>=12: ok.add((s1%3,s2%3))
    print(p,cls[p],'allowed (s1,s2) mod 3:',sorted(ok))
