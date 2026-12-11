"""Polarized strains on a twisted S3. Run from the paper directory."""
import numpy as np
from scipy.special import eval_jacobi, roots_legendre
from scipy.linalg import eigh_tridiagonal
import matplotlib.pyplot as plt


def jacobi(q, sign, size, t, w):
    # sign = 0 (vacuum), +1 or -1 (one unit of signed-plane angular momentum).
    a, b = max(0, -sign), max(0, sign)
    n = np.arange(size)
    ell = 2*n+a+b
    z = ell.astype(float)
    diagonal = np.zeros(size) if not sign else sign / (z*(z+2))
    j, s = n[1:], z[1:]
    off = 2/s*np.sqrt(j*(j+a)*(j+b)*(j+a+b)/(s*s-1))
    e, v = eigh_tridiagonal(ell*(ell+2)/2-q*diagonal, -q*off)
    p = eval_jacobi(n[:, None], a, b, t[None, :])
    if sign:
        p *= np.sqrt((1+sign*t)/2)
    p /= np.sqrt((p**2)@w)[:, None]
    return e, v.T@p


def spectrum(q, size=48):
    t, w = roots_legendre(size+3)
    w /= 2
    e, f = jacobi(q, 0, size, t, w)
    polarization = (w*t)@(f[0]**2)
    row = [e[0], polarization]
    for sign in [1, -1]:
        ev, u = jacobi(q, sign, size, t, w)
        weights = (u@(w*f[0]*np.sqrt((1+sign*t)/4)))**2
        total = (1+sign*polarization)/4
        assert abs(weights.sum()-total) < 3e-12
        assert abs(weights@(ev-e[0]) - .5*(1-total)) < 1e-10
        row += [ev[0]-e[0], weights[0], weights[1:].sum()]
    return np.array(row)


def cells(q, size):
    # Independent discretization in D, factoring out the endpoint power.
    edge = np.linspace(-1., 1., size+1)
    t = (edge[1:]+edge[:-1])/2
    row = []
    for sign in (0, 1, -1):
        mass = 1+sign*t
        p = 2*(1-edge**2)*(1+sign*edge)*(size/2)**2
        diag = (p[1:]+p[:-1])/mass-q*t+1.5*abs(sign)
        off = -p[1:-1]/np.sqrt(mass[1:]*mass[:-1])
        e, v = eigh_tridiagonal(diag, off, select='i', select_range=(0, 0))
        if not sign:
            ground, f = e[0], v[:, 0]
            row += [ground, (f*f)@t]
        else:
            source = f*np.sqrt(mass/4)
            w = (source@v[:, 0])**2
            row += [e[0]-ground, w, source@source-w]
    return np.array(row)


def optics():
    x = np.geomspace(.001, 24., 1000)
    a = x/np.sinh(x)
    h2 = 2*x/np.tanh(x)-a*a-1
    f2 = np.sinh(x)/np.sqrt(h2)
    # Worst transverse plane of the full two by two optical form
    # minus the projected angular metric, in smooth-gauge coordinates.
    u = (1-a)/2
    matrix = np.array([[f2*(h2/4+u*u), f2*u], [f2*u, f2-1]])
    mineig = np.linalg.eigvalsh(matrix.transpose(2, 0, 1))[:, 0]
    assert mineig.min() > 0
    print('minimum sampled optical eigenvalue', mineig.min())


def checks():
    optics()
    print('q  eps0  D  gap+  w+  rest+  gap-  w-  rest-')
    for q in (0., .1, .5, 1., 2., 4., 9., 16., 100., 1e4):
        r = spectrum(q, 96)
        print('%g'%q, *(f'{x:.10f}' for x in r))
        assert np.max(abs(r-spectrum(q, 64))) < 1e-9
        assert np.max(abs(spectrum(-q, 96)-r[[0,1,5,6,7,2,3,4]]*
                          [1,-1,1,1,1,1,1,1])) < 1e-9
    for q in (.2, .05, .01, .002):
        e, d, x, u, p, y, v, r = spectrum(q)
        print('weak q, E0/q^2, splitting/(2q), mean curvature coefficient,',
              'weight slope, avg rest/q^2', q, e/q**2, (y-x)/(2*q),
              ((x+y)/2-1.5)/q**2, (u-v)/(2*q), (p+r)/(2*q*q))
    for n in (128, 512, 2048, 8192):
        delta = np.max([abs(cells(q,n)-spectrum(q)) for q in
                        (.1, 1., 4., 16.)], axis=0)
        print('cell max absolute errors', n, delta)
    assert max(delta) < 3e-6


def plot():
    q = np.linspace(0, 16, 161)
    rows = np.array([spectrum(x, 24) for x in q])
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.1, 3.2), layout='constrained')
    for i, label, c in [(2, 'aligned plane', '#006f75'), (5, 'other plane', '#ae421f')]:
        a.plot(q,rows[:,i],color=c,label=label,lw=2)
        b.plot(q,rows[:,i+1],color=c,lw=2)
    a.axhline(.5, color='.55', lw=1, ls=':')
    a.legend(frameon=False, loc='upper left',fontsize=9)
    a.set_ylabel(r'Gap $KL\,\Delta E$')
    b.set_ylabel('First weight per component')
    for ax in a, b:
        ax.set(xlabel=r'Twist product $q$', xlim=(0,16), ylim=(0,None))
        ax.spines[['right','top']].set_visible(False)
        ax.set_xticks(range(0,17,4))
    fig.savefig('results/lines.png',dpi=215)


if __name__ == '__main__':
    checks()
    plot()
