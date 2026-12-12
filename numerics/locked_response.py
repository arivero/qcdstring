"""P47, Gaussian probe check in the uneliminated gauge variables."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from itertools import product


def response(L):
    # Unit spacing. Compute an independent scalar inverse in position space.
    size=L**4
    idx=np.arange(size).reshape((L,)*4)
    i,j,k=[],[],[]
    for d in range(4):
        for shift in (-1,1):
            i.extend(idx.ravel())
            j.extend(np.roll(idx,shift,d).ravel())
            k.extend([-1.]*size)
    lap=coo_matrix((k,(i,j)),shape=(size,size)).tocsc()
    lap.setdiag(8.)
    points=[(0,0,0,0),(2,0,1,1),(1,0,0,0),(2,0,1,2)]
    x,X,y,Y=[idx[p] for p in points]
    src=np.zeros(size)
    src[y]=1
    src[Y]=-1
    G=np.r_[0.,spsolve(lap[1:,1:],src[1:])]
    difference=G[x]-G[X]
    assert np.max(abs(lap@G-src))<1.e-10
    # Gauge theta_m=0 on the nonconstant sector. Order: alpha,theta_e,
    # four links. Every direction has all three kinetic squares.
    p=np.array(list(product(range(L),repeat=4)))[1:]
    grad=np.exp(2j*np.pi*p/L)-1
    A=np.zeros((len(p),12,6),dtype=complex)
    for d in range(4):
        A[:,3*d,0]=A[:,3*d+1,1]=grad[:,d]
        A[:,3*d:3*d+3,2+d]=[-1.,-1.,-7.]
    # Remaining 97 electric and 4 reversed magnetic sources and an
    # independently chosen background, the same in all four experiments.
    sites=[n for n in range(size) if n not in [x,X,y,Y]]
    q0=np.zeros((size,2))
    q0[sites[:97]]=[1.,-1.]
    q0[sites[97:101]]=[-7.,0.]
    q0+=np.random.default_rng(576).normal(0,.15,q0.shape)
    eu=np.array([1.,-1.])
    mm=np.array([-7.,0.])
    # Testing the opposite sign uses two new compensating reversed marks.
    for sign in [1,-1]:
        waves=[]
        for a,b in [(x,y),(X,Y),(x,Y),(X,y)]:
            q=q0.copy()
            if sign==-1:
                q[sites[101:103]]+=mm
            q[a]+=eu
            q[b]+=sign*mm
            q-=q.mean(axis=0)
            waves.append(np.fft.fftn(q.reshape((L,)*4+(2,)),axes=(0,1,2,3)).reshape(size,2)[1:])
        F=np.zeros((len(p),6,4),complex)
        F[:,:2,:]=np.stack(waves,axis=-1)
        for ah,e0,b0 in [(1.,2.,3.),(10.,2.,3.),(1.,2.,30.),(10.,2.,30.),(1.,5.,3.)]:
            W=np.tile([ah,e0,b0],4)
            matrix=(A.conj().transpose(0,2,1)*W)@A
            sol=np.linalg.solve(matrix,F)
            log=-.5*np.real(np.sum(F.conj()*sol,axis=(0,1)))/size
            val=log[0]+log[1]-log[2]-log[3]
            pred=sign*7*difference/ah
            print(L,sign,ah,e0,b0,f"{sign*7*difference/e0:.11g}",f'{val:.11g}',f'{pred:.11g}',f'{abs(val-pred):.3g}')
            assert abs(val-pred)<1.e-8


if __name__=='__main__':
    print("L sign root electric magnetic  initial_forecast  log_ratio  scalar_prediction  absolute_error")
    for L in [4,6,8]:
        response(L)
