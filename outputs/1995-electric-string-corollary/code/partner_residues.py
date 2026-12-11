"""Massive-vortex residue and RMS energy tests using the P33 and P37 solvers.

Run with --budget 0.5 to test an RMS ceiling of half a scalar separation.
Masses use m_gamma units. The RMS is conditional on the massive cluster.
"""
import argparse
import json
from pathlib import Path

import numpy as np

from partner_splitting import projected_evolution


def test_source(energies, basis, source, masses):
    """Project a normalized complex source onto the two positive pole spaces."""
    weights = abs(basis.conj().T @ source)**2
    strength = weights.sum()
    if strength <= 0:
        raise ValueError("No spectral weight in the massive positive cluster")
    probabilities = weights / strength
    gap = masses[1] - masses[0]
    rms = np.sqrt((energies[None, :] - masses[:, None])**2 @ probabilities) / gap
    return strength, probabilities[:2].sum(), rms


def far_limit(near, far, budget):
    """Upper bound on the conditional far-pole weight, or NaN if infeasible."""
    if not 0 <= near < far:
        raise ValueError("Pole distances must be ordered and distinct")
    if budget < near:
        return np.nan
    return min(1., (budget**2-near**2)/(far**2-near**2))


def check(row, budget):
    w = row["w"]
    scalar = np.asarray(row["masses"])
    gap = scalar[1] - scalar[0]
    if w <= 0 or gap <= 0:
        raise ValueError("Requires nonzero deformation and separated scalar levels")
    nu, evolution = projected_evolution(w, row["radius"], row["spacing"], row["angles"])
    energies, basis = np.linalg.eigh(evolution)
    assert energies[3] < 0 < energies[4]
    energies, basis = energies[4:], basis[:, 4:]
    # Sum projector weights within each real-component multiplicity.
    assert np.max(abs(energies[::2] - energies[1::2])) < 1.e-10
    assert np.allclose((energies-nu)/gap, [-.25,-.25,.25,.25], atol=.01)
    eye = np.eye(8)
    up, um = (eye[0]-1j*eye[4])/np.sqrt(2), (eye[2]-1j*eye[6])/np.sqrt(2)
    single, even, odd = [
        test_source(energies, basis, v, scalar)
        for v in (up, (up+um)/np.sqrt(2), (up-um)/np.sqrt(2))]
    assert abs(single[0]-.5) < .01
    assert abs((single[1]-.5)/w-1/(8*nu)) < .001
    assert abs(even[1]-1) < 1.e-8 and odd[1] < 1.e-8
    for result, target in [(single, [np.sqrt(5)/4]*2),
                           (even, [.25,.75]), (odd, [.75,.25])]:
        assert np.allclose(result[2], target, atol=.01)
    distances = abs(energies - scalar[0])/gap
    assert max(distances[:2]) < min(distances[2:])
    cap = far_limit(min(distances[:2]), min(distances[2:]), budget)
    print(f"{row['radius']:2} {w:6.3f} {gap:.8f} {single[0]:.6f} {single[1]:.6f} "
          f"{single[2][0]:.6f} {single[2][1]:.6f} {even[2][0]:.6f} "
          f"{odd[2][0]:.6f} {cap:.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=float, default=.5,
                        help="maximum conditional RMS as a fraction of the scalar separation")
    args = parser.parse_args()
    if not np.isfinite(args.budget) or args.budget < 0:
        parser.error("budget must be finite and nonnegative")
    assert np.isnan(far_limit(.25, .75, .2))
    assert far_limit(.25, .75, .25) == 0
    assert far_limit(.25, .75, .5) == .375
    assert far_limit(.25, .75, 1.) == 1
    data = Path(__file__).resolve().parents[1] / "results/goldstino-widths.json"
    print(" R      w   gap/m_g   Zpos    P_low    rms_low  rms_high sym_low  anti_low far_cap")
    for row in json.loads(data.read_text()):
        if row["w"] > 0:
            check(row, args.budget)
