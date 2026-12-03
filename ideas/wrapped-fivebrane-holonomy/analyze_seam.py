#!/usr/bin/env python3
"""Recover the multiplicities and gaps from independently projected thermal traces."""

import sys

import numpy as np
from scipy.optimize import least_squares


def ensemble(path, combine):
    with open(path) as source:
        source.readline()
        ns, stiffness, nt, *_ = map(float, source.readline().split()[1:])
    raw = np.loadtxt(path, ndmin=2)
    usable = (len(raw) // combine) * combine
    blocks = raw[:usable].reshape(-1, combine, 3).mean(axis=1)
    mean = blocks.mean(axis=0)
    ratios = mean[1:] / mean[0]
    leave_one = (len(blocks) * mean - blocks) / (len(blocks) - 1)
    leave_ratios = leave_one[:, 1:] / leave_one[:, :1]
    covariance = (len(blocks) - 1) * np.cov(leave_ratios.T, bias=True)
    time = nt / (ns * stiffness)
    print(path, 's=', time, 'Z_j/Z0=', ratios, 'SE=', np.sqrt(np.diag(covariance)))
    return time, ratios, covariance


def main():
    ensembles = [ensemble(path, 4) for path in sys.argv[1:]]
    times = np.array([row[0] for row in ensembles])
    for index in (0, 1):
        ratios = np.array([row[1][index] for row in ensembles])
        errors = np.array([np.sqrt(row[2][index, index]) for row in ensembles])

        def residual(params):
            dimension, gap = params
            return (dimension * np.exp(-gap * times) - ratios) / errors

        fit = least_squares(residual, [2.0, 1.0], bounds=([0.0, 0.0], [20.0, 12.0]))
        standard_errors = np.sqrt(np.diag(np.linalg.inv(fit.jac.T @ fit.jac)))
        chi_square = np.dot(fit.fun, fit.fun) / (len(ratios) - 2)
        print('j=', (index + 1) / 2, 'd and KL gap:', fit.x, 'SE', standard_errors, 'chi2/dof', chi_square)


if __name__ == '__main__':
    main()
