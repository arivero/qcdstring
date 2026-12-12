"""Magnetic BPS string and independent Gauss projection in units g=v=1.

Run from the paper directory with
OPENBLAS_NUM_THREADS=1 python3 code/gauge.py > results/gauge.txt
"""
import numpy as np
from scipy.integrate import solve_bvp, simpson, cumulative_simpson
from scipy.special import i0, k0, j0
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
import matplotlib.pyplot as plt


def profiles(kappa, x0, xmax, tol):
    # Four first-order profile equations in t = log x.
    t = np.linspace(np.log(x0), np.log(xmax), 401)
    x = np.exp(t)
    y = np.array([np.tanh(.6*x), np.ones_like(x), np.exp(-x*x/4), np.exp(-x*x/4)])

    def equations(t, y):
        a, b, f, g = y
        z = np.exp(2*t)*.5
        return np.array([a*(f+g)/2, b*(f-g)/2, -kappa**2*z*(2-a*a-b*b),
                         -z*(b*b-a*a)])

    def ends(l, r):
        return np.array([l[2]-1, l[3]-1, r[0]-1, r[1]-1])
    sol = solve_bvp(equations, ends, t, y, tol=tol, max_nodes=50000)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


def gauss(t, a, b, g):
    # Independent centred finite differences of the original Gauss equation.
    # No ratio A/B is used as an input or as an initial guess.
    dt = t[1]-t[0]
    x = np.exp(t)
    diag = 2/dt**2+g*g+x*x*(a*a+b*b)/2
    off = -np.ones(len(t)-3)/dt**2
    source = (x*x*a*b)[1:-1]
    source[-1] += 1/dt**2
    h = spsolve(diags([off, diag[1:-1], off], [-1, 0, 1], format='csc'), source)
    return np.r_[0., h, 1.]


def response(kappa, x0=1.e-8, xmax=68., tol=2.e-10, intervals=32768, display=True):
    sol = profiles(kappa, x0, xmax, tol)
    t = np.linspace(np.log(x0), np.log(xmax), intervals+1)
    x = np.exp(t)
    a, b, f, g = sol.sol(t)
    S, D = 2-a*a-b*b, b*b-a*a
    h = gauss(t, a, b, g)
    current = (a*a+b*b-2*h*a*b)/2
    Kdensity = np.gradient(h, t, edge_order=2)**2+(g*h)**2
    Kdensity += x*x*((a-h*b)**2+(h*a-b)**2)/2

    def integral(v):
        return simpson(v, x=t)
    def radius(d):
        return integral(x**4*d)/integral(x**2*d)
    def transform(d,p):
        return integral(x*x*d*j0(p*x))/integral(x*x*d)
    W = integral(x*x*S*kappa*kappa*g/2)
    s2, d2 = radius(S), radius(D)
    singlet_error = s2-5/kappa**2-1
    adjoint_error = d2-6-2*(1/kappa**2-1)*W
    sign = np.sign(kappa-1)
    if sign:
        assert sign*(W-.5)>0 and sign*(d2-s2)>0 and sign*(b[0]-1)>0
    assert np.min(S)>-1.e-10 and np.min(D)>-1.e-10
    assert max(abs(singlet_error), abs(adjoint_error)) < 5.e-6
    assert abs(integral(Kdensity)-1)<1.e-6
    if display:
        print(f'e/g {kappa:.6g}  intervals {intervals}  x0 {x0:g}  xmax {xmax:g}  '
              f'tol {tol:g}  nodes {sol.x.size}')
        print(f'Binner/v {b[0]:.10f}  W {W:.10f}  RS2 {s2:.10f}  RD2 {d2:.10f}  '
              f'moment residuals {singlet_error:.3g} {adjoint_error:.3g}')
        print(f'int S e^2/(4pi) {integral(x*x*S*kappa**2/2):.10f} '
              f'int D g^2/(4pi) {integral(x*x*D/2):.10f} '
              f'K g^2/(2pi) {integral(Kdensity):.10f}')
        print(f'max |h-A/B| {np.max(abs(h-a/b)):.3g}  '
              f'max |J-D/2| {np.max(abs(current-D/2)):.3g}  '
              f'int J g^2/(2pi) {integral(x*x*current):.10f}  '
              f'RJ2 {radius(current):.9f}')
        for p in (.25,.5,1.):
            print(f'p {p:g}  S {transform(S,p):.10f}  D {transform(D,p):.10f}  '
                  f'J {transform(current,p):.10f}  |D|^2 {transform(D,p)**2:.10f}')
        print()
    return s2, d2, W, x, S, D, f, g


def curvature(x,S):
    # Green kernel of the free 2-dimensional modified Helmholtz operator.
    # Evaluate each tail in its own direction to avoid a subtraction.
    def forward(y):
        return cumulative_simpson(y, x=x, initial=0.)
    def backward(y):
        return cumulative_simpson(y[::-1], x=-x[::-1], initial=0.)[::-1]
    w = (k0(x)*forward(x*S*i0(x))+i0(x)*backward(x*S*k0(x)))/2
    return 2*simpson(x*w*w, x=x)


def plot(samples):
    fig, axs = plt.subplots(1,2,figsize=(8.4,3.15),layout='constrained')
    for kappa, data in samples.items():
        _,_,_,x,S,D,f,g = data
        for j,(ax,value) in enumerate(zip(axs,[f,g])):
            ax.plot(x, value, label=f'{kappa:g}', lw=1.8)
            ax.set(xlim=(0,8),ylim=(0,1.02),xlabel=r'$gv r$',
                   ylabel=['Singlet fraction outside','Flavour fraction outside'][j])
            ax.spines[['right','top']].set_visible(False)
    axs[0].legend(title=r'$e/g$',frameon=False)
    fig.savefig('results/gauge.png',dpi=215)


if __name__ == '__main__':
    # A shorter interval, shown separately to diagnose the long singlet tail.
    t = np.linspace(np.log(1.e-7), np.log(40.), 8193)
    a, b, _, _ = profiles(.5, 1.e-7, 40., 2.e-8).sol(t)
    S = 2-a*a-b*b
    rs2 = simpson(np.exp(4*t)*S,x=t)/simpson(np.exp(2*t)*S,x=t)
    print(f'Short interval e/g=0.5 xmax=40 RS2 {rs2:.9f}')
    print('Coarse runs')
    for kappa in (.5,1.,2.):
        response(kappa,x0=1.e-7,xmax=52.,tol=2.e-8,intervals=8192)
    print('Fine runs')
    samples = {k:response(k) for k in (.5,1.,2.)}
    s0,d0,w0,x,S,*_ = samples[1.]
    slope = curvature(x,S)
    print(f'Green W slope {slope:.10f}  predicted D quadratic {3-4*slope:.10f}')
    print('step, singlet slope, adjoint slope, W slope, adjoint quadratic')
    for eps in (.04,.02,.01,.005,.0025):
        sp,dp,wp,*_ = response(1+eps, display=False)
        sm,dm,wm,*_ = response(1-eps, display=False)
        print(f'{eps:.5f} {(sp-sm)/(2*eps):.9f} {(dp-dm)/(2*eps):.9f} '
              f'{(wp-wm)/(2*eps):.9f} {(dp+dm-2*d0)/(2*eps*eps):.9f}')
    plot(samples)
