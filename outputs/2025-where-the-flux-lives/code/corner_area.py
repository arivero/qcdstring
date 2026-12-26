"""Area insertion on both triangles of each square, averaged over diagonals.

Requires Python, NumPy, SciPy. Infinite time. Unit free stiffness and spacing.
"""
import numpy as np
from scipy.fft import dct
from scipy.special import digamma


def contractions(n):
    """Normal link variance and temporal link covariance at offsets 0,1."""
    t = np.sin(np.arange(n+1) * (np.pi/(2*n)))
    h = t / np.hypot(1.,t)
    h[-1] = 0.  # neither endpoint is a Dirichlet mode
    c = dct(h, type=1)/(2*n)
    c = np.r_[c, c[-2::-1]]
    vn = c[0] + c[1::2]
    vt = 1 - c[0] + c[::2]
    vt[[0,-1]] = 0.
    wt = -c[1] + c[1::2]
    return vn, vt, wt


def response(n, k):
    vn, vt, wt = contractions(n)
    om = 2*np.sin(k/2)
    if k:
        gam = 2*np.arcsinh(om/2)
        r = np.sinh(np.arange(n+1)*gam)/np.sinh(n*gam)
        free = np.sinh(gam)/np.sinh(n*gam)
    else:
        r = np.arange(n+1)/n
        free = 1/n
    l = r[::-1]
    dl, dr = np.diff(l), np.diff(r)
    # A corner with outgoing spatial link toward its neighbour has
    # mixed covariance (vt[this]-wt[edge])/2. Average both time senses.
    left = ((vt[:-1]-wt)/2) * (dl*r[:-1]+l[:-1]*dr)
    right = -((vt[1:]-wt)/2) * (dl*r[1:]+l[1:]*dr)
    diagonal = 2*(np.sum(vn*dl*dr) + om**2*np.sum(vt*l*r))
    mixed = -om**2/2*np.sum(left+right)
    return (diagonal+mixed)/free


def shape(x):
    return ((digamma(1+1j*x/np.pi).real-np.log(x))/np.pi
            + np.pi/(12*x*np.tanh(x)))


def comparison(x):
    a = 2.5
    change = x/np.tanh(x)-a*x/np.tanh(a*x)
    slip = x*(1/np.tanh(x)-1/np.tanh(a*x))/np.sqrt(2)
    bulk = -(1-2/np.pi)*change/4
    target = shape(x)-shape(a*x)
    print(f"x={x:.2f} expected raw {target+bulk:.9f} corrected {target:.9f}")
    print("   R           raw        corrected        residual")
    for n in (16,32,64,128,256,512,1024,2048,4096,8192):
        k = x/n
        raw = (response(n,k)-response(int(n*a),k)-slip/n)/k**2
        print(f"{n:5}   {raw:13.9f}    {raw-bulk:13.9f}    {raw-bulk-target:+.8f}")


if __name__ == "__main__":
    for x in (1.35,3.65):
        comparison(x)
