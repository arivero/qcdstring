"""Full open SU(3) staggered chain at half filling, with and without two static sources."""
from dataclasses import dataclass
from itertools import combinations, product
import json

import numpy as np
from scipy import linalg, sparse
from scipy.optimize import brentq


NC = 3
CF = 4 / 3


def transfer(bits, i, j):
    """Apply c_i^dagger c_j, i != j, in site-major canonical order."""
    if not bits & (1 << j) or bits & (1 << i):
        return None
    low, high = sorted((i, j))
    middle = ((1 << high) - 1) ^ ((1 << (low + 1)) - 1)
    return bits ^ (1 << i) ^ (1 << j), (-1) ** (bits & middle).bit_count()


def cartan_basis(sites, external, fermions):
    heavy = list(product(range(NC), repeat=2)) if external else [(-1, -1)]
    states = []
    for occupied in combinations(range(NC * sites), fermions):
        bits = sum(1 << i for i in occupied)
        counts = [sum(i % NC == c for i in occupied) for c in range(NC)]
        for left, right in heavy:
            weight = [n + (left == c) - (right == c) for c, n in enumerate(counts)]
            if len(set(weight)) == 1:
                states.append((bits, left, right))
    return states


def casimir(states, stop, sites):
    """Partial SU(3) Casimir via the Gram matrices of the U(3) step operators."""
    size = len(states)
    diagonal = np.zeros(size)
    for k, (bits, left, right) in enumerate(states):
        weights = [sum((bits >> (NC*x + i)) & 1 for x in range(stop))
                   + (left == i) - (stop == sites and right == i) for i in range(NC)]
        diagonal[k] = (sum(w*w for w in weights) - sum(weights)**2 / NC) / 2
    result = sparse.diags(diagonal, format='csr')
    for i, j in product(range(NC), repeat=2):
        if i == j:
            continue
        rows, cols, values = [], [], []
        labels = {}

        def add(state, column, value):
            rows.append(labels.setdefault(state, len(labels)))
            cols.append(column)
            values.append(value)

        for column, (bits, left, right) in enumerate(states):
            for x in range(stop):
                moved = transfer(bits, NC*x + i, NC*x + j)
                if moved is not None:
                    target, sign = moved
                    add((target, left, right), column, sign)
            if left == j:
                add((bits, i, right), column, 1)
            if stop == sites and right == i:
                add((bits, left, j), column, -1)
        step = sparse.csr_matrix((values, (rows, cols)), shape=(len(labels), size))
        result = result + (step.T @ step) * 0.5
    return result


@dataclass
class Chain:
    field: np.ndarray
    pair: np.ndarray
    hops: np.ndarray
    cartan_size: int
    residual: float
    string: int
    screened: int
    states: list
    embedding: np.ndarray


