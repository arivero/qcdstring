"""Six-mode check of the static spinor response identity in endpoint-quartet.md.

Only NumPy is needed. The shell represents the graded algebra, without gauge
links. Integrate the breaking matrix elements by resolving the Hamiltonian.
Use independent finite differences of the actual eigenvalues for the slopes.
"""
from itertools import permutations

import numpy as np


def creator(j):
    op = np.zeros((64, 64), complex)
    for k in range(64):
        if not (k >> j) & 1:
            op[k + (1 << j), k] = (-1) ** (k % (1 << j)).bit_count()
    return op


def expect(f, op, i):
    return np.vdot(f, op @ i)


def projection(v):
    return np.outer(v, v.conj())


def comm(a, b):
    return a @ b - b @ a


def check(z, target, atol=1e-11):
    np.testing.assert_allclose(z, target, atol=atol, rtol=0)


def sign(p):
    return (-1) ** sum(y > z for i, y in enumerate(p) for z in p[i+1:])


def static_tensor(alpha):
    """Canonical coefficients of (4), before Gauss projection, in units sqrt(mu)."""
    out = {}
    for colour in permutations(range(3)):
        for flavour in permutations(range(3)):
            for spin in permutations(range(2)):
                legs = tuple(zip(colour, flavour, (*spin, alpha), (1, 1, -1)))
                weight = sign(colour) * sign(flavour) * sign(spin) * sign(legs)
                key = tuple(sorted(legs))
                out[key] = out.get(key, 0) + weight
    assert len(out) == 36 and sum(v**2 for v in out.values()) == 144
    assert all(sum(leg[-1] for leg in k) == 1 for k in out)
    return out


id64 = np.eye(64, dtype=complex)
x = id64[:, 0]
c, d, b1, d1, b2, d2 = map(creator, range(6))
nc, nd, nb1, nd1, nb2, nd2 = (z @ z.T for z in (c, d, b1, d1, b2, d2))
w1, w2 = b1 @ d1, b2 @ d2
q1, q2 = (z @ (w1 + w2) / np.sqrt(2) for z in (c, d))
top = id64[:, -1]
check(q1 @ q2 @ x, top)
check(q1 @ q2 + q2 @ q1, 0)
check(q1 @ x, (c @ w1 @ x + c @ w2 @ x) / np.sqrt(2))
# Contact with three elementary annihilators fixes the coefficient independently.
p = c.T @ q1 + q1 @ c.T
p = comm(b1.T, p)
check(d1.T @ p + p @ d1.T, id64 / np.sqrt(2))
v0 = (nb1 + nd1 - nb2 - nd2) / 2 + (nc + nd) / 5


def trial(tangent, splitting=(1., 3., 8.), extra=0., phase=0.):
    ex, ea, ed = splitting
    cs = np.cos(np.arctan(tangent))
    sn = np.sin(np.arctan(tangent)) * np.exp(1j * phase)
    a, b = [z @ (cs * w1 + sn * w2) @ x for z in (c, d)]
    upper = [z @ (-sn.conjugate() * w1 + cs * w2) @ x for z in (c, d)]
    h = 16 * id64.copy()
    for energy, vec in zip((ex, ea, ea, ed, ea + 4, ea + 4),
                           (x, a, b, top, *upper)):
        h += (energy - 16) * projection(vec)
    e, u = np.linalg.eigh(h)
    v = v0 + extra * (nc @ nd)
    b1op, b2op = comm(h, q1), comm(h, q2)
    w = comm(v, q2)

    def integral(energy):
        # The shifted breaking has zero elastic projection. The external
        # charge and spin sectors annihilate lower off-sector eigenvectors.
        use = e > energy + 1e-8
        return (u[:, use] / (e[use] - energy)) @ u[:, use].conj().T

    def external(f, ef, i, ei):
        shifted = b2op - (ef - ei) * q2
        return expect(f, v @ integral(ef) @ shifted
                      + shifted @ integral(ei) @ v, i)

    qd, qx = expect(top, q1, b), expect(a, q1, x)
    check(expect(top, q2, a), -qd)
    check(expect(b, q2, x), qx)
    j = expect(top, q1 @ w + w @ q1, x)
    check(j, -extra)
    outer = qd * external(b, ea, x, ex) + qx * external(top, ed, a, ea)
    diff = expect(top, (b1op - (ed - ea) * q1) @ integral(ea) @ w
                  - w @ integral(ea) @ (b1op - (ea - ex) * q1), x)
    predicted = (outer - j - diff) / (qd * qx)

    def levels(lam):
        energies = np.linalg.eigvalsh(h + lam * v)
        return sum(energies[np.argmin(abs(energies - en))] * sign
                   for en, sign in ((ed, 1), (ex, 1), (ea, -2)))

    if len(set(splitting)) == 3:
        step = 1e-5
        observed = (levels(step) - levels(-step)) / (2 * step)
        check(predicted, observed, 1e-7)
    else:
        # Project onto the fixed particle-number sectors at degeneracy.
        observed = expect(top, v, top) + expect(x, v, x) - 2 * expect(a, v, a)
        check(predicted, observed)
    if tangent == .5 and phase == 0:
        check(abs(qx) ** 2, .9)
        check(abs(qd) ** 2, .9)
        check(outer, -12/25)
        check(diff, .6 + extra / 10)
        check(predicted, -1.2 + extra)
    if tangent == 1 and phase == 0 and ex == ea == ed:
        band = sum(map(projection, (x, a, b, top)))
        for left, right in ((q1, q1), (q1, q2), (q2, q2)):
            check(comm(h, left) @ band, 0)
            check(comm(h, left.T) @ band, 0)
            check((left @ right.T + right.T @ left) @ band,
                  band if left is right else 0)
        check(predicted, 0)
    # Both orders on A1. The reverse order reaches X, the direct order
    # can reach the top. Each double derivative is a breaking norm.
    for charge in (q1, q2, q1.T, q2.T):
        gaps = e - ea
        weights = abs(u.conj().T @ charge @ a) ** 2
        breaks = abs(u.conj().T @ comm(h, charge) @ a) ** 2
        check(gaps ** 2 * weights, breaks)
    # Check the two opposite endpoint jumps integrated against t+1,
    # including the difference of the two propagation energies.
    for charge, f, ef, i, ei in ((q1, top, ed, b, ea), (q1.T, b, ea, top, ed)):
        time = .75
        nodes, weights = np.polynomial.legendre.leggauss(16)
        t = (nodes + 1) * (time / 2)
        kernel = np.exp(-(time - t) * ef - t * ei)
        amp = expect(f, charge, i)
        bulk = expect(f, comm(h, charge), i)
        ends = amp * (np.exp(-time * ef) - (time + 1) * np.exp(-time * ei))
        check((time / 2) * np.dot(weights, kernel * ((1+t) * bulk + amp)) + ends, 0)
    print(f"tan={tangent:g} phase={phase:g} |q|²={abs(qx)**2:.8f} "
          f"J={j.real:+.8f} I={diff.real:+.8f} external={outer.real:+.8f} "
          f"Xi={predicted.real:+.8f} observed={observed.real:+.8f}")


if __name__ == "__main__":
    assert static_tensor(0).keys().isdisjoint(static_tensor(1))
    trial(1, (2., 2., 2.))
    trial(.5)
    trial(.5, extra=1/3)
    trial(.75, phase=.38)
