"""Finite radial overlaps conditional on the P29 three-channel kinetic basis.

Run with Python 3, NumPy and SciPy. Input is the existing 27 digitized energies.
The least-squares examples establish feasibility only. The data lack the full
covariance needed for any interpretation as a goodness-of-fit statistic.
"""
import csv
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


def pair(left, right):
    """Orient every column by positive amplitude on the fixed string direction."""
    if not (np.all(left < right) and np.all(right[:-1] < left[1:])):
        raise ValueError("This formula needs strictly interlacing triplets")
    du = sum(right-left)
    q = np.poly1d((np.poly(left)-np.poly(right))[1:]/du)

    def weights(e):
        w = q(e)/np.polyval(np.polyder(np.poly(e)), e)
        assert np.all(w > 0) and np.isclose(sum(w), 1)
        return w

    a, b = weights(left), weights(right)
    overlap = du*np.sqrt(a[:, None]*b[None, :])/(right[None, :]-left[:, None])
    assert np.allclose(overlap.T@overlap, np.eye(3), atol=1e-10)
    # Independent check in the explicit Hamiltonian of Eq. (13).
    d = np.sort(np.roots(q))
    assert np.isrealobj(d) and d[0] < d[1]
    h = np.sqrt(-np.polyval(np.poly(left), d)/np.polyder(q)(d))
    x = np.r_[d, h, sum(left)-sum(d), sum(right)-sum(d)]
    levels, vectors = spectrum(x)
    assert np.allclose(levels, [left, right], atol=1e-11)
    assert np.allclose(vectors[0].T@vectors[1], overlap, atol=1e-10)
    return overlap, x


def spectrum(x):
    d1, d2, h1, h2 = x[:4]
    matrices = np.array([[[u, h1, h2], [h1, d1, 0.], [h2, 0., d2]] for u in x[4:]])
    levels, vectors = np.linalg.eigh(matrices)
    vectors *= np.sign(vectors[:, :1, :])
    return levels, vectors


def inspect(energy, error):
    ab, _ = pair(energy[0], energy[1])
    bc, _ = pair(energy[1], energy[2])
    ac, seed = pair(energy[0], energy[2])
    print("17 to 21, squared overlaps from endpoints")
    print(np.round(ac**2, 6))
    print("Central composition error (spectral norm)", np.linalg.norm(ab@bc-ac, 2))
    start = np.insert(seed, 5, sum(energy[1])-sum(seed[:2]))

    def residual(x):
        return ((spectrum(x)[0]-energy)/error).ravel()

    fit = least_squares(residual, start, gtol=1e-12, xtol=1e-12, ftol=1e-12)
    if not fit.success:
        raise RuntimeError(fit.message)
    assert fit.x[0] < fit.x[1] and np.all(fit.x[2:4] > 0)
    assert np.all(np.diff(fit.x[4:]) > 0)
    print("One common model (d1 d2 h1 h2 u17 u19 u21)", np.round(fit.x, 9))
    print("Largest displacement / displayed error", max(abs(fit.fun)))
    fitted, v = spectrum(fit.x)
    fitted_ab, _ = pair(fitted[0], fitted[1])
    fitted_bc, _ = pair(fitted[1], fitted[2])
    assert np.allclose(fitted_ab@fitted_bc, v[0].T@v[2], atol=1e-10)
    print("17 to 21, squared overlaps in that common model")
    print(np.round((v[0].T@v[2])**2, 6))


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1]/"data"/"mass-scan-levels.csv"
    with path.open() as stream:
        table = list(csv.DictReader(stream))
    for label in ("D200", "N200", "N203"):
        print(label)
        rows = [a for a in table if a["ensemble"] == label]
        assert [(int(a["r_over_a"]), int(a["n"])) for a in rows] == [
            (r, n) for r in (17, 19, 21) for n in range(3)]
        inspect(*(np.array([float(a[key]) for a in rows]).reshape(3, 3)
                  for key in ("aE", "displayed_error")))
