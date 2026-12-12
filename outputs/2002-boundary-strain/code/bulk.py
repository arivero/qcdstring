"""Finite shell quadrupole response. Run from the 2002 article directory."""
import csv
from pathlib import Path
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.spatial.transform import Rotation

RADII=(1.,2.,3.)
FREQUENCIES=(0.,2.,6.)
DATA=np.array([[1.,1.],[1.,0.],[0.,1.]])


def shoot(mu,eps=1.e-4,tol=3.e-12):
    # Regular columns of (mean,difference) and scalar comparison solutions.
    q=8-mu
    def rhs(r,y):
        x=2*r
        sh=math.sinh(x)
        ch=math.cosh(x)
        a=x/sh
        h=r*ch/sh-(a*a+1)/4
        hp=(ch*(sh-x)**2+2*x*sh*(ch-1))/sh**3
        friction=2*ch/sh+.5*hp/h
        b=(1-a)**2/h
        u,v,m,n,l,w=y.reshape(6,2)
        return np.r_[m,n,(q+4*b/3)*u-2*b*v/9-friction*m,
                     -b*u+(q+(5*(1+a*a)+8*a)/(3*h))*v-friction*n,
                     w,(q+b*np.array([1.,2.]))*l-friction*w]
    init=np.array([1+q*eps**2/6,0.,0.,3*eps**2,q*eps/3,0.,0.,6*eps,
                   1+q*eps**2/6,1+q*eps**2/6,q*eps/3,q*eps/3])
    sol=solve_ivp(rhs,(eps,max(RADII)),init,method='DOP853',rtol=tol,atol=tol/1000,
                  t_eval=RADII,max_step=.05)
    if not sol.success:
        raise ArithmeticError(sol.message)
    for c,y in zip(RADII,sol.y.T):
        u,v,_,_,l,_=y.reshape(6,2)
        basis=np.array([u+v/3,u-2*v/3])
        Z=np.linalg.solve(basis,DATA.T)[0]
        yield c,Z,1/l[1],1/l[0]


def galerkin(c,mu,m):
    # Linear elements in the original t,s variables. Assemble from the
    # positive angular squares themselves. Use one common central node.
    dr=c/m
    i=np.arange(m)
    diag=np.diag([2.,1.])
    K=np.zeros((m,4,4))
    for xi in (0.5-1/math.sqrt(12),0.5+1/math.sqrt(12)):
        r=(i+xi)*dr
        a=2*r/np.sinh(2*r)
        h=r/np.tanh(2*r)-(a*a+1)/4
        p=np.sinh(2*r)*np.sqrt(h)
        diff=np.array([[-np.ones(m),a],[-a,np.ones(m)]]).transpose(2,0,1)
        V=(8-mu)*diag + 2*(diff.transpose(0,2,1)@diff)/h[:,None,None]
        basis=np.array([1-xi,xi])
        stiff=np.kron(np.array([[1.,-1.],[-1.,1.]]),diag)/dr**2
        pot=np.einsum('i,j,nab->niajb',basis,basis,V).reshape(-1,4,4)
        K+=dr/2*p[:,None,None]*(stiff+pot)
    local=np.maximum(2*i[:,None]+np.arange(4)[None,:]-1,0)
    row,col=np.broadcast_arrays(local[:,:,None],local[:,None,:])
    A=coo_matrix((K.ravel(),(row.ravel(),col.ravel())),shape=(2*m+1,2*m+1)).tocsc()
    return spsolve(A[:-2,:-2],-A[:-2,-2:]@DATA.T)[0]


