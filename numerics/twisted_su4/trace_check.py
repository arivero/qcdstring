"""Periodic four-state transfer. Example only; no Monte Carlo inputs are read."""
import numpy as np
from mpmath import mp
from reduce import periodic, values

mp.dps=35
D1,D2=mp.mpf('.84'),mp.mpf('1.12')
rates={1:D2/4,2:(D1-D2/2)/4}


def E(k,theta):
    return sum(2*rates[r]*(1-mp.cos(r*(2*mp.pi*k+theta)/4)) for r in rates)


def logg(T,k,t,z):
    return (mp.log(sum(mp.exp(-(T-t)*E(j,z)-t*E(j+k,z)) for j in range(4)))-
            mp.log(sum(mp.exp(-T*E(j,z)) for j in range(4))))


def model(T,n):
    # log G, K2=-log G'', imaginary part of weighted Q=-log G'
    p=np.zeros((3,1,2,n+1))
    for k in (1,2):
        for j in range(n+1):
            t=mp.mpf(j)/n
            fun=lambda z:logg(T,k,t,z)
            p[:,0,k-1,j]=[float(fun(0)),float(-mp.diff(fun,0,2)),float(-mp.diff(fun,0))]
    out=[]
    for calc in (values,periodic):
        args=[p,n]+([T*n] if calc==periodic else [])+[n//2,n,'all']
        d,b,c,v,r=calc(*args)[0]
        vals=[d,b,c,v,r,c-4*d+1.5*b,b-2*v,c-r/2-4*d+2*b]
        print(T,n,calc.__name__,*(f'{x:.8f}' for x in vals))
        out.append(vals)
    return np.array(out)


if __name__=='__main__':
    print("T/L n method D1 D2 C1 V1 C2 P43 short even")
    for n in (6,8,10):
        y=[model(T,n) for T in (6,10,24)]
        assert abs(y[0][0][6])>abs(y[1][0][6])>abs(y[2][0][6])
        assert np.max(abs(y[-1][:,5:]))<1.e-4