def construct(sites, external, fermions=None):
    half = NC * sites // 2
    fermions = half if fermions is None else fermions
    states = cartan_basis(sites, external, fermions)
    lookup = {state: k for k, state in enumerate(states)}
    rows, cols, values = [], [], []
    occupancies = {}
    for k, (bits, left, right) in enumerate(states):
        occupation = tuple(((bits >> (NC*x)) & 7).bit_count() for x in range(sites))
        occupancies.setdefault(occupation, []).append(k)
        for x in range(sites - 1):
            for c in range(NC):
                moved = transfer(bits, NC*(x + 1) + c, NC*x + c)
                if moved is not None:
                    target, sign = moved
                    target_index = lookup[(target, left, right)]
                    rows.extend((target_index, k))
                    cols.extend((k, target_index))
                    values.extend((sign, sign))
    hops = sparse.csr_matrix((values, (rows, cols)), shape=(len(states), len(states)))
    cuts = [casimir(states, stop, sites) for stop in range(1, sites + 1)]
    total = cuts[-1]
    electric = sum(cuts[:-1])
    embeddings, energies, pair_counts = [], [], []
    bare_occupation = tuple(3 if x % 2 == 0 else 0 for x in range(sites))
    meson_occupation = list(bare_occupation)
    meson_occupation[0] -= 1
    meson_occupation[-1] += 1
    string = screened = -1
    for occ, subset in sorted(occupancies.items()):
        index = np.array(subset)
        eigen, basis = linalg.eigh(total[index][:, index].toarray())
        singlet = basis[:, np.abs(eigen) < 1.e-9]
        if singlet.shape[1] == 0:
            continue
        fluxes, rot = linalg.eigh(singlet.T @ electric[index][:, index] @ singlet)
        embedded = np.zeros((len(states), len(fluxes)))
        embedded[index, :] = singlet @ rot
        if occ == bare_occupation:
            assert len(fluxes) == 1
            string = len(energies)
        if external and occ == tuple(meson_occupation):
            assert abs(fluxes[0]) < 1.e-10 and fluxes[1] > 1
            screened = len(energies)
        embeddings.append(embedded)
        energies.extend(fluxes)
        pair_counts.extend([sum(occ[1::2]) - (fermions - half)/2] * len(fluxes))
    physical = np.hstack(embeddings)
    rotor = physical.T @ (hops @ physical)
    residual = np.max(np.abs(hops @ physical - physical @ rotor))
    assert residual < 1.e-10 and np.max(np.abs(total @ physical)) < 1.e-10
    assert np.max(np.abs(rotor - rotor.T)) < 1.e-10
    if fermions == half:
        assert string >= 0 and (not external or screened >= 0)
    return Chain(np.array(energies), np.array(pair_counts), rotor, len(states), residual,
                 string, screened, states, physical)


def spectrum(chain, mass_pair, t, count=3):
    return linalg.eigh(np.diag(chain.field + mass_pair * chain.pair) + t * chain.hops,
                       subset_by_index=[0, count-1])


def source_maps(chain, vacuum, sites):
    """Wilson-line and local screening insertions acting on the interacting vacuum."""
    lookup = {state: k for k, state in enumerate(chain.states)}
    maps = []
    for screened in (False, True):
        raw = np.zeros((len(chain.states), len(vacuum.pair)))
        for k, (bits, _, _) in enumerate(vacuum.states):
            if screened:
                for i, j in product(range(NC), repeat=2):
                    hop = transfer(bits, NC*(sites-1) + j, i)
                    if hop is not None:
                        target, sign = hop
                        raw[lookup[target, i, j]] += sign * vacuum.embedding[k] / NC
            else:
                for c in range(NC):
                    raw[lookup[bits, c, c]] += vacuum.embedding[k] / np.sqrt(NC)
        matrix = chain.embedding.T @ raw
        assert np.max(np.abs(chain.embedding @ matrix - raw)) < 1.e-10
        maps.append(matrix)
    assert np.max(np.abs(maps[0].T @ maps[0] - np.eye(len(vacuum.pair)))) < 1.e-10
    return maps


def source_weights(maps, vacuum_state, modes):
    weights = []
    for insertion in maps:
        state = insertion @ vacuum_state
        weights.append(((modes.T @ state)**2 / (state @ state)).tolist())
    return weights


