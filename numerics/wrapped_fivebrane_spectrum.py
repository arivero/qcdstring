"""Transfer kernel of the tip rotor and Rayleigh quotient of the angular tensor."""

from math import cos, exp, log, pi, sin, sinh, sqrt, tanh

from scipy.integrate import quad


def angular_mean(function):
    """Uniform S³ measure for a function of one Cartesian coordinate."""
    def integrand(theta):
        return (2 / pi) * sin(theta) ** 2 * function(cos(theta))

    return quad(integrand, 0, pi, epsabs=1e-14, epsrel=1e-12)[0]


def transfer_energies(kappa):
    def kernel(x):
        return exp(kappa * (x - 1))

    constant = angular_mean(kernel)
    vector = angular_mean(lambda x: kernel(x) * x)
    tensor = angular_mean(lambda x: kernel(x) * (4 * x**2 - 1) / 3)
    return -2 * kappa * log(vector / constant), -2 * kappa * log(tensor / constant)


def rayleigh_density(rho):
    x = 2 * rho
    sphere_radius_sq = rho / tanh(x) - (rho / sinh(x)) ** 2 - 0.25
    radius_sq_derivative = (1 + (x / sinh(x)) ** 2) / tanh(x) - 2 * x / sinh(x) ** 2
    half_log_weight_derivative = 1 / tanh(x) + radius_sq_derivative / (4 * sphere_radius_sq)
    phase = pi * (rho - 1) / 3
    chi = sqrt(2 / 3) * sin(phase)
    chi_derivative = sqrt(2 / 3) * (pi / 3) * cos(phase)
    return (chi_derivative - half_log_weight_derivative * chi) ** 2 + 2 * chi**2 / sphere_radius_sq


if __name__ == "__main__":
    for kappa in (25, 100, 400):
        vector, tensor = transfer_energies(kappa)
        print(f"kappa={kappa:3}, 2I times gaps=({vector:.8f}, {tensor:.8f}), ratio={tensor/vector:.8f}")
    vector_weight = angular_mean(lambda x: x**2)
    tensor_weight = angular_mean(lambda x: (4 * x**2 - 1) ** 2 / 12)
    print(f"Strain weights = ({vector_weight:.10f}, {tensor_weight:.10f})")
    mean, _ = quad(rayleigh_density, 1, 4, epsabs=1e-12, epsrel=1e-12)
    print(f"N alpha' times mean squared mass = {mean:.10f}")
    print(f"Mass bound for half the spectral weight, in units of 1/b = {sqrt(2 * mean):.9f}")
