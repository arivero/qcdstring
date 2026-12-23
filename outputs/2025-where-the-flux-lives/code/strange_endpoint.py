"""Fractions of one endpoint current between isoscalar mesons and strange decuplet baryons. Checks of strange-endpoint.md."""
import numpy as np

rng = np.random.default_rng(3)
unit = lambda v: v / np.linalg.norm(v)


def rows(a, b):
    """Amplitudes to the Xi* and the Omega; a, b are the singlet and octet amplitudes of any number of radial copies."""
    a, b = np.atleast_1d(a).astype(complex), np.atleast_1d(b).astype(complex)
    return np.concatenate([a, -b]), np.concatenate([a, -2 * b])


def best(X, O):
    """Largest mean fraction for two orthogonal parents, from the pair that spans the plane of the two rows."""
    x, o = unit(X), unit(O)
    c = abs(np.vdot(o, x))
    w, v = np.linalg.eigh(np.outer(x, x.conj()) - np.outer(o, o.conj()))
    p1, p2 = v[:, -1], v[:, 0]
    F = (abs(np.vdot(p1, x)) ** 2 + abs(np.vdot(p2, o)) ** 2) / 2
    assert abs(F - (1 + np.sqrt(max(0, 1 - c * c))) / 2) < 1e-9
    return F, c


top = 0
for _ in range(4000):
    n = rng.integers(1, 8)
    a, b = (rng.normal(size=n) + 1j * rng.normal(size=n) for _ in range(2))
    X, O = rows(a, b * np.exp(rng.normal()))
    F, c = best(X, O)
    SX, SO = np.linalg.norm(X) ** 2, np.linalg.norm(O) ** 2
    assert abs(abs(np.vdot(O, X)) - (2 * SX + SO) / 3) < 1e-9 * SO and SX <= SO * (1 + 1e-12) <= 4 * SX * (1 + 1e-9)
    top = max(top, F)
    q, _ = np.linalg.qr(rng.normal(size=(2 * n, 2)) + 1j * rng.normal(size=(2 * n, 2)))       # arbitrary orthonormal parents
    assert (abs(np.vdot(q[:, 0], X)) ** 2 / SX + abs(np.vdot(q[:, 1], O)) ** 2 / SO) / 2 <= F + 1e-9
assert top <= 2 / 3 + 1e-9
print("up to seven radial copies: largest mean fraction %.6f" % top)

# quark lines: a = sqrt(2) b; ideally mixed parents
X, O = rows(np.sqrt(2), 1)
strange, light = np.array([1 / np.sqrt(3), -2 / np.sqrt(6)]), np.array([np.sqrt(2 / 3), 1 / np.sqrt(3)])
part = lambda row, p: abs(row @ p) ** 2 / np.linalg.norm(row) ** 2
print("quark lines: Xi* from s sbar %.4f, from light pairs %.4f; Omega %.4f, %.4f" % (part(X, strange), part(X, light), part(O, strange), part(O, light)))
print("fractions: s sbar to Xi* and light to Omega %.4f, the reverse %.4f" % ((part(X, strange) + part(O, light)) / 2, (part(X, light) + part(O, strange)) / 2))
assert abs(best(X, O)[0] - 2 / 3) < 1e-9

# two radial copies of s sbar with a flavour-blind endpoint: parallel rows
f = unit(rng.normal(size=2))
for t in rng.uniform(0, np.pi, 5):
    p1, p2 = np.array([np.cos(t), np.sin(t)]), np.array([-np.sin(t), np.cos(t)])
    assert abs(((p1 @ f) ** 2 + (p2 @ f) ** 2) / 2 - 0.5) < 1e-12
print("two radial copies of s sbar: mean fraction 1/2")

# size of the breaking, and the octet current in the octet parent channel of the Xi*
theta0 = np.arccos(2 * np.sqrt(2) / 3)
for F in (0.8, 0.9, 1.0):
    theta = np.arcsin(2 * F - 1)
    print("mean fraction %.1f: relative change of each row at least %.2f" % (F, np.sin((theta - theta0) / 2)))
d = 2.0                                                                                       # in units of b at the quark-line point
assert abs(np.vdot(O, X + np.array([0, d]))) < 1e-12
print("octet current for a complete selection: d = %.1f b" % d)

