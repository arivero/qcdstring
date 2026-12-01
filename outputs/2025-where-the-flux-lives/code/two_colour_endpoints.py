"""Contract screened static pairs and a bare string in a two-colour Wilson background."""
from functools import lru_cache
from itertools import product
import json

import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import splu


DIMS = (4, 2, 2, 5)
SITES = list(np.ndindex(DIMS))
INDEX = {x: i for i, x in enumerate(SITES)}
I2 = np.eye(2)
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
EPS = (1j * PAULI[1]).real
ZERO = np.zeros((2, 2))
GAMMA = [np.block([[ZERO, -1j * s], [1j * s, ZERO]]) for s in PAULI]
GAMMA.append(np.block([[ZERO, I2], [I2, ZERO]]))
GT = np.kron(GAMMA[3], I2)
K = np.kron(GAMMA[1] @ GAMMA[3], EPS)
K_DAGGER_SOURCE = -(np.linalg.inv(K) @ GT).T


def neighbour(site, axis, step):
    result = list(site)
    result[axis] = (result[axis] + step) % DIMS[axis]
    return tuple(result)


def haar(rng, shape):
    q = rng.normal(size=(*shape, 4))
    q /= np.linalg.norm(q, axis=-1, keepdims=True)
    return q[..., 0, None, None] * I2 + 1j * np.einsum('...k,kab->...ab', q[..., 1:], PAULI)


def wilson(links, mass):
    """Wilson r=1, antiperiodic time and periodic space."""
    dim = 8 * len(SITES)
    matrix = lil_matrix((dim, dim), dtype=complex)
    for site in SITES:
        row = slice(8 * INDEX[site], 8 * INDEX[site] + 8)
        matrix[row, row] = (4 + mass) * np.eye(8)
        for mu, gamma in enumerate(GAMMA):
            for step in (1, -1):
                adj = neighbour(site, mu, step)
                link = links[site + (mu,)] if step == 1 else links[adj + (mu,)].conj().T
                boundary = -1 if mu == 3 and abs(site[mu] - adj[mu]) > 1 else 1
                col = slice(8 * INDEX[adj], 8 * INDEX[adj] + 8)
                matrix[row, col] -= boundary * np.kron(np.eye(4) - step * gamma, link) / 2
    return splu(matrix.tocsc())


def transporter(links, start, axis, steps):
    """Fundamental transporter from the last site to the first."""
    site, line = start, I2
    for _ in range(steps):
        line = line @ links[site + (axis,)]
        site = neighbour(site, axis, 1)
    return line


def tensors(links, masses, r, t):
    x, y = (0, 0, 0, 0), (r, 0, 0, 0)
    # Sinks first, then sources in the reverse endpoint order for the adjoint.
    sites = [(0, 0, 0, t), (r, 0, 0, t), y, x]
    spins = (0, 1, 1, 0)
    indices = np.concatenate([np.arange(8 * INDEX[z], 8 * INDEX[z] + 8) for z in sites])
    rhs = np.eye(len(SITES) * 8)[:, indices]
    inverses = {m: wilson(links, m).solve(rhs)[indices, :] for m in set(masses)}

    def field(point, flavour):
        adjoint, conjugated = point >= 2, flavour >= 2
        if not adjoint:
            coeff = K if conjugated else np.eye(8)
        else:
            coeff = K_DAGGER_SOURCE if conjugated else GT.T
        spin = spins[point]
        return bool(adjoint ^ conjugated), coeff[2 * spin:2 * spin + 2]

    @lru_cache(None)
    def pair(point, flavour, other, partner):
        if flavour % 2 != partner % 2:
            return np.zeros((2, 2))
        left_bar, left = field(point, flavour)
        right_bar, right = field(other, partner)
        if left_bar == right_bar:
            return np.zeros((2, 2))
        prop = inverses[masses[flavour % 2]]
        i, j = slice(8 * point, 8 * point + 8), slice(8 * other, 8 * other + 8)
        block = -prop[j, i].T if left_bar else prop[i, j]
        return left @ block @ right.T

    # Distinguishable anticolour sources propagate forward on the two actual temporal lines.
    wx, wy = [transporter(links, z, 3, t).T for z in (x, y)]
    static = np.einsum('ax,by->abyx', wx, wy)
    gram = np.zeros((4, 4, 4, 4), dtype=complex)
    mix = np.zeros((4, 4), dtype=complex)
    # Colour-singlet bare string at the source, with the same two lines.
    bare = (transporter(links, x, 0, r) @ EPS).conj() / np.sqrt(2)
    for a, b in product(range(4), repeat=2):
        sink = pair(0, a, 1, b)
        mix[a, b] = np.einsum('ab,abyx,xy', sink, static, bare)
        for c, d in product(range(4), repeat=2):
            # All three Wick pairings, including same-slice annihilation.
            four = (np.einsum('ab,yx->abyx', sink, pair(2, d, 3, c))
                    - np.einsum('ay,bx->abyx', pair(0, a, 2, d), pair(1, b, 3, c))
                    + np.einsum('ax,by->abyx', pair(0, a, 3, c), pair(1, b, 2, d)))
            gram[a, b, c, d] = np.sum(static * four)
    return gram, mix


def exterior(a, b):
    tensor = np.zeros((4, 4))
    tensor[a, b], tensor[b, a] = 1 / np.sqrt(2), -1 / np.sqrt(2)
    return tensor


def measure(links, masses, r, t):
    gram, mix = tensors(links, masses, r, t)
    charged = exterior(0, 1)
    neutral = (exterior(0, 2) - exterior(1, 3)) / np.sqrt(2)
    singlet = (exterior(0, 2) + exterior(1, 3)) / np.sqrt(2)
    def correlator(tensor):
        return np.einsum('ab,abcd,cd', tensor, gram, tensor)
    ca, cn = correlator(charged), correlator(neutral)
    cs = correlator(singlet)
    reconstructed = 2 * correlator(exterior(0, 2)) - ca
    amplitude = np.sum(singlet * mix)
    assert min(abs(ca), abs(cn), abs(amplitude)) > 1.e-12
    return {
        'R': r, 'T': t, 'masses': masses,
        'charged': [ca.real, ca.imag], 'neutral': [cn.real, cn.imag],
        'singlet': [cs.real, cs.imag],
        'singlet_reconstruction_relative_residual': abs(cs - reconstructed) / abs(cs),
        'relative_fiveplet_difference': abs(ca - cn) / max(abs(ca), abs(cn)),
        'ordered_squared_over_singlet_squared': abs(mix[0, 2] / amplitude) ** 2,
        'all_string_components_relative_residual': np.linalg.norm(mix - singlet * amplitude) / abs(amplitude),
        'singlet_string_amplitude': [amplitude.real, amplitude.imag],
    }


def main():
    links = haar(np.random.default_rng(20261201), (*DIMS, 4))
    equal = [measure(links, (0.25, 0.25), r, t) for r, t in [(1, 1), (2, 2)]]
    broken = measure(links, (0.25, 0.85), 1, 1)
    for row in equal:
        assert row['relative_fiveplet_difference'] < 1.e-9
        assert row['singlet_reconstruction_relative_residual'] < 1.e-9
        assert abs(row['ordered_squared_over_singlet_squared'] - 0.25) < 1.e-9
        assert row['all_string_components_relative_residual'] < 1.e-9
    assert broken['relative_fiveplet_difference'] > 1.e-3
    print(json.dumps({'dimensions': DIMS, 'equal_mass': equal, 'unequal_mass': broken}, indent=2))


if __name__ == '__main__':
    main()
