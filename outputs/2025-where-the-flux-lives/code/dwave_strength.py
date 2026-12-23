"""Mesons with j=3/2 reached from the axial dd cloud by local three-quark operators. Checks of extra-third.md, section 4.

Run: python3 code/dwave_strength.py      (NumPy and SciPy, ten seconds)

Quarks and antiquark are Dirac particles in a scalar potential m + sigma r and a vector potential -a/r around the static source.
psi = (f(r) Omega_kappa, i g(r) Omega_-kappa).  Operators eta_S = (u^T C gamma5 d) d and eta_P = (u^T C d) gamma5 d, integrated over
space.  r is the ratio of axial to scalar strength, rho_J the strength of j=3/2 relative to the direct antiquark state.
"""

import numpy as np
from scipy.special import spherical_jn, sph_harm_y

one, sigma = np.eye(2), [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
gamma = [np.kron(np.diag([1, -1]), one).astype(complex)] + [np.kron(np.array([[0, 1], [-1, 0]]), s) for s in sigma]
gamma5, charge = 1j * gamma[0] @ gamma[1] @ gamma[2] @ gamma[3], 1j * gamma[2] @ gamma[0]


def omega(l, j, m, theta, phi):
    """spin-angle function <l m-s 1/2 s|j m> Y_l"""
    out = np.zeros(np.shape(theta) + (2,), complex)
    for k, s in enumerate((.5, -.5)):
        ml = int(round(m - s))
        if abs(ml) <= l:
            a, b = np.sqrt((l + .5 + 2 * s * m) / (2 * l + 1)), np.sqrt((l + .5 - 2 * s * m) / (2 * l + 1))
            out[..., k] = (a if j == l + .5 else -2 * s * b) * sph_harm_y(l, ml, theta, phi)
    return out


def angular(kappa, m, theta, phi):
    j, l = abs(kappa) - .5, kappa if kappa > 0 else -kappa - 1
    return omega(l, j, m, theta, phi), omega(l - 1 if kappa > 0 else l + 1, j, m, theta, phi)


# 0. signs: free massless waves with g from g = -+ j must solve alpha.p psi = k psi
def free_wave(kappa, m, x, k=1.3):
    r = np.linalg.norm(x)
    up, low = angular(kappa, m, np.arccos(x[2] / r), np.arctan2(x[1], x[0]))
    l = kappa if kappa > 0 else -kappa - 1
    return np.r_[spherical_jn(l, k * r) * up, 1j * np.sign(kappa) * spherical_jn(l - 1 if kappa > 0 else l + 1, k * r) * low]


for kappa, m in ((-1, .5), (2, .5), (2, -1.5)):
    x, h = np.array([.7, -.4, .9]), 1e-5
    grad = [(free_wave(kappa, m, x + h * e) - free_wave(kappa, m, x - h * e)) / (2 * h) for e in np.eye(3)]
    lhs = -1j * sum(gamma[0] @ gamma[i + 1] @ grad[i] for i in range(3))
    assert np.allclose(lhs, 1.3 * free_wave(kappa, m, x), atol=1e-8)


# 1. bound states, all trial energies in parallel
def bound(kappa, m, tension, a, radius=14., n=700):
    r = np.linspace(1e-4, radius, n + 1)
    h, match, power = r[1] - r[0], int(.2 * n), np.sqrt(kappa ** 2 - a ** 2)

    def slope(x, y, E):
        M, V = m + tension * x, -a / x
        return np.array([-kappa * y[0] / x + (E + M - V) * y[1], kappa * y[1] / x - (E - M - V) * y[0]])

    def march(x, y, E, steps, d, keep=False):
        path = [y]
        for _ in range(steps):
            k1 = slope(x, y, E)
            k2 = slope(x + d / 2, y + d / 2 * k1, E)
            k3 = slope(x + d / 2, y + d / 2 * k2, E)
            y, x = y + d / 6 * (k1 + 2 * k2 + 2 * k3 + slope(x + d, y + d * k3, E)), x + d
            if keep:
                path.append(y)
        return np.array(path) if keep else y

    def start(E):
        x = r[0]
        if a:
            return np.array([np.ones_like(E), np.full_like(E, (power + kappa) / a)]) * x ** power
        if kappa < 0:
            return np.array([np.full_like(E, x ** -kappa), -(E - m) * x ** (1 - kappa) / (1 - 2 * kappa)])
        return np.array([(E + m) * x ** (kappa + 1) / (2 * kappa + 1), np.full_like(E, x ** kappa)])

    def mismatch(E):
        y, z = march(r[0], start(E), E, match, h), march(r[-1], np.array([np.ones_like(E), -np.ones_like(E)]) * 1e-30, E, n - match, -h)
        return y[0] * z[1] - y[1] * z[0]

    E = np.linspace(.05, 2.6, 60)
    for _ in range(5):
        w = mismatch(E)
        i = np.flatnonzero(np.sign(w[1:]) != np.sign(w[:-1]))[0]                       # lowest root
        E = np.linspace(E[i], E[i + 1], 24)
    E = E[12:13]
    y, z = march(r[0], start(E), E, match, h, True)[..., 0], march(r[-1], np.array([[1.], [-1.]]) * 1e-30, E, n - match, -h, True)[::-1, :, 0]
    psi = np.vstack([y, z[1:] * (y[-1, 0] / z[0, 0])])
    weight = np.full(n + 1, h)
    weight[[0, -1]] /= 2
    f, g = psi[:, 0] / r, psi[:, 1] / r
    norm = np.sqrt(weight @ (r ** 2 * (f ** 2 + g ** 2)))
    return E[0], r, weight * r ** 2, f / norm, g / norm


# 2. amplitudes of both operators from the clouds A (dd, J=1, M=-1) and T ([ud], J=0) into an antiquark state
node, w_theta = np.polynomial.legendre.leggauss(8)
azimuth = np.arange(12) * 2 * np.pi / 12
theta, phi = np.meshgrid(np.arccos(node), azimuth, indexing="ij")
w_angle = w_theta[:, None] * np.ones(12) * 2 * np.pi / 12


def orbital(kappa, m, f, g):
    up, low = angular(kappa, m, theta, phi)
    return np.concatenate([f[:, None, None, None] * up, 1j * g[:, None, None, None] * low], axis=-1)


def amplitudes(quark, state, kappa, weight):
    """arrays [m][operator][component] for A and T"""
    q = {s: orbital(-1, s, *quark) for s in (.5, -.5)}
    pair = lambda a, M, b: np.einsum("...a,ab,...b->...", a, M, b)
    space = lambda density, M, spinor: np.einsum("r,tp,rtp,ab,rtpb->a", weight, w_angle, density, M, spinor)
    A, T = {}, {}
    for m in np.arange(-(abs(kappa) - .5), abs(kappa)):
        v = np.einsum("ab,...b->...a", 1j * gamma[2], orbital(kappa, m, *state).conj())   # negative-energy solution
        A[m], T[m] = [], []
        for M, N in ((charge @ gamma5, np.eye(4)), (charge, gamma5)):
            A[m].append(2 * space(pair(v, M, q[-.5]), N, q[-.5]))
            T[m].append(space(pair(q[.5], M, q[-.5]) - pair(q[-.5], M, q[.5]), N, v)
                        + space(pair(q[.5], M, v), N, q[-.5]) - space(pair(q[-.5], M, v), N, q[.5]))
        A[m], T[m] = np.array(A[m]), np.array(T[m])
    return A, T


if __name__ == "__main__":
    print("free Dirac waves solved for kappa = -1 and 2: signs of the lower components fixed")
    largest = lambda table, c: max((x[:, c] for x in table.values()), key=np.linalg.norm)
    mix = np.linspace(0, np.pi, 40001)
    combine = lambda x: np.cos(mix) * x[0] + np.sin(mix) * x[1]
    print("m, sigma(quark), sigma(antiquark), a | energies S1/2 D3/2 P1/2 P3/2")
    worst = 0
    for m, tq, ta, a in ((0., .18, .18, 0.), (.3, .18, .18, 0.), (0., .09, .18, 0.), (0., .18, .18, .4), (.3, .12, .18, .4)):
        _, r, weight, f, g = bound(-1, m, tq, a)
        level = {}
        for name, kappa in (("S1/2", -1), ("D3/2", 2), ("P1/2", 1), ("P3/2", -2)):
            e, _, _, fs, gs = bound(kappa, m, ta, a)
            level[name] = (e, *amplitudes((f, g), (fs, gs), kappa, weight))
        print((m, tq, ta, a), "|", " ".join("%.3f" % level[n][0] for n in level))
        for direct, extra, c in (("S1/2", "D3/2", 3), ("P1/2", "P3/2", 1)):       # component of the charge with definite parity
            axial, scalar, other = largest(level[direct][1], c), largest(level[direct][2], c), largest(level[extra][1], c)
            ratio = 9 / 4 * abs(combine(axial)) ** 2 / abs(combine(scalar)) ** 2   # Clebsch factors 2/3 of spin and isospin
            rho = 2 * abs(combine(other)) ** 2 / abs(combine(axial)) ** 2          # factors 1/3 against 2/3
            r_P, rho_P = 9 / 4 * abs(axial[1] / scalar[1]) ** 2, 2 * abs(other[1] / axial[1]) ** 2
            r_S = 9 / 4 * abs(axial[0] / scalar[0]) ** 2
            at_three = [round(float(rho[i]), 4) for i in range(40000) if (ratio[i] - 3) * (ratio[i + 1] - 3) < 0]
            print("   direct state %s: eta_S r = %.3f; eta_P r = %.6f, rho_J = %.3g; largest rho_J for r >= 1: %.4f; rho_J at r = 3: %s"
                  % (direct, r_S, r_P, rho_P, rho[ratio >= 1].max(), at_three))
            if direct == "S1/2":
                same, mixed = ratio[10000], ratio[30000]                           # eta_S + eta_P: three equal chiralities; eta_S - eta_P: mixed
                print("      three quarks of one chirality: r = %.2f, rho_J = %.4f; mixed chirality: r = %.2f, rho_J = %.4f" % (same, rho[10000], mixed, rho[30000]))
                assert same < 0.7 and mixed > 1.9
                assert abs(r_P - 9) < 1e-9 and rho_P < 1e-20
                worst = max(worst, rho[ratio >= 1].max())
            else:
                assert abs(r_P - 1) < 1e-9 and rho_P > 1
    print("ground-state parity: largest rho_J of the D wave for r >= 1: %.4f" % worst)
    assert worst < 0.01
    print("all assertions hold")
