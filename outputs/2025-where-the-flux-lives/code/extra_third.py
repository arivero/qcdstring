"""Soft pions and the two extra channels of the polarized dd endpoint. Checks of ../extra-third.md.

Run OPENBLAS_NUM_THREADS=1 python3 extra_third.py (a few seconds).
"""
import itertools

import numpy as np

sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
eps = np.zeros((3, 3, 3))
for p in itertools.permutations(range(3)):
    eps[p] = np.linalg.det(np.eye(3)[list(p)])
S1 = np.array([[[-1j * eps[i, j, k] for k in range(3)] for j in range(3)] for i in range(3)])      # spin one, cartesian
minus = np.array([1, -1j, 0]) / np.sqrt(2)                                                        # m = -1
QA = sig / np.sqrt(3)                                                                             # <s| Q_sigma |cartesian j>: 1 x 1/2 -> 1/2
c = {0.5: 2 / 3, 1.5: 1 / 3}

# 1. recoupling factors of one spin (equally one isospin) for a pion emitted by T, A or S
Jt = [np.kron(sig[k] / 2, np.eye(3)) + np.kron(np.eye(2), S1[k]) for k in range(3)]
C = sum(j @ j for j in Jt)
P = {0.5: (C - 15 / 4 * np.eye(6)) / -3, 1.5: (C - 3 / 4 * np.eye(6)) / 3}
factor = {"T": np.array([[minus[i] if s == 0 else 0 for i in range(3)] for s in range(2)]),
          "A": np.array([[sum(QA[j][s, 0] * (S1[i] @ minus)[j] for j in range(3)) for i in range(3)] for s in range(2)]),
          "S": np.array([[(sig[i] @ sum(QA[j][:, 0] * minus[j] for j in range(3)))[s] for i in range(3)] for s in range(2)])}
R = {}
for j in P:
    ref = P[j] @ factor["T"].reshape(6)
    assert abs(np.vdot(ref, ref).real - c[j]) < 1e-12
    for k in "TAS":
        w = P[j] @ factor[k].reshape(6)
        R[k, j] = (np.vdot(ref, w) / np.vdot(ref, ref)).real
        assert np.allclose(w, R[k, j] * ref)
print("recoupling factors (j' = 1/2, 3/2):", {k: (round(R[k, .5], 6), round(R[k, 1.5], 6)) for k in "TAS"})
assert np.allclose([R["A", .5], R["A", 1.5], R["S", .5], R["S", 1.5]], [2 / np.sqrt(3), -1 / np.sqrt(3), np.sqrt(3), 0])

# 2. strengths at first order in the pion coupling, relative to the direct antiquark strength
f, g1, g2, g3, gap = 0.132, 0.449, 0.84, 0.71, 0.205                                              # GeV; axial couplings of arXiv:1109.2480; gap of arXiv:1104.4921


def bracket(w, a, j, i):
    return -a * g3 / (w - gap) - g2 / np.sqrt(2) * R["A", j] * R["A", i] / w + g1 / np.sqrt(2) * R["S", j] * R["S", i] / w


def strength(E, mpi, a, j, i):
    w = np.linspace(mpi, E, 4001)
    p = np.sqrt(np.maximum(w ** 2 - mpi ** 2, 0))
    y = p ** 3 * bracket(w, a, j, i) ** 2
    return (y[1:] + y[:-1]).sum() / 2 * (w[1] - w[0]) / (12 * np.pi ** 2 * f ** 2)


print("strength in units of the direct antiquark strength, m_pi = 0.34 GeV")
top = {}
for a, name in ((3 ** -0.5, "48 states +"), (-3 ** -0.5, "48 states -"), (1 / 3, "64 states +"), (-1 / 3, "64 states -")):
    row = [strength(E, 0.34, a, .5, 1.5) for E in (0.50, 0.65, 0.87)]
    assert np.allclose(row, [strength(E, 0.34, a, 1.5, .5) for E in (0.50, 0.65, 0.87)])
    top[name] = row
    print("  alpha/beta %-11s: rho_I = rho_J = %.4f (0.50 GeV) %.4f (0.65) %.4f (0.87)" % (name, *row))
print("  largest value below 0.65 GeV: %.3f, below 0.87 GeV: %.3f" % (max(r[1] for r in top.values()), max(r[2] for r in top.values())))


def level(L, mpi, a):
    p = 2 * np.pi / (L / 0.19733)
    w = np.hypot(p, mpi)
    return 6 * p ** 2 * bracket(w, a, .5, 1.5) ** 2 / (3 * f ** 2 * 2 * w * (L / 0.19733) ** 3), w


