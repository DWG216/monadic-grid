"""t315 P3 (rented machine, PARI): BSD-predicted height of the second generator at 68743 and 86131, with a calibration at p = 19 where ellrank finds both generators."""
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(8*10**9)
def curve(p): return pari(f'ellinit([0,0,0,0,-432*{p}^2])')
t0 = time.time()
E = curve(19); ar = pari.ellanalyticrank(E); c = pari.ellbsd(E)
rk = pari.ellrank(E); L = rk[3]
reg = pari.matdet(pari.ellheightmatrix(E, L)) if len(L) >= 2 else None
print(f'p 19: analytic rank {ar[0]}, first nonzero derivative {float(ar[1]):.10f}, ellbsd {float(c):.10f}, ellrank {rk[0]}..{rk[1]}, points {L}', flush=True)
if reg is not None:
    print(f'   regulator of found points {float(reg):.10f}; derivative/(2 c reg) = {float(ar[1]/(2*c*reg)):.6f}; derivative/(c reg) = {float(ar[1]/(c*reg)):.6f}', flush=True)
for p, x in ((68743, '824916/49'), (86131, '1033572/49')):
    E = curve(p); ts = time.time()
    xx = pari(x); y2 = xx**3 - 432*p*p; y = pari.sqrt(y2) if pari.issquare(y2) else None
    P = [xx, pari.sqrtint(pari.numerator(y2))/pari.sqrtint(pari.denominator(y2))]
    assert pari.ellisoncurve(E, P)
    hP = pari.ellheight(E, P)
    ar = pari.ellanalyticrank(E); c = pari.ellbsd(E)
    print(f'p {p}: analytic rank {ar[0]}, first nonzero derivative {float(ar[1]):.10f}, ellbsd {float(c):.10f}, h(P) {float(hP):.6f}, {time.time() - ts:.0f} s', flush=True)
    for f, name in ((2, 'derivative/2'), (1, 'derivative')):
        R = ar[1]/f/c
        print(f'   if L^(r)/r! = {name}: regulator {float(R):.4f}, second generator height in [{float(R/hP):.2f}, {float(R/hP + hP/4):.2f}] with Sha = 1; /9 if |Sha| = 9', flush=True)
print(f'total {time.time() - t0:.0f} s')
