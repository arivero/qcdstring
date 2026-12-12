"""Finite C-field projection and induced M2 area for P46, in M_KK units.

Run from repository root with: python3 numerics/d4_twisted.py
The character simulation uses a finite list of saddle representatives.
It does not sample a Yang-Mills ensemble.
"""
from functools import lru_cache

from mpmath import mp
from twisted_flux_response import floor_two

mp.dps = 260
N = 120
a = mp.mpf('0.5')
pi = mp.pi
lam = 4*pi**2*a
# Select string length in M_KK units. This is a unit convention only.
ls = mp.mpf('0.1')
gs = lam/(2*pi*N*ls)
R = (pi*gs*N*ls**3)**(mp.mpf(1)/3)
Ty = 1/(4*pi**2*gs*ls**3)
ry = gs*ls
sigma0 = 2*lam/(27*pi)
v0 = 2*N**2*lam/(3**7*pi**2)
zeta = mp.expjpi(mp.mpf(2)/N)
charges = tuple(range(-4,5))


def fmt(x):
    return mp.nstr(x, 14)


def theta_var(angle):
    return a*angle/N


def energy(angle):
    return -v0/(1+theta_var(angle)**2)**3


def area(b):
    return sigma0*b/(energy(2*pi)-energy(0))


def metric(angle, ratio):
    # Lift of the string-frame metric from the dilaton and RR connection.
    z = theta_var(angle)
    u = ratio*4*R**3/(9*(1+z*z))
    f = 1-ratio**(-3)
    H = 1-(1-f)*z*z/(1+z*z)
    dil = (u/R*H)**mp.mpf('.75')
    base = (u/R)**mp.mpf('1.5')*mp.sqrt(H)*dil**(-mp.mpf(2)/3)
    h = dil**(mp.mpf(4)/3)
    C = z*f/H
    G = mp.diag([base,base,base*f/H,h])
    G[2,2] += h*C*C
    G[2,3] = G[3,2] = -h*C
    return G


@lru_cache(maxsize=None)
def m2(angle):
    G = metric(angle,mp.mpf(1))
    # Induced coordinates time, x_3, M circle. x_4 is constant.
    P = mp.matrix([[1,0,0],[0,1,0],[0,0,0],[0,0,1]])
    return Ty*2*pi*ry*mp.sqrt(mp.det(P.T*G*P))


def membrane_test():
    err = mp.mpf(0)
    for angle in [mp.mpf('0'),mp.mpf('.3'),pi,2*pi,6*pi]:
        theory = sigma0/(1+theta_var(angle)**2)**2
        err = max(err,abs(m2(angle)/theory-1))
        for ratio in [mp.mpf('1.001'),mp.mpf('1.2'),mp.mpf(2),mp.mpf(10)]:
            G = metric(angle,ratio)
            # Directly vary dx4/dy at fixed dy using the lifted metric.
            def det(slope):
                P = mp.matrix([[1,0,0],[0,1,0],[0,0,slope],[0,0,1]])
                return mp.det(P.T*G*P)
            vals = [det(x) for x in (-1,0,1)]
            stationary = (vals[0]-vals[2])/(2*(vals[0]+vals[2]-2*vals[1]))
            minimal = Ty*2*pi*ry*mp.sqrt(det(stationary))
            err = max(err,abs(minimal/theory/ratio**mp.mpf('1.5')-1))
            assert minimal>theory
    print('induced M2 and radial Schur lower bound, max relative discrepancy',fmt(err))
    assert err<mp.mpf('1e-95')


@lru_cache(maxsize=None)
def branch_wave(j):
    # Generate amplitudes recursively from the two meridian constraints
    # on the Z_N x Z_N flux sublattice, before specifying b12=1.
    wave = [mp.mpc(1)]*N
    for m in range(2):
        inc = zeta**(-j*m)
        for t in range(1,N):
            wave[t] = wave[t-1]*inc
        assert abs(wave[-1]*inc-wave[0])<mp.mpf('1.e-100')
        if m==0:
            previous=wave.copy()
    for t in range(N):
        assert abs(wave[t]*zeta**(j*t)-previous[t])<mp.mpf('1.e-100')
    return wave


@lru_cache(maxsize=None)
def fourier(j,q):
    wave=branch_wave(j)
    return [wave[t]*zeta**(q*t) for t in range(N)]


@lru_cache(maxsize=None)
def projected_character(j,q,k):
    total=mp.fsum(x*zeta**(-k*t) for t,x in enumerate(fourier(j,q)))/N
    assert abs(total-int((q-j-k)%N==0))<mp.mpf('1e-100')
    return total.real