for L in (3.0, 4.0, 6.0):
    v = [level(L, 0.34, a)[0] for a in (3 ** -0.5, -3 ** -0.5, 1 / 3, -1 / 3)]
    print("  box of %.0f fm: lowest S pi level at %.3f GeV, strength %.1e to %.1e" % (L, level(L, 0.34, 1)[1], min(v), max(v)))

# 3. exchange symmetry beyond first order: clouds A, T and S, one radial P-wave mode b_ia, up to two pions
nmax = 2
occ = [()] + [t for n in range(1, nmax + 1) for t in itertools.combinations_with_replacement(range(9), n)]
index = {t: k for k, t in enumerate(occ)}
b = np.zeros((9, len(occ), len(occ)))
for t in occ:
    for m in range(9):
        if m in t:
            r = list(t)
            r.remove(m)
            b[m, index[tuple(r)], index[t]] = np.sqrt(t.count(m))
N = sum(x.T @ x for x in b)
pion = lambda i, a: 3 * i + a
Lp = [sum(S1[k][i, j] * b[pion(i, a)].T @ b[pion(j, a)] for i in range(3) for j in range(3) for a in range(3)) for k in range(3)]
Ip = [sum(S1[k][a, e] * b[pion(i, a)].T @ b[pion(i, e)] for a in range(3) for e in range(3) for i in range(3)) for k in range(3)]
one, w0, lam = np.eye(len(occ)), 0.45, 0.35
# baryon clouds: A (9 states, cartesian j and b) and T
XB = np.zeros((3, 3, 10, 10), complex)
for i in range(3):
    for a in range(3):
        XB[i, a, :9, :9] = 0.84 * np.kron(S1[i], S1[a])
        v = np.zeros(10)
        v[3 * i + a] = 1
        XB[i, a, 9, :] += v
        XB[i, a, :, 9] += v
XS = np.array([[0.63 * np.kron(sig[i], sig[a]) for a in range(3)] for i in range(3)]) / 2 * np.sqrt(2)
EB = np.diag([0.205] * 9 + [0.0])
HB = np.kron(EB, one) + w0 * np.kron(np.eye(10), N) + lam * sum(np.kron(XB[i, a], b[pion(i, a)] + b[pion(i, a)].T) for i in range(3) for a in range(3))
HS = w0 * np.kron(np.eye(4), N) + lam * sum(np.kron(XS[i, a], b[pion(i, a)] + b[pion(i, a)].T) for i in range(3) for a in range(3))
# polarized ground state of the A band: lowest state with total J = I = 1, m = n = -1
JB = [np.kron(np.block([[np.kron(S1[k], np.eye(3)), np.zeros((9, 1))], [np.zeros((1, 10))]]), one) + np.kron(np.eye(10), Lp[k]) for k in range(3)]
IB = [np.kron(np.block([[np.kron(np.eye(3), S1[k]), np.zeros((9, 1))], [np.zeros((1, 10))]]), one) + np.kron(np.eye(10), Ip[k]) for k in range(3)]
shift = 50 * ((sum(j @ j for j in JB) - 2 * np.eye(len(HB))) @ (sum(j @ j for j in JB) - 2 * np.eye(len(HB))) + (sum(j @ j for j in IB) - 2 * np.eye(len(HB))) @ (sum(j @ j for j in IB) - 2 * np.eye(len(HB))))
e, v = np.linalg.eigh(HB + shift + 1e-3 * (JB[2] + IB[2]))
state = v[:, 0]
print("polarized state: energy %.4f, J3 = %.6f, I3 = %.6f" % (e[0], np.vdot(state, JB[2] @ state).real, np.vdot(state, IB[2] @ state).real))
Q = np.zeros((4, 10), complex)
for s in range(2):
    for t in range(2):
        for j in range(3):
            for k in range(3):
                Q[2 * s + t, 3 * j + k] = QA[j][s, 0] * QA[k][t, 0]
Q[0, 9] = 0.5                                                                                      # any alpha
image = np.kron(Q, one) @ state
JS = [np.kron(np.kron(sig[k] / 2, np.eye(2)), one) + np.kron(np.eye(4), Lp[k]) for k in range(3)]
IS = [np.kron(np.kron(np.eye(2), sig[k] / 2), one) + np.kron(np.eye(4), Ip[k]) for k in range(3)]
J2, I2 = sum(j @ j for j in JS), sum(j @ j for j in IS)
es, vs = np.linalg.eigh(HS + 1e-5 * J2 + 1.37e-5 * I2)
amp = np.abs(vs.conj().T @ image) ** 2
jj, ii = np.einsum("ij,ij->j", vs.conj(), J2 @ vs).real, np.einsum("ij,ij->j", vs.conj(), I2 @ vs).real
tot = {}
for j in (0.5, 1.5, 2.5):
    for i in (0.5, 1.5, 2.5):
        sel = (abs(jj - j * (j + 1)) < 1e-3) & (abs(ii - i * (i + 1)) < 1e-3)
        tot[j, i] = amp[sel].sum()
