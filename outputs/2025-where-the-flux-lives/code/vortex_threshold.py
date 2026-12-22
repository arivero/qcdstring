"""Localized and threshold modes of the five-flavour vortex with charges (2,2,-1,-1,-1). Checks of vortex-threshold.md."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import solve_banded
from scipy.special import j1, y1

EULER = np.euler_gamma
n = np.array([2.0, 2.0, -1.0])                                             # charges of the condensed flavours


def exponents(wind):
    """Large-distance powers of q_f (colour a) and qtilde_f (colour a) for the extra flavours of charge -1; wind = condensed flavour that winds."""
    # q_c ~ r^(w_c - n_c p - s_c), s_1 + s_2 + s_3 = 0, all condensed fields constant at infinity
    w = np.eye(3)[wind]
    p = w.sum() / n.sum()
    s = w - n * p
    return -(-1) * p - s, (-1) * p + s


def flux(k):
    """Units of flux seen by q_f in colours 1, 2, 3 and by qtilde_f, for windings k of the condensed flavours."""
    q, qt = sum(kk * np.array(exponents(w)) for w, kk in enumerate(k))
    return -q, -qt


for k in ((0, 0, 1), (1, 0, 0), (0, 0, 2), (2, 0, 0), (1, 0, 1), (1, 1, 0)):
    fq, ft = flux(k)
    bound = int(sum(max(0, round(x) - 1) for x in np.r_[fq, ft]))
    print("windings %s: flux of q %s, of qtilde %s, normalizable modes per extra flavour: %d" % (k, np.round(fq).astype(int), np.round(ft).astype(int), bound))
    assert bound == {(0, 0, 1): 0, (1, 0, 0): 0, (1, 1, 0): 0, (0, 0, 2): 3, (2, 0, 0): 1, (1, 0, 1): 1}[k]
q, qt = exponents(2)
assert np.allclose(q, [1, 1, -1]) and np.allclose(qt, [-1, -1, 1])
q, qt = exponents(0)
assert np.allclose(q, [0, 1, 0]) and np.allclose(qt, [0, -1, 0])


def profiles(alpha=1.0, beta=1.0, R=30.0, N=24000):
    """BPS profiles for winding (0,0,1): L_c = log |q_c|^2/v^2, L_1 = L_2. Newton iteration on a radial grid, l3 = L_3 - log r^2/(1+r^2)."""
    r = (np.arange(N) + 0.5) * R / N
    h = R / N
    base = np.log(r * r / (1 + r * r))
    src = 4 / (1 + r * r) ** 2                                             # minus the laplacian of base away from zero
    far = np.array([0.0, np.log1p(1 / (R + h / 2) ** 2)])                  # both condensates at their vacuum values outside
    y = np.zeros((2, N))
    lap = np.zeros((3, N))
    lap[0, 1:] = (r[:-1] + h / 2) / (r[:-1] * h * h)
    lap[2, :-1] = (r[1:] - h / 2) / (r[1:] * h * h)
    lap[1] = -((r + h / 2) + (r - h / 2)) / (r * h * h)
    lap[1, 0] = -(r[0] + h / 2) / (r[0] * h * h)
    for it in range(60):
        e1, e3 = np.exp(y[0]), np.exp(y[1] + base)
        D1, S = 4 * e1 - e3 - 3, 2 * e1 + e3
        F1 = 2 * (2 * alpha * D1 + beta * (e1 - S / 3))
        F3 = 2 * (-alpha * D1 + beta * (e3 - S / 3))
        J = np.array([[2 * (8 * alpha + beta / 3) * e1, 2 * (-2 * alpha - beta / 3) * e3], [2 * (-4 * alpha - 2 * beta / 3) * e1, 2 * (alpha + 2 * beta / 3) * e3]])
        ab = np.zeros((5, 2 * N))                                          # interleaved unknowns
        for c in range(2):
            ab[2, c::2] = lap[1] - J[c, c]
            ab[0, 2 + c::2] = lap[0, 1:]
            ab[4, c:-2:2] = lap[2, :-1]
        ab[1, 1::2] = -J[0, 1]
        ab[3, 0::2] = -J[1, 0]
        apply = lambda v: lap[1] * v + np.r_[lap[0, 1:] * v[1:], 0] + np.r_[0, lap[2, :-1] * v[:-1]]
        res = np.array([apply(y[0]) - F1, apply(y[1]) - src - F3])
        res[:, -1] += (r[-1] + h / 2) / (r[-1] * h * h) * far
        step = solve_banded((2, 2), ab, -res.T.ravel()).reshape(N, 2).T
        y += step
        if np.abs(step).max() < 1e-11:
            break
    return r, np.exp((y[1] + base) / 2), np.exp(y[0] / 2)


r, phi, chi = profiles()
print("profiles: phi(R) = %.6f, chi(R) = %.6f, chi(0) = %.4f" % (phi[-1], chi[-1], chi[0]))
h = r[1] - r[0]


def core(f):
    """Core length from int f^2 r dr = log(R/rho) for f -> 1/r."""
    R = r[-1] + h / 2
    return R * np.exp(-np.sum(f * f * r) * h)


for name, f in (("x: phi/r", phi / r), ("Y: chi phi/r", chi * phi / r)):
    rho = core(f)
    a = -r * np.gradient(np.log(f), r)
    ia = lambda s: np.interp(s, r, a, left=0, right=1)
    pot = a * a / r ** 2 - np.gradient(a, r) / r
    U = lambda s: np.interp(s, r, pot, left=pot[1], right=0) if s < r[-3] else 1 / s ** 2
    out = []
    for k in (0.1, 0.03, 0.01):
        s = solve_ivp(lambda s, y: [y[1], -y[1] / s + (U(s) - k * k) * y[0]], (r[1], 25.0), [f[1], np.gradient(f, r)[1]], rtol=1e-9, atol=1e-12, max_step=0.05)
        v, d = s.y[0, -1], s.y[1, -1]
        X = 25.0 * k
        dJ, dN = k * (np.real(j1(X + 1e-5) - j1(X - 1e-5)) / 2e-5), k * ((y1(X + 1e-5) - y1(X - 1e-5)) / 2e-5)
        W = j1(X) * dN - dJ * y1(X)
        ak, bk = (v * dN - d * y1(X)) / W, (d * j1(X) - v * dJ) / W
        out.append((k, (ak * ak + bk * bk) / k ** 2, np.log(2 * np.exp(-EULER) / (k * rho)) ** 2 + np.pi ** 2 / 4))
    print(name, " rho = %.2f inverse vector masses, residue for L/rho = 10^2, 10^3, 10^6: %s" % (np.sqrt(2) * rho, " ".join("%.3f" % (1 / np.log(x)) for x in (1e2, 1e3, 1e6))))
    for k, num, th in out:
        print("   k = %.2f: (a^2+b^2)/k^2 = %.3f, formula %.3f" % (k, num, th))
    assert abs(out[-1][1] / out[-1][2] - 1) < 2e-3
print("all assertions hold")
