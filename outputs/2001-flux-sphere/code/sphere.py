"""Fixed integral flux in the leading D3 action. Run from the paper folder."""
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre, roots_chebyu, eval_legendre
from scipy.optimize import minimize_scalar


class Brane:
    """Axially symmetric displacements and a smooth angular gauge potential."""

    def __init__(self, kappa, order=32, jmax=4):
        self.z, wt = roots_legendre(order)
        self.w = wt / 2
        self.k = kappa
        self.d = 1 - self.z**2
        j = np.arange(jmax+1)[:, None]
        Y = np.sqrt(2*j+1) * eval_legendre(j, self.z)
        deriv = np.zeros_like(Y)
        deriv[1:] = j[1:]*(np.sqrt(2*j[1:]+1)*eval_legendre(j[:-1], self.z)
                             - self.z*Y[1:])/self.d
        self.Y, self.dY = Y, deriv
        self.A = -self.d*deriv[1:]/np.sqrt(j[1:]*(j[1:]+1))
        self.dA = np.sqrt(j[1:]*(j[1:]+1))*Y[1:]
        self.n = jmax+1
        self.basis = np.eye(2*jmax+1)
        self.blank = np.zeros(2*jmax+1)
        # Uniform orientation of a unit vector n on S3.
        self.t, weight = roots_chebyu(16)
        self.av = weight/weight.sum()

    def density(self, q, v):
        psi = self.k+q[:self.n]@self.Y
        psiz, psit = q[:self.n]@self.dY, v[:self.n]@self.Y
        sin, cos = np.sin(psi), np.cos(psi)
        M = np.zeros((len(self.z), 3, 3))
        M[:, 0, 0] = -1+psit**2
        M[:, 1, 1] = sin**2/self.d + psiz**2
        M[:, 2, 2] = sin**2*self.d
        M[:, 0, 1] = M[:, 1, 0] = psit*psiz
        M[:, 1, 2] = psi-sin*cos-self.k + q[self.n:]@self.dA
        M[:, 0, 2] = v[self.n:]@self.A
        M[:, 2, :2] = -M[:, :2, 2]
        return np.sqrt(-np.linalg.det(M)), cos, sin

    def equilibrium(self):
        def energy(psi):
            q = (psi-self.k)*self.basis[0]
            return self.density(q, self.blank)[0]@self.w
        opt = minimize_scalar(energy, bounds=(0, np.pi), method="bounded",
                              options={"xatol": 1.e-13})
        assert opt.success
        return opt.x, opt.fun

    def strain(self, q):
        d, c, s = self.density(q, self.blank)
        t = self.t[:, None]
        x = t*c + np.sqrt(1-t*t)*s*self.z
        f = np.array([x, (2/np.sqrt(3))*(x*x-.25)])
        return (f*d) @ self.w / self.tension

    def hessian(self, h, kinetic=False):
        def energy(x):
            if kinetic:
                d = -self.density(self.blank, x)[0]
            else:
                d = self.density(x, self.blank)[0]
            return d@self.w/self.tension
        mat = np.zeros((len(self.basis),)*2)
        for i, u in enumerate(self.basis):
            for j, v in enumerate(self.basis[:i+1]):
                a, b = h*(u+v), h*(u-v)
                mat[i, j] = mat[j, i] = (energy(a)+energy(-a)-energy(b)-energy(-b))/(4*h*h)
        return mat

    def solve(self, h):
        self.tension = self.density(self.blank, self.blank)[0]@self.w
        V = self.hessian(h)
        K = self.hessian(h, kinetic=True)
        eigen, P = eigh(V, K)
        grad = np.stack([(self.strain(h*u)-self.strain(-h*u))/(2*h)
                         for u in self.basis], axis=-1)
        modes = grad@P
        groups = [0, 2, 6, 12, 20, 30]
        res = np.array([((modes[:, :, abs(eigen-M)<.01]**2).sum(axis=2)@self.av)
                        for M in groups])
        assert abs(res.sum(axis=0)-(modes**2).sum(axis=2)@self.av).max() < 1.e-11
        # A unit change of centre in the direction of z has chi=z.
        motion = P[:, 0] / (np.sqrt(3)*P[1, 0])
        inertia = motion@K@motion
        q0 = self.strain(self.blank)
        return eigen, inertia, q0**2@self.av, res, motion


def predicted(k):
    u = np.cos(k)**2
    v = 1-u
    elastic = np.array([u/4, (4*u-1)**2/108])
    C = np.array([[3*u/4, 2*(4*u-1)**2/27],
                  [v/4, 4*v*u/3],
                  [0, 4*v*v/27], [0, 0], [0, 0], [0, 0]])
    return elastic, C


def record(x):
    print(" ".join(f"{z:.10f}" for z in x))


def run():
    print("charge, fitted latitude and tension, slow weights, "
          "gradient strengths at 0,2,6,12,20,30 by mass group")
    for frac in [1/6, 1/4, 1/3, .5, 2/3, .8]:
        b = Brane(np.pi*frac)
        fitted = b.equilibrium()
        e, I, w, res, motion = b.solve(5e-5)
        el, C = predicted(b.k)
        print(f"k/N={frac:.10f}")
        record(fitted)
        print("slow"); record(w)
        print("eigenvalues"); record(e)
        print("inertia",f"{I:.10f}","flux/displacement", f"{np.sqrt(2)*motion[b.n]/motion[1]:.10f}")
        print("dipole"); record(res[:, 0])
        print("quadrupole"); record(res[:, 1])
        assert abs(fitted[0]-b.k)<2.e-7 and abs(fitted[1]-np.sin(b.k))<1.e-11
        assert np.max(abs(el-w))<1.e-12
        assert abs(I-1)<8e-6 and np.max(abs(res-C))<8e-6
    print("1/3: order, step, max mass^2, inertia, strength errors")
    for order in [16, 32, 64]:
        b = Brane(np.pi/3, order)
        for h in [1e-3, 2e-4, 5e-5, 1e-5]:
            e, I, w, res, motion = b.solve(h)
            ref = np.array([0,2,2,6,6,12,12,20,30])
            print(order, f"{h:.1e}", f"{max(abs(e-ref)):.3e}",
                  f"{abs(I-1):.3e}", f"{np.max(abs(predicted(b.k)[1]-res)):.3e}")


if __name__ == "__main__":
    run()
