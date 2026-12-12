"""Periodic U(3) links, traceless curvature, chiral spectra and phase projection.
Run with OPENBLAS_NUM_THREADS=1 python3 numerics/locked_transition.py
"""
from itertools import product
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh, eigvalsh, qr

pi=np.pi
twopi=2*pi
sx=np.array([[0,1],[1,0]])
sy=np.array([[0,-1j],[1j,0]])
sz=np.diag([1,-1])


def links(m,n,r,f):
    """rank r projectively flat bundle of degree r*f, r=1,2."""
    I=np.eye(r,dtype=complex)
    P,Q=(1j*sx,1j*sz) if r==2 and f%1 else (I,I)
    U=np.zeros((2,m,n,r,r),complex)
    for i,j in product(range(m),range(n)):
        U[0,i,j]=np.exp(-1j*twopi*f*j/n)*P if i==m-1 else I
        U[1,i,j]=np.exp(1j*twopi*f*i/(m*n))*(Q if j==n-1 else I)
    return U


def plaq(U):
    A,B=U
    return (A@np.roll(B,-1,axis=0))@(B@np.roll(A,-1,axis=1)).conj().swapaxes(-1,-2)


def frames(N):
    pair=[]
    for m,n,f,l in ((N,N,1,.5),(2*N,N,0,1)):
        U=np.zeros((2,m,n,3,3),complex)
        U[:,:,:,0:1,0:1]=links(m,n,1,f)
        U[:,:,:,1:,1:]=links(m,n,2,l)
        p=plaq(U)
        phases=np.angle(np.linalg.eigvals(p[0,0]))*m*n/twopi
        assert np.max(abs(p-p[0,0]))<1.e-12
        assert np.allclose(phases,[f,l,l])
        pair.append(U)
    return pair


def gauge(N):
    U,V=frames(N)
    flux=[]
    S3=S1=0.
    vol=2*N**4
    for field in [U,V]:
        m,n=field.shape[1:3]
        p=plaq(field)
        phi=np.angle(np.linalg.det(p))/3
        W=p*np.exp(-1j*phi[...,None,None])
        S3+=2*vol*(3-np.trace(W,axis1=-2,axis2=-1).real.mean())/(8*pi*pi)
        S1+=vol*(1-np.cos(phi).mean())/(8*pi*pi)
        flux.append(np.angle(np.diagonal(p[0,0]))*m*n/twopi)
    # The seam index is determined by continuous determinant transport.
    G=V[0,-1].conj().transpose(0,2,1)
    G=np.concatenate([G,G[:1]])
    det=np.unwrap(np.angle(np.linalg.det(G)))
    winding=(det[-1]-det[0])/twopi
    colour=G*np.exp(-1j*det[:,None,None]/3)
    z=np.trace(colour[-1]@colour[0].conj().T)/3
    assert abs(z-np.exp(2j*pi/3))<1e-12 and abs(winding-2)<1e-12
    a,b=flux
    h=2*a.sum()*b.sum()
    n=.5*h-a@b
    Q=-(a-a.mean())@(b-b.mean())
    assert np.allclose([h,n,Q],[8,3,1/3],atol=1.e-10)
    print('L',N,'h,n,Qc,det winding,centre/2pi',*(f'{t:.10g}' for t in (h,n,Q,winding,np.angle(z)/twopi)))
    print(' S3,S1 (g_i^2/8pi^2)',S3,S1)
    return np.array([S3,S1])


