"""P44 geometric colour current. Run with OPENBLAS_NUM_THREADS=1, Python 3,
NumPy, SciPy and mpmath. Plane waves use mostly negative signature.
"""
from functools import lru_cache
import numpy as np
from scipy.linalg import block_diag, eigh
from scipy.optimize import brentq
from scipy.integrate import quad
import mpmath as mp

pi=np.pi
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
g0=np.kron(Z,I)
g=[np.kron(1j*Y,p) for p in (X,Y,Z)]
g5=1j*g0@g[0]@g[1]@g[2]
one=np.eye(4)
projs=np.stack([(one+g5)/2,(one-g5)/2])


def check(x,target,tol=.001):
    assert np.abs(x-target)<tol*abs(target),(x,target)


def matrices():
    out=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        for B in (X,Y):
            a=np.zeros((3,3),complex)
            a[np.ix_([i,j],[i,j])]=B/2
            out.append(a)
    out.insert(2,np.diag([1.,-1.,0.])/2)
    out.append(np.diag([1.,1.,-2.])/(2*np.sqrt(3)))
    return np.array(out)


def real_lift(M):
    return np.block([[M.real,-M.imag],[M.imag,M.real]])


def parts(A):
    if A is None:
        return np.diag([2/3]*3+[-1/3]*3+[-1,0]), real_lift(2j*np.eye(3)/3)
    return block_diag(A,A,0,0),real_lift(-1j*A)


def lie_check():
    a=matrices()
    np.testing.assert_allclose(np.einsum('aij,bji->ab',a,a),.5*np.eye(8),atol=2e-15)
    p=np.array([parts(t)[0] for t in a])
    k=np.array([parts(t)[1] for t in a])
    q=1j*k
    worst=0.
    for i in range(8):
        for j in range(8):
            f=2*np.einsum('ij,aji->a',a[i]@a[j]-a[j]@a[i],a)
            for op in (p,q):
                diff=op[i]@op[j]-op[j]@op[i]-np.einsum('a,aij->ij',f,op)
                worst=max(worst,np.max(abs(diff)))
            # Lie derivative of the B Killing form by the A vector field.
            diff=-1j*(k[j]@k[i]-k[i]@k[j])-np.einsum('a,aij->ij',f,k)
            worst=max(worst,np.max(abs(diff)))
    assert worst<1.e-13
    print('max coefficient/orbital/Killing-form commutator residual',worst)


def sphere_weights(K):
    # Project onto all 15 independent real Killing forms using both signs of
    # every coordinate axis as nodes. The rule integrates quadratics exactly.
    points=np.vstack([np.eye(6),-np.eye(6)])
    current=points@K.T
    overlaps=[]
    for i in range(6):
        for j in range(i):
            v=np.zeros_like(points)
            v[:,i]=points[:,j]
            v[:,j]=-points[:,i]
            overlaps.append(np.mean((v*current).sum(axis=1))/np.sqrt(np.mean((v*v).sum(axis=1))))
    return np.array(overlaps)


@lru_cache(maxsize=None)
def axial(h,lam,n):
    # Galerkin form of A* A on u, A = d/dx + lam*T, with the essential
    # end lines imposed on u. Reconstruct the opposite profile v=A u/M.
    c=h**3
    s=np.sqrt(1-c*c)
    T,L=c*Z+s*X,s*Z-c*X
    sign=np.sign(lam)
    dx=h/n
    nodes=np.zeros((2*(n+1),2*n))
    for k,j in [(0,-1),(-1,1)]:
        uu=eigh(s*L+j*c*sign*T)[1][:,-1]
        nodes.reshape(n+1,2,-1)[k,:,k]=uu
    nodes[2:-2,1:-1]=np.eye(2*(n-1))
    gram=np.zeros((len(nodes),len(nodes)))
    H=gram.copy()
    # Exact integrals for piecewise linear finite elements.
    loc=np.kron(np.array([[2,1],[1,2]])*dx/6,I)
    grad=np.kron(np.array([[1,-1],[-1,1]])/dx,I)
    stiff=grad+lam**2*loc+lam*block_diag(-T,T)
    for i in range(n):
        sl=slice(2*i,2*i+4)
        gram[sl,sl]+=loc
        H[sl,sl]+=stiff
    E,U=eigh(nodes.T@H@nodes,nodes.T@gram@nodes,driver='gvd')
    mass=sign*np.sqrt(E)
    u=(nodes@U).reshape(n+1,2,-1)
    avg=(u[:-1]+u[1:])/2
    grad=np.diff(u,axis=0)/dx
    Tavg=np.einsum('ij,kjn->kin',T,avg)
    v=(grad+lam*Tavg)/mass
    # Overlaps against normalized harmonic opposite components.
    aa=np.array([Tavg[:,1].mean(axis=0), (T[0]@v.mean(axis=0))]).T*np.sqrt(h)
    # Integrate v^T T u = (u'^T T u + lam u^T u)/M for the first mode.
    B=(np.sum(grad[:,:,0]*Tavg[:,:,0])*dx+lam)/mass[0]
    return mass,aa,B