print("two-pion truncation, coupling 0.35: strengths (1/2,3/2) %.6f, (3/2,1/2) %.6f, (3/2,3/2) %.6f, (1/2,1/2) %.6f" % (tot[.5, 1.5], tot[1.5, .5], tot[1.5, 1.5], tot[.5, .5]))
assert abs(tot[.5, 1.5] - tot[1.5, .5]) < 1e-9 and tot[.5, 1.5] > 1e-3 and abs(sum(tot.values()) - np.vdot(image, image).real) < 1e-9

# 4. static algebra {Q_A, Q_B^+} = C + g (spin rotation - isospin rotation + k N): closure for N_f flavours
def generators(n):
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            a = np.zeros((n, n), complex)
            a[i, j] = a[j, i] = .5
            out.append(a)
            a = np.zeros((n, n), complex)
            a[i, j], a[j, i] = -.5j, .5j
            out.append(a)
    for k in range(1, n):
        out.append(np.diag([1.0] * k + [-k] + [0] * (n - k - 1)).astype(complex) / np.sqrt(2 * k * (k + 1)))
    return out


def jacobi(nf, k):
    """largest coefficient in [{Q_a, Q_b^+}, Q_c] + (a <-> c); N counts the charges applied"""
    A = [np.kron(s, np.eye(nf)) for s in generators(2)]
    B = [np.kron(np.eye(2), f) for f in generators(nf)]
    worst = 0
    for a, b_, c_ in itertools.product(range(2 * nf), repeat=3):
        v = np.zeros(2 * nf, complex)
        for x, y in ((a, c_), (c_, a)):
            v += 2 * sum(G[b_, x] * G[:, y] for G in A) - 2 * sum(G[b_, x] * G[:, y] for G in B)
            v[y] += k * (x == b_)
        worst = max(worst, abs(v).max())
    return worst


for nf in (2, 3, 4):
    assert jacobi(nf, .5 - 1 / nf) < 1e-12 and (nf == 2 or jacobi(nf, 0) > .1)
print("closure: spin minus isospin plus (1/2 - 1/N_f) N, checked for N_f = 2, 3, 4")

occ4 = [t for n in range(5) for t in itertools.combinations(range(4), n)]
idx = {t: k for k, t in enumerate(occ4)}
raise_ = np.zeros((4, 16, 16))
for t in occ4:
    for a in range(4):
        if a not in t:
            n = tuple(sorted(t + (a,)))
            raise_[a, idx[n], idx[t]] = (-1) ** n.index(a)
sA, tA = [np.kron(sig[k] / 2, np.eye(2)) for k in range(3)], [np.kron(np.eye(2), sig[k] / 2) for k in range(3)]
zero = [np.zeros((1, 1))] * 3
BASE = {"(0,1)": ([np.zeros((3, 3))] * 3, list(S1)), "(1,0)": (list(S1), [np.zeros((3, 3))] * 3), "(1/2,1/2)": (sA, tA)}


