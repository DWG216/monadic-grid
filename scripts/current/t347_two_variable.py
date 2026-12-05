"""t347 (exploratory): the two-variable Fourier system of Kezuka-Li's sum at split p.
A_ab = sum over c in (O/p)^x of (c/pi)^a (c/pibar)^b / (wp(c Omega/p) - 1), on y^2 = 4x^3 - 1 (g2 = 0, g3 = 1, lattice Omega O_K).
(a,b) = (1,1): L(C_p); (2,2): L(C_p^2); (1,2), (2,1): anticyclotomic twists (the plane's chi_p line); (a,0), (0,b): conductor pi or pibar."""
import cmath, math, sys
W=cmath.exp(2j*math.pi/3); TAU=W
q=cmath.exp(2j*math.pi*TAU)
def wp_O(z):  # Weierstrass wp for lattice Z + Z w, via q-series
    u=cmath.exp(2j*math.pi*z); s=1/12 + u/(1-u)**2
    for n in range(1,12):
        qn=q**n; s+= qn*u/(1-qn*u)**2 + qn/u/(1-qn/u)**2 - 2*qn/(1-qn)**2
    return (2j*math.pi)**2*s
# g3 of Z + Z w: g3 = 140 G6 ; compute from wp via Laurent check: use g3 = 4 wp(z)^3 - wp'(z)^2 ... simpler: numeric via Eisenstein sum
def G6():
    s=0
    for m in range(-60,61):
        for n in range(-60,61):
            if m or n: s+=1/(m+n*W)**6
    return s
g3=140*G6()
lam=g3**(1/6)   # lattice scale: Lambda = O / lam has g3 = lam^6 g3(O)... choose Omega with g3(Omega O) = 1
def wp(z): return lam**(-2)*wp_O(z)*1.0  # wp for lattice lam^{-1}... placeholder, rescaled below
def primK(p):
    B=int(2*math.sqrt(p/3))+2
    for b in range(-B,B+1):
        if b%3: continue
        D=4*p-3*b*b
        if D<0: continue
        s=math.isqrt(D)
        if s*s!=D: continue
        for a2 in (b+s,b-s):
            if a2%2==0:
                a=a2//2
                if a%3==1 and a*a-a*b+b*b==p: return a,b
cls={}
for l in open('t325_run.log'):
    f=l.split()
    if f and f[0].isdigit(): cls[int(f[0])]=('L0' if f[1]=='1' else ('deep' if f[3]=='9' else 'plain'))
# scale: wp_Lambda(z) for Lambda = Omega*O with g3 = 1 :  wp_{t O}(t z) = t^-2 wp_O(z), g3(tO) = t^-6 g3(O) -> t^6 = g3(O)
t=g3**(1/6)
RAW = True
for p in [int(x) for x in sys.argv[1:]]:
    a,b=primK(p); wP=(-a*pow(b,-1,p))%p; wB=(-1-wP)%p
    def ex(v,w):
        return [1,w,w*w%p].index(pow(v%p,(p-1)//3,p))
    A=[[0j]*3 for _ in range(3)]
    for x in range(p):
        for y in range(p):
            c1=(x+y*wP)%p; c2=(x+y*wB)%p
            if c1==0 or c2==0: continue
            i=ex(c1,wP); j=ex(c2,wB)
            z=complex(x+y*W.real, y*W.imag)/p
            val=1/(t**-2*wp_O(z)-1)
            for aa in range(3):
                for bb in range(3):
                    A[aa][bb]+=W**(aa*i+bb*j)*val
    sc=abs(A[1][1]) if abs(A[1][1])>1e-6 else 1
    print(p,cls.get(p),' '.join('%d%d:%.4f'%(aa,bb,abs(A[aa][bb])) for aa in range(3) for bb in range(3)),flush=True)
    if RAW: print('RAW',p,repr([[A[aa][bb] for bb in range(3)] for aa in range(3)]),flush=True)
