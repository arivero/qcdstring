"""Strength summed over all energies, for one and for both time orders. Checks of extra-third.md, section 7.

Run: python3 code/total_strength.py      (NumPy and SciPy, fifteen seconds, the potentials run in parallel)

1. {Q,Q+} of a cubic form in fermions has no term with six fields.
2. The part with two fields in a sea of density 1/2 + kappa gamma0: its form on the three operators, exactly, for both parities.
3. Both orders: removal of the two quarks of the cloud at one point, all components of the third field. It vanishes for no operator.
   Least distance from the algebra on the antiquark cloud, a number that depends on no potential and no kappa.
4. One order: a quark is removed and two free antiquarks are created, strength C omega^3 / 48 pi^2.
5. The transition [ud] -> anti-s with s in place of the last d.
C and the totals carry the polarization (j3, I3) of the cloud; Clebsch factors separate the channels (j, I).
"""

from itertools import permutations
from multiprocessing import Pool

import dwave_strength as dw                                                        # sets the number of threads first
import numpy as np
from dwave_strength import OPERATORS, POTENTIALS, SUPERCURRENT, amplitudes, bound, gamma, largest, orbital, w_angle

sign = lambda p: np.linalg.det(np.eye(3)[list(p)])
levi = np.zeros((3, 3, 3))
for p in permutations(range(3)):
    levi[p] = sign(p)
alternate = lambda O: sum(sign(p) * O.transpose(p) for p in permutations(range(3)))
velocity = [gamma[0] @ gamma[i + 1] for i in range(3)]
polarizations = [(f, s) for f in (0, 1) for s in (.5, -.5)]                        # flavour (u, d) and spin of both quarks


def identity():
    n, rng = 5, np.random.default_rng(1)
    ladder = []
    for i in range(n):
        M = np.eye(1)
        for j in range(n):
            M = np.kron(M, np.diag([1., -1.]) if j < i else np.array([[0., 1.], [0., 0.]]) if j == i else np.eye(2))
        ladder.append(M)
    A = alternate(rng.normal(size=(n,) * 3) + 1j * rng.normal(size=(n,) * 3))
    index = range(n)
    Q = sum(A[i, j, k] * ladder[i] @ ladder[j] @ ladder[k] for i in index for j in index for k in index) / 6
    B, D = np.einsum("abc,dbc->ad", A, A.conj()), np.einsum("abc,ade->bcde", A, A.conj())
    right = np.eye(2 ** n) * np.sum(abs(A) ** 2) / 6
    right = right - .5 * sum(B[i, j] * ladder[j].T @ ladder[i] for i in index for j in index)
    right = right + .25 * sum(D[b, c, d, e] * ladder[d].T @ ladder[e].T @ ladder[c] @ ladder[b] for b in index for c in index for d in index for e in index)
    assert np.allclose(Q @ Q.conj().T + Q.conj().T @ Q, right)
    print("anticommutator of a cubic form: constant, one-body and two-body terms only")


def operator(M, N, component):
    """fields psi with flavour (u, d), colour and Dirac index; component 3 of the charge has the parity of the ground state, 1 the opposite one"""
    O = np.zeros((2, 3, 4) * 3, complex)
    O[0, :, :, 1, :, :, 1, :, :] = np.einsum("abc,xy,z->axbycz", levi, M, N[component])
    return alternate(O.reshape(24, 24, 24))


def tensors(component=3):
    return [operator(M, N, component) for M, N in OPERATORS]


