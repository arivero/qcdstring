"""Metric of the CP^2 of the unit vortex with charges (2,2,-1), and the second chirality of its localized fermions
with an adjoint mass mu. Checks of sections 5 and 6 of vortex-threshold.md. Units v = g = 1, xi = sum of the charges."""
import numpy as np
from scipy.integrate import quad, solve_bvp

N0 = (2, 2, -1)


def profiles(e2, wind, n=N0):
    """|q_f|^2(r) for one unit of winding in flavour `wind`: lap log|q_f|^2 = 2[n_f e^2 (sum n|q|^2 - xi) + (|q_f|^2 - mean)/2]."""
    n = np.array(n, float)
    mass = np.linalg.eigvals([[2*(e2*n[f]*n[h] + 0.5*((f == h) - 1/3)) for h in range(3)] for f in range(3)]).real
    lo, hi = np.sqrt(mass.min()), np.sqrt(mass.max())
    R, a = max(16/lo, 16.0), 1e-3/hi

    def rhs(r, y):
        q = np.exp(y[:3]); q[wind] *= r**2
        lap = 2*(n[:, None]*e2*((n[:, None]*q).sum(0) - n.sum()) + 0.5*(q - q.mean(0)))
        return np.vstack([y[3:], lap - y[3:]/r])

    end = np.array([-2*np.log(R) if f == wind else 0.0 for f in range(3)])
    r = np.concatenate([np.geomspace(a, 0.3/hi, 60), np.linspace(0.3/hi, R, 700)[1:]])
    y = np.zeros((6, r.size)); y[wind] = -np.log(r**2 + 1/lo**2); y[3 + wind] = -2*r/(r**2 + 1/lo**2)
    s = solve_bvp(rhs, lambda ya, yb: np.r_[ya[3:], yb[:3] - end], r, y, tol=1e-8, max_nodes=200000)
    assert s.success
    rp = min(R, 25.0)

    def q2(x):
        x = np.asarray(x, float); z = np.minimum(x, rp); q = np.exp(s.sol(z)[:3]); q[wind] = q[wind]*z**2
        return np.where(x < rp, q, 1.0)
    return q2, a


def zero_mode_factor(q, r, A, B, n=N0):
    """f^2 for the component colour B, flavour A at the vortex of flavour A: D_zbar f = 0."""
    return q[B]*(r**2/q.prod(0))**((n[B] - n[A])/sum(n))


def inertia(e2, A, B, n=N0):
    """Coefficient of the metric at the winding of A in the direction of B: 2 pi int r f^2 alpha dr."""
    q2, a = profiles(e2, A, n); R = 40.0

    def rhs(r, y):
        q = q2(r); f2 = zero_mode_factor(q, r, A, B, n)
        return np.vstack([y[1]*q[A]/(r*f2), r*f2*y[0], r*f2*y[0]])
    r = np.concatenate([np.geomspace(a, 0.3, 80), np.linspace(0.3, R, 900)[1:]])
    y = np.zeros((3, r.size)); y[0] = np.exp(-r)
    s = solve_bvp(rhs, lambda ya, yb: np.array([ya[0] - 1, yb[0], ya[2]]), r, y, tol=1e-8, max_nodes=300000)
    assert s.success
    return 2*np.pi*s.y[2, -1], s, q2


