"""Rows of a neutron-like endpoint current: flavour, the mesonic multiplet, contact strength, scales. Checks of ../endpoint-rows.md.

Run OPENBLAS_NUM_THREADS=1 python3 endpoint_rows.py (about two seconds). Uses the algebra module of extra_third.py.
"""
import contextlib
import io
import os
import sys

import numpy as np
from scipy.special import ai_zeros, airy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import extra_third as et

# 1. a charge of three quarks has N_f-ality 3; the static algebra needs the fundamental representation or its conjugate
print("three quarks carry the N_f-ality of the fundamental or its conjugate for N_f =", [n for n in range(2, 9) if 3 % n in (1, n - 1)])
assert [n for n in range(2, 9) if 3 % n in (1, n - 1)] == [2, 4]

# 2. mesonic multiplet: singlet base, 16 states, pion (0,1) and vector (1,0) at step two, lepton doublet at step three
et.BASE["(0,0)"] = ([np.zeros((1, 1))] * 3, [np.zeros((1, 1))] * 3)
for g in (0.0, 0.3, -0.3, 0.9):
    M = et.Module(1.0, g, "(0,0)")
    assert M.defect < 1e-12
    lep = M.space(3, .5, .5)
    down = lambda state, final: sum((lambda v: (v.conj() @ np.linalg.pinv(final.conj().T @ M.G @ final, hermitian=True) @ v).real)(final.conj().T @ M.G @ (M.S[a] @ state)) for a in range(4)) / (state.conj() @ M.G @ state).real
    e = M.space(3, .5, .5, .5, .5)[:, 0]
    pi, vec = down(e, M.space(2, 0, 1)), down(e, M.space(2, 1, 0))
    neutral = [0, 2]                                                                       # components with isospin +1/2, both spins
    up = lambda state: sum((lambda v: (v.conj() @ np.linalg.pinv(lep.conj().T @ M.G @ lep, hermitian=True) @ v).real)(lep.conj().T @ M.G @ (M.Q[a] @ state)) for a in neutral) / (state.conj() @ M.G @ state).real
    pm, p0 = up(M.space(2, 0, 1, 0, -1)[:, 0]), up(M.space(2, 0, 1, 0, 0)[:, 0])
    print("g/C = %+.1f: lepton to pions %.3f, to the vector %.3f, ratio of pi- to pi0 for the neutral charge %.3f" % (g, pi, vec, pm / p0))
    assert np.allclose([pi, vec, pm / p0], [1.5 * (1 + g), 1.5 * (1 - g), 2])

# pions as the base: equal strengths to isospin 1/2 and 3/2 at g = 0, eight states without a vector at g = C
M = et.Module(1.0, 0.0, "(0,1)")
norms = [np.linalg.eigvalsh(x.conj().T @ M.G @ x) for x in (M.space(1, .5, .5), M.space(1, .5, 1.5))]
assert np.allclose(norms[0], 1) and np.allclose(norms[1], 1)
M = et.Module(1.0, 1.0, "(0,1)")
e = np.linalg.eigvalsh(M.G)
lep, pions = M.space(1, .5, .5, .5, .5)[:, 0], M.space(0, 0, 1)
tot = sum((lambda v: (v.conj() @ np.linalg.pinv(pions.conj().T @ M.G @ pions, hermitian=True) @ v).real)(pions.conj().T @ M.G @ (M.S[a] @ lep)) for a in range(4)) / (lep.conj() @ M.G @ lep).real
print("base (0,1) at g = C: %d states of positive norm, %d negative; lepton to pions %.3f" % ((e > 1e-9).sum(), (e < -1e-9).sum(), tot))
assert (e > 1e-9).sum() == 8 and e.min() > -1e-9 and abs(tot - 3) < 1e-9

# 3. contact strength of S-wave levels in a linear potential sigma r with reduced mass mu: |psi(0)|^2 = mu sigma / 2 pi for every level
mu, sigma = 0.7, 0.9
kappa = (2 * mu * sigma) ** (1 / 3)
for zn in ai_zeros(4)[0]:
    r = np.linspace(0, 14 / kappa - zn / kappa, 200001)
    u = airy(kappa * r + zn)[0]
    norm = ((u[1:] ** 2 + u[:-1] ** 2) / 2 * np.diff(r)).sum()
    slope = kappa * airy(zn)[1]
    assert abs(slope ** 2 / norm / (4 * np.pi) / (mu * sigma / (2 * np.pi)) - 1) < 1e-6
print("|psi_n(0)|^2 = mu sigma/2 pi for the first four levels")

# 4. scales in units of the string tension
root, mn, mpi = 0.445, 0.93957, 0.13957
print("m_n/sqrt(sigma) = %.2f; static levels above S: T %.2f, A %.2f, D wave %.2f" % (mn / root, 0.430 / root, 0.635 / root, 0.870 / root))
F = (mn ** 2 - mpi ** 2) / 13.0
print("reference scale from (m_n^2 - m_pi^2)/13: sqrt(F) = %.3f GeV = %.2f sqrt(sigma)" % (F ** .5, F ** .5 / root))
print("bound on the share outside the direct channel for r = 1: %.4f" % (1 - 4 / 9))
print("all assertions hold")