def angular():
    # Integrate the covariant gradient by transporting the fibre along great
    # circles. The three positive axes suffice for the even quadratic moments.
    v=np.array([2.,3.,5.])/math.sqrt(38.)
    err=0.
    h=2.e-5
    for r in (.05,.7,1.4,2.7):
        a=2*r/math.sinh(2*r)
        for t,s in ((1.,1.),(.3,-.25),(0.,1.),(1.,0.)):
            total=0.
            for e in np.eye(3):
                for f in np.eye(3):
                    if e@f:
                        continue
                    def sample(u):
                        n=e*math.cos(u)+f*math.sin(u)
                        row=t*v+(s-t)*n*(n@v)
                        # Physical infinitesimal orbit has angular velocity -A.
                        rot=Rotation.from_rotvec(u*(1-a)*np.cross(e,f))
                        return rot.inv().apply(row)
                    grad=(sample(h)-sample(-h))/(2*h)
                    total+=grad@grad/3
            expected=(2/3)*((a*s-t)**2+(s-a*t)**2)
            err=max(err,abs(total-expected))
    print("Maximum horizontal gradient discrepancy",f"{err:.3g}")
    assert err<1.e-8


def main():
    angular()
    results={}
    for mu in FREQUENCIES:
        achk = list(shoot(mu,eps=4.e-4,tol=1.e-11))
        for (c,Z,lo,hi),(_,trial,_,_) in zip(shoot(mu),achk):
            A,B,C=Z
            assert 0<C<A/3<B<A<1 and B>2*C and lo<A<hi
            assert abs(A-B-C)<1.e-12
            results[c,mu]=Z
            print(f"rho_c={c:.0f} mu={mu:.0f}  lower={lo:.11g} A={A:.11g} upper={hi:.11g} "
                  f"B={B:.11g} C={C:.11g} B/C={B/C:.10f} shootChange={np.max(abs(trial/Z-1)):.2e}")
        assert np.all(np.diff([results[c,mu][0] for c in RADII])<0)
        assert np.all(np.diff([results[c,mu][1]/results[c,mu][2] for c in RADII])>0)
    for m in (128,512,2048):
        error=np.zeros(3)
        fem={}
        for c in RADII:
            for mu in FREQUENCIES:
                val=galerkin(c,mu,m)
                fem[c,mu]=val
                error=np.maximum(error,np.abs(val/results[c,mu]-1))
        print("elements",m,"max rel errors A B C",*(f"{x:.3e}" for x in error))
    assert max(error)<1.e-4
    for c in RADII:
        t=np.array([results[c,mu] for mu in FREQUENCIES])
        assert (np.diff(t,axis=0)>0).all()
        ratio=t[:,1]/t[:,2]
        assert (np.diff(ratio)>0).all()
        alt=np.array([fem[c,mu][1]/fem[c,mu][2] for mu in FREQUENCIES])
        gap=ratio[2]-ratio[1]
        discrepancy=abs(gap-(alt[2]-alt[1]))
        assert (np.diff(alt)>0).all() and discrepancy<1.e-4*gap
        print(f"rho_c={c:.0f} r6-r2={gap:.10g} elementGap={alt[2]-alt[1]:.10g} "
              f"gapChange={discrepancy:.3g} maxRatioChange={np.max(abs(alt-ratio)):.3g}")
        Z=t[:,1]-ratio[1]*t[:,2]
        check=np.array([fem[c,mu][1]-ratio[1]*fem[c,mu][2] for mu in FREQUENCIES])
        print(f"rho_c={c:.0f} signed B-(B2/C2) C at mu=0,2,6",
              *(f"{v:.10g}" for v in Z),"elements",*(f"{v:.10g}" for v in check))
        assert check[0]<0 and abs(check[1])<1.e-6 and check[2]>0
    for name,table in [('bulk',results),('bulk-elements',fem)]:
        with Path('results',name+'.csv').open('w',newline='') as stream:
            out=csv.writer(stream,lineterminator='\n')
            out.writerow(['rho_c','mu','A','B','C'])
            for c in RADII:
                for mu in FREQUENCIES:
                    out.writerow([int(c),int(mu),*(f"{x:.15g}" for x in table[c,mu])])


if __name__=='__main__':
    main()