def crossing(chain, vacuum, maps, links, t):
    def slope_difference(b):
        _, modes = spectrum(chain, b, t, 2)
        return np.diff(chain.pair @ (modes**2))[0]

    b0 = links * CF
    b = brentq(slope_difference, b0 - .2, b0 + .2, xtol=2.e-15)
    energy, vec = spectrum(chain, b, t)
    ev, vv = spectrum(vacuum, b, t, 2)
    gap = energy[1] - energy[0]
    detuned = []
    for sign in (-1, 1):
        mass = b + sign*gap
        shifted_e, shifted_modes = spectrum(chain, mass, t, 2)
        _, reference = spectrum(vacuum, mass, t, 1)
        w, screened = source_weights(maps, reference[:, 0], shifted_modes)
        detuned.append({'offset_in_gaps': sign, 'gap_ratio': (shifted_e[1]-shifted_e[0])/gap,
                        'wilson_weights': w, 'screened_weights': screened})
    w, screened = source_weights(maps, vv[:, 0], vec)
    return {
        't': t, 'b_min': b, 'static_energies_above_vacuum': (energy - ev[0]).tolist(),
        'interacting_wilson_weights': w, 'interacting_screened_weights': screened,
        'detuned': detuned, 'vacuum_energy': ev[0], 'vacuum_singlet_gap': ev[1] - ev[0], 'static_gap': gap,
        'scaled_gap': gap / t**links, 'scaled_shift': (b-b0) / t**2,
        'string_weights': (vec[chain.string]**2).tolist(),
        'screened_weights': (vec[chain.screened]**2).tolist(),
        'vacuum_sea_weight': vv[vacuum.string, 0]**2,
    }


def run(sites):
    chain, vacuum = construct(sites, True), construct(sites, False)
    links = sites - 1
    b0 = links * CF
    unperturbed = chain.field + b0 * chain.pair
    active = np.isclose(unperturbed, unperturbed.min(), atol=1.e-10)
    assert active.sum() == 2 and active[chain.string] and active[chain.screened]
    maps = source_maps(chain, vacuum, sites)
    rows = [crossing(chain, vacuum, maps, links, t) for t in (.16, .08, .04, .02)]
    fits = {}
    for key in ('scaled_gap', 'scaled_shift'):
        x = [r['t']**2 for r in rows[-3:]]
        y = [r[key] for r in rows[-3:]]
        fits[key] = np.polynomial.polynomial.polyfit(x, y, 2)[0]
    target_gap = (2 / np.sqrt(3) if links == 1 else 1 / (2 * np.sqrt(3) * CF**2))
    for branch in rows[-1]['detuned']:
        assert abs(branch['gap_ratio'] - np.sqrt(2)) < .002
        target_weight = (1 + branch['offset_in_gaps'] / np.sqrt(2))/2
        if links == 3:
            assert abs(branch['wilson_weights'][0] - target_weight) < 3.e-5
    target_shift = -7/18 if links == 1 else -377/816
    assert abs(fits['scaled_gap'] - target_gap) < 1.e-5
    assert abs(fits['scaled_shift'] - target_shift) < 1.e-5
    lightest = rows[-1]
    charge_sectors = []
    for fermions in range(0, NC*sites + 1, NC):
        baryon = (fermions - NC*sites//2)//NC
        if not baryon:
            continue
        block = construct(sites, False, fermions)
        ground, _ = spectrum(block, lightest['b_min'], lightest['t'], 1)
        charge_sectors.append({'baryon_number': baryon, 'states': len(block.pair),
                               'gap': ground[0]-lightest['vacuum_energy']})
    charged_gap = min(r['gap'] for r in charge_sectors)
    assert (charged_gap < lightest['vacuum_singlet_gap']) == (links == 1)
    return {
        'charged_vacuum_sectors_at_smallest_hop': charge_sectors,
        'full_vacuum_gap_at_smallest_hop': min(charged_gap, lightest['vacuum_singlet_gap']),
        'sites': sites, 'links': links, 'fermions': 3 * sites // 2,
        'static_cartan_and_singlet_sizes': [chain.cartan_size, len(chain.pair)],
        'vacuum_cartan_and_singlet_sizes': [vacuum.cartan_size, len(vacuum.pair)],
        'hopping_projection_residual': chain.residual,
        'unperturbed_third_level_separation': np.min(unperturbed[~active]) - b0,
        'samples': rows, 'extrapolations': fits,
    }


if __name__ == '__main__':
    print(json.dumps([run(sites) for sites in (2, 4)], indent=2))
