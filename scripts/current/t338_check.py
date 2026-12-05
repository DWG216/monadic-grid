"""t338: check PREDICTIONS_t338 on t338_amps.log (t337 method, 2000 < p < 9000)."""
import sys
sys.argv=['x','calib','1']
exec(open('t315_reduced.py').read().split("if __name__ == '__main__':")[0])
_s3=open('t315_sol3_check.py').read(); exec(_s3[_s3.index('def v3'):_s3.rindex("if __name__ == '__main__':")])
src=open('t337_f3_fit.py').read(); exec(src[src.index('def feats'):src.index('data=')])
n=ok1=ok3=0; fails=[]
for l in open('t338_amps.log'):
    f=l.replace('(',' ').replace(')',' ').replace(',',' ').split()
    p,cl,s1,s2,err,ga,gb=int(f[0]),f[1],int(f[3]),int(f[5]),float(f[7]),int(f[9]),int(f[10])
    F=feats(p,ga,gb)
    pred=(2*F['al1']+F['al2']+F['p3_0']+2*F['p3_1'])%3
    n+=1; a=(pred==s1%3); b=((pred+2*F['eps3'])%3==s2%3); ok1+=a; ok3+=b
    if not a: fails.append((p,cl,s1,pred))
    print(p,cl,'s1',s1,'pred',pred,'P1' if a else 'FAIL','s2',s2,'P3' if b else 'FAIL3','err',err,flush=True)
print('P1 holds at',ok1,'of',n,'; P3 at',ok3,'of',n,'; failures',fails)
