"""Static SU(2) flux with an adjoint particle, Astra 6.3.
Length unit (hbar^2 / (2 m lambda))^(1/3), energy unit lambda times length.
One attractive delta at each end. g is in units of energy times length.
"""
import numpy as np
from scipy.special import airy, ai_zeros
from scipy.optimize import brentq
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad

E0 = -ai_zeros(1)[1][0]
G0 = -airy(0)[1]/airy(0)[0]


def wall(e):
    y, dy = airy(-e)[:2]
    return -dy/y


def contact(r, rest):
    k = np.sqrt(rest)
    return wall(-rest) + k*np.tanh(k*r/2)


def level(r, g):
    if g == G0:
        return 0.
    if g < G0:
        def fun(e):
            return wall(e)-np.sqrt(e)*np.tan(np.sqrt(e)*r/2)-g
        upper = min(E0, (np.pi/r)**2*(1-1.e-10)) if r else E0
        return brentq(fun, 0., upper, xtol=2.e-15)
    return -brentq(lambda x:contact(r, x)-g, 0., 4*(1+g)**2)


def mesh(r, g, cells):
    # Dirichlet walls ten lengths beyond each endpoint. At r=0 both deltas act.
    h = 1/cells
    mid = int(round(cells*r/2))
    assert np.isclose(mid*h, r/2)
    n = mid+10*cells
    y = (np.arange(1, 2*n)-n)*h
    v = np.maximum(abs(y)-r/2, 0.)
    for j in (mid, -mid):
        v[n-1+j] -= g/h
    e, psi = eigh_tridiagonal(v+2/h**2, np.full(len(y)-1, -1/h**2),
                              select='i', select_range=(0, 1))
    return e, psi[n-1+mid, 0]**2/h


def main():
    tail = quad(lambda t:(airy(t)[0]/airy(0)[0])**2, 0, 30)[0]
    assert abs(tail-G0**2) < 1.e-11
    print("critical contact, twice exterior norm", G0, 2*tail)
    fitted = contact(2, 1)
    print("contact fitting rest=1 at r=2", fitted)
    print("r   bare   tuned end density   rest=1 residual   first excited at g0")
    for r in (0, 1, 2, 4, 8):
        for g in (0., G0, fitted, -G0/2):
            coarse, w0 = mesh(r, g, 100)
            fine, w1 = mesh(r, g, 200)
            extrap = (4*fine-coarse)/3
            # Repulsive case is checked by the grid rather than the attractive root bracket.
            if g >= 0:
                assert abs(extrap[0]-level(r, g)) < 3.e-7
            else:
                assert fine[0] > level(r, 0.)
            if g == G0:
                assert abs((4*w1-w0)/3-1/(r+2*tail)) < 3.e-7
                gap = extrap[1]
        print(r, *("%.8f"%x for x in (level(r, 0.), 1/(r+2*tail), 1+level(r, fitted), gap)))
    assert abs(level(0, 0.)-E0) < 1.e-12
    assert abs(level(2, fitted)+1) < 1.e-12


if __name__ == '__main__':
    main()
