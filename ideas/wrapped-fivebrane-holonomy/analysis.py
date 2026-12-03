#!/usr/bin/env python3
"""Fit the closed-cylinder correlators and evaluate the exact static cumulant."""

import argparse

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import least_squares


def analyze(path, combine, minimum_time):
    with open(path) as source:
        source.readline()
        ns, stiffness, nt, seed, blocks, samples, spacing = map(float, source.readline().split()[1:])
        offsets = np.array(list(map(float, source.readline().split()[2:])))

    raw = np.loadtxt(path, ndmin=2)
    usable = (len(raw) // combine) * combine
    grouped = raw[:usable].reshape(-1, combine, raw.shape[1]).mean(axis=1)
    times = offsets / (ns * stiffness)
    period = nt / (ns * stiffness)
    masks = [(times >= minimum_time) & (times <= maximum) for maximum in (1.25, 0.65)]
    covariance_factors = []
    for component, mask in enumerate(masks):
        observations = grouped[:, component : 2 * len(offsets) : 2][:, mask]
        covariance = np.cov(observations.T) / len(grouped)
        covariance_factors.append(np.linalg.cholesky(covariance))

    def estimate(blocks_to_use):
        mean = blocks_to_use.mean(axis=0)
        values = []
        chi_squares = []
        for component, mask in enumerate(masks):
            selected_times = times[mask]
            measured = mean[component : 2 * len(offsets) : 2][mask]

            def residual(params):
                slope, amplitude = params
                prediction = amplitude * (
                    np.exp(-slope * selected_times) + np.exp(-slope * (period - selected_times))
                )
                return solve_triangular(covariance_factors[component], prediction - measured, lower=True)

            fit = least_squares(residual, [2.5, max(measured)], bounds=([0.0, 0.0], [20.0, 1.0]))
            values.extend(fit.x)
            chi_squares.append(np.dot(fit.fun, fit.fun) / (len(measured) - 2))

        static_derivative = mean[-4] + mean[-1] - mean[-2] * mean[-3]
        ratio = values[2] / values[0]
        return np.array([*values, static_derivative, ratio]), chi_squares

    full, chi_squares = estimate(grouped)
    leave_one = np.array([estimate(np.delete(grouped, i, axis=0))[0] for i in range(len(grouped))])
    leave_mean = leave_one.mean(axis=0)
    errors = np.sqrt((len(grouped) - 1) * np.mean((leave_one - leave_mean) ** 2, axis=0))
    corrected = full + (len(grouped) - 1) * (full - leave_mean)
    print(
        f'{path} block={int(combine * samples)} tmin={minimum_time:g}:',
        ' '.join(f'{v:.5f}({w:.5f})' for v, w in zip(corrected, errors)),
        'reduced chi2', *(round(x, 2) for x in chi_squares),
    )


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('paths', nargs='+')
    parser.add_argument('--combine', type=int, default=1)
    parser.add_argument('--tmin', type=float, default=0.11)
    args = parser.parse_args()
    for filename in args.paths:
        analyze(filename, args.combine, args.tmin)
