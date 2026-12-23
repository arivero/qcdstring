"""Strength summed over all energies, for one and for both time orders. Checks of extra-third.md, section 7.

Run: python3 code/total_strength.py      (NumPy and SciPy, half a minute)

1. {Q,Q+} of a cubic form in fermions has no term with six fields.
2. Both orders: removal of the two quarks of the cloud at one point, all components of the third field.
3. One order: a quark is removed and two free antiquarks are created, strength C omega^3 / 48 pi^2.
4. The transition [ud] -> anti-s with eta_S -> (u^T C gamma5 d) s and eta_P -> (u^T C d) gamma5 s.
5. A quark condensate in the sum of both orders, and the relations of the static algebra on the polarizations of the axial cloud.
C and the totals carry the polarization (j3, I3) of the cloud; Clebsch factors separate the channels (j, I).
"""

from itertools import permutations

import numpy as np

from dwave_strength import amplitudes, angular, bound, charge, gamma, gamma5, orbital, w_angle

sign = lambda p: np.linalg.det(np.eye(3)[list(p)])
levi = np.zeros((3, 3, 3))
for p in permutations(range(3)):
    levi[p] = sign(p)
alternate = lambda O: sum(sign(p) * O.transpose(p) for p in permutations(range(3)))

# 1. the operator identity on five fermion modes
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


# 2. and 3. fields psi with flavour (u, d), colour and Dirac index; component 3 of the charge has the parity of the ground state
def operator(M, N):
    O = np.zeros((2, 3, 4) * 3, complex)
    O[0, :, :, 1, :, :, 1, :, :] = np.einsum("abc,xy,z->axbycz", levi, M, N[3])
    return alternate(O.reshape(24, 24, 24))


eta_S, eta_P = operator(charge @ gamma5, np.eye(4)), operator(charge, gamma5)
velocity = [gamma[0] @ gamma[i + 1] for i in range(3)]


def one_order(A, flavour, spin, quark, weight):
    """C for a pair of quarks with this flavour and spin: average of the projectors on antiquark waves with opposite momenta"""
    phi = orbital(-1, spin, *quark)
    density = np.einsum("r,tp,rtpa,rtpb->ab", weight, w_angle, phi, phi.conj())
    occupied = np.zeros((2, 2))
    occupied[flavour, flavour] = 1
    B = np.einsum("Abc,AZ->Zbc", A, np.kron(np.kron(occupied, np.eye(3) * 2 / 3), density))
    pair = lambda G: np.einsum("Zbc,bB,cC,ZBC->", B, np.kron(np.eye(6), G), np.kron(np.eye(6), G), A.conj(), optimize=True).real
    return .125 * (pair(np.eye(4)) - sum(pair(v) for v in velocity) / 3)


def both_orders(A, terms, quark, weight):
    """valence value of {Q,Q+}; the cloud is a sum of c eps_abe q+_{f1 s1 a} q+_{f2 s2 b} / 2"""
    phi = {s: orbital(-1, s, *quark).reshape(-1, 4) for s in (.5, -.5)}
    measure, T, V = (weight[:, None, None] * w_angle[None]).ravel(), A.reshape(2, 3, 4, 2, 3, 4, 24), 0
    for c, f1, s1, f2, s2 in terms:
        left = np.einsum("axbyK,ab->xyK", T[f1][:, :, f2], levi[:, :, 2]).reshape(16, 24)
        V = V + c / 2 * np.einsum("px,py->pxy", phi[s1], phi[s2]).reshape(-1, 16) @ left
    return (measure @ abs(V) ** 2).sum()


def channels(t):
    """reduced strengths (j, I) from the four polarizations t[flavour, spin]; the neutral charge has j3 = +1/2 and I3 = +1/2"""
    s33 = t[0, .5]
    s13, s31 = 1.5 * (t[0, -.5] - s33 / 3), 1.5 * (t[1, .5] - s33 / 3)
    return 2.25 * (t[1, -.5] - 2 / 9 * (s13 + s31) - s33 / 9), s13, s31, s33


def condensate_term(A, B, flavour, spin, quark, weight):
    """sum of both orders with two fields contracted in a sea of density <qbar q> gamma0 / 12 per colour; coefficient of <qbar q>"""
    phi = orbital(-1, spin, *quark)
    occupied = np.zeros((2, 2))
    occupied[flavour, flavour] = 1
    density = np.kron(np.kron(occupied, np.eye(3) * 2 / 3), np.einsum("r,tp,rtpa,rtpb->ab", weight, w_angle, phi, phi.conj()))
    return np.einsum("ABC,AZ,BY,ZYC->", A, density, np.kron(np.eye(6), gamma[0] / 12), B.conj(), optimize=True).real


def quadratic(form):
    """matrix of a quadratic form of the operator on eta_S, eta_P"""
    a, b = form(eta_S), form(eta_P)
    c = (form(eta_S + eta_P) - a - b) / 2
    return np.array([[a, c], [c, b]])