def two_field_part(component):
    """psi+ (1 -+ gamma0)(a + b Sigma3) psi for each flavour: matrices a_u, a_d, b_u, b_d on the three operators, in units of <qbar q>"""
    E, contraction = tensors(component), np.kron(np.eye(6), gamma[0] / 12)
    K = np.array([[np.einsum("ABC,BY,ZYC->ZA", y, contraction, x.conj(), optimize=True) for y in E] for x in E])
    K = np.einsum("xyfcagcb->xyfagb", K.reshape(3, 3, 2, 3, 4, 2, 3, 4)) / 3
    spin, parity = np.kron(np.eye(2), np.diag([1., -1.])), gamma[0].real if component == 3 else -gamma[0].real
    a, b = [], []
    for f in (0, 1):
        a.append(np.einsum("xyaa->xy", K[:, :, f, :, f, :]).real / 4)
        b.append(np.einsum("xyab,ab->xy", K[:, :, f, :, f, :], spin).real / 4)
        assert np.allclose(K[:, :, f, :, f, :], sum(np.multiply.outer(c, (np.eye(4) - parity) @ S) for c, S in ((a[f], np.eye(4)), (b[f], spin))))
    return (*a, *b)


def removal(E, terms, phi):
    """removal of both quarks of the cloud sum c eps_abe q+_{f1 s1 a} q+_{f2 s2 b} / 2 at every point, third field open"""
    out = []
    for A in E:
        T, V = A.reshape(2, 3, 4, 2, 3, 4, 24), 0
        for c, f1, s1, f2, s2 in terms:
            left = np.einsum("axbyK,ab->xyK", T[f1][:, :, f2], levi[:, :, 2]).reshape(16, 24)
            V = V + c / 2 * np.einsum("px,py->pxy", phi[s1], phi[s2]).reshape(-1, 16) @ left
        out.append(V)
    return out


def one_order(E, flavour, spin, quark, weight):
    """C for a pair of quarks with this flavour and spin: average of the projectors on antiquark waves with opposite momenta"""
    phi = orbital(-1, spin, *quark)
    density = np.einsum("r,tp,rtpa,rtpb->ab", weight, w_angle, phi, phi.conj())
    occupied = np.zeros((2, 2))
    occupied[flavour, flavour] = 1
    B = [np.einsum("Abc,AZ->Zbc", A, np.kron(np.kron(occupied, np.eye(3) * 2 / 3), density)) for A in E]

    def pair(G):
        G = np.kron(np.eye(6), G)
        W = [np.einsum("Zbc,bB,cC->ZBC", x, G, G, optimize=True) for x in B]
        return np.array([[np.sum(y * x.conj()) for y in W] for x in E]).real

    return .125 * (pair(np.eye(4)) - sum(pair(v) for v in velocity) / 3)


def antiquark_deviation(a_u, a_d, b_u, b_d):
    """least distance of the four values on the antiquark cloud from the plane (C, C - 2g, C + 2g, C), relative to their norm"""
    order = [a_d - b_d, a_d + b_d, a_u - b_u, a_u + b_u]                            # (J3, I3) = (+,+), (-,+), (+,-), (-,-)
    rng = np.random.default_rng(11)
    c = rng.normal(size=(400000, 3)) + 1j * rng.normal(size=(400000, 3))
    v = np.array([np.einsum("ni,ij,nj->n", c.conj(), M, c, optimize=True).real for M in order])
    square = (v ** 2).sum(0)
    return np.sqrt((square - v.sum(0) ** 2 / 4 - (v[2] - v[1]) ** 2 / 2) / square).min()


def channels(t):
    """reduced strengths (j, I) from the four polarizations t[flavour, spin]; the neutral charge has j3 = +1/2 and I3 = +1/2"""
    s33 = t[0, .5]
    s13, s31 = 1.5 * (t[0, -.5] - s33 / 3), 1.5 * (t[1, .5] - s33 / 3)
    return 2.25 * (t[1, -.5] - 2 / 9 * (s13 + s31) - s33 / 9), s13, s31, s33


