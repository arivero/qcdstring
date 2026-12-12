"""Finite two-patch comparison on the same deformed D3 surface, in units b=1."""
import numpy as np
from scipy.integrate import quad
from sphere import Brane


def compare(fraction):
    brane = Brane(np.pi*fraction)
    # Finite, smooth graph and exact flux perturbation through j=4.
    q = np.array([.017,.041,-.015,.009,-.003,.027,-.03,.007,.003])
    vel = np.array([-.019,.031,.003,.008,.001,-.017,.021,.005,-.009])
    north, _, _ = brane.density(q,vel)
    psi = brane.k+q[:brane.n]@brane.Y
    assert min(psi)>0 and max(psi)<np.pi
    # In the original oriented coordinates integrate H from the south pole.
    def potential(u):
        return quad(lambda x: 2*np.sin(x)**2,np.pi,u,
                    epsabs=1.e-13,epsrel=1.e-13)[0]
    h = np.array([potential(u) for u in psi])
    curvature = -np.pi*(fraction-1) + q[brane.n:]@brane.dA
    assert abs(curvature@brane.w+np.pi*(fraction-1)) < 1.e-13
    # Independent expansion of minus the determinant of (34).
    t, z = vel[:brane.n]@brane.Y, q[:brane.n]@brane.dY
    a = vel[brane.n:]@brane.A
    b = np.sin(psi)**2/brane.d + z*z
    c = np.sin(psi)**2*brane.d
    def density(F):
        return np.sqrt((1-t*t)*(b*c+F*F)+(t*z)**2*c+2*t*z*F*a-b*a*a)
    south = density(h+curvature)
    wrong = density(h+curvature-np.pi)
    err = max(abs(north-south))
    ctrl = max(abs(north-wrong))
    print('k/N=%.6f  max density error %.3e  without relabelling %.6f'%(fraction,err,ctrl))
    assert err<1.e-13 and ctrl>1


if __name__ == '__main__':
    for x in [1/6,1/3,1/2,2/3,5/6]:
        compare(x)
