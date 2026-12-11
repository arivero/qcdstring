"""Reproduce the 44-state figure in Section 11 (energies in K=1 units)."""
import numpy as np
from scipy import linalg, sparse
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from two_flavour import one_bond_spectrum, hamiltonian, CF, moves
(col,sing), states, frame=one_bond_spectrum()
(vac,_), sea, vf=one_bond_spectrum(False)
t=.005
def diff(b):
    _,v=linalg.eigh(hamiltonian(sing,b,b,t),subset_by_index=[0,1])
    return np.diff(np.sum(v*((sing[1]+sing[2])@v),axis=0))[0]
b=brentq(diff,CF-.2,CF+.2,xtol=2e-15)
H=hamiltonian(col,b,b,t)
rows=[]; cols=[]; v=[]; lookup={}
for j, st in enumerate(states):
    for stp,z in moves(st,2,raise_flavour=True):
        rows.append(lookup.setdefault(stp,len(lookup))); cols.append(j); v.append(z)
ra=sparse.csr_matrix((v,(rows,cols)),shape=(len(lookup),len(states)))@frame
C=ra.T@ra
assert np.linalg.norm(H@C-C@H)<1e-10
vals, U=linalg.eigh(C)
Iall=np.rint((np.sqrt(1+4*vals)-1)/2).astype(int)
assert np.allclose(vals,Iall*(Iall+1),atol=1.e-10)
P={i:U[:,Iall==i] for i in range(4)}
M=col[1]+col[2]
def H0(b,t):
 return hamiltonian(col,b,b,t)
def parts(b,t):
 H=H0(b,t)
 return [linalg.eigvalsh(p.T@H@p) for p in P.values()]
H00=P[0].T@col[0]@P[0]; M0=P[0].T@M@P[0]; T0=P[0].T@col[3]@P[0]
def dgap(x,t):
 _,v=linalg.eigh(H00+x*M0+t*T0,subset_by_index=[0,1])
 return np.diff(np.sum(v*(M0@v),axis=0))[0]
ts=np.linspace(.005,1,200)
bs=[]; ret=[]; fixed=[]
for t in ts:
 b=brentq(lambda x:dgap(x,t),CF-.2,CF+.2,xtol=4e-15)
 assert dgap(b-1e-4,t)<0<dgap(b+1e-4,t)
 rr,ff=parts(b,t),parts(CF,t)
 assert len(np.concatenate(rr))==44
 assert np.allclose(np.sort(np.concatenate(rr)),linalg.eigvalsh(H0(b,t)),atol=2e-13)
 assert all(p[0][0]<p[1][0]<p[0][1] for p in (rr,ff))
 bs.append(b); ret.append(rr); fixed.append(ff)
r=[np.array([p[i] for p in ret]) for i in range(4)]
f=[np.array([p[i] for p in fixed]) for i in range(4)]
s=r[0][:,1]-r[0][:,0]; u=r[1][:,0]-r[0][:,0]
sf=f[0][:,1]-f[0][:,0]; uf=f[1][:,0]-f[0][:,0]
print('ratios',u[0]/s[0],u[-1]/s[-1],uf[-1]/sf[-1], 'masses',bs[0],bs[-1])
plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#A4B5C4','axes.labelcolor':'#293C4A','xtick.color':'#3A5161','ytick.color':'#3A5161','font.size':10,'mathtext.fontset':'dejavusans'})
fig=plt.figure(figsize=(8,9.5),facecolor='#F5F8FB')
gs=fig.add_gridspec(3,1,left=.14,right=.93,top=.787,bottom=.092,height_ratios=[1.44,.80,.85],hspace=.42)
a,g,k=[fig.add_subplot(gs[i]) for i in range(3)]
colors=['#146C8C','#B04C24','#6B50A2','#287856']
fig.text(.14,.949,'QCDSTRING  /  EXACT DIAGONALIZATION',color='#446577',size=10,weight='bold')
fig.text(.14,.908,'The one-bond spectrum',color='#102638',size=23,weight='bold')
fig.text(.14,.875,'44 states across the hopping sweep',color='#293C4A',size=12)
fig.text(.14,.849,'SU(3) · one bond · static sources · two equal-mass flavours',color='#446577',size=9.5)
for ax in [a,g,k]:
 ax.set_facecolor('#FFFFFF'); ax.set_axisbelow(True);ax.grid(axis='y',color='#E7EEF4')
 ax.set_xlim(0,1.015)
a.set_title('A   ·   ALL 44 STATES, WITH THE MASS RETUNED',loc='left',pad=27,color='#173246',fontweight='bold',size=10)
for I,M in enumerate(r):
 for j in range(M.shape[1]):
  a.plot(ts,M[:,j]-r[0][:,0],c=colors[I],lw=.95,alpha=.84,label=f'I = {I}  ({M.shape[1]})' if j==0 else None)
a.legend(loc='lower left',bbox_to_anchor=(0,1),ncol=4,frameon=False,borderaxespad=.0,columnspacing=.8,fontsize=9)
a.set_ylabel(r'$(E-E_0)/K$');a.tick_params(labelbottom=False)
g.set_title('B   ·   THE THREE LOWEST STATES',loc='left',pad=8,color='#173246',fontweight='bold',size=10)
g.plot(ts,s,c=colors[0],lw=2,label='Upper singlet')
g.plot(ts,u,c=colors[1],lw=2,label='Neutral triplet component')
g.axhline(0,c=colors[0],lw=2,ls=':',label='Lower singlet')
g.legend(loc='upper left',frameon=False,fontsize=9)
g.set_ylabel(r'$(E-E_0)/K$');g.tick_params(labelbottom=False)
k.set_title('C   ·   TRIPLET POSITION BETWEEN THE SINGLETS',loc='left',pad=8,color='#173246',fontweight='bold',size=10)
k.axhline(.5,ls=':',c='#7A8F9E',lw=1)
k.plot(ts,u/s,c=colors[1],lw=2.2,label='Mass retuned')
k.plot(ts,uf/sf,c='#414F83',lw=1.8,ls='--',label=r'Fixed mass, $b/K=4/3$')
k.legend(loc='upper left',frameon=False,fontsize=9)
k.set_ylabel('Fraction of the interval');k.set_xlabel(r'$t/K$');k.set_ylim(.484,.71)
fig.text(.14,.035,'Retuning locally minimizes the gap between the two lowest singlets.',size=9,color='#446577')
fig.text(.14,.016,'At equal masses the triplet has zero Wilson-line weight by flavour symmetry.',size=9,color='#446577')
fig.savefig('one-bond-spectrum.png',dpi=180,facecolor=fig.get_facecolor())