class Module:
    """Fock space of four raising operators times a base multiplet: Q, the contravariant form G, J, I and the step"""

    def __init__(self, C, g, base, sign=-1.0):
        Jb, Ib = BASE[base]
        d = len(Jb[0])
        one, self.size, self.d = np.eye(d), 16 * d, d
        self.J = [np.kron(sum(sA[k][a, c] * raise_[a] @ raise_[c].T for a in range(4) for c in range(4)), one) + np.kron(np.eye(16), Jb[k]) for k in range(3)]
        self.I = [np.kron(sum(tA[k][a, c] * raise_[a] @ raise_[c].T for a in range(4) for c in range(4)), one) + np.kron(np.eye(16), Ib[k]) for k in range(3)]
        self.Q = [np.kron(raise_[a], one) for a in range(4)]
        M = [[C * (a == e) * np.eye(self.size) + 2 * g * sum(sA[k][e, a] * self.J[k] + sign * tA[k][e, a] * self.I[k] for k in range(3)) for e in range(4)] for a in range(4)]
        S = [np.zeros((self.size, self.size), complex) for _ in range(4)]
        G = np.zeros((self.size, self.size), complex)
        G[:d, :d] = one
        block = lambda t: slice(d * idx[t], d * idx[t] + d)
        for t in occ4[1:]:
            for e in range(4):
                S[e][:, block(t)] = M[t[0]][e][:, block(t[1:])] - self.Q[t[0]] @ S[e][:, block(t[1:])]
        for t in occ4[1:]:
            G[block(t), :] = G[block(t[1:]), :] @ S[t[0]]
        self.G, self.S = G, S
        self.defect = max(max(abs(self.Q[a] @ S[e] + S[e] @ self.Q[a] - M[a][e]).max(), abs(S[a] @ S[e] + S[e] @ S[a]).max()) for a in range(4) for e in range(4))
        self.step = np.repeat([len(t) for t in occ4], d)
        self.J2, self.I2 = sum(x @ x for x in self.J), sum(x @ x for x in self.I)

    def space(self, k, j, i, m=None, n=None):
        s = np.where(self.step == k)[0]
        A = (self.J2 - j * (j + 1) * np.eye(self.size)) + 31.7 * (self.I2 - i * (i + 1) * np.eye(self.size))
        if m is not None:
            A = A + 211.3 * (self.J[2] - m * np.eye(self.size)) + 977.1 * (self.I[2] - n * np.eye(self.size))
        w = np.linalg.svd(A[np.ix_(s, s)])
        out = np.zeros((self.size, (w[1] < 1e-8).sum()), complex)
        out[s] = w[2][w[1] < 1e-8].conj().T
        return out

    def strength(self, state, final):
        img = self.Q[0] @ state / np.sqrt((state.conj() @ self.G @ state).real)
        v = final.conj().T @ self.G @ img
        return (v.conj() @ np.linalg.pinv(final.conj().T @ self.G @ final, rcond=1e-9, hermitian=True) @ v).real

    def table(self, k):
        """alpha^2, beta^2, S_{1/2,3/2}, S_{3/2,1/2} with the diquark clouds at step k"""
        T, D = self.space(k, 0, 0, 0, 0)[:, 0], self.space(k, 1, 1, -1, -1)[:, 0]
        f = {(j, i): self.space(k + 1, j, i) for j in (.5, 1.5) for i in (.5, 1.5)}
        s = {ji: self.strength(D, x) if x.shape[1] else 0.0 for ji, x in f.items()}
        return np.array([self.strength(T, f[.5, .5]), s[.5, .5] * 9 / 4, s[.5, 1.5] * 9 / 2, s[1.5, .5] * 9 / 2])


assert Module(1.0, 0.3, "(0,1)").defect < 1e-12 < 1e-3 < Module(1.0, 0.3, "(0,1)", 1.0).defect
print("two flavours: spin minus isospin closes, spin plus isospin does not")
for g in (0.0, 0.2, 0.4):
    A01, A10 = Module(1.0, g, "(0,1)").table(2), Module(1.0, g, "(1,0)").table(2)
    B = Module(1.0, g, "(1/2,1/2)")
    low, high = B.table(1), B.table(3)
    assert np.allclose(A01, [(1 - g) / 2, 1.5 * (1 + g), 1.5 * (1 - 2 * g), 0]) and np.allclose(A10, [(1 + g) / 2, 1.5 * (1 - g), 0, 1.5 * (1 + 2 * g)])
    assert np.allclose(low, [.75, .75, .75 * (2 - 4 * g), .75 * (2 + 4 * g)]) and np.allclose(high, [.25, 2.25, 0, 0])
    for name, x in (("base (0,1)", A01), ("base (1,0)", A10), ("base (1/2,1/2), clouds at step one", low), ("base (1/2,1/2), clouds at step three", high)):
        r, X = x[1] / x[0], 1 - 4 / 9 * x[1]
        print("  g/C = %.1f %-37s alpha^2 %.3f beta^2 %.3f r %.3f rho_I %.3f rho_J %.3f, share outside the direct channel %.3f >= 1 - 4r/9 = %.3f" % (g, name, x[0], x[1], r, x[2] / x[1], x[3] / x[1], X, 1 - 4 * r / 9))
        assert X >= 1 - 4 * r / 9 - 1e-12
r = 3 * 1.2 / 0.8
assert np.isclose((9 - r) / (2 * r), 1.5 * (1 - .4) / (1.5 * 1.2))
e = np.linalg.eigvalsh(Module(1.0, 0.5, "(0,1)").G)
print("  short multiplet at g = C/2: %d states of positive norm, %d of zero norm, %d negative" % ((e > 1e-9).sum(), (abs(e) < 1e-9).sum(), (e < -1e-9).sum()))
assert (abs(e) < 1e-9).sum() == 16 and e.min() > -1e-9
print("all assertions hold")