def work(potential):
    m, tq, ta, a = potential
    _, r, weight, f, g = bound(-1, m, tq, a)
    _, _, _, fs, gs = bound(-1, m, ta, a)
    _, _, _, fd, gd = bound(2, m, ta, a)
    axial, scalar = amplitudes((f, g), (fs, gs), -1, weight)
    orbital_wave, _ = amplitudes((f, g), (fd, gd), 2, weight)
    out = {"direct": largest(axial, 3), "singlet": largest(scalar, 3), "dwave": largest(orbital_wave, 3)}
    out["lowest"] = np.array([sum(abs(x[:, 3] @ c) ** 2 for x in axial.values()) for c in (np.array([0, 1, 0]), SUPERCURRENT)])
    q = {s: orbital(-1, s, f, g) for s in (.5, -.5)}
    k = max(scalar, key=lambda k: np.linalg.norm(scalar[k][:, 3]))
    v = np.einsum("ab,...b->...a", 1j * gamma[2], orbital(-1, k, fs, gs).conj())
    pair = lambda x, M, y, N: np.einsum("r,tp,rtpa,ab,rtpb,c,rtpc->", weight, w_angle, x, M, y, N[3], v, optimize=True)
    out["strange"] = np.array([pair(q[.5], M, q[-.5], N) - pair(q[-.5], M, q[.5], N) for M, N in OPERATORS])
    phi, measure = {s: q[s].reshape(-1, 4) for s in q}, (weight[:, None, None] * w_angle[None]).ravel()
    form = lambda V: np.array([[np.einsum("p,pk,pk->", measure, x.conj(), y) for y in V] for x in V])
    for component in (3, 1):
        E = tensors(component)
        values = {x: form(removal(E, [(1, *x, *x)], phi)) for x in polarizations}
        assert max(abs(x.imag).max() for x in values.values()) < 1e-12 and max(abs(values[0, s]).max() for s in (.5, -.5)) < 1e-15   # zero on uu
        out["least", component] = np.linalg.eigvalsh(values[1, .5] + values[1, -.5])[[0, -1]]
        if component == 3:
            out["both"] = {x: values[x].real for x in values}
            out["both scalar"] = form(removal(E, [(1, 0, .5, 1, -.5), (-1, 0, -.5, 1, .5)], phi)).real
            out["one"] = {x: one_order(E, *x, (f, g), weight) for x in polarizations}
    return out


