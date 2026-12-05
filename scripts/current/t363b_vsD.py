exec(open('t363_centre_split.py').read().split("for p,s1,s2 in (fit+test)[:10]:")[0])
import re
Dm={}
for line in open('t344_all.log'):
    m=re.match(r'(\d+) Sigma (\d) A-B (\d) D (\d)',line)
    if m: Dm[int(m.group(1))]=(int(m.group(2)),int(m.group(4)))
rows=[]
for p,s1,s2 in (fit+test):
    if p not in Dm or p>2500: continue
    c=run(p)
    g=lambda k: c.get(k,0)
    f1=(g(((1,0),0))-g(((1,0),1))).real
    f2=(g(((4,6),0))-g(((4,6),1)))
    rows.append((p,s1%3,Dm[p][0],Dm[p][1],round(f1,2),round(f2.real,2),round(f2.imag,2)))
for r in rows: print(r)
