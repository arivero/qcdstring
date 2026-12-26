"""One fixed static colour block. Explicit Fock states and both orders.
Run python3 -B resolved_sea.py with NumPy and SymPy.
"""
from functools import lru_cache
from itertools import product, permutations
from collections import defaultdict
from math import sqrt

import numpy as np
from sympy import Rational
from sympy.physics.wigner import clebsch_gordan


def m(j):
    return range(-j,j+1,2)


@lru_cache(None)
def cg(a,i,b,j,c,k):
    return float(clebsch_gordan(*(Rational(x,2) for x in (a,b,c,i,j,k))))


def pair(i,j,a,b):
    return cg(1,i[1],1,j[1],a,i[1]+j[1])*cg(1,i[2],1,j[2],b,i[2]+j[2])


spin = dict(q=1,h=1,v=1,w=3,V=1,W=3)
modes = {r:list(product([r],m(j),m(1))) for r,j in spin.items()}
labels = [(c,k) for c in range(3) for group in modes.values() for k in group]
index = {x:i for i,x in enumerate(labels)}
vacuum = sum(1<<i for i,(_,k) in enumerate(labels) if k[0] in ('h','V','W'))
twos = list(product(m(1), repeat=2))


def op(ket, seq, create):
    sign = 1
    for i in seq:
        if bool((ket>>i)&1) == create:
            return 0,ket
        if (ket&((1<<i)-1)).bit_count()%2:
            sign=-sign
        ket ^= (1<<i)
    return sign,ket


def phase(s,t):
    return s*t


def couple(x,y,z,a,b,s,t):
    L=1.
    for i,j in [(1,a),(2,b)]:
        l=spin[y[0]] if i==1 else 1
        L*=cg(1,x[i],l,y[i],j,x[i]+y[i])*cg(j,x[i]+y[i],1,z[i],1,(-s if i==1 else -t))
    return L*phase(s,t)


def tensor(s,t,balanced):
    f={}
    spec = [('qqh',{(0,0):.25,(2,2):.75}),
        ('qvh',{(0,0):sqrt(3/32),(0,2):.75,(2,0):sqrt(3/16),(2,2):sqrt(27/32)}),
        ('hwq',{(2,0):sqrt(3/8),(2,2):.75})]
    if balanced:
        scale=sqrt(7)/3
        phase=(3*sqrt(3)/5-sqrt(6)/4)*16/sqrt(105)
        z=complex(phase,sqrt(1-phase*phase))
        spec[1]=('qvh',{(0,0):scale*sqrt(3)/4,(0,2):scale*sqrt(18)/4,
                      (2,0):scale/4,(2,2):scale*sqrt(6)/4})
        spec[2]=('qwh',{(2,0):scale*sqrt(5)/4,(2,2):scale*z*sqrt(21)/4})
    for tags,coeff in spec:
        for x,y,z in product(*(modes[r] for r in tags)):
            if x[1]+y[1]+z[1]!=-s or x[2]+y[2]+z[2]!=-t:continue
            val=sum(c*couple(x,y,z,a,b,s,t) for (a,b),c in coeff.items())
            if not val:continue
            for slots in permutations((x,y,z)):
                def address(c,v,filled):
                    if v[0] in ('v','w') and filled:
                        v=(v[0].upper(),v[1],v[2])
                    return index[c,v]
                tau = 5/14 if balanced else float('w' in tags)
                terms = [(False,1.)] if tags=='qqh' else [(False,sqrt(1-tau)),(True,sqrt(tau))]
                for filled,factor in terms:
                    if not factor: continue
                    ids=tuple(address(c,v,filled) for c,v in enumerate(slots))
                    assert abs(f.get(ids,val*factor)-val*factor)<1e-14
                    f[ids]=val*factor
    return f


def act(f,state,create):
    out=defaultdict(float)
    for k,v in state.items():
        for ids,coef in f.items():
            sign,bits=op(k,ids[::-1] if create else ids,create)
            if sign:
                out[bits]+=v*sign*(coef.conjugate() if create else coef)
    return out


def cloud():
    # labels are twice the spin, isospin and their two projections
    for j in [0,2]:
        for s,t in product(m(j),repeat=2):
            psi={}
            for x,y in product(modes['q'],repeat=2):
                if (x[1]+y[1],x[2]+y[2])!=(s,t):continue
                sign,bits=op(vacuum,[index[1,y],index[0,x]],True)
                psi[bits]=pair(x,y,j,j)*sign
            yield (j,j,s,t),psi
    for s,t in twos:
        sign,bits=op(vacuum,[index[2,('h',-s,-t)]],False)
        yield (1,1,s,t),{bits:phase(s,t)*sign}


def matrices(states):
    rows=sorted({k for x in states for k in x})
    return np.array([[x.get(k,0) for x in states] for k in rows])


def verify(balanced):
    labels,basis=zip(*cloud())
    fs=[tensor(s,t,balanced) for s,t in twos]
    for f in fs:
        assert not act(f,{vacuum:1},False) and not act(f,{vacuum:1},True)
    N=len(basis)
    mat=matrices(list(basis)+[act(f,x,rev) for rev in (False,True) for f in fs for x in basis])
    src=mat[:,:N]
    assert np.allclose(src.T@src,np.eye(N))
    q,adj=np.split(mat[:,N:],2,axis=1)
    assert np.linalg.norm(q.reshape(len(q),4,N)[:,:,10:])==0
    assert np.linalg.norm(adj.reshape(len(adj),4,N)[:,:,:10])==0
    G=q.conj().T@q
    bracket=G.reshape(4,N,4,N).transpose(2,1,0,3).reshape(4*N,4*N)+adj.conj().T@adj
    # compare the [s',s] convention by reversing the two free charge labels
    R=bracket.reshape(4,N,4,N).transpose(2,1,0,3).reshape(4*N,4*N)
    transform=[]
    pred=[]
    for j in (0,2,1):
        for a,b in product(range(abs(j-1),j+2,2),repeat=2):
            for m1,m2 in product(m(a),m(b)):
                v=[cg(1,s,j,x,a,m1)*cg(1,t,j,y,b,m2) if jj==j else 0
                   for s,t in twos for jj,ii,x,y in labels]
                transform.append(v)
                pred.append(1+(a*(a+2)-b*(b+2))/16)
    U=np.array(transform)
    assert np.allclose(U@U.T,np.eye(4*N))
    err=np.max(abs(U@R@U.T-np.diag(pred)))
    print('Maximum bracket error',err)
    print('Direct charge strengths for T, polarized dd, total dd')
    row=3*N
    d=labels.index((2,2,-2,-2))
    t=src.T@q[:,row:row+N]
    print(np.vdot(t[:,0],t[:,0]),np.vdot(t[:,d],t[:,d]),G[row+d,row+d])
    assert err<1e-10
    assert abs(np.vdot(t[:,0],t[:,0])-1/16)<1e-10
    assert abs(np.vdot(t[:,d],t[:,d])-1/4)<1e-10
    assert abs(G[row+d,row+d]-1)<1e-10
    print('Eigenvalue multiplicities of forward order on A')
    ax=[N*i+k for i in range(4) for k in range(1,10)]
    print(np.unique(np.round(np.linalg.eigvalsh(G[np.ix_(ax,ax)]),9),return_counts=True))
    assert np.allclose(np.sort(np.linalg.eigvalsh(G[np.ix_(ax,ax)])),[.25]*8+[1]*20+[1.75]*8)


if __name__=='__main__':
    verify(False)
    verify(True)
