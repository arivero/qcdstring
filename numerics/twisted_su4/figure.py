"""Finite-volume diagnostics from the saved correlated estimates."""
import numpy as np
import matplotlib.pyplot as plt
from summary import data,linear,contrasts,SETS

styles={'l6':('#1b6d74','o','6'),'l8':('#be5316','s','8'),
        'l10':('#622480','^','10'),'long6':('#3966bc','D','6 long'),
        'repeat10':('#505c2a','v','10 repeat')}
fig,axes=plt.subplots(2,2,figsize=(8,6.1),layout='constrained')
for j,(name,state) in enumerate(data.items()):
    n,t,_,_=SETS[name]
    col,m,label=styles[name]
    # Adjacent slopes in the two n=6 boxes.
    if n==6:
        for i,k in enumerate([0,2]):
            ax=axes[0,i]
            points=list(state['step'].items())
            x=np.array([int(key)+.5 for key,_ in points])/n
            ax.errorbar(x+.009*(-1 if name=='l6' else 1),
                        [r['central'][k] for _,r in points],
                        [r['error'][k] for _,r in points],
                        color=col,fmt=m+'-',capsize=2,ms=3,lw=.9,label='T/L = '+str(t//n))
    for i,k in enumerate(['P43','short']):
        ax=axes[1,i]
        for offset,method in [(-.08,'main'),(.08,'periodic')]:
            v,err=linear(state[method]['primary'],contrasts[k])
            ax.errorbar(j+offset,v,err,color=col,fmt=m,capsize=3,mfc=col if offset<0 else 'white')
for i,name in enumerate([r'$L D_1$',r'$L C_1$']):
    a=axes[0,i]
    a.set(ylabel=name,xlabel='Midpoint of time step / L')
    a.axvspan(.5,1,color='#f2eedd',zorder=-1)
    a.legend(frameon=False,fontsize=8)
    a=axes[1,i]
    a.axhline(0,color='.55',lw=.8)
    a.set(xticks=range(len(data)),xticklabels=[styles[r][2] for r in data],
          ylabel=[r'$L(C_1-4D_1+1.5D_2)$',r'$L(D_2-2V_1)$'][i],xlabel='Spatial sites per direction')
for a in axes.ravel():
    a.spines[['top','right']].set_visible(False)
    a.tick_params(labelsize=8)
fig.savefig('data/p43.png',dpi=180)
