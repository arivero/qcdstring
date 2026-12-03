#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <vector>

using Spin = std::array<double, 4>;
using Axis = std::array<double, 3>;
using Adjoint = std::array<double, 9>;

template <std::size_t n>
double dot(const std::array<double, n>& a, const std::array<double, n>& b) {
    double sum = 0;
    for (std::size_t i = 0; i < n; ++i) {
        sum += a[i] * b[i];
    }
    return sum;
}

// Scaling by exp(-s) keeps the temporal projection finite at large stiffness.
double scaled_bessel(int order, double s) {
    if (s < 500) {
        return std::exp(-s) * std::cyl_bessel_i(double(order), s);
    }
    double series = 1;
    double term = 1;
    for (int k = 1; k <= 6; ++k) {
        double odd = 2 * k - 1;
        term *= (odd * odd - 4 * order * order) / (8 * k * s);
        series += term;
    }
    return series / std::sqrt(2 * std::acos(-1.) * s);
}

class Worldsheet {
public:
    int ns, nt, volume;
    double stiffness;

    Worldsheet(int sites, double k, int seed, double aspect, bool open_time)
        : ns(sites), nt(std::lround(aspect * k * sites)), volume(ns * nt), stiffness(k),
          rng(seed), spin(volume), neighbors(volume), cluster_number(volume) {
        cluster.reserve(volume);
        for (int t = 0; t < nt; ++t) {
            for (int x = 0; x < ns; ++x) {
                int i = t * ns + x;
                spin[i] = {1., 0., 0., 0.};
                neighbors[i] = {t * ns + (x + 1) % ns, t * ns + (x + ns - 1) % ns,
                                ((t + 1) % nt) * ns + x, ((t + nt - 1) % nt) * ns + x};
                if (open_time && t == nt - 1) neighbors[i][2] = -1;
                if (open_time && t == 0) neighbors[i][3] = -1;
            }
        }
    }

    int cluster_update() {
        Spin axis;
        for (double& value : axis) value = normal(rng);
        double norm = std::sqrt(dot(axis, axis));
        for (double& value : axis) value /= norm;

        ++epoch;
        cluster.clear();
        int seed = std::uniform_int_distribution<int>(0, volume - 1)(rng);
        cluster_number[seed] = epoch;
        cluster.push_back(seed);
        for (std::size_t pos = 0; pos < cluster.size(); ++pos) {
            int i = cluster[pos];
            double projection = dot(axis, spin[i]);
            for (int j : neighbors[i]) {
                if (j < 0 || cluster_number[j] == epoch) continue;
                double d = 2 * stiffness * projection * dot(axis, spin[j]);
                if (d > 0 && uniform(rng) > std::exp(-d)) {
                    cluster_number[j] = epoch;
                    cluster.push_back(j);
                }
            }
        }
        for (int i : cluster) {
            double reflection = 2 * dot(axis, spin[i]);
            for (int component = 0; component < 4; ++component) {
                spin[i][component] -= reflection * axis[component];
            }
        }
        return static_cast<int>(cluster.size());
    }

    std::vector<double> temporal_seam() const {
        Spin q{};
        // The seam kernel depends on the quaternion sum of g_first g_last^dagger.
        for (int x = 0; x < ns; ++x) {
            const Spin& first = spin[x];
            const Spin& last = spin[(nt - 1) * ns + x];
            q[0] += dot(first, last);
            for (int j = 0; j < 3; ++j) {
                int u = (j + 1) % 3 + 1;
                int v = (j + 2) % 3 + 1;
                q[j + 1] += last[0] * first[j + 1] - first[0] * last[j + 1]
                          + first[u] * last[v] - first[v] * last[u];
            }
        }
        double norm = std::sqrt(dot(q, q));
        double s = stiffness * norm;
        double maximum = stiffness * ns;
        double scale = std::pow(maximum, 1.5) * std::exp(s - maximum);
        if (s == 0) return {scale / 2, 0, 0};
        double c = q[0] / norm;
        return {scale * scaled_bessel(1, s) / s,
                scale * scaled_bessel(2, s) * (2 * c) * 2 / s,
                scale * scaled_bessel(3, s) * (4 * c * c - 1) * 3 / s};
    }

