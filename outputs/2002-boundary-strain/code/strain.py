"""Finite shell to moving D3 response, from the article directory."""
import csv
from itertools import product,combinations
import numpy as np
from scipy.special import roots_legendre,sph_harm_y
from scipy.linalg import block_diag
import matplotlib.pyplot as plt


def data(path):
    with open(path) as f:
        return {(int(row['rho_c']),int(row['mu'])):np.array([float(row[x]) for x in 'ABC'])
                for row in csv.DictReader(f)}


def orientation():
    # 24-cell centres. An orthonormal tangent frame by quaternion multiplication.
    frames=[]
    for i,j in combinations(range(4),2):
        for s,t in product([-1.,1.],repeat=2):
            n=np.zeros(4)
            n[i],n[j]=s/np.sqrt(2),t/np.sqrt(2)
            a,b,c,d=n
            frames.append([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
    return np.array(frames)


def geometry(n):
    z,w=roots_legendre(n)
    z=z.repeat(2*n)
    w=w.repeat(2*n)/(4*n)
    phi=np.tile(np.arange(2*n)*np.pi/n,n)
    r=np.array([np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z])
    modes=[]
    lam=[]
    for j in range(4):
        for m in range(j+1):
            p=sph_harm_y(j,m,np.arccos(z),phi)*np.sqrt(4*np.pi)
            modes.extend([p.real] if m==0 else [np.sqrt(2)*p.real,np.sqrt(2)*p.imag])
            lam.extend([j*(j+1)]*(1 if m==0 else 2))
    basis=np.array(modes)
    assert np.max(abs((basis*w)@basis.T-np.eye(len(lam))))<1.e-12
    F=orientation()
    return w,basis,np.array(lam),F[:,:,0,None],F[:,:,1:]@r


def test(denom,h,angular):
    k=np.pi/denom
    s,c=np.sin(k),np.cos(k)
    w,Y,lam,normal,tangent=angular
    S=np.array([1.,-1.,-1.,1.])/2
    # Fixed local electric displacement. d is its variation in units of A.
    def energy(x,d,grad=0.):
        r=k+x
        l=np.sin(r)
        u=k+d-r+l*np.cos(r)
        return np.sqrt(l**4+l*l*grad**2+u*u)/s

    def raw(x,d):
        X=np.cos(k+x)*normal+np.sin(k+x)*tangent
        return np.einsum('ain,i,ain->an',X,S,X)*energy(x,d)

    # Real derivatives of the Legendre density and its local source.
    dxx=(energy(h,0)+energy(-h,0)-2*energy(0,0))/h**2
    dpp=(energy(0,h)+energy(0,-h)-2*energy(0,0))/h**2
    dxp=(energy(h,h)-energy(-h,h)-energy(h,-h)+energy(-h,-h))/(4*h*h)
    grad=2*(energy(0,0,h)-energy(0,0))/h**2
    X=((raw(h,0)-raw(-h,0))*w)@Y.T/(2*h)
    P=((raw(0,h)-raw(0,-h))*w)@Y.T/(2*h)
    mean=raw(0,0)@w
    slow=np.mean(mean**2)
    # Unit-normalized magnetic harmonics, varied directly by the opposite sign.
    def magnetic(x,u):
        r=k+x
        l=np.sin(r)
        return np.sqrt(l**4+(r-l*np.cos(r)-k+u)**2)/s
    def mag_src(x,u):
        X=np.cos(k+x)*normal+np.sin(k+x)*tangent
        return np.einsum('ain,i,ain->an',X,S,X)*magnetic(x,u)

    Xb=((mag_src(h,0)-mag_src(-h,0))*w)@Y.T/(2*h)
    Vb=((mag_src(0,h)-mag_src(0,-h))*w)@Y.T/(2*h)*np.sqrt(lam)
    assert max(np.max(abs(X-Xb)),np.max(abs(P*np.sqrt(lam)+Vb)))<1.e-9
    # Hamiltonian reduction: coordinates (chi,p); kinetic form (1,1/lambda)
    # from conjugate variables (p_chi,-Q); p is absent in the constant mode.
    H=block_diag(*([np.array([[dxx]])]+[
        np.array([[dxx+grad*l,dxp*np.sqrt(l)],[dxp*np.sqrt(l),dpp*l]])
        for l in lam[1:]]))
    U=np.concatenate([X[:,0:1],np.stack((X[:,1:],P[:,1:]*np.sqrt(lam[1:])),axis=2).reshape(len(X),-1)],axis=1)
    masses,vectors=np.linalg.eigh(H)
    residues=(U@vectors)**2
    R=np.array([residues[:,abs(masses-j)<1.e-3].sum()/len(X) for j in (0,2,6)])
    rest=np.mean(residues.sum(axis=1))-R.sum()
    # Magnetic signed eigenprojections directly, no numerical eigenvectors.
    mag=np.zeros(3)
    mag[1]=np.mean(Xb[:,0]**2)
    for i,l in enumerate(lam[1:],1):
        j=round(np.sqrt(l+.25)-.5)
        for mass,d in [(j*(j-1),np.sqrt(j)*Xb[:,i]-np.sqrt(j+1)*Vb[:,i]),
                       ((j+1)*(j+2),np.sqrt(j+1)*Xb[:,i]+np.sqrt(j)*Vb[:,i])]:
            if mass in (0,2,6):
                mag[(0,2,6).index(mass)]+=np.mean(d**2)/(2*j+1)
    ref=np.array([2*(4*c*c-1)**2/27,4*s*s*c*c/3,4*s**4/27])
    assert abs(slow-(4*c*c-1)**2/108)<1.e-10
    err=max(np.max(abs(R-ref)),np.max(abs(R-mag)))
    assert err<1.e-5 and abs(rest)<1.e-9
    return np.array([slow,R[1],R[2]]),np.array([slow,mag[1],mag[2]]),R[0],err,rest


def run():
    sh=data('results/bulk.csv')
    fe=data('results/bulk-elements.csv')
    for n,h in [(6,2.e-4),(10,5.e-5)]:
        geom=geometry(n)
        elec,mag=[],[]
        print('angular order, step',n,h)
        for k in (3,4,6):
            e,b,zero,err,rest=test(k,h,geom)
            elec.append(e)
            mag.append(b)
            print('N/%d  slow, R2, R6, R0, max discrepancy, rest'%k,
                  *(f'{x:.10g}' for x in (*e,zero,err,rest)))
        assert abs(elec[0][0])<1.e-8 and abs(elec[1][0]*108-1)<1.e-6
    ratios=[]
    with open('results/strain.csv','w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['rho_c','profile','k/N','slow','I_W2','I_W6','W2/W6'])
        for c in (1,2,3):
            for i,b in enumerate('ABC'):
                E=elec*np.array([sh[c,j][i]**2 for j in (0,2,6)])
                M=mag*np.array([fe[c,j][i]**2 for j in (0,2,6)])
                mask=E>1.e-9
                assert np.max(abs(M[mask]/E[mask]-1))<1.e-4
                a=E[:,1]/E[:,2]
                ratios.append(a)
                print(c,b,'ratios',*np.round(a,9),'double',a[0]/a[1])
                assert abs(3*a[0]/a[1]-1)<1.e-4 and abs(a[2]/a[1]/3-1)<1.e-4
                assert abs(a[2]/27*(sh[c,6][i]/sh[c,2][i])**2-1)<1.e-4
                for d,u,z in zip((3,4,6),E,a):
                    out.writerow([c,b,'1/'+str(d),*(f'{x:.11g}' for x in u),f'{z:.11g}'])
    a=np.array(ratios)[::3]
    fig,(l,r)=plt.subplots(1,2,figsize=(8,3.3),layout='constrained')
    colors=['#006967','#b44826','#504197']
    for j,m in enumerate([0,2,6]):
        l.semilogy([1,2,3],[sh[c,m][0] for c in (1,2,3)],'o-',color=colors[j],label=rf'$\mu={m}$')
    for j,d in enumerate([3,4,6]):
        r.semilogy([1,2,3],a[:,j],'o-',color=colors[j],label=rf'$k=N/{d}$')
    for ax,y in zip((l,r),['Transmission amplitude',r'Boundary ratio $W_2/W_6$']):
        ax.set(xlabel=r'Outer radius $\rho_c$',xticks=[1,2,3],ylabel=y)
        ax.spines[['right','top']].set_visible(False)
        ax.legend(frameon=False,fontsize=9)
    fig.savefig('results/strain.png',dpi=215)


if __name__=='__main__':
    run()
