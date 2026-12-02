"""Microscopic colour-Fock checks for one and three bonds with two staggered species.

Basis states carry two consecutive colour triplets (u,d) at each physical site.
Only the Casimir after *both* triplets contributes to the link electric energy.
All outputs are in units K=1.
"""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import sys

import numpy as np
from scipy import linalg, sparse
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2025-where-the-flux-lives/code"))
from staggered_string import CF, NC, casimir, transfer


def occupation(bits, sites):
    return tuple(((bits >> (NC*j)) & 7).bit_count() for j in range(2*sites))


def cartan(occ, external=True):
    """Fixed site/flavour occupancies, zero total Cartan weight including the probes."""
    states = []
    endpoints = list(product(range(NC), repeat=2)) if external else [(-1, -1)]
    for local in product(*(combinations(range(NC), n) for n in occ)):
        bits = sum(1 << (NC*j+c) for j, colours in enumerate(local) for c in colours)
        counts = [sum(c in colours for colours in local) for c in range(NC)]
        for left, right in endpoints:
            if len({n + (left == c) - (right == c) for c, n in enumerate(counts)}) == 1:
                states.append((bits, left, right))
    return states


def bare_states(links):
    sites = links + 1
    sea = sum(7 << (NC*(2*x+f)) for x in range(0, sites, 2) for f in (0, 1))
    string = {(sea, i, i): 1 / np.sqrt(NC) for i in range(NC)}
    low = [string]
    for hole, particle in ((0, 0), (1, 1), (0, 1), (1, 0)):
        screened = {}
        for i, j in product(range(NC), repeat=2):
            new, sign = transfer(sea, NC*(2*links+particle)+j, NC*hole+i)
            screened[new, i, j] = sign/NC
        low.append(screened)
    return low


def moves(state, sites, raise_flavour=False):
    bits, left, right = state
    if raise_flavour:
        pairs = ((2*x, 2*x+1) for x in range(sites))
    else:
        pairs = ((2*dest+f, 2*src+f) for x in range(sites-1)
                 for dest, src in ((x+1, x), (x, x+1)) for f in (0, 1))
    for dest, src in pairs:
        for c in range(NC):
            result = transfer(bits, NC*dest+c, NC*src+c)
            if result is not None:
                new, sign = result
                yield (new, left, right), sign


def hop(vector, sites):
    out = {}
    for state, value in vector.items():
        for target, sign in moves(state, sites):
            out[target] = out.get(target, 0.) + sign*value
    return out


def column_matrix(states, vectors):
    return np.array([[v.get(state, 0.) for v in vectors] for state in states])


def null_frame(positive):
    values, vectors = linalg.eigh(positive.toarray())
    assert values.min() > -1.e-9
    return vectors[:, values < 1.e-9]


def mass_readings(occ):
    """Derivatives of the mass energy with respect to b_f=2m_f."""
    return np.array([sum((3-n if x % 2 == 0 else n) for x, n in enumerate(occ[f::2]))/2
                     for f in (0, 1)])


@lru_cache(None)
def electric_block(occ):
    states = cartan(occ)
    slots = len(occ)
    colour = null_frame(casimir(states, slots, slots))
    electric = sum(casimir(states, cut, slots) for cut in range(2, slots, 2))
    return states, colour, electric


def perturbation(links, b1, b2):
    """Hermitian second-order block, and P V R V R V P at a common bare energy."""
    sites = links+1
    low = bare_states(links)
    hopped = [hop(v, sites) for v in low]
    patterns = {occupation(state[0], sites) for v in hopped for state in v}
    energies = np.array([links*CF, b1, b2, (b1+b2)/2, (b1+b2)/2])
    second = np.zeros((5, 5))
    resolved = [{} for _ in low]
    for occ in sorted(patterns):
        states, colour, electric = electric_block(occ)
        retained = colour.T @ column_matrix(states, low)
        qframe = colour @ linalg.null_space(retained.T) if np.any(retained) else colour
        if not qframe.shape[1]:
            continue
        vals, vecs = linalg.eigh(qframe.T @ (electric @ qframe))
        basis = qframe @ vecs
        vals += mass_readings(occ) @ [b1, b2]
        source = column_matrix(states, hopped)
        overlaps = basis.T @ source
        solutions = np.zeros_like(overlaps)
        for j, energy in enumerate(energies):
            if np.any(source[:, j]):
                den = energy-vals
                assert np.min(np.abs(den)) > 1.e-8
                solutions[:, j] = overlaps[:, j]/den
        product_matrix = overlaps.T @ solutions
        second += (product_matrix + product_matrix.T)/2
        for j, col in enumerate((basis @ solutions).T):
            resolved[j].update((state, z) for state, z in zip(states, col) if z != 0.)
    third = None
    if np.max(np.abs(energies-energies[0])) < 1.e-12:
        vh = hop(resolved[0], sites)
        third = np.array([sum(z*vh.get(state, 0.) for state, z in v.items())
                          for v in resolved])
    return second, third


