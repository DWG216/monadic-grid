import itertools, ast
rows=[]
for l in open('t344_run.log'):
    if not l[0].isdigit(): continue
    f=l.split()
    loc=ast.literal_eval(l[l.index('loc')+4:l.index('coset')].strip())
    rows.append(dict(p=int(f[0]),Sg=int(f[2]),AB=int(f[4]),D=int(f[6]),X=int(f[8]),loc=loc,cos=int(l.split()[-1])))
def feats(x,quad=True,cos=None):
    v=[1]+list(x)
    if quad: v+=[x[i]*x[j]%3 for i in range(len(x)) for j in range(i,len(x))]
    if cos is not None: v+=[cos]+[(cos*xi)%3 for xi in x]
    return v
def fit(tkey,quad,withcos=False):
    M=[feats(r['loc'],quad,r['cos'] if withcos else None)+[r[tkey]] for r in rows]
    n=len(M[0])-1; rk=0
    for c in range(n):
        pr=next((i for i in range(rk,len(M)) if M[i][c]%3),None)
        if pr is None: continue
        M[rk],M[pr]=M[pr],M[rk]; inv=M[rk][c]%3; M[rk]=[(x*inv)%3 for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]%3: M[i]=[(x-M[i][c]*y)%3 for x,y in zip(M[i],M[rk])]
        rk+=1
    ok=not any(all(x==0 for x in r[:-1]) and r[-1] for r in M)
    return ok, rk, len(rows)
for t in ('AB','X','Sg','D'):
    print(t,'quadratic in local coords:',fit(t,True),' +coset:',fit(t,True,True))