def spin(slashed_left,slashed_right,q,charge,dipoles,pols):
    # Complex chiral Pauli form factors and Dirac vertex.
    moment=np.einsum('...i,ijk->...jk',dipoles,projs)
    result=0.
    for i in pols:
        vertex=charge*g[i]+(q@g[i]-g[i]@q)@moment/2
        bar=g0@vertex.conj().swapaxes(-2,-1)@g0
        result+=np.trace(slashed_left@vertex@slashed_right@bar,axis1=-1,axis2=-2).real
    return result


def ordered(s,a,b,f,d):
    energy=np.sqrt(s)
    e=(s+a*a-b*b)/(2*energy)
    p=np.sqrt(e*e-a*a)
    trace=spin(e*g0-p*g[2]+a*one,(energy-e)*g0+p*g[2]-b*one,energy*g0,f,d,range(3))
    return trace*p/(2*s*energy)


def mixed(h,n,K):
    # Each co-closed one-form produces signed 1/sqrt(2) amplitudes in
    # (alpha +- d alpha / m8) / sqrt(2), summed over the 15 Killing forms.
    cut=lowest=all_modes=0.
    for sign in (-1,1):
        m,ax,_=axial(h,sign*np.sqrt(8),n)
        for k in sphere_weights(K):
            if k==0:
                continue
            d=-1j*k*ax/(4*np.sqrt(2))
            cut+=8*(ordered(16,m[0],0.,0.,d[0])+
                    ordered(16,0.,m[0],0.,d[0,::-1].conj()))
            # Parent at rest, outgoing massless particle along -z.
            trace=spin(.5*(g0+g[2]),g0+np.sign(m)[:,None,None]*one,
                       .5*(-g0+g[2]),0.,d,(0,1))
            widths=trace/(32*pi)
            all_modes+=widths.sum()
            lowest+=widths[0]
    return np.array([cut,lowest/all_modes,all_modes])


def elastic(h,n,A,scale=1):
    # Pair production on the complete lowest shell 5+5, including
    # interference within each orbital matrix element.
    C,K=parts(A)
    out=np.zeros(4)
    for sign in (-1,1):
        lam=sign*np.sqrt(5)
        m,_,B=axial(h,lam,n)
        a=m[0]
        s=4.8*a*a
        for c in np.linalg.eigvalsh(C):
            for w in np.linalg.eigvalsh(1j*K):
                dip=[-scale*B*w/(4*lam)]*2
                out+=np.array([ordered(s,a,a,c,[0,0]),ordered(s,a,a,w,[0,0]),
                               ordered(s,a,a,w,dip),ordered(s,a,a,c+w,dip)])
    assert abs(out[0]+out[2]-out[3])<1.e-10
    return out


def root_values(h):
    c=h**3
    m=np.sqrt(8.)
    z=brentq(lambda z: np.cos(z)+c*m*h*np.sinc(z/pi)-np.sqrt(1-c*c),1.e-8,pi)
    M=np.hypot(m,z/h)
    a=z/h/(M+m)
    N=(1+np.sinc(z/pi)+a*a*(1-np.sinc(z/pi)))/2
    eta2=(np.cos(np.arcsin(c)/2)*np.sinc(z/(2*pi)))**2/N
    u=M*M/16
    return M,eta2,16/12*(1-u)**2*(1+2*u)*eta2


def wall_check():
    lie_check()
    print('h cells T  M8R   12pi^2*rho08  share  768pi*widthsum/g3^2  stripped ratio  coupled ratio')
    for h in (.5,.75):
        M,share,cut=root_values(h)
        for n in (64,128,256):
            photon=mixed(h,n,parts(None)[1])
            total=0.
            for j,A in enumerate(matrices()):
                raw=mixed(h,n,parts(A)[1])
                m=axial(h,np.sqrt(8),n)[0][0]
                ratio=raw[0]/photon[0]
                total+=raw[2]
                if j in (0,7):
                    print(h,n,j+1,*(f'{x:.10f}' for x in
                          [m,raw[0],raw[1],768*pi*raw[2],ratio,ratio*8/3]))
                if n>=128:
                    for x,y in zip([m,raw[0],raw[1],raw[2],ratio,ratio*8/3],
                                   [M,cut,share,1/(768*pi),3/8,1]):
                        check(x,y)
            print('inclusive adjoint / photon',f'{total*8/(3*photon[2]):.10f}')
            if n>=128:
                check(total*8/(3*photon[2]),8)
        print('5+5 per generator at s=4.8 M5^2: h T Pauli coefficient orbital geometric_orbital total')
        for j in (0,7):
            for scale in (1,.5,0,-1):
                el=elastic(h,n,matrices()[j],scale)
                em=elastic(h,n,None,scale)
                assert abs(el[3]/em[3]-3/8)<1.e-12
                print(h,j+1,scale,*(f'{x:.9f}' for x in el))


