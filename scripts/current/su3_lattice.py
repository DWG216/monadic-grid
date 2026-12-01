"""SU(3) lattice gauge theory in 4D: Wilson action with optional 't Hooft twist factors per plaquette, Cabibbo-Marinari heat bath (Creutz SU(2) sampling), vectorised with numpy."""
import numpy as np
Z3 = np.exp(2j*np.pi/3)
SUB = [(0, 1), (1, 2), (0, 2)]
def sh(A, mu, s): return np.roll(A, -s, axis=mu)
def dag(M): return np.conj(np.swapaxes(M, -1, -2))
def reunit(U):
    a = U[..., 0, :]; a = a/np.linalg.norm(a, axis=-1, keepdims=True)
    b = U[..., 1, :] - np.sum(np.conj(a)*U[..., 1, :], -1, keepdims=True)*a; b = b/np.linalg.norm(b, axis=-1, keepdims=True)
    c = np.conj(np.cross(a, b))
    return np.stack([a, b, c], -2)
class Lattice:
    def __init__(self, L, beta, seed=0, twist=None):
        if L % 2: raise ValueError('L must be even: the two-colour checkerboard update is wrong on odd periodic lattices (t263, §436)')
        self.L, self.beta = L, beta; self.rng = np.random.default_rng(seed)
        self.U = np.broadcast_to(np.eye(3, dtype=complex), (4, L, L, L, L, 3, 3)).copy()
        self.T = {(m, n): np.ones((L,)*4, complex) for m in range(4) for n in range(m+1, 4)}   # factor on plaquette (m,n), m < n
        if twist: self.set_twist(twist)
        self.par = np.indices((L,)*4).sum(0) % 2
    def set_twist(self, tw):
        # tw: dict plane -> (mask, factor) ; factor multiplies P_mn on masked sites
        for pl, (mask, fac) in tw.items():
            self.T[pl] = np.where(mask, fac, 1.0 + 0j)
    def tw(self, m, n): return self.T[(m, n)] if m < n else np.conj(self.T[(n, m)])
    def staple(self, mu):
        U = self.U; A = np.zeros(U.shape[1:], complex)
        for nu in range(4):
            if nu == mu: continue
            up = sh(U[nu], mu, 1) @ dag(sh(U[mu], nu, 1)) @ dag(U[nu])
            A += self.tw(mu, nu)[..., None, None]*up
            dn = dag(sh(sh(U[nu], mu, 1), nu, -1)) @ dag(sh(U[mu], nu, -1)) @ sh(U[nu], nu, -1)
            A += np.conj(sh(self.tw(mu, nu), nu, -1))[..., None, None]*dn
        return A
    def plaq(self, m, n):
        U = self.U
        return U[m] @ sh(U[n], m, 1) @ dag(sh(U[m], n, 1)) @ dag(U[n])
    def mean_plaq(self):
        return np.mean([np.real(np.trace(self.plaq(m, n), axis1=-2, axis2=-1)).mean()/3 for m in range(4) for n in range(m+1, 4)])
    def su2_heatbath(self, a):
        # sample y0 with density ~ sqrt(1-y0^2) exp(a y0) (Creutz), vectorised
        n = a.shape[0]; y0 = np.empty(n); todo = np.arange(n)
        while todo.size:
            aa = a[todo]; u1 = self.rng.random(todo.size); u2 = self.rng.random(todo.size)
            e = np.exp(-2*aa); x = 1 + np.log(u1*(1 - e) + e)/aa
            ok = u2 < np.sqrt(np.clip(1 - x*x, 0, 1))
            y0[todo[ok]] = x[ok]; todo = todo[~ok]
        r = np.sqrt(np.clip(1 - y0*y0, 0, 1)); v = self.rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1, keepdims=True); v *= r[:, None]
        return np.stack([np.stack([y0 + 1j*v[:, 2], v[:, 1] + 1j*v[:, 0]], -1), np.stack([-v[:, 1] + 1j*v[:, 0], y0 - 1j*v[:, 2]], -1)], -2)
    def update_dir(self, mu, p):
        sel = self.par == p
        A = self.staple(mu)[sel]; Um = self.U[mu][sel]
        for (i, j) in SUB:
            W = Um @ A
            a_ = (W[:, i, i] + np.conj(W[:, j, j]))/2; b_ = (W[:, i, j] - np.conj(W[:, j, i]))/2
            k = np.sqrt(np.abs(a_)**2 + np.abs(b_)**2) + 1e-300
            q = np.stack([np.stack([a_, b_], -1), np.stack([-np.conj(b_), np.conj(a_)], -1)], -2)/k[:, None, None]
            y = self.su2_heatbath(2*self.beta*k/3)
            r = y @ dag(q)
            R = np.broadcast_to(np.eye(3, dtype=complex), Um.shape).copy()
            R[:, i, i] = r[:, 0, 0]; R[:, i, j] = r[:, 0, 1]; R[:, j, i] = r[:, 1, 0]; R[:, j, j] = r[:, 1, 1]
            Um = R @ Um
        self.U[mu][sel] = Um
    def sweep(self):
        for mu in range(4):
            for p in (0, 1): self.update_dir(mu, p)
        self.U = reunit(self.U)
if __name__ == '__main__':
    import time, sys
    for beta in (5.7, 6.0):
        lat = Lattice(4, beta, seed=1); t0 = time.time(); vals = []
        for s in range(150):
            lat.sweep()
            if s >= 50: vals.append(lat.mean_plaq())
        print(f'beta {beta}: <P> = {np.mean(vals):.4f} +- {np.std(vals)/np.sqrt(len(vals)/5):.4f}; {(time.time()-t0)/150:.3f} s/sweep at L=4', flush=True)
