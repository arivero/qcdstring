"""Cross-check incident preparations in the r*j_1, i*r*h_1 convention."""
from bo_poles import Grid, ROOT, ROWS, T, FM
import numpy as np
import csv
from scipy.special import spherical_jn
from scipy.linalg import solve_banded


def driven(g,E,op):
    # Directly solve for the scattered fields (rather than subtracting
    # a growing, analytically continued closed-channel incident solution).
    n,h=g.n,g.h
    r=h*np.arange(1,n+1)
    k=np.array([np.sqrt(g.m[j+1]*(E-th)) if j<op
                else 1j*np.sqrt(g.m[j+1]*(th-E)) for j,th in enumerate([T,g.ts])])
    band=np.zeros((7,3*n),complex)
    for i in range(3):
        for j in range(3):
            band[3+i-j,j:3*(n-1):3]=g.B[:,i,j]-(h*h*g.m[i]*E if i==j else 0)
    band[0,3:]=-1
    band[6,:-3]=-1
    band[3,-3]=1
    band[6,-6]=0
    band[3,-2:]=np.exp(-1j*k*h)*(k+1j/r[-2])/(k+1j/r[-1])
    rhs=np.zeros((3*n,2),complex)
    u=g.r[:,None]
    rhs[:-3:3,:]=-h*h*np.sqrt(g.m[0])*g.V[:,0,1:]*u*spherical_jn(1,u*k)
    wave=solve_banded((3,3),band,rhs).reshape(n,3,2)*np.sqrt(g.m[None,:,None])
    out=-1j*(1+1j/(k*r[-1]))*np.exp(1j*k*r[-1])/k
    return wave, wave[-1,1:,:]/out[:,None]


def detector(g,z,op):
    # Columns are incident channels. Residue at a simple pole has rank one.
    w,_=driven(g,z.real,op)
    def MM(v):
        cut=int(round(2.4/g.box*g.n))
        a=np.abs(w[:cut]@v)**2
        norm=a.sum(axis=0)-a[-1]/2
        return 1-norm[0]/norm.sum()
    def compare(eps):
        _,matrix=driven(g,z+eps,op)
        value,vector=np.linalg.eig(matrix)
        idx=np.argmax(abs(value))
        return MM(vector[:,idx]),abs(value[1-idx]/value[idx])
    p,q=compare(1.e-7)
    a,b=compare(1.e-8)
    return MM([1,0]),a,abs(a-p),b


if __name__=='__main__':
    rows=list(csv.DictReader((ROOT/'results/bo-poles.csv').open()))
    print('row open M_MeV MM24_light MM24_pole_direction change eig_ratio')
    for row in ROWS:
        g=Grid(row,4800)
        for rec in rows:
            if rec['model']!='base' or rec['input']!=row or not int(rec['open']):
                continue
            z=complex(float(rec['M_MeV']),-float(rec['width_MeV'])/2)/1000
            op=int(rec['open'])
            ans=detector(g,z,op)
            print(row,op,'%.4f'%(1000*z.real), *(f'{x:.8g}' for x in ans))