def saddles(theta,b,half=3):
    # Keep a translated branch window for theta -> theta + 2 pi.
    center=int(mp.floor((theta+pi)/(2*pi)))
    for j in range(center-half,center+half+1):
        angle=theta-2*pi*j
        cost=area(b)*(energy(angle)-energy(theta-2*pi*center))/sigma0
        for q in charges:
            yield j,q,cost+abs(q)*m2(angle)/sigma0


def minimum(theta,b,k,half=3):
    return min((v,j,q) for j,q,v in saddles(theta,b,half)
               if projected_character(j,q,k)>mp.mpf('.5'))


def finite(theta,b,tau=240,half=3):
    # Assemble traces BEFORE projection. Extract E via d/dtau and
    # subtract the identically projected zero-sector effective energy.
    z=[mp.mpc(0)]*N
    dz=z.copy()
    for j,q,value in saddles(theta,b,half):
        weight=mp.exp(-tau*value)
        for t,phase in enumerate(fourier(j,q)):
            z[t]+=weight*phase
            dz[t]+=value*weight*phase
    out=[]
    for k in [0,1,-1,2,-2]:
        kernel=[zeta**(-k*t) for t in range(N)]
        ratio=mp.fdot(kernel,dz)/mp.fdot(kernel,z)
        assert abs(ratio.imag)<mp.mpf('1e-34')
        out.append(ratio.real)
    return [(out[1]+out[2])/2-out[0],(out[3]+out[4])/2-out[0]]


def derivatives(b,step):
    x=finite(0,b)
    y=finite(step,b)
    z=finite(2*step,b)
    second=2*(y[0]-x[0])/step**2
    fourth=2*(z[0]-4*y[0]+3*x[0])/step**4
    return [x[0],x[1]/x[0],-N**2*second/x[0],x[0]*fourth/second**2]


def run():
    membrane_test()
    print('N, a, lambda_4',N,fmt(a),fmt(lam))
    for b in [mp.mpf(3),mp.mpf('.75'),mp.mpf(100)]:
        print('b, square side M_KK L1',fmt(b),fmt(mp.sqrt(area(b))))
        for k in [0,1,-1,2,-2]:
            value,j,q=minimum(0,b,k)
            print('k, j, q, energy',k,j,q,fmt(value))
            for t in [-mp.mpf('.7'),0,mp.mpf('.7')]:
                u=minimum(t,b,k)
                v=minimum(t+2*pi,b,k-1)
                assert abs(u[0]-v[0])<mp.mpf('1e-90') and u[1]+1==v[1] and u[2]==v[2]
                assert u==minimum(t,b,k,5)
        for tau in [16,48,240]:
            gaps=finite(mp.mpf('.7'),b,tau)
            print('tau, D1, D2 at theta=.7',tau,*map(fmt,gaps))
            if tau==240:
                for i in [1,2]:
                    expected=sum(minimum(mp.mpf('.7'),b,k)[0] for k in [i,-i])/2
                    expected-=minimum(mp.mpf('.7'),b,0)[0]
                    assert abs(gaps[i-1]-expected)<mp.mpf('1e-5')
        for step in [mp.mpf('.001'),mp.mpf('.0005')]:
            vals=derivatives(b,step)
            print('step, D1, D2/D1, R1, normalized fourth',fmt(step),*map(fmt,vals))
            if b>=3:
                for u,v in zip(vals,[1,2,4*a*a,mp.mpf('4.5')]):
                    assert abs(u/v-1)<mp.mpf('1.e-5')
    print('P43 floor at D2/D1=2',fmt(floor_two(N,mp.mpf(2))))
    b=mp.mpf(100)
    low,high=mp.mpf(0),pi
    for _ in range(72):
        mid=(low+high)/2
        v,j,q=minimum(mid,b,-1)
        if j==0:
            low=mid
        else:
            assert j==1 and q==0
            high=mid
    delta=pi-(high+low)/2
    print('b, delta, b delta/pi',fmt(b),fmt(delta),fmt(b*delta/pi))
    assert abs(b*delta/pi-1)<mp.mpf('.02')
    for theta in [low,high]:
        print('theta, minimizers at k=0,-1',fmt(theta),minimum(theta,b,0)[1:],
              minimum(theta,b,-1)[1:])
    print('Fourier selection, flow and stated tolerances passed')


if __name__=='__main__':
    run()