polarizations = [(f, s) for f in (0, 1) for s in (.5, -.5)]
violation, sea_values = [], []
low, crossing_I, crossing_J, totals, control = [], [], [], {}, {}
print("m, sigma(quark), sigma(antiquark), a | r | rho_I, rho_J at 0.65 GeV | rho_I = 1, rho_J = 1 at GeV | both orders: rho_J, r | anti-s/anti-d")
for m, tq, ta, a in ((0., .18, .18, 0.), (.3, .18, .18, 0.), (0., .09, .18, 0.), (0., .18, .18, .4), (.3, .12, .18, .4)):
    _, r, weight, f, g = bound(-1, m, tq, a)
    _, _, _, fs, gs = bound(-1, m, ta, a)
    axial, scalar = amplitudes((f, g), (fs, gs), -1, weight)
    k_A, k_T = (max(x, key=lambda k: np.linalg.norm(x[k][:, 3])) for x in (axial, scalar))
    direct, singlet = axial[k_A][:, 3], scalar[k_T][:, 3]
    q = {s: orbital(-1, s, f, g) for s in (.5, -.5)}
    v = np.einsum("ab,...b->...a", 1j * gamma[2], orbital(-1, k_T, fs, gs).conj())
    strange = np.array([np.einsum("r,tp,rtpa,ab,rtpb,c,rtpc->", weight, w_angle, q[.5], M, q[-.5], N[3], v, optimize=True)
                        - np.einsum("r,tp,rtpa,ab,rtpb,c,rtpc->", weight, w_angle, q[-.5], M, q[.5], N[3], v, optimize=True)
                        for M, N in ((charge @ gamma5, np.eye(4)), (charge, gamma5))])
    angle = np.linspace(0, np.pi, 40001)
    mix = lambda x, t=angle: abs(np.cos(t) * x[0] + np.sin(t) * x[1]) ** 2
    ratio = 9 / 4 * mix(direct) / mix(singlet)
    circle = np.stack([np.cos(np.linspace(0, np.pi, 721)), np.sin(np.linspace(0, np.pi, 721))])
    pairs = {x: quadratic(lambda A: both_orders(A, [(1, x[0], x[1], x[0], x[1])], (f, g), weight)) for x in polarizations}
    sea = {x: quadratic(lambda A: condensate_term(A, A, *x, (f, g), weight)) for x in polarizations}
    sea_values += [-.25 ** 3 * sea[x][1, 1] for x in polarizations]
    for scale in (0, .20, .25, .28):
        up_up, up_down, down_up, down_down = (np.einsum("at,ab,bt->t", circle, pairs[x] - scale ** 3 * sea[x], circle) for x in polarizations)
        norm = np.sqrt(up_up ** 2 + up_down ** 2 + down_up ** 2 + down_down ** 2)       # values C, C - 2g, C + 2g, C in the algebra
        violation.append((np.hypot(down_down - up_up, up_down + down_up - 2 * up_up) / norm).min())
    cases = [("9", np.pi / 2)] + [(str(target), angle[i]) for target in (3, 1) for i in np.flatnonzero((ratio[1:] - target) * (ratio[:-1] - target) < 0)]
    for label, t in cases:
        A = np.cos(t) * eta_S + np.sin(t) * eta_P
        norm = 9 / 4 * mix(direct, t) * 48 * np.pi ** 2                                 # reduced direct strength
        _, c13, c31, _ = channels({x: one_order(A, *x, (f, g), weight) for x in polarizations})
        valence = {x: both_orders(A, [(1, x[0], x[1], x[0], x[1])], (f, g), weight) for x in polarizations}
        t11, t13, t31, t33 = channels(valence)
        scalar_total = both_orders(A, [(1, 0, .5, 1, -.5), (-1, 0, -.5, 1, .5)], (f, g), weight)
        assert abs(t13) + abs(t33) < 1e-12 * t11                                        # no isospin 3/2 in the sum of both orders
        row = (c13 * .65 ** 3 / norm, c31 * .65 ** 3 / norm, (norm / c13) ** (1 / 3), (norm / c31) ** (1 / 3), t31 / t11, t11 / scalar_total,
               mix(strange, t) / mix(singlet, t))
        print((m, tq, ta, a), "|", label, "| %.3f %.3f | %.1f %.1f | %.3f %.2f | %.3f" % row)
        if label != "1":
            low.append(row[0]), crossing_I.append(row[2])
        totals.setdefault(label, []).append(row[4]), control.setdefault(label, []).append(row[6])
        if label == "9":
            assert row[4] < 1e-12 and abs(row[5] - 9) < 1e-9 and row[6] < 1e-20
            assert abs(valence[1, -.5] / scalar_total - 4) < 1e-9 and valence[1, .5] < 1e-12 * valence[1, -.5]
            lowest = sum(abs(x[1, 3]) ** 2 for x in axial.values()) / valence[1, -.5]
            print("   eta_P: share of the ground state of the antiquark in the sum of both orders %.2f" % lowest)
            assert .3 < lowest < .65
print("r = 3 and 9: rho_I at 0.65 GeV at most %.3f; rho_I = 1 between %.1f and %.1f GeV" % (max(low), min(crossing_I), max(crossing_I)))
print("both orders: rho_J at most %.3f at r = 3 and %.3f at r = 1" % (max(totals["3"]), max(totals["1"])))
assert max(low) < .05 and min(crossing_I) > 1.8 and max(totals["3"]) < .06
print("condensate -(250 MeV)^3, eta_P: %.4f to %.4f GeV^3 on the four polarizations" % (max(sea_values), min(sea_values)))
print("smallest violation of the algebra over all combinations, potentials and condensates up to (280 MeV)^3: %.2f of the norm" % min(violation))
assert min(violation) > .37
print("all assertions hold")
