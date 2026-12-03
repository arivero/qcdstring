"""Independent checks of the holonomy source and character seam on arbitrary configurations."""
import numpy as np
import mpmath as mp
from scipy.integrate import quad
from scipy.special import iv
rng=np.random.default_rng(128)
pauli=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
unit=np.eye(2,dtype=complex)

def group(p):
    return p[0]*unit+1j*sum(x*a for x,a in zip(p[1:],pauli))

def versors(n):
    p=rng.normal(size=(n,4));return p/np.linalg.norm(p,axis=1)[:,None]

def coeffs(p,q):
    c=np.cross(p[1:],q[1:]); a=p@q
    l=q[0]*p[1:]-p[0]*q[1:]+c
    r=p[0]*q[1:]-q[0]*p[1:]+c
    b=np.outer(p[1:],q[1:])+np.outer(q[1:],p[1:])+np.eye(3)*(p[0]*q[0]-p[1:]@q[1:])
    w=p[0]*q[1:]+q[0]*p[1:]
    for i in range(3):
        b[i,(i+1)%3]+=w[(i+2)%3];b[i,(i+2)%3]-=w[(i+1)%3]
    return a,l,r,b

mx=0.; coeff=[]
for p,q in zip(versors(31),versors(31)):
    a,l,r,b=coeffs(p,q);P=group(p).conj().T;Q=group(q)
    for i in range(3):
        for j in range(3):
            u,v=.271,-.511
            actual=np.trace(P@(np.cos(u)*unit+1j*np.sin(u)*pauli[i])@Q@(np.cos(v)*unit-1j*np.sin(v)*pauli[j])).real/2
            expansion=a*np.cos(u)*np.cos(v)+l[i]*np.sin(u)*np.cos(v)+r[j]*np.cos(u)*np.sin(v)+b[i,j]*np.sin(u)*np.sin(v)
            mx=max(mx,abs(actual-expansion))
    coeff.append((a,l[0],r[2],b[0,2]))
# Symmetrize independent L/R signs and differentiate the logarithm directly.
mp.mp.dps=35
c=[tuple(mp.mpf(float(x)) for x in row) for row in coeff]
sym=[(a,i*l,j*r,i*j*d) for a,l,r,d in c for i in [-1,1] for j in [-1,1]]
def log_z(u,v):
    cu,su,cv,sv=mp.cos(u),mp.sin(u),mp.cos(v),mp.sin(v)
    return mp.log(sum(mp.exp(a*(cu*cv-1)+l*su*cv+r*cu*sv+d*su*sv) for a,l,r,d in sym)/len(sym))
num=mp.diff(log_z,(0,0),(2,2))
a,l,r,d=np.asarray(sym,float).T
x=l*l-a;y=r*r-a
form=np.mean(a-2*(l*l+r*r)+2*d*d+4*d*l*r)+np.mean(x*y)-np.mean(x)*np.mean(y)
# The character transform for each j follows from conjugating V and doing the two remaining angular integrals.
errs=[]
for s,c0 in [(0.8,-.4),(4.1,.7),(7.,-.8)]:
    for w in [1,2,3]:
        def integrand(phi):
            z=s*np.sqrt(1-c0*c0)*np.sin(phi)
            return 2/np.pi*np.sin(phi)*np.sin(w*phi)*np.exp(s*c0*np.cos(phi))*(np.sinh(z)/z if z else 1.)
        numeric=quad(integrand,0,np.pi)[0]
        ch=np.sin(w*np.arccos(c0))/np.sqrt(1-c0*c0)
        errs.append(abs(numeric-2*iv(w,s)*ch/s))
print('quaternion bond',mx,'fourth derivative',float(abs(num-form)),'character seam',max(errs))
assert mx<1e-13 and abs(num-form)<1e-12 and max(errs)<1e-11