def second_chirality(q2, a, A, B, mu):
    """The normalizable solution of the four radial equations. Residues at the string of the two quark components and m_L."""
    mL = np.sqrt(1 + mu*mu/4) - mu/2; R = 14/mL

    def fs(r):
        q = q2(r); f1 = zero_mode_factor(q, r, A, B); return f1, q[A]*q[B]/(r**2*f1), f1*r**2/q[A]

    def rhs(r, y):
        u, l, w, k = y; f1, f2, G = fs(r)
        return np.vstack([r*l/G, r*f1*u + mu*G*k, G*k, f2*w + mu*l/G - k/r])
    f1a, f2a, Ga = [x.item() for x in fs(np.array([a]))]; f1R, f2R, _ = [x.item() for x in fs(np.array([R]))]
    r = np.concatenate([np.geomspace(a, 0.2, 60), np.geomspace(0.2, R, 900)[1:]])
    for sg in (1.0, -1.0):
        bc = lambda ya, yb: np.array([ya[3] - a/2*(f2a*ya[2] + mu*ya[1]/Ga), np.sqrt(f1a)*ya[0] + sg*np.sqrt(f2a)*ya[2] - 1, np.sqrt(f1R)*yb[0], np.sqrt(f2R)*yb[2]])
        d = np.exp(-mL*r); y0 = np.vstack([d/np.sqrt(f1a), -0.1*d, sg*0.1*d/np.sqrt(f2a), 0*r])
        s = solve_bvp(rhs, bc, r, y0, tol=1e-6, max_nodes=60000)
        if s.success:
            break
    assert s.success
    x = np.concatenate([np.geomspace(a, 0.2, 400), np.geomspace(0.2, R, 6000)[1:]]); u, l, w, k = s.sol(x); f1, f2, G = fs(x)
    norm = 2*np.pi*np.trapezoid(x*(f1*u*u + f2*w*w + l*l/G + G*k*k), x)
    return f1a*u[0]**2/norm, f2a*w[0]**2/norm, mL


print("Metric. Size of the CP^2 and product of the coefficients at the windings of d and u, in units of (4 pi/g^2) and its square")
r0 = 4*np.pi
g0, s, q = inertia(1/3, 2, 0, (1, 1, 1)); gi, _, _ = inertia(1/3, 0, 2, (1, 1, 1)); x = np.array([0.5, 1.0, 2.0, 4.0])
assert abs(g0*gi/r0**2 - 1) < 1e-4 and np.allclose(s.sol(x)[0], 1 - q(x)[2]/q(x)[0], atol=1e-5)
print("  equal charges: product %.5f, alpha = 1 - phi^2/chi^2 confirmed" % (g0*gi/r0**2))
for e2, known in ((0.1, 2.308), (1/3, 2.924), (1.0, 3.286), (3.0, 3.455)):
    g0, _, qd = inertia(e2, 2, 0); gi, _, qu = inertia(e2, 0, 2)
    size = np.pi*quad(lambda r: r*(qu(r)[2] - qd(r)[2]), 1e-3, 24, limit=500)[0]/r0
    print("  e^2/g^2 = %.3f: size %.5f, product %.3f" % (e2, size, g0*gi/r0**2))
    assert abs(size - 1) < 1e-4 and abs(g0*gi/r0**2 - known) < 2e-3

print("Second chirality at e^2 = g^2/3: residue at the string in units of g^2 v^2")
mus = (0.0, 1.0, 3.0, 10.0, 30.0); print("  mu/gv                      " + "".join("%9.0f" % m for m in mus) + "   heavy limit")
for A, B, comp, name in ((2, 0, 1, "winding d, mode u "), (0, 1, 1, "winding u, mode u'"), (0, 2, 0, "winding u, mode d ")):
    q2, a = profiles(1/3, A); res = [second_chirality(q2, a, A, B, m) for m in mus]
    F = lambda r: np.sqrt((zero_mode_factor(q2(r), r, A, B) if comp == 0 else q2(r)[A]*q2(r)[B]/(r**2*zero_mode_factor(q2(r), r, A, B))))
    F0 = float(F(a))
    if A == 2:
        norm = 2*np.pi*(quad(lambda r: r*F(r)**2, a, 24, limit=400)[0] + 0.5/24**2); lim = "%.4f" % (F0**2/norm)
        assert abs(res[-1][1]/(F0**2/norm) - 1) < 0.02
    else:
        rho = 24*np.exp(-quad(lambda r: r*F(r)**2, a, 24, limit=400)[0]); law = F0**2/(2*np.pi*np.log(2*np.exp(-np.euler_gamma)/(res[-1][2]*rho)))
        lim = "logarithm, rho = %.2f, %.4f at the last mass" % (rho, law); assert abs(res[-1][comp]/law - 1) < 5e-3
    print("  " + name + ", boson %.3f" % res[0][0]); assert abs(res[0][0] - {(2, 0): 0.0443, (0, 1): 0.1069, (0, 2): 0.1363}[A, B]) < 1e-3
    print("  " + name + ", component %s" % ("I " if comp == 0 else "II") + "".join("%9.4f" % z[comp] for z in res) + "   " + lim)
print("all assertions hold")
