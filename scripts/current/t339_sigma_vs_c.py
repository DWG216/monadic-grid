"""t339: Sigma(p) (t338's residue-symbol formula) against c(p) from t325, all 1592 primes. usage: part nparts"""
import sys, math
part, nparts = int(sys.argv[1]), int(sys.argv[2])
sys.argv=['x','calib','1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
_s3=open('t315_sol3_check.py').read(); exec(_s3[_s3.index('def v3'):_s3.rindex("if __name__ == '__main__':")])
src=open('t337_f3_fit.py').read(); exec(src[src.index('def feats'):src.index('data=')])
def primK(p):
    B=int(2*math.sqrt(p/3))+2
    for b in range(-B,B+1):
        if b%3: continue
        Dd=4*p-3*b*b
        if Dd<0: continue
        s=math.isqrt(Dd)
        if s*s!=Dd: continue
        for a2 in (b+s,b-s):
            if a2%2==0:
                a=a2//2
                if a%3==1 and a*a-a*b+b*b==p: return (a,b)
rows=[l.split() for l in open('t325_run.log') if l.strip() and l.split()[0].isdigit()]
for i,r in enumerate(rows):
    if i%nparts!=part: continue
    p=int(r[0]); c0=(r[3]=='9'); L0=(r[1]=='1')
    a,b=primK(p); F=feats(p,1-a,-b)   # feats takes G0 = 1 - pi
    Sg=(2*F['al1']+F['al2']+F['p3_0']+2*F['p3_1'])%3
    print(p,int(L0),int(c0),Sg,int((Sg==0)==c0),flush=True)