def cut(z,force=False):
    # Return exp(z) times the radial kernel. y = sqrt(s) r = z+v.
    def integrand(v):
        y=z+v
        w=v*(2*z+v)/y**2
        return y*w*w*(1+2*(z/y)**2)*np.exp(-v)*((1+y) if force else 1)
    return quad(integrand,0,np.inf,epsrel=5.e-13,epsabs=1.e-15)[0]


def spacelike(z,force=False):
    # Fourier transform of the Feynman-parameter logarithm.
    def integrand(x):
        y=z/np.sqrt(1-x)
        return 6*x*(1-x)*np.exp(z-y)*((3*(1+y)+y*y) if force else 1+y)
    return quad(integrand,0,1,epsrel=5.e-13,epsabs=1.e-15)[0]


def full(z,eps,F,force=False):
    # p connection with H(0)=0. Units s/M8^2, F=MF^2/M8^2.
    # Integrate the combined Fourier kernel, including the pole terms.
    with mp.workdps(45):
        z,F,eps=map(mp.mpf,(z,F,eps))
        A,B=1+eps,eps*F
        def Y(s):
            return mp.exp(z*(1-mp.sqrt(s)))*((1+z*mp.sqrt(s)) if force else 1)
        y=Y(F)
        yp=-z/(2*mp.sqrt(F))*y
        ypp=y*(z*z/F+z/F**mp.mpf('1.5'))/4

        if force:
            yp=-z*z*mp.exp(z*(1-mp.sqrt(F)))/2
            ypp=-z*yp/(2*mp.sqrt(F))

        def integrand(s):
            if abs(s-F)<mp.mpf('1e-14'):
                d1,d2=-yp,ypp/2
            else:
                d1=(Y(s)-y)/(F-s)
                d2=(d1+yp)/(F-s)
            kernel=A*A*Y(s)-2*A*B*(d1-y/s)+B*B*(d2+yp/s)
            return (1-1/s)**2*(1+2/s)*kernel

        edges=sorted({mp.mpf(1),1+1/z,1+6/z,1+40/z,F,2*F,mp.inf})
        return float(z*z/2*mp.quad(integrand,edges))


def radial_checks():
    print('z  exp(z)*P_cut  exp(z)*P_Euclidean  exp(z)*force_cut  exp(z)*force_Euclidean')
    for z in (1,4,12,3000):
        terms=[]
        for force in (False,True):
            a,b=cut(z,force),spacelike(z,force)
            check(a,b,1.e-6)
            terms.extend([a,b])
        print(z,*(f'{x:.12g}' for x in terms))
    primary=cut(3000)*3000/24
    print('massless eigenconnection scaled tail at 3000',primary)
    check(primary,1,.01)
    for h in (.5,.75):
        M=root_values(h)[0]
        u=12*h**3
        X=np.sqrt(1+h**6)
        D=X+u
        eps=u/D
        f=8*(1+eps)
        assert f>M*M
        mat=-M*M*np.diag([D,u])+8*u*np.array([[1.,-1.],[-1.,1.]])
        factor=(-M*M*np.linalg.inv(mat)[0,0]*(D+u))**2
        expect=((1+eps)*(8-M*M)/(f-M*M))**2
        check(factor,expect,.001)
        print('h, eps, MF R, threshold exchange factor from inverse and residue',h,eps,np.sqrt(f),factor,expect)
        slope=12*M*M*(1/(M*M-8)+1/(f-M*M))
        print('predicted first inverse-z coefficient',slope)
        for z in (1,4,12):
            q=full(z,eps,f/(M*M),True)
            dz=.00005*z
            # Five-point derivative of the unscaled radial potential.
            def test(y):
                return np.exp(z-y)*full(y,eps,f/(M*M))/y**3
            fd=z**4*(test(z+2*dz)-8*test(z+dz)+8*test(z-dz)-test(z-2*dz))/(12*dz)
            check(q,fd,1.e-6)
            print('p-source  z, exp(z)*force, numerical derivative',z,q,fd)
        for z in (1,4,12,3000,6000,12000):
            p=full(z,eps,f/(M*M))
            print('p-source  z, exp(z)*P_p, P_p/P_cut',z,p,p/cut(z))
            if z>=3000:
                ratio=p/cut(z)/factor
                print('relative shift from leading limit and corrected relative error',
                      ratio-1,ratio/(1+slope/z)-1)
                if z==3000:
                    print('registered 3 percent at 3000:', 'pass' if abs(ratio-1)<.03 else 'MISS')
                else:
                    check(ratio,1+slope/z,.001)
                    check(ratio,1,.03)


if __name__=='__main__':
    wall_check()
    radial_checks()
