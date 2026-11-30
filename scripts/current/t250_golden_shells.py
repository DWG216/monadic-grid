"""t250: Sabra shell model with golden shells k_n = phi^n; 3D type (second invariant weights (-phi)^n, the reversing mode) against 2D type (weights phi^(2n) = k_n^2, the advancing mode squared); unforced."""
import numpy as np
from scipy.integrate import solve_ivp
phi = (1 + 5**0.5)/2; N = 26; n = np.arange(N); k = phi**n
TYPES = {'3D': (1.0, -1/phi**2, -1/phi), '2D': (1.0, -(1 + 1/phi**2), 1/phi**2)}
def rhs_factory(a, b, c, nu):
    kp = np.concatenate([k, [phi**N, phi**(N+1)]]); km = np.concatenate([[phi**-2, phi**-1], k])
    def rhs(t, y):
        u = y[:N] + 1j*y[N:]
        U = np.concatenate([[0, 0], u, [0, 0]])                 # U[j+2] = u_j
        up2 = U[4:]; up1 = U[3:-1]; um1 = U[1:-3]; um2 = U[:-4]
        du = 1j*(a*kp[1:N+1]*up2*np.conj(up1) + b*k*up1*np.conj(um1) - c*km[1:N+1]*um1*um2) - nu*k**2*u
        return np.concatenate([du.real, du.imag])
    return rhs
rng = np.random.default_rng(250)
u0 = np.zeros(N, complex); u0[:4] = np.exp(2j*np.pi*rng.random(4))
y0 = np.concatenate([u0.real, u0.imag])
def E(u): return np.sum(abs(u)**2)
def Q(u, z): return np.sum(z**n*abs(u)**2)
def Om(u): return np.sum(k**2*abs(u)**2)
res = {}
if __name__ == "__main__":
    # P1 inviscid invariants
    p1 = True
    for name, (a, b, c) in TYPES.items():
        z = a/c
        s = solve_ivp(rhs_factory(a, b, c, 0.0), (0, 2), y0, rtol=1e-11, atol=1e-13, method='DOP853', dense_output=False, t_eval=np.linspace(0, 2, 201))
        U = s.y[:N].T + 1j*s.y[N:].T
        e = np.array([E(u) for u in U]); q = np.array([Q(u, z) for u in U])
        de = np.max(abs(e - e[0]))/abs(e[0]); dq = np.max(abs(q - q[0]))/max(abs(q[0]), 1e-30)
        print(f'P1 {name}: z = a/c = {z:.6f}; energy drift {de:.2e}; second-invariant drift {dq:.2e}')
        p1 &= de < 1e-6 and dq < 1e-6
    # viscous runs
    out = {}
    for name, (a, b, c) in TYPES.items():
        ts = np.linspace(0, 40, 4001)
        s = solve_ivp(rhs_factory(a, b, c, 1e-7), (0, 40), y0, rtol=1e-9, atol=1e-12, method='RK45', t_eval=ts)
        U = s.y[:N].T + 1j*s.y[N:].T
        om = np.array([Om(u) for u in U]); en = np.array([E(u) for u in U]); cen = np.array([np.sum(n*abs(u)**2)/E(u) for u in U])
        out[name] = dict(t=s.t, U=U, om=om, en=en, cen=cen, status=s.status)
        print(f'{name}: solver status {s.status}, t reached {s.t[-1]:.2f}; enstrophy max/initial {om.max()/om[0]:.3f} at t = {s.t[om.argmax()]:.2f}; energy final/initial {en[-1]/en[0]:.4f}; mean shell {cen[0]:.2f} to {cen[-1]:.2f}')
    D3, D2 = out['3D'], out['2D']
    ip = D3['om'].argmax(); tp = D3['t'][ip]
    i2 = np.searchsorted(D2['t'], tp)
    p2 = D2['om'].max()/D2['om'][0] <= 1.0001
    p3 = D3['om'].max()/D3['om'][0] > 100
    p4 = D3['cen'][ip] > D3['cen'][0] and D2['cen'][i2] < D2['cen'][0]
    up = D3['U'][ip]; hi = n > 10
    Hhi = np.sum((-phi)**n[hi]*abs(up[hi])**2); Shi = np.sum(phi**n[hi]*abs(up[hi])**2)
    p5 = abs(Hhi)/Shi < 0.1
    print(f'P4: 3D mean shell {D3["cen"][0]:.2f} to {D3["cen"][ip]:.2f} at the peak; 2D {D2["cen"][0]:.2f} to {D2["cen"][i2]:.2f}')
    print(f'P5: shells above 10 at the 3D peak: helicity {Hhi:.3e}, scale sum phi^n|u|^2 {Shi:.3e}, ratio {abs(Hhi)/Shi:.4f}')
    print('spectrum at the 3D peak, log10 |u_n|^2:', np.round(np.log10(abs(up)**2 + 1e-300), 1).tolist())
    print('SCORES  P1', p1, ' P2', p2, ' P3', p3, ' P4', p4, ' P5', p5)
    np.savez('t250_series.npz', t3=D3['t'], om3=D3['om'], t2=D2['t'], om2=D2['om'], cen3=D3['cen'], cen2=D2['cen'])