if __name__ == "__main__":
    identity()
    for component in (3, 1):
        a_u, a_d, b_u, b_d = two_field_part(component)
        assert np.allclose(b_u, a_u / 3) and np.allclose(b_u + b_d, a_u - a_d)     # used in the theorem: the value is x (1-sigma)(1-tau) + y (1+sigma/3)(1+tau/3)
        least, exact = antiquark_deviation(a_u, a_d, b_u, b_d), 12 ** -.5                # minimum over the ratio of the two forms
        assert exact <= least < exact + .001
        if component == 3:
            print("distance from the algebra on the antiquark cloud: at least %.4f of the norm of its values (exact 1/sqrt(12) = %.4f)" % (least, exact))
            print("12 a_u =", np.round(12 * a_u).astype(int).tolist(), " 12 a_d =", np.round(12 * a_d).astype(int).tolist())
    with Pool(len(POTENTIALS)) as pool:
        results = pool.map(work, POTENTIALS)
    angle = np.linspace(0, np.pi, 40001)
    circle = np.array([np.cos(angle), np.sin(angle), 0 * angle])
    low, crossing_I, totals = [], [], {}
    print("m, sigma(quark), sigma(antiquark), a | operator | rho_I, rho_J at 0.65 GeV | rho_I = 1, rho_J = 1 at GeV | both orders: rho_J, r | anti-s/anti-d")
    for potential, x in zip(POTENTIALS, results):
        square = lambda y, c: abs(y @ c) ** 2
        ratio = 9 / 4 * square(x["direct"], circle) / square(x["singlet"], circle)
        cases = [("eta_P", np.array([0, 1, 0])), ("eta_V", SUPERCURRENT), ("one chirality", np.array([1, 1, 0]))]
        cases += [(str(R), circle[:, i]) for R in (3, 1) for i in np.flatnonzero((ratio[1:] - R) * (ratio[:-1] - R) < 0)]
        for label, c in cases:
            value = lambda forms: {y: c @ forms[y] @ c for y in forms}
            norm = 9 / 4 * square(x["direct"], c) * 48 * np.pi ** 2                 # reduced direct strength
            _, c13, c31, _ = channels(value(x["one"]))
            both, scalar_total = value(x["both"]), c @ x["both scalar"] @ c
            t11, t13, t31, t33 = channels(both)
            assert abs(t13) + abs(t33) < 1e-12 * t11                                # no isospin 3/2 in the sum of both orders
            row = (c13 * .65 ** 3 / norm, c31 * .65 ** 3 / norm, (norm / c13) ** (1 / 3), (norm / c31) ** (1 / 3), t31 / t11, t11 / scalar_total,
                   square(x["strange"], c) / square(x["singlet"], c))
            print(potential, "|", label, "| %.3f %.3f | %.1f %.1f | %.3f %.2f | %.3f" % row)
            if label in ("eta_P", "3"):
                low.append(row[0]), crossing_I.append(row[2])
            totals.setdefault(label, []).append(row)
            if label == "eta_P":
                assert row[4] < 1e-12 and abs(row[5] - 9) < 1e-9 and row[6] < 1e-20
                assert abs(both[1, -.5] / scalar_total - 4) < 1e-9 and both[1, .5] < 1e-12 * both[1, -.5]
                share = x["lowest"][0] / both[1, -.5]
                print("   eta_P: share of the ground state of the antiquark in the sum of both orders %.2f" % share)
                assert .3 < share < .65
        _, i32, _, _ = channels(x["one"])
        largest_i32 = np.linalg.eigvalsh(i32)[-1] * .65 ** 3 / (48 * np.pi ** 2 * 9 / 4 * x["direct"][1] ** 2)
        amplitudes_ = np.array([x["direct"], x["singlet"], x["dwave"]])
        tuned = []
        for s in (1, -1):
            for t in (1, -1):                                                       # r = 3 and rho_J = 1 on the lowest mesons
                c = np.linalg.solve(amplitudes_, [2 / np.sqrt(3), s, t * np.sqrt(2 / 3)])
                tuned.append(square(x["direct"], c / np.linalg.norm(c)) / x["direct"][1] ** 2)
        totals.setdefault("isospin 3/2", []).append(largest_i32), totals.setdefault("tuned", []).extend(tuned)
        for component in (3, 1):
            assert x["least", component][0] > 1e-3 * x["least", component][1]       # both quarks of dd are removed by every operator
        totals.setdefault("least", []).append(min(x["least", c][0] / x["least", c][1] for c in (3, 1)))
    span = lambda label, k: "%.3f to %.3f" % (min(y[k] for y in totals[label]), max(y[k] for y in totals[label]))
    print("eta_V: rho_I and rho_J at 0.65 GeV %s and %s, rho_I = 1 at %s GeV, both orders rho_J %s, r %s, anti-s/anti-d %s"
          % tuple(span("eta_V", k) for k in (0, 1, 2, 4, 5, 6)))
    print("one chirality: rho_I and rho_J at 0.65 GeV %s and %s, rho_I = 1 at %s GeV, both orders rho_J %s, r %s, anti-s/anti-d %s"
          % tuple(span("one chirality", k) for k in (0, 1, 2, 4, 5, 6)))
    print("r = 3 and 9: rho_I at 0.65 GeV at most %.3f; rho_I = 1 between %.1f and %.1f GeV" % (max(low), min(crossing_I), max(crossing_I)))
    print("both orders: rho_J at most %.3f at r = 3 and %.3f at r = 1" % (max(y[4] for y in totals["3"]), max(y[4] for y in totals["1"])))
    print("all operators, unit norm, in units of the direct strength of eta_P: isospin 3/2 up to 0.65 GeV at most %.3f to %.3f"
          % (min(totals["isospin 3/2"]), max(totals["isospin 3/2"])))
    print("   operators with r = 3 and rho_J = 1 on the lowest mesons: direct strength %.3f to %.3f" % (min(totals["tuned"]), max(totals["tuned"])))
    print("removal of both quarks of dd: least over largest eigenvalue at least %.4f, both parities" % min(totals["least"]))
    assert max(low) < .05 and min(crossing_I) > 1.8 and max(y[4] for y in totals["3"]) < .06
    print("all assertions hold")
