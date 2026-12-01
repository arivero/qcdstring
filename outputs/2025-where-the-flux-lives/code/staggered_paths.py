"""Leading off-diagonal resolvent directly on coloured Fock states of the open chain."""
from functools import lru_cache
from itertools import combinations, product
import json
from math import factorial, sqrt

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve

from staggered_string import casimir, transfer, NC, CF


def unprojected_resolvent(links):
    sites = links + 1
    full = (1 << links) - 1
    sea = sum(7 << (NC*x) for x in range(0, sites, 2))
    vacuum_occupation = [3 if x % 2 == 0 else 0 for x in range(sites)]
    e0 = links * CF
    b = e0

    @lru_cache(None)
    def block(mask):
        occ = vacuum_occupation.copy()
        for bond in range(links):
            if mask & (1 << bond):
                occ[bond] -= 1
                occ[bond+1] += 1
        if not all(0 <= n <= NC for n in occ):
            return (), {}, 0
        local = [list(combinations(range(NC), n)) for n in occ]
        states = []
        for config in product(*local):
            bits = sum(1 << (3*x+c) for x, colors in enumerate(config) for c in colors)
            counts = [sum(c in colors for colors in config) for c in range(NC)]
            for left, right in product(range(NC), repeat=2):
                if all(n + (left == c) - (right == c) == sites//2 for c, n in enumerate(counts)):
                    states.append((bits, left, right))
        return states, {state: k for k, state in enumerate(states)}, sum(occ[1::2])

    initial, _, _ = block(0)
    propagated = {0: np.array([1/sqrt(NC) if i == j else 0 for _, i, j in initial])}
    max_residual = 0.
    block_sizes = []
    for mask in range(1, full + 1):
        states, lookup, pairs = block(mask)
        if not states:
            continue
        vector = np.zeros(len(states))
        for bond in range(links):
            previous = mask ^ (1 << bond)
            if not mask & (1 << bond) or previous not in propagated:
                continue
            for value, (bits, left, right) in zip(propagated[previous], block(previous)[0]):
                if value == 0:
                    continue
                for c in range(NC):
                    hop = transfer(bits, NC*(bond+1) + c, NC*bond + c)
                    if hop is not None:
                        target, sign = hop
                        vector[lookup[target, left, right]] += value * sign
        if not np.any(vector):
            continue
        if mask == full:
            screened = np.zeros(len(states))
            for i, j in product(range(NC), repeat=2):
                bits, sign = transfer(sea, NC*links + j, i)
                screened[lookup[bits, i, j]] = sign / NC
            amplitude = abs(screened @ vector)
        else:
            electric = sum(casimir(states, stop, sites) for stop in range(1, sites))
            matrix = (e0 - pairs*b) * sparse.eye(len(states)) - electric
            solution = spsolve(matrix.tocsc(), vector)
            max_residual = max(max_residual, np.linalg.norm(matrix @ solution - vector))
            propagated[mask] = solution
            block_sizes.append(len(states))
    assert max_residual < 1.e-10
    k = (links - 1)//2
    formula = 1/(sqrt(3) * (2**k * factorial(k))**2 * CF**(2*k))
    assert abs(amplitude/formula - 1) < 1.e-10
    return {'links': links, 'off_diagonal_coefficient': amplitude,
            'closed_form': formula, 'relative_error': abs(amplitude/formula-1),
            'intermediate_masks': len(block_sizes), 'largest_cartan_block': max(block_sizes, default=0),
            'max_linear_solve_residual': max_residual}


if __name__ == '__main__':
    print(json.dumps([unprojected_resolvent(r) for r in (1, 3, 5, 7)], indent=2))
