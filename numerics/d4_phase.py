"""Finite-volume checks of the separable phase response, R=F_m=1."""
import numpy as np
from scipy.linalg import eigh, solve
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import exp1

m=.2


def box(side,g,n):
    j=np.arange(-n,n+1)
    p2=((j[:,None]**2+j**2)*(2*np.pi/side)**2).ravel()
    f=np.exp(-p2/2)/side
    id0=np.eye(1,len(f),len(f)//2)[0]
    one=side*id0
    V=m*m*np.eye(len(f))-g*np.outer(f,f)
    H=np.diag(p2)+V
    eig,U=eigh(H,subset_by_index=[0,0])
    shift=eig[0]-m*m
    assert 0<eig[0]<m*m
    print('box',side,'g',g,'n',n,'shift',f'{shift:.11g}','ratio',f'{-shift*side**2/g:.9f}',
          'constant-mode weight',f'{U[len(f)//2,0]**2:.10f}')
    if g==.01:
        assert abs(-shift*side**2/g-1)<.01
    for x in [0,.25,1,4]:
        u=x*m*m
        b=V@one
        # Schur complement for the full dynamical Gaussian field.
        val=one@b-b@solve(H+u*np.eye(len(f)),b,assume_a='pos')-side**2*m*m*u/(m*m+u)
        pred=-g*(u/(u+m*m))**2/(1-g*sum(f*f/(p2+m*m+u)))
        assert abs(val-pred)<1.e-7*abs(pred)+1.e-13
        if n==8:
            print('u/m^2',x,'excess/c',f'{-val/g:.10f}','abs residual',f'{abs(val-pred):.3g}')


def continuum(g):
    # y=log(p^2), integrate through the transition y=log(kappa^2)
    def residual(z):
        f=lambda y:np.exp(-np.exp(y))/(1+np.exp(z-y))
        return quad(f,z-60,6,points=[z,0],epsabs=1.e-12,epsrel=1.e-12)[0]-4*np.pi/g
    z=brentq(residual,-45,-1,xtol=1.e-13)
    x=np.exp(z)
    assert abs(np.exp(x)*exp1(x)-4*np.pi/g)<1.e-10
    assert abs(z+4*np.pi/g+np.euler_gamma)<.001
    print('plane g',g,'kappa^2',f'{x:.12g}','log constant',f'{z+4*np.pi/g:.10f}')


if __name__=='__main__':
    for side in [8,12]:
        for g in [.01,.1]:
            for n in [6,8]:
                box(side,g,n)
    for g in [.5,1.]:
        continuum(g)
