"""One-hop colour resolvents for the diagonal shifts of the static doublet (K=1)."""
from itertools import combinations, product
from pathlib import Path
import sys

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2025-where-the-flux-lives/code"))
from staggered_string import casimir, transfer
from check_paths import resonance_shift


def one_hop_shifts(links):
    sites = links + 1
    sea = sum(7 << (3*x) for x in range(0, sites, 2))
    string = {(sea, i, i): 1 / np.sqrt(3) for i in range(3)}
    screened = {}
    for i, j in product(range(3), repeat=2):
        bits, sign = transfer(sea, 3*links + j, i)
        screened[bits, i, j] = sign/3
    bare = links*4/3
    shifts = []
    for initial in (string, screened):
        total = 0.
        for bond in range(links):
            source, dest = (bond, bond+1) if bond % 2 == 0 else (bond+1, bond)
            vector = {}
            for (bits, i, j), amplitude in initial.items():
                for c in range(3):
                    hop = transfer(bits, 3*dest+c, 3*source+c)
                    if hop is not None:
                        target = (hop[0], i, j)
                        vector[target] = vector.get(target, 0.) + amplitude*hop[1]
            first = next(iter(vector))[0]
            occ = [((first >> (3*x)) & 7).bit_count() for x in range(sites)]
            states = []
            for local in product(*(combinations(range(3), n) for n in occ)):
                bits = sum(1 << (3*x+c) for x, colors in enumerate(local) for c in colors)
                counts = [sum(c in colors for colors in local) for c in range(3)]
                for i, j in product(range(3), repeat=2):
                    if all(n + (i == c) - (j == c) == sites//2 for c, n in enumerate(counts)):
                        states.append((bits, i, j))
            electric = sum(casimir(states, cut, sites) for cut in range(1, sites))
            matrix = electric + (sum(occ[1::2])-1)*bare*sparse.eye(len(states))
            rhs = np.array([vector.get(state, 0.) for state in states])
            sol = spsolve(matrix.tocsc(), rhs)
            np.testing.assert_allclose(matrix @ sol, rhs, atol=1e-12)
            total -= rhs @ sol
        shifts.append(total)
    return shifts


if __name__ == "__main__":
    for r in (3, 5, 7):
        string, screened = one_hop_shifts(r)
        shift = string - screened
        np.testing.assert_allclose(shift, float(resonance_shift(r)), atol=1e-12)
        print(f"R={r} string={string:.12f} screened={screened:.12f} shift={shift:.12f}")