@lru_cache(None)
def spectrum(N,plane,block,d):
    # Decompose the product bundle, keeping the projective mixing on plane 12.
    g=frames(N)[plane]
    m,n=g.shape[1:3]
    det=np.linalg.det(g)[...,None,None]
    if block==2:
        u=det**d
    elif block==0:
        u=g[:,:,:,0:1,0:1]*det**d
    else:
        u=(g[:,:,:,1:,1:] if plane==0 else g[:,:,:,1:2,1:2])*det**d
    # antiperiodic in the first direction of each factor
    u[0,-1]*=-1
    r=u.shape[-1]
    dim=m*n*r
    I=np.eye(dim,dtype=complex)
    dw=2*np.eye(2*dim,dtype=complex)
    for l,pauli in enumerate([sx,sy]):
        W=np.zeros((m,n,r,m,n,r),complex)
        for i,j in product(range(m),range(n)):
            W[i,j,:,(i+1-l)%m,(j+l)%n,:]=u[l,i,j]
        w=W.reshape((dim,dim))
        dw-=.5*(np.kron(np.eye(2)-pauli,w)+np.kron(np.eye(2)+pauli,w.conj().T))
    g5=np.kron(-sz,I)
    # Two independent negative mass parameters within the physical branch.
    ii=[]
    for mass in [.8,1.2]:
        H=g5@(dw-mass*np.eye(2*dim))
        assert np.max(abs(H-H.conj().T))<1.e-12
        e,M=eigh(H)
        assert np.min(abs(e))>.05
        ii.append(-int(np.sign(e).sum()/2))
    assert ii[0]==ii[1]
    # Check actual nullity and independence of a point-split detector.
    op=g5+(M*np.sign(e))@M.conj().T
    E,U=eigh(op)
    K=U[:,abs(E)<1.e-8]
    assert K.shape[1]==abs(ii[0])
    if K.shape[1]:
        assert np.max(abs(g5@K-np.sign(ii[0])*K))<1.e-8
        _,_,perm=qr(K.T,pivoting=True,mode='economic')
        low=np.linalg.svd(K[perm[:K.shape[1]]],compute_uv=False)[-1]
        assert low>.001
    else:
        low=1.
    return ii[0],low


def test_indices(N):
    cols=[]
    def index(block,d):
        a,b=[spectrum(N,i,block,d) for i in [0,1]]
        cols.append(a[1]*b[1])
        return a[0]*b[0]
    def E(d):
        return index(0,d)+index(1,d)
    def line(d):
        return index(2,d)
    for weak in [0,1]:
        Q=E(weak)+E(-weak)
        L=line(-1+weak)+line(-1-weak)
        up,down,nu,el=E(1),E(-1),line(0),line(-2)
        baryon=Q-up-down
        leptons=3*(L-nu-el)
        vortex=3*(2*(Q+L)-up-down-nu-el)
        print('N',N,'w',-8*weak,'indices',(Q,L,up,down,nu,el),'B,L,Nv',baryon,leptons,vortex)
        assert (Q,L,up,down,nu,el)==(2+24*weak,8+8*weak,21,5,0,16)
        assert (baryon,leptons,vortex)==(-24+24*weak,-24+24*weak,-66+192*weak)
    print('minimum selected singular value (factor-product basis)',min(cols))


def project():
    # Build characters at primitive integration points with actual monomials
    # in the periods. Fourier recover the neutralized and neighboring probes.
    t=np.arange(257)*twopi/257
    u=t[:,None]
    v=t[None,:]
    e=.397
    alpha=u+e
    mag=v+7*e
    ordinary=np.exp(-1j*alpha)**(3*21)
    periods=np.exp(1j*e)**98*np.exp(-1j*mag)**5
    R=ordinary*periods
    for i,j in [(63,5),(62,5),(64,5),(63,4),(63,6)]:
        z=np.mean(R*np.exp(1j*(i*u+j*v)))
        print('character',i,j,'absolute',f'{abs(z):.10g}')
        assert abs(z-int((i,j)==(63,5)))<1.e-12


if __name__=='__main__':
    a,b=gauge(8),gauge(16)
    m=(16*b-a)/15
    print('Richardson S3,S1',m)
    assert np.max(abs(m/np.array([1/3,5/18])-1))<1.e-4
    test_indices(6)
    test_indices(8)
    project()