    std::vector<double> spatial_twists(const std::vector<int>& offsets) const {
        std::vector<Spin> mean_spin(nt);
        std::vector<Adjoint> mean_bond(nt);
        Axis left{}, right{};
        Adjoint mixed{};
        double aligned = 0;
        for (int t = 0; t < nt; ++t) {
            for (int x = 0; x < ns; ++x) {
                int site = t * ns + x;
                const Spin& p = spin[site];
                const Spin& q = spin[neighbors[site][0]];
                aligned += stiffness * dot(p, q);
                for (int h = 0; h < 4; ++h) mean_spin[t][h] += p[h] / ns;

                // Pauli coefficients of Re tr(g^dagger U_L g_next U_R^dagger)/2.
                double vector_dot = 0;
                for (int h = 1; h <= 3; ++h) vector_dot += p[h] * q[h];
                for (int a = 0; a < 3; ++a) {
                    int u = (a + 1) % 3 + 1;
                    int v = (a + 2) % 3 + 1;
                    double cross = p[u] * q[v] - p[v] * q[u];
                    left[a] += stiffness * (q[0] * p[a + 1] - p[0] * q[a + 1] + cross);
                    right[a] += stiffness * (p[0] * q[a + 1] - q[0] * p[a + 1] + cross);
                    for (int b = 0; b < 3; ++b) {
                        double bond = p[a + 1] * q[b + 1] + q[a + 1] * p[b + 1];
                        if (a == b) {
                            bond += p[0] * q[0] - vector_dot;
                        } else {
                            int c = 3 - a - b;
                            double sign = (a + 1) % 3 == b ? 1 : -1;
                            bond += sign * (p[0] * q[c + 1] + p[c + 1] * q[0]);
                        }
                        mean_bond[t][3 * a + b] += bond / ns;
                        mixed[3 * a + b] += stiffness * bond;
                    }
                }
            }
        }

        std::vector<double> result;
        for (int d : offsets) {
            double vector_corr = 0;
            double bond_corr = 0;
            for (int t = 0; t < nt; ++t) {
                int other = (t + d) % nt;
                vector_corr += dot(mean_spin[t], mean_spin[other]);
                bond_corr += dot(mean_bond[t], mean_bond[other]);
            }
            result.push_back(vector_corr / (4 * nt));
            result.push_back(bond_corr / (36 * nt));
        }

        // The full angle derivative includes the exchanges of the linear currents.
        double left_sq = dot(left, left) / 3;
        double right_sq = dot(right, right) / 3;
        double mixed_sq = dot(mixed, mixed) / 9;
        double three_point = 0;
        for (int a = 0; a < 3; ++a) {
            for (int b = 0; b < 3; ++b) {
                three_point += left[a] * mixed[3 * a + b] * right[b] / 9;
            }
        }
        double scale = double(nt) * ns * ns * ns * stiffness * stiffness * stiffness;
        // Centering aligned by a fixed constant preserves the covariance.
        double x = (left_sq - (aligned - stiffness * volume)) / std::sqrt(scale);
        double y = (right_sq - (aligned - stiffness * volume)) / std::sqrt(scale);
        result.push_back((aligned - 2 * (left_sq + right_sq) + 2 * mixed_sq + 4 * three_point) / scale);
        result.insert(result.end(), {x, y, x * y});
        return result;
    }

private:
    std::mt19937_64 rng;
    std::uniform_real_distribution<double> uniform{0., 1.};
    std::normal_distribution<double> normal;
    std::vector<Spin> spin;
    std::vector<std::array<int, 4>> neighbors;
    std::vector<unsigned> cluster_number;
    std::vector<int> cluster;
    unsigned epoch = 0;
};

int main(int argc, char** argv) {
    if (argc != 6 && argc != 7) {
        throw std::invalid_argument("Usage: mc Ns K seed blocks samples-per-block [temporal-aspect]");
    }
    int ns = std::stoi(argv[1]);
    double k = std::stod(argv[2]);
    int seed = std::stoi(argv[3]);
    int blocks = std::stoi(argv[4]);
    int samples = std::stoi(argv[5]);
    bool temporal = argc == 7;
    double aspect = temporal ? std::stod(argv[6]) : 10.;
    if (ns < 2 || k <= 0 || blocks < 1 || samples < 1 || aspect * k * ns < 1.5) {
        throw std::invalid_argument("Use a positive stiffness, at least two sites in each direction and positive sample counts.");
    }
    Worldsheet lattice(ns, k, seed, aspect, temporal);
    std::vector<int> offsets;
    for (double f : {0., 0.08, 0.12, 0.16, 0.22, 0.3, 0.4, 0.5, 0.65, 0.8, 1.0, 1.25, 1.5}) {
        int d = std::lround(f * k * ns);
        if (offsets.empty() || offsets.back() != d) offsets.push_back(d);
    }

    for (long long count = 0; count < 180LL * lattice.volume;) count += lattice.cluster_update();
    constexpr int calibration_steps = 2000;
    long long reflected = 0;
    for (int n = 0; n < calibration_steps; ++n) reflected += lattice.cluster_update();
    int separation = std::max(2, int(std::lround(double(calibration_steps) * lattice.volume / reflected)));

    std::cout << "# Ns K Nt seed blocks samples-per-block cluster-updates-per-sample\n# "
              << ns << ' ' << k << ' ' << lattice.nt << ' ' << seed << ' ' << blocks
              << ' ' << samples << ' ' << separation << '\n';
    if (temporal) {
        std::cout << "# seam coefficients Z0, Z1/2, Z1 with common normalization\n";
    } else {
        std::cout << "# offsets";
        for (int d : offsets) std::cout << ' ' << d;
        std::cout << '\n';
    }
    std::cout << std::setprecision(13);
    for (int b = 0; b < blocks; ++b) {
        std::vector<double> means(temporal ? 3 : 2 * offsets.size() + 4);
        for (int n = 0; n < samples; ++n) {
            for (int j = 0; j < separation; ++j) lattice.cluster_update();
            auto values = temporal ? lattice.temporal_seam() : lattice.spatial_twists(offsets);
            for (std::size_t j = 0; j < means.size(); ++j) means[j] += values[j] / samples;
        }
        for (size_t i = 0; i < means.size(); ++i) {
            if (i) std::cout << ' ';
            std::cout << means[i];
        }
        std::cout << '\n';
    }
}
