# Reproducing the spatial and temporal holonomy experiments

The C++17 program samples pointwise unit spins in two Euclidean dimensions using single-cluster reflections. `g++`, Python 3, NumPy, SciPy and mpmath suffice. The closed-cylinder files are the actual block averages for the reported runs. Each row begins with a vector and a bond-quadrupole correlator at each temporal offset in the header, then the four static-cumulant statistics. The open-cylinder files contain three block-averaged character coefficients. The corresponding ratios and fits are computed after averaging. The integer spatial lattice size is independent of the spin dimension.

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic holonomy_worldsheet.cpp -o mc
./mc 4 12 199112 192 32 > main-n4k12.dat
./mc 4 24 199124 192 32 > main-n4k24.dat
./mc 4 48 199148 192 32 > main-n4k48.dat
./mc 8 24 199224 192 32 > main-n8k24.dat
./mc 4 48 330251 512 128 .25 > projected-025.dat
./mc 4 48 330401 512 128 .40 > projected-040.dat
./mc 4 48 330551 512 128 .55 > projected-055.dat
./mc 4 48 330721 512 128 .72 > projected-072.dat
./mc 4 48 330901 512 128 .90 > projected-090.dat
OPENBLAS_NUM_THREADS=1 python3 analysis.py --combine 2 main-n*.dat
OPENBLAS_NUM_THREADS=1 python3 analysis.py --combine 4 --tmin .19 main-n*.dat
OPENBLAS_NUM_THREADS=1 python3 analyze_seam.py projected-*.dat
OPENBLAS_NUM_THREADS=1 python3 source_check.py
```

On the main grids the closed time extent is $10KN_s$. On the open grid it is the nearest integer to the final argument times $KN_s$. At each time extent the first 180 updated lattice volumes and 2,000 calibration clusters are discarded. The calibration determines a fixed, configuration-independent update count between measurements during production. Gauge-equivalent rotation axes and time origins are averaged when available. The program uses a single CPU core. The finite-$K$ simulations cover the two-dimensional angular effective theory.
