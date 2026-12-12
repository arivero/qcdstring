"""Euclidean flip action, and a separate moving-string kinematic check."""
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from tunnel import spectrum


def relax(n, theta, seed, extent=8):
    # L=K=1. Unit vectors at the interior sites, fixed north/south ends.
    x = np.arange(n)/n
    nt = int(2*extent*n/abs(theta))
    dt = (2*extent/abs(theta))/nt
    t = np.linspace(-extent,extent,nt+1)[1:-1,None]
    rng = np.random.default_rng(seed)
    ang = 2*np.arctan(np.exp((.55+.06*seed)*t+.6*np.cos(2*np.pi*x)))
    phi = .4*seed+.7*np.sin(2*np.pi*x)+.3*np.tanh(t)
    st = np.sin(ang)
    start = np.stack((st*np.cos(phi),st*np.sin(phi),np.cos(ang)),axis=2)
    start += rng.normal(0,.035,start.shape)
    a = theta/n
    R = np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]])
    field = np.zeros((nt+1,n,3))
    field[0,:,2],field[-1,:,2] = 1,-1

    def objective(y):
        r = y.reshape(start.shape)
        lengths = np.linalg.norm(r,axis=-1,keepdims=True)
        field[1:-1] = r/lengths
        d = np.diff(field,axis=0)
        s = np.roll(field,-1,axis=1)@R-field
        # The auxiliary radial penalty has minimum zero at every site.
        action = ((d*d).sum()/(dt*n)+(s*s).sum()*dt*n+((lengths-1)**2).sum())/2
        grad = -np.diff(d,axis=0)/(dt*n)
        grad += (np.roll(s,1,axis=1)@R.T-s)[1:-1]*dt*n
        u = field[1:-1]
        grad = (grad-u*(grad*u).sum(axis=-1,keepdims=True))/lengths+u*(lengths-1)
        return action, grad.ravel()

    startval = objective(start.ravel())[0]
    res = minimize(objective,start.ravel(),jac=True,method="L-BFGS-B",
                   options=dict(gtol=1.e-10,ftol=1.e-15,maxiter=3000))
    val,grad=objective(res.x)
    spread = np.max(np.linalg.norm(field-field.mean(axis=1,keepdims=True),axis=-1))
    print(theta,seed,n,nt,res.nit,'%.6f %.10f %.10f %.3g %.3g'%(
        startval,val,val/(2*abs(theta)),spread,abs(grad).max()))
    assert res.success and max(abs(grad))<3.e-6


def recoil():
    # m_g=1, K=T, L=12, exact boost in the two noncompact directions.
    L,p,h = 12.,.5,4.
    row=spectrum(h)
    print("K, scaled elastic, z, z minus elastic, x, x minus elastic")
    for K in (4,8,16,32,64):
        G = np.array([0.,row[1],row[4]])
        rest = K*L+row[0]/(K*L)
        masses = rest+G/(K*L)
        gaps = K*L*(np.hypot(masses,p)-rest)
        print(K,*('%.10f'%y for y in [gaps[0],gaps[1],gaps[1]-gaps[0],gaps[2],gaps[2]-gaps[0]]))
    print('e/g, scalar elastic, z weight, x weight at p=gv/2')
    raw=Path('results/gauge.txt').read_text().split("Fine runs")[1]
    for r in raw.splitlines():
        if r.startswith("e/g "):
            coupling=r.split()[1]
        if r.startswith('p 0.5 '):
            v=r.split()
            print(coupling,'%.9f %.9f %.9f'%(float(v[3])**2,float(v[5])**2*row[2],float(v[5])**2*row[5]))


if __name__ == '__main__':
    recoil()
    print("theta seed space time iterations initial final ratio maxSpatialSpread maxGradient")
    for theta in (2.,-2.):
        for seed in (1,3):
            for n in (8,16,32):
                relax(n,theta,seed)
