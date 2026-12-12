# Four-colour winding and charge measurements

[Analysis and limitations](../../ideas/su4-measurement.md) · [PDF](../../ideas/su4-measurement.pdf) · [Pre-measurement choices and subsequent controls](protocol.md) · [Original prediction](../../ideas/twisted-flux-response.md)

The five compressed measurement archives contain individual time series, including both spatial smoothing depths. Reproduce the analysis from this directory using Python 3, NumPy and, for the checks and plot, mpmath and Matplotlib.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 reduce.py gaps
python3 reduce.py first
python3 reduce.py all
python3 summary.py > data/summary.txt
python3 trace_check.py > data/trace.txt
python3 scale.py > data/scale.txt
python3 histories.py > data/histories.txt
python3 angles.py > data/angles.txt
python3 figure.py
python3 ../../outputs/build_article.py ../../ideas/su4-measurement.md
~~~

## Reading the data

Each of l6, l8, l10, long6 and repeat10 in data/ has a compressed NumPy file with array **series**. The first axes are stream and consecutive observation. The last axis starts with the normalized plaquette and three clover charges. Reshape the remainder as (2,T,3) per observation. For each of two spatial smoothing depths and each time slice the entries are real and imaginary traced fundamental winding and real traced antisymmetric winding, averaged over the transverse plane. There is no factor of the inverse representation dimension. The data are the measured winding and charge observables in single precision. No gauge field snapshots are required for these estimators. New operators or an alternative flow integrator require new fields.

The stage files gaps.json, first.json and all.json preserve the granularity of the held-out comparison. The five-observable vectors in the last file are ordered as $LD_1,LD_2,LC_1,LV_1,LC_2$. Each **cov** is a delete-block covariance in the same order. Errors are absolute single standard errors. The key **main** uses 100 observations per block, **large** uses 200 or 250 and **small** uses 50. **less** uses the first spatial smoothing, **complex** fits both oriented logarithms without imposing the reflection identities. **rawmid** uses the earlier integer charge, and **rawq1** through **rawq3** use unrounded charges divided by their slopes against the final integer. The diagnostics in **periodic** and **constant** are conditional thermal estimates. **step** holds adjacent estimates by starting separation. The extra files ending in **-time.npz** give full cross-time covariances. Each entry of **labels** names a start and end separation in lattice units and indexes a block of five consecutive components in **central**, **error**, **bias** and the two axes of **cov**. Some large covariance matrices have more components than independent blocks. They must not be inverted without controlling their rank.

In summary.txt **P43** is $L(C_1-4D_1+3D_2/2)$ and **short** is $L(D_2-2V_1)$. The entries **odd**, **even** are $L(C_2-3D_2+4V_1)$ and $L(C_1-C_2/2-4D_1+2D_2)$, and **tower_cap** is $L(C_1-D_1)$. The label **tower** in the stage JSON is the difference from an algebraic extension of the tower equation. Test its physical domain before interpreting it. The five-component **bias** entry is the ordinary jackknife bias estimate, separate from the reported central value. The scale inputs and the choice of common physical times are in the analysis.

The two-angle check in angles.py reads the same measured series. In angles.json the seven entries are $LD_2,LU,LF$ at $\eta=0.5$, the same three at $\eta=1$, then their $LF$ difference (second minus first). Each pair under **weights** gives the nominal effective fraction for the reflection-averaged weights and the largest fraction of total weight in one block. The two data columns come from reweighting the same observations. The independent physical test of [P48](../../PREDICTIONS.md#p48--a-two-angle-test-of-the-carrier-of-odd-electric-flux) is pending.

## Generating new ensembles

The run script is a record of the production parameters. Its last line is the additional pair of fine streams specified after reviewing the first topology histories. The build used CUDA 12.4, GCC 11 and an RTX 3060. The output directory must be new or disposable. Run a fresh simulation outside the checkout. The archive command writes the measured series back to data/ and should only be used in a separate copy for comparison.

~~~sh
out=$(mktemp -d)
bash run.sh "$out"
python3 reduce.py archive --root "$out"
nvcc -O3 -arch=sm_86 -ccbin g++-11 controls.cu -o "$out/check"
"$out/check"
~~~

The numerical generator uses single-precision links, a separate xoshiro128** state per site initialized from a SplitMix64 sequence, and ordered even-odd colour subgroup updates. GPU arithmetic and compiler changes can alter a Markov trajectory. Reproduction of the analysis is distinct from repeating the ensemble generation. The original run used the same main function with the implicit successful return at its end. The explicit return added later avoids a warning in the control program which includes the kernels under a renamed entry point.
