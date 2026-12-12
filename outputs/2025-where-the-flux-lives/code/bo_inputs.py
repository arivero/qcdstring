"""Reconstruct the static inputs from the published vector fit, not a bootstrap.
Run with argument giving the extracted arXiv:2403.00754v2 source directory.
"""
import csv
from hashlib import sha256
from pathlib import Path
import sys
import pymupdf
import numpy as np
from scipy.optimize import least_squares


DIGESTS = {
    'gMassdep': 'd27943d267972bb91ff5e7a1ed3cba265777b15b77e89e8e3e06e3dc2961d56a',
    'gammaMassdep': '596c6b3f695b748b1bd56424026fd808cb7edb4d0a610cd288d68d61ab754bc1',
    'SigmaMassdep': '7fbd5e1e44ae3a5245444a6568fbda09be3501763fa09f69a7f860832a7f02d6',
    'VRensembles': 'abeae9c810a8b0b00250328c87951fbdb4739de0cf400d9a60f89c88c3981783'}
ROOT = Path(__file__).resolve().parents[1]


def drawings(name):
    file = Path(sys.argv[1])/(name+'.pdf')
    assert sha256(file.read_bytes()).hexdigest() == DIGESTS[name]
    with pymupdf.open(file) as doc:
        paths = doc[0].get_drawings()
    ticks = [p['rect'].y0 for p in paths if p['color']==(0,0,0)
             and abs(p['rect'].x0-52.7)<.01 and abs(p['rect'].width-4.05)<.02]
    return paths, sorted(ticks,reverse=True)


def markers(name,start,stop):
    paths,t = drawings(name)
    fit = np.polyfit(t,np.linspace(start,stop,len(t)),1)
    xy = np.array([[(p['rect'][i]+p['rect'][i+2])/2 for i in (0,1)]
                   for p in paths if p['type']=='fs'])
    assert np.allclose(xy[:,0].reshape(-1,3),[98.7,144.05,188.],atol=.02)
    return np.polyval(fit,xy[:,1]).reshape(-1,3)


def mid(p,x):
    xy = np.array([piece[1] for piece in p['items']]+[p['items'][-1][-1]])
    x1,y1=xy[:-1].T
    x2,y2=xy[1:].T
    select=(x1<x)!=(x2<x)
    assert select.sum()==2
    return (y1[select]+(x-x1[select])*((y2-y1)[select]/(x2-x1)[select])).mean()


def main():
    sg, = markers('SigmaMassdep',.098,.108)
    a, = markers('gammaMassdep',.420,.520)
    gl,gs=markers('gMassdep',.010,.028)
    paths,t=drawings('VRensembles')
    fit = np.polyfit(t,np.linspace(-.08,.08,9),1)
    x = sorted(p['rect'].x0 for p in paths if p['color']==(0,0,0)
               and 169.9<p['rect'].y0<170.1 and p['rect'].width<.01)
    bands = [p for p in paths if p['type']=='f' and len(p['items'])>90]
    assert len(bands)==9 and len(x)==18
    table = list(csv.DictReader((ROOT/'data/mass-scan-levels.csv').open()))
    ens = list(csv.DictReader((ROOT/'data/mass-scan-ensembles.csv').open()))
    rows=[]
    for i,tag in enumerate(('D200','N200','N203')):
        scale = np.sqrt(float(ens[i]['t0_a2']))
        xx=np.array(x[6*i:6*i+6])
        r=np.linspace(17.02,21.98,51)
        pix=np.interp(r,np.arange(17,23),xx)
        levels=np.array([[mid(b,pt) for b in bands[3*i:3*i+3]] for pt in pix])
        yy=np.polyval(fit,levels)*scale
        def model(u,r):
            v0,d1,d2=u
            H=np.tile([[v0,np.sqrt(2)*gl[i],gs[i]],[np.sqrt(2)*gl[i],d1,0],[gs[i],0,d2]],(len(r),1,1))
            H[:,0,0]+=sg[i]*r/scale-a[i]*scale/r
            return np.linalg.eigvalsh(H)
        sol=least_squares(lambda u:(model(u,r)-yy).ravel(),[-.84,0,.08],gtol=1.e-13)
        assert sol.success
        raw=np.array([[float(z['aE']),float(z['displayed_error'])]
                      for z in table if z['ensemble']==tag])
        pull=(model(sol.x,np.array([17.,19.,21.])).ravel()/scale-raw[:,0])/raw[:,1]
        print(tag,'V0 E1 E2',sol.x,'sigma gamma gl gs',sg[i],-a[i],gl[i],gs[i],
              'maximum residual aE',max(abs(sol.fun))/scale,'largest marker pull',max(abs(pull)))
        rows.append([tag,*sol.x,sg[i],-a[i],gl[i],gs[i]])
    rows.append(['physical',-.835,.0034,.1005,.1061,-.434,.0256,.0134])
    with (ROOT/'data/bo-static.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['ensemble','V0','E1','E2','sigma','gamma','gl','gs'])
        for row in rows:
            writer.writerow([row[0],*(f'{x:.8f}' for x in row[1:])])


if __name__=='__main__':
    main()
