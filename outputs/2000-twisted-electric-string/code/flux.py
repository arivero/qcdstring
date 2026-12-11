"""Physical IIB spinor check on the wrapped D5 cap (b=1).
Python 3, numpy, scipy. Run from the paper folder with python3 code/flux.py.
"""
from functools import reduce
from itertools import permutations
from math import log, pi, sqrt
from collections import Counter

import numpy as np
from scipy.special import k1
from scipy.integrate import quad

eye = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])

# Flat coordinates 0,1 along string; 2,3 other Minkowski directions,
# 4,5,6 the fibre directions T and 7,8,9 the Cartesian normals N.
G = [reduce(np.kron, [Z]*j + [q] + [eye]*(4-j))
     for j in range(5) for q in (X, Y)]
G[0] = 1j*G[0]
unit = np.eye(32)
eta = np.diag([-1]+[1]*9)


def check(A, B):
    np.testing.assert_allclose(A, B, rtol=0, atol=1e-11)


for i in range(10):
    for j in range(10):
        check(G[i] @ G[j]+G[j] @ G[i], 2*eta[i, j]*unit)
chirality = reduce(np.matmul, G)
check(chirality @ chirality, unit)
longitudinal = G[0] @ G[1]

# Antisymmetrize the polar-frame flux, including the radius and dilaton
# factors. H enters only in taking the origin limit of a'/sqrt(H) and
# (a^2-1)/H. Their limits follow from a=1-2 rho^2/3 and H=rho^2+...
def flux(f):
    terms = [(4, 5, 6, -2.)] + [(4+i, 7+(i+1)%3, 7+(i+2)%3, f/2)
                                 for i in range(3)]
    result = np.zeros((32, 32), complex)
    for i, j, k, value in terms:
        for perm in permutations(range(3)):
            parity = (-1)**sum(x > y for a, x in enumerate(perm) for y in perm[a+1:])
            result += (parity*value/6)*reduce(np.matmul, [G[(i, j, k)[q]] for q in perm])
    return result


# Spin under the stabilizer, with a vector rotation of angle phi.
J = [-0.5j*(G[4+j] @ G[4+k] + G[7+j] @ G[7+k])
     for j, k in [(1, 2), (2, 0), (0, 1)]]
casimir = sum(q @ q for q in J)
for f in (-4/3, 0, 4/3):
    F = flux(f)
    # Contract the derivative after choosing equal Majorana spinors.
    M = sum(eta[i,i]*G[i] @ F @ G[i] for i in (0, 1))/8
    check(M.conj().T, -M)
    check(chirality @ M, -M @ chirality)
    check(M @ longitudinal, longitudinal @ M)
    for q in J:
        check(M @ q, q @ M)
    print("mixed curvature = % .8f" % f)
    for sign in (+1, -1):
        p = (unit+chirality) @ (unit+sign*longitudinal)/4
        d, q = np.linalg.eigh(p)
        q = q[:, d > .5]
        assert q.shape[1] == 8
        m2 = q.conj().T @ M.conj().T @ M @ q
        c = q.conj().T @ casimir @ q
        z = q.conj().T @ J[2] @ q
        # Simultaneously diagonalize the three Hermitian observables.
        _, v = np.linalg.eigh(m2+3*c+10*z)
        spectrum = []
        for a in (m2, c, z):
            a = v.conj().T @ a @ v
            check(a, np.diag(a.diagonal().real))
            spectrum.append(a.diagonal().real)
        table = Counter(zip(*[np.round(s, 9)+0. for s in spectrum]))
        print(" chirality %+d, (b^2 m^2, j(j+1), J3) x count:" % sign)
        for key in sorted(table):
            print("  (%.9f, %.0f, %+.0f) x %d" % (*key, table[key]))
        if f == -4/3:
            check(m2, (2/9)*c)
            check(np.trace(m2), 8/3)
            assert np.count_nonzero(spectrum[0] < 1e-10) == 2

mB, mF = sqrt(8)/3, 2/3
# Infinite-line 1/2 sum of frequencies. Rationalize the second
# difference of square roots to avoid large-momentum cancellation.
def difference(p):
    u, v = np.hypot(p, mB), np.hypot(p, mF)
    return -3*mF**2*mB**2/((u+v)*(v+p)*(u+p))


tension = quad(difference, 0, np.inf, epsabs=1e-13, epsrel=1e-13)[0]/(2*pi)
check(tension, -log(2)/(3*pi))
print("b^2 delta sigma = %.12f" % tension)
w = np.arange(1, 301)
for L in (3, 6, 12, 24):
    B, F = mB*L/pi*k1(w*mB*L), mF*L/pi*k1(w*mF*L)
    r = -pi/2+np.sum((-3*B+6*F)/w)
    ns = -pi+np.sum((-3*B+6*(-1.)**w*F)/w)
    fast = -1/(2*pi)+np.sum(w*(B-2*(-1.)**w*F))
    print("L/b = %2d: L E_R = % .10f, L E_NS = % .10f, "
          "L(R-NS) = %.10f, c_NS = % .10f" % (L, r, ns, r-ns, fast))