# every flavour structure with a spectator at the other end: mean fraction <= (1 + sin(alpha)^2)/2
strange_part = X + np.array([0, d])
assert abs(strange_part @ strange) < 1e-12                       # d = 2b removes sbar -> s d and leaves dbar -> s s
for alpha in (0.0, np.radians(9), 0.4):
    top = 0.0
    for _ in range(20000):
        r = rng.normal(size=3) + 1j * rng.normal(size=3)         # radial overlaps, three levels
        r[1:] *= rng.random() ** 3
        c1, c2 = rng.normal(size=2) + 1j * rng.normal(size=2)
        if rng.random() < 0.5:                                   # include the direction that is best for the selection
            c1, c2 = np.cos(alpha), np.sin(alpha)
        x, o = np.r_[c1 * r, c2 * r], np.r_[r, 0 * r]
        x, o = x / np.linalg.norm(x), o / np.linalg.norm(o)
        p1 = np.zeros(6)
        p1[0], p1[3] = np.cos(alpha), np.sin(alpha)
        top = max(top, (abs(p1 @ x) ** 2 + 1 - abs(p1 @ o) ** 2) / 2)
    bound = (1 + np.sin(alpha) ** 2) / 2
    assert top <= bound + 1e-12 and top > bound - 0.01
    print("light admixture %.3f rad: largest mean fraction %.4f, bound %.4f" % (alpha, top, bound))

# radial overlaps with flavour breaking: P-wave tensor mesons to S-wave quark-diquark states, operator with one derivative
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import spherical_jn
SIZE, NB = 18.0, 50                                              # GeV^-1, Bessel functions in a sphere
node, weight = np.polynomial.legendre.leggauss(300)
rad, weight = SIZE * (node + 1) / 2, weight * SIZE / 2
wave = [np.arange(1, NB + 1) * np.pi / SIZE,
        np.array([brentq(lambda z: spherical_jn(1, z), (n + .5) * np.pi - 1, (n + .5) * np.pi + .5) for n in range(1, NB + 1)]) / SIZE]
bessel = [np.array([spherical_jn(l, q * rad) for q in wave[l]]).T for l in (0, 1)]
size = [np.sqrt((weight * rad**2) @ b**2) for b in bessel]
bessel = [b / n for b, n in zip(bessel, size)]
# d/dr + 2/r turns j1(kr) into k j0(kr)
derivative = np.array([q * spherical_jn(0, q * rad) for q in wave[1]]).T / size[1]
matrix = bessel[0].T @ ((weight * rad**2)[:, None] * derivative)


def levels(l, m1, m2, sigma, a, relativistic):
    k = wave[l]
    kinetic = np.sqrt(k**2 + m1**2) + np.sqrt(k**2 + m2**2) if relativistic else k**2 * (1 / m1 + 1 / m2) / 2
    v = (weight * rad**2 * (sigma * rad - 4 * a / (3 * rad)))[:, None] * bessel[l]
    return eigh(np.diag(kinetic) + bessel[l].T @ v)[1]


def shares(baryon, meson):
    amplitude = (baryon.T @ matrix @ meson)[0]
    return amplitude**2 / (amplitude @ amplitude)


alpha, largest, top = np.radians(9), 0.0, 0.0
for relativistic in (True, False):
    for ms, mq, msd, mss in ((.50, .33, 1.069, 1.203), (.419, .22, .95, 1.10), (.55, .33, .90, 1.10)):
        for sigma, a in ((.18, 0.), (.18, .4), (.15, .3)):
            args = (sigma, a, relativistic)
            strange_pair, light_pair = levels(1, ms, ms, *args), levels(1, mq, mq, *args)
            rx, ro = shares(levels(0, ms, msd, *args), strange_pair), shares(levels(0, ms, mss, *args), strange_pair)
            rl = shares(levels(0, mq, mss, *args), light_pair)
            bound = (1 + np.cos(alpha)**2 * (rx[0] - ro[0]) + np.sin(alpha)**2 * rl[0]) / 2
            largest, top = max(largest, abs(rx[0] - ro[0])), max(top, bound)
            if relativistic and ms == .50 and sigma == .18:
                x1 = (np.sqrt(8 / 9 * rx[0]) * np.cos(alpha) + np.sqrt(rl[0] / 9) * np.sin(alpha))**2
                print("alpha_s %.1f: shares %.3f %.3f %.3f, bound %.3f; decuplet current: Xi* %.2f %.2f, Omega %.2f %.2f"
                      % (a, rx[0], ro[0], rl[0], bound, x1, 8 / 9 * rx[1], np.cos(alpha)**2 * ro[0], ro[1]))
print("largest difference of the shares %.3f, largest bound %.3f" % (largest, top))
assert largest < 0.035 and top < 0.53
print("all checks passed")
