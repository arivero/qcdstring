"""Finite-volume flavour rotor. Units of 1/(K L). Run in the paper directory."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import roots_legendre, lpmv
from mpmath import mp
import matplotlib.pyplot as plt


def solve(h, m, parity, z, w, size):
    ell = m+parity+2*np.arange(size)
    def a(j):
        return np.sqrt(np.maximum(0., ((j+1)**2-m*m)/((2*j+1)*(2*j+3))))
    diag = .5*(ell*(ell+1)+h*h*(1-a(ell)**2-a(ell-1)**2))
    off = -.5*h*h*a(ell[:-1])*a(ell[:-1]+1)
    e, v = eigh_tridiagonal(diag, off)
    basis = lpmv(m, ell[:,None], z[None,:])
    basis /= np.sqrt((basis**2)@w)[:,None]
    return e, v.T@basis


def spectrum(h, size=32):
    z,w = roots_legendre(2*size+4)
    e, f = solve(h,0,0,z,w,size)
    out = [e[0]]
    for m, parity, source in [(0,1,z),(1,0,np.sqrt((1-z*z)/2))]:
        E, U = solve(h,m,parity,z,w,size)
        weights = (U@(w*f[0]*source))**2
        total = (f[0]*source)**2@w
        assert abs(weights.sum()-total) < 1.e-10
        assert abs(weights@(E-e[0])-.5*(1-total)) < 1.e-9
        out.extend([E[0]-e[0],weights[0],weights[1:].sum()])
    assert abs(sum(out[2:4])+2*sum(out[5:])-1)<1.e-11
    return np.array(out)


def grid(h, n):
    # Cell flux for m=0 and the regular part for m=1.
    p = lambda x: 1-x*x
    faces = np.linspace(-1.,1.,n+1)
    z = (faces[1:]+faces[:-1])/2
    for m in (0,1):
        weight = p(z)**m
        c = p(faces)**(m+1)*n*n/8
        diag = ((c[1:]+c[:-1])/weight + m*(m+1)/2 + .5*h*h*p(z))
        off = -c[1:-1]/np.sqrt(weight[1:]*weight[:-1])
        energy, u = eigh_tridiagonal(diag,off, select='i',select_range=(0,1-m))
        if m == 0:
            e,f = energy[0], u[:,0]
            row = [e,energy[1]-e,(u[:,1]@(z*f))**2]
        else:
            row.extend([energy[0]-e,(u[:,0]@(np.sqrt(p(z)/2)*f))**2])
    return np.array(row)


def lower(h,parity,size):
    # High-precision Sturm bisection. Only off-diagonal squares enter.
    def a2(j):
        return mp.mpf((j+1)**2)/((2*j+1)*(2*j+3))
    ll = range(parity,2*size,2)
    d = [(j*(j+1)+h*h*(1-a2(j)-a2(j-1)))/2 for j in ll]
    b2 = [h**4*a2(j)*a2(j+1)/4 for j in ll]
    left, right = mp.mpf(0),d[0]
    for _ in range(mp.prec-6):
        x = (left+right)/2
        pivot = d[0]-x
        for j in range(1,size):
            if pivot <= 0:
                break
            pivot = d[j]-x-b2[j-1]/pivot
        if pivot <= 0:
            right = x
        else:
            left = x
    return (left+right)/2


def check():
    print('h    E0   gap_z  W_z  rest_z  gap_x  W_x  rest_x')
    for h in (0,.25,.5,1,2,3,4,6,8,10,12):
        row = spectrum(h)
        assert np.max(abs(row-spectrum(h,48))) < 1e-10
        print(h,*(f'{x:.11g}' for x in row))
    print('weak: h  longitudinal curvature, transverse curvature, weight, rest/h^4')
    for h in (.2,.1,.05,.02,.01):
        r=spectrum(h)
        print(h,(r[1]-1)/h**2,(r[4]-1)/h**2,(r[2]-1/3)/h**2,r[3]/h**4)
    for n in (128,512,2048,8192):
        print('max grid abs errors E0,Gz,Wz,Gx,Wx',n,np.max([
              abs(grid(h,n)-spectrum(h)[[0,1,2,4,5]]) for h in (0,1,2,4,6)],axis=0))
    print('h  high-precision gap  gap/(16 h^2 exp(-2h))  relative cutoff change')
    for h in (4,8,12,16,24,32,48,64):
        with mp.workdps(80):
            x = lower(h,1,80)-lower(h,0,80)
        with mp.workdps(100):
            y = lower(h,1,110)-lower(h,0,110)
            print(h,mp.nstr(y,13),mp.nstr(y*mp.exp(2*h)/(16*h*h),12),mp.nstr(abs(x/y-1),3))
            assert abs(x/y-1)<1.e-10
            if h<=12:
                assert abs(float(y)-spectrum(h)[1]) < 1.e-11


def figure():
    h = np.linspace(0,8,129)
    row = np.array([spectrum(x,20) for x in h])
    fig,(a,b)=plt.subplots(1,2,figsize=(8,3.3),layout='constrained')
    for offset,name,color in [(1,'along axis','#005e70'),(4,'across axis','#ba4900')]:
        a.semilogy(h,row[:,offset],label=name,color=color,lw=2.2)
        b.plot(h,row[:,offset+1],color=color,lw=2.2)
    a.legend(frameon=False,loc='lower left',fontsize=9)
    a.set_ylabel(r'Gap $KL\,\Delta E$')
    b.set_ylabel('First pole weight')
    for axis in (a,b):
        axis.set(xlabel=r'Scaled flavour angle $h$',xlim=(0,8))
        axis.spines[['right','top']].set_visible(False)
    b.set_ylim(0,1)
    fig.savefig('results/tunnel.png',dpi=220)


if __name__ == '__main__':
    check()
    figure()
