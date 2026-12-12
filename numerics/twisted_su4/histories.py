"""Charge sampling and post-unblinding sensitivity to dropping early samples."""
from reduce import *
from summary import data,linear,contrasts
import matplotlib.pyplot as plt

fig,aa=plt.subplots(len(data),1,figsize=(8,6.6),layout='constrained')
for ax,name in zip(aa,data):
    n,d,p,g=load(name)
    z,q=cal(d[:,:,3])
    print(name,'mean complex winding and antisymmetric',data[name]['Pmean'])
    for i,x in enumerate(q):
        print(i, 'histogram',list(zip(*[r.tolist() for r in np.unique(x.astype(int),return_counts=True)])),
              'quarter means',np.array([a.mean() for a in np.array_split(x,4)]).round(4))
        ax.step(np.arange(len(x)),x,where='mid',lw=.70,alpha=.72,
                color=['#00635d','#bd4d14','#66559b','#915b23'][i])
    ax.set_ylabel(name,rotation=0,labelpad=27)
    ax.axhline(0,color='.45',lw=.4)
    ax.spines[['top','right']].set_visible(False)
    ax.set_xlim(0,q.shape[1])
    for start in [0,q.shape[1]//4,q.shape[1]//2]:
        N=q.shape[1]-start
        block=max(i for i in range(1,101) if N%i==0)
        s=profile(d[:,start:],g[:,start:,1],block,'all')
        res=report(values(s,n,n//2,n,'all'))
        print('drop',start,'block',block,'Q2',np.mean(q[:,start:]**2),'obs',np.round(res['central'],5),
              'se',np.round(res['error'],5),'P43 %.5f(%.5f)'%linear(res,contrasts['P43']),
              'short %.5f(%.5f)'%linear(res,contrasts['short']))
aa[-1].set_xlabel('Observation within each stream (different strides)')
fig.savefig('data/charge.png',dpi=180)