def one_bond_spectrum(external=True):
    """The full neutral Cartan space and its colour-only and colour/isospin singlet frames."""
    states = [s for u in range(4) for d in range(4)
              for s in cartan((u, d, 3-u, 3-d), external)]
    lookup = {s: i for i, s in enumerate(states)}
    rows, cols, coeff = [], [], []
    raised = {}
    hopping = np.zeros((len(states), len(states)))
    for i, s in enumerate(states):
        for target, sign in moves(s, 2):
            hopping[lookup[target], i] += sign
        for target, sign in moves(s, 2, raise_flavour=True):
            rows.append(raised.setdefault(target, len(raised)))
            cols.append(i)
            coeff.append(sign)
    raising = sparse.csr_matrix((coeff, (rows, cols)), shape=(len(raised), len(states)))
    c2 = casimir(states, 4, 4)
    colour = null_frame(c2)
    singlet = null_frame(c2 + raising.T @ raising)
    electric = casimir(states, 2, 4)
    counts = np.array([mass_readings(occupation(s[0], 2)) for s in states])
    result = []
    for frame in (colour, singlet):
        result.append((frame.T @ (electric @ frame), frame.T @ (counts[:, :1]*frame),
                       frame.T @ (counts[:, 1:]*frame), frame.T @ hopping @ frame))
    return result, states, colour


def hamiltonian(parts, b1, b2, t):
    electric, mass1, mass2, hopping = parts
    return electric + b1*mass1 + b2*mass2 + t*hopping


def compare_one_bond():
    (colour, singlet), states, frame = one_bond_spectrum()
    (vacuum, _), sea_states, vacuum_frame = one_bond_spectrum(external=False)

    def wilson_weights(b1, b2, t, vec):
        _, ground = linalg.eigh(hamiltonian(vacuum, b1, b2, t), subset_by_index=[0, 0])
        omega = {state[0]: value for state, value in zip(sea_states, vacuum_frame @ ground[:, 0])}
        source = np.array([omega[bits]/np.sqrt(3) if left == right else 0.
                           for bits, left, right in states])
        np.testing.assert_allclose(source @ source, 1., atol=1.e-12)
        return (vec.T @ (frame.T @ source))**2

    print("R=1 neutral colour singlets, isospin singlets:", len(colour[0]), len(singlet[0]))
    rows = []
    for t in (0.04, 0.02, 0.01, 0.005):
        def slopes(b):
            _, v = linalg.eigh(hamiltonian(singlet, b, b, t), subset_by_index=[0, 1])
            return np.diff(np.sum(v*((singlet[1]+singlet[2]) @ v), axis=0))[0]
        centre = brentq(slopes, CF-.2, CF+.2, xtol=2.e-15)
        all_e, vec = linalg.eigh(hamiltonian(colour, centre, centre, t), subset_by_index=[0, 2])
        sing_e = linalg.eigvalsh(hamiltonian(singlet, centre, centre, t), subset_by_index=[0, 1])
        np.testing.assert_allclose(sing_e, all_e[[0, 2]], atol=2.e-13, rtol=0.)
        readings = ((centre-CF)/t**2, np.diff(sing_e)[0]/t,
                    (all_e[1]-(all_e[0]+all_e[2])/2)/t**2)
        print(f"t={t:.3f} centre, singlet gap, triplet offset:", *[f"{v:.9f}" for v in readings])
        rows.append(readings)
        weights = wilson_weights(centre, centre, t, vec)
        assert weights[1] < 1.e-20
        eta = np.sqrt(2/3)*t
        _, split = linalg.eigh(hamiltonian(colour, centre+eta, centre-eta, t), subset_by_index=[0, 2])
        split_weights = wilson_weights(centre+eta, centre-eta, t, split)
        print("  Wilson weights, equal and split:", weights, split_weights)
        np.testing.assert_allclose(split_weights, [.25, .5, .25], atol=2*t, rtol=0.)
    # Richardson elimination of the leading even-in-t correction.
    extrapolated = (4*np.array(rows[-1])-rows[-2])/3
    np.testing.assert_allclose(extrapolated, [-1/36, 2*np.sqrt(2/3), 1/4], atol=2.e-6, rtol=0.)


def analytic_second(links, b1, b2):
    masses = (b1, b2)
    result = np.zeros((5, 5))
    if links == 1:
        result[0, 0] = -sum(8/(3*(b-CF+3)) for b in masses)
        result[1, 2] = result[2, 1] = -sum(1/(b+CF) for b in masses)/6
        active, spectator, mixed = 4/3, 3, 2
    else:
        k = (links-1)//2
        result[0, 0] = -sum((k+1)*(1/(3*(b-CF))+8/(3*(b-CF+3)))
                             + k*(1/b+2/(b-CF+10/3)) for b in masses)
        active, spectator, mixed = 3*links-2, 3*links, 3*links-1
    for i, b in enumerate(masses):
        result[1+i, 1+i] = -active/(b+CF)-spectator/(masses[1-i]+CF)
    result[3, 3] = result[4, 4] = -mixed*sum(1/(b+CF) for b in masses)
    return result


if __name__ == "__main__":
    compare_one_bond()
    for r in (1, 3):
        for b1, b2 in ((r*CF, r*CF), (r*CF-.09, r*CF+.17)):
            second, third = perturbation(r, b1, b2)
            expected = analytic_second(r, b1, b2)
            np.testing.assert_allclose(second, expected, atol=3.e-12, rtol=0.)
            print(f"R={r} masses={b1:.6f},{b2:.6f} max quadratic error {abs(second-expected).max():.2g}")
            if r == 3 and third is not None:
                amp = 1/(4*np.sqrt(3)*CF**2)
                np.testing.assert_allclose(abs(third[1:3]), [amp, amp], atol=2.e-12, rtol=0.)
                np.testing.assert_allclose([third[1]-third[2], *third[3:]], 0., atol=2.e-12, rtol=0.)
                print(f"R=3 per-flavour amplitude {abs(third[1]):.12f}; singlet gap coefficient {np.sqrt(2)*2*abs(third[1]):.12f}")
