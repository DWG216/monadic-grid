import itertools, math, sys
def pieces(n):
    d=n+2; m=n//2
    units=[u for u in range(1,d) if math.gcd(u,d)==1]
    seen=set(); out=[]
    for V in itertools.combinations_with_replacement(range(d),n+2):
        if sum(V)%d: continue
        # canonical rep mod W and permutation
        key=min(tuple(sorted((v+r)%d for v in V)) for r in range(d))
        if key in seen: continue
        seen.add(key)
        def types(V):
            ts=[]
            for r in range(d):
                W=[(v+r)%d for v in V]
                if 0 in W: continue
                ts.append(sum(W)//d-1)
            return ts
        orbit={}
        for u in units:
            Vu=[(u*v)%d for v in V]
            orbit[u]=types(Vu)
        ts=orbit[1]
        if not ts: continue
        finite=all(len(set(t%2 for t in orbit[u]))<=1 for u in units)
        hodge=any(m in orbit[u] for u in units)
        if hodge:
            out.append((key,len(ts),finite,{u:sorted(orbit[u]) for u in units}))
    return out
for n in [2,4,6,8]:
    res=pieces(n)
    fin=[r for r in res if r[2]]
    print(f"n={n} d={n+2}: pieces with an (m,m) component: {len(res)}, finite-monodromy among them: {len(fin)}")
    for r in fin[:12]: print("   ",r)
