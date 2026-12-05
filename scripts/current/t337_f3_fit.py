import sys
sys.argv=['x','calib','1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
_s3=open('t315_sol3_check.py').read(); exec(_s3[_s3.index('def v3'):_s3.rindex("if __name__ == '__main__':")])
rows=[]
for l in open('t337_run.log'):
    f=l.replace('(',' ').replace(')',' ').replace(',',' ').split()
    rows.append((int(f[0]),f[1],int(f[3]),int(f[5]),int(f[9]),int(f[10])))
def feats(p,ga,gb):
    A,B=1-ga,-gb; w=(-A*pow(B,-1,p))%p
    def ex(x):
        x%=p
        if x==0: return None
        return [1,w,w*w%p].index(pow(x,(p-1)//3,p))
    roots=[r for r in range(p) if (r**3-3*r+1)%p==0]
    pi=find_pi(p)
    ev=lambda x,S:(x[0]+x[1]*S+x[2]*S*S)%p
    S0=next(S for S in roots if ev(pi,S)==0)
    S=[S0,(S0*S0-2)%p]; S.append((S[1]*S[1]-2)%p)
    coset=next(c for c in range(3) if sol3(ternary(mul(mul(pw(U2,c),P3),pi))[1],4))
    al=mul(mul(pw(U2,coset),P3),pi)
    F={}
    F['al1']=ex(ev(al,S[1])); F['al2']=ex(ev(al,S[2]))
    for nm,u in (('u1',U1),('u2',U2),('p3',P3)):
        for k in range(3): F['%s_%d'%(nm,k)]=ex(ev(u,S[k]))
    F['eps3']=ex(3); F['coset']=coset
    return F
data=[(r,feats(r[0],r[4],r[5])) for r in rows]
names=sorted(data[0][1])
def solve(target,use):
    M=[[1]+[d[1][n] for n in use]+[target(d[0])%3] for d in data]
    ncol=len(use)+1; r=0; piv=[]
    for c in range(ncol):
        pr=next((i for i in range(r,len(M)) if M[i][c]%3),None)
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]; inv=M[r][c]%3; M[r]=[(x*inv)%3 for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%3: M[i]=[(a-M[i][c]*b)%3 for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
    incons=any(all(x==0 for x in row[:-1]) and row[-1] for row in M)
    sol={(['const']+use)[piv[i]]:M[i][-1] for i in range(r)} if not incons else None
    return sol, r
print(names)
for tname,t in [('s1',lambda r:r[2]),('s2',lambda r:r[3]),('[3|s1]',lambda r:int(r[2]%3==0))]:
    sol,rank=solve(t,names); print(tname,'rank',rank,'formula' if sol else 'none', sol)
for r,F in data[:12]: print(r[0],r[1],'s1',r[2],'s2',r[3],F)
