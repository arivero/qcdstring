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
