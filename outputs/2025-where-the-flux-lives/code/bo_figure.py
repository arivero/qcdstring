"""Draw the base poles and the source dependence of the nearest one."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

base=Path(__file__).resolve().parents[1]
data=list(csv.DictReader((base/'results/bo-poles.csv').open()))
names=['D200','N200','N203','physical']
colors=['#007877','#c05519','#5e3a8b','#1d2c37']
markers=['o','s','^','D']
fig,(a,b)=plt.subplots(1,2,figsize=(9,3.8),width_ratios=[1.55,1],layout='constrained')
# Experimental parameters, in the order of the comparison table.
a.scatter([10579.4,10756.6,10885.2,11000],[20.5,29.,37.,24.],marker='x',
          color='black',s=50,label='PDG parameters',linewidths=1.6,zorder=3)
for i,(name,c,m) in enumerate(zip(names,colors,markers)):
    rows=[r for r in data if r['input']==name and r['model']=='base']
    for r in rows:
        x=float(r['M_MeV'])
        if x<10550:
            continue
        a.scatter(x,float(r['width_MeV']),edgecolors=c,marker=m,s=47,
                  facecolors=c if r['chosen']=='1' else 'none',
                  label=name if x==float(rows[3]['M_MeV']) else None)
    for j,key in enumerate(['base','tail','shift','turn','reverse']):
        row,=[r for r in data if r['model']==key and r['input']==name and r['chosen']=='1']
        b.scatter(float(row['MM24'])*100,4-j+(1.5-i)*.125,color=c,marker=m,s=36)
a.set(xlim=(10548,11115),ylim=(-8,209),xlabel='Mass (MeV)',ylabel='Width (MeV)')
a.legend(frameon=False,fontsize=8,ncol=2,loc='upper right')
a.set_xticks(np.arange(10600,11101,100))
a.tick_params(labelsize=8)
b.set(xlim=(0,100),ylim=(-.5,4.5),xlabel='Emergent meson fraction (%)')
b.set_yticks(range(5),['− rotation','+ rotation','shift','short tail','base'])
b.axvline(50,ls=':',lw=1,c='grey')
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',color='.92',lw=.8)
    ax.set_axisbelow(True)
fig.savefig(base/'results/bo-poles.png',dpi=215)
