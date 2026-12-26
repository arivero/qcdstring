"""Finite D4 worldsheet. Lengths in inverse compactification mass units.

Independent calculation for the registered pole and moving-end response.
Integrate from the physical turning radius to the probe on each side.
"""
from functools import lru_cache
import math
from math import exp, log, log1p, sqrt, pi, sinh
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

def log_dist(v, p):
    # log(s^3-1) = log(delta) + 2 log cosh(v)
    return 2*(v + log1p(exp(-2*v)) - log(2))-p

def radial(v, p, D):
    d=exp(log_dist(v,p))
    tip=1+D*exp(-p)
    return sqrt(tip)/(1+d)**(2/3), (1+D*d)/tip

def edge(p,cut):
    return (p+cut)*.5+log(2)

@lru_cache(maxsize=256)
def turn(L,D,cut):
    def size(p):
        return 2*quad(lambda v: radial(v,p,D)[0],0,edge(p,cut),
                      epsabs=8e-13,epsrel=2.e-14,points=[p/2],limit=256)[0]-L
    return brentq(size,0.,L+4,xtol=1.e-13)

def columns(L,D,omega2,cut=108,tol=3e-13):
    p=turn(L,D,cut)
    def rhs(v,y):
        dx,w=radial(v,p,D)
        a=omega2*w*dx
        return (y[1]*dx,y[0]*a,y[3]*dx,y[2]*a)
    sol=solve_ivp(rhs,(0.,edge(p,cut)),[1.,0.,0.,1.],method='DOP853',
                  max_step=0.36,atol=tol/L,rtol=tol)
    if not sol.success:raise RuntimeError(sol.message)
    return sol.y[0,-1],sol.y[2,-1]

def mixed(L,D,k,cut=108,tol=3e-13):
    E,O=columns(L,D,k*k,cut,tol)
    return sqrt(1+D*exp(-turn(L,D,cut)))*sinh(k*L)/(k*2*E*O)

def pole(L,D,cut=108,tol=3e-13):
    return brentq(lambda w:columns(L,D,-(w/L)**2,cut,tol)[0],
                  2.0,3.8,xtol=3e-15)

def scalings(L,theta,x=.93,cut=108,tol=3e-13):
    D=1+theta**2
    n=mixed(L,D,x/L,cut,tol)
    n3=mixed(3*L,D,x/L,cut,tol)
    return (turn(L,D,cut), L**3*(pole(L,D,cut,tol)-pi),
            L**3*(n-n3),L**2*(n-1))

def predictions(theta,x=.93):
    D=1+theta**2
    def F(s):
        return log1p(3*s/(s-1)**2)/6-math.atan(sqrt(3)/(2*s+1))/sqrt(3)
    J=2*quad(lambda s:F(s)/(s*s+s+1),1.,math.inf,epsabs=1e-12)[0]
    A=1.5**2*pi/(3*sqrt(3))*D
    B=1.5**3*J*D
    return -2*pi**3*B,2*x**3*B*(1/math.tanh(x)-1/math.tanh(3*x)),-2*x*x*A

def first_poles(L,D,n=4):
    # Even and odd half-string initial conditions alternate by the node theorem.
    def value(x,j):
        return columns(L,D,-(x/L)**2)[j%2]
    return [brentq(value,(j+.75)*pi,(j+1.25)*pi,args=(j,),xtol=5.e-14)/L
            for j in range(n)]

def residual_interval(L,theta,x1,x2):
    D=1+theta**2
    poles=first_poles(L,D)
    def normalized(x):
        return mixed(L,D,x/L)*x/sinh(x)/sqrt(1+D*exp(-turn(L,D,108)))
    def known(x):
        return math.prod(1/(1+(x/L/w)**2) for w in poles)
    B=-log(normalized(x1)/known(x1))
    lower=log1p((x2/L/poles[-1])**2)/log1p((x1/L/poles[-1])**2)
    upper=(x2/x1)**2
    return poles,normalized(x1),known(x2)*exp(-upper*B),known(x2)*exp(-lower*B),normalized(x2)

if __name__=='__main__':
    import numpy as np
    lengths=[12,16,24,32,48,64,96,128,192,256,384]
    for theta in [0,.5]:
        print("Predicted pole, two-length response and one-length response",theta,predictions(theta))
        for cut,tol in [(108,3e-13),(84,5e-14)]:
            data=[]
            for L in lengths:
                p,*obs=scalings(L,theta,cut=cut,tol=tol)
                print(theta,L,cut,tol,p,*obs,flush=True)
                data.append(obs)
            for n in range(3,7):
                invL=384/np.array(lengths[-n:])
                fit=np.polynomial.polynomial.polyfit(invL,data[-n:],2)
                print("quadratic extrapolation divided by 1+theta^2",n,fit[0]/(1+theta**2))
        print("four poles and two momenta",theta,residual_interval(64,theta,1.,2.))
