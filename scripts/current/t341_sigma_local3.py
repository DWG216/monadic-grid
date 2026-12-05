"""t341 (exploratory): is Sigma(p) a function of the 3-adic class of pi_L in L = Q(zeta9)^+ (modulo cubes and global units)?
Key: class of U2^coset pi_L in (Z[s]/27)^* / <cubes, s, s - 1, -1>. usage: part nparts"""
import sys, itertools
part, nparts = int(sys.argv[1]), int(sys.argv[2])
sys.argv=['x','calib','1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
_s3=open('t315_sol3_check.py').read(); exec(_s3[_s3.index('def v3'):_s3.rindex("if __name__ == '__main__':")])
M=27
def m27(x): return tuple(v%M for v in x)
def mm(x,y): return m27(mul(x,y))
A=[x for x in itertools.product(range(M),repeat=3) if norm(x)%3]
D={m27((1,0,0))}
gens=[m27(mm(x,mm(x,x))) for x in A]
gens=list(set(gens))+[m27(U1),m27(U2),m27((-1,0,0))]
frontier=list(D)
while frontier:
    new=[]
    for d in frontier:
        for g in gens[-3:]+gens[:0]:
            e=mm(d,g)
            if e not in D: D.add(e); new.append(e)
    frontier=new
cubes=set(gens[:-3])
# close D under cubes too
D2=set()
for d in D:
    for c in cubes: D2.add(mm(d,c))
D=D2
reps={}
def key(x):
    x=m27(x)
    for r,idx in reps.items():
        pass
    return x
# coset id: smallest element of x*D
def coset(x):
    x=m27(x); return min(mm(x,d) for d in D)
print('|A|',len(A),'|D|',len(D),'index',len(A)//len(D),flush=True)
sig={int(l.split()[0]):int(l.split()[3]) for l in open('t339_run.log')}
cz={int(l.split()[0]):int(l.split()[2]) for l in open('t339_run.log')}
for i,p in enumerate(sorted(sig)):
    if i%nparts!=part: continue
    pi=find_pi(p)
    co=next(c for c in range(3) if sol3(ternary(mul(mul(pw(U2,c),P3),pi))[1],4))
    print(p,sig[p],cz[p],coset(mul(pw(U2,co),pi)),flush=True)
