"""Combine independent lattices, preserving covariances of the five observables."""
import json
from pathlib import Path
import numpy as np
from reduce import SETS,load,jack,report,profile,values,cal

folder=Path('data')
data=json.loads((folder/'all.json').read_text())
contrasts={'P43':[-4,1.5,1,0,0],'short':[0,1,0,-2,0],
           'odd':[0,-3,0,4,1],'even':[-4,2,1,0,-.5],'tower_cap':[-1,0,1,0,0]}


def linear(obj,c):
    x=np.array(c)
    return float(x@obj['central']),float(np.sqrt(x@obj['cov']@x))


def numbers(obj):
    m=np.array(obj['central'])
    s=np.array(obj['error'])
    return ' '.join(f'{v:.4f}({w:.4f})' for v,w in zip(m,s))+'  '+' '.join(
        '%.4f(%.4f)'%linear(obj,c) for c in contrasts.values())


def combine(names,key='main',window='primary',weights=None):
    rows=[data[n][key][window] for n in names]
    x=np.array([1/SETS[n][0]**2 for n in names])
    y=np.array([row['central'] for row in rows])
    cov=np.array([row['cov'] for row in rows])
    T=np.column_stack([np.ones(len(x)),x])
    scale=np.ones_like(x)
    if weights:
        scale=1./np.array([linear(row,contrasts[weights])[1] for row in rows])
    W=np.linalg.pinv(T*scale[:,None])*scale[None,:]
    u=W[0]@y
    v=np.einsum('i,ijk->jk',W[0]**2,cov)
    out={'central':u.tolist(),'cov':v.tolist(),'error':np.sqrt(v.diagonal()).tolist(),
         'coefficients':W[0].tolist(),'inputs':names}
    if weights:
        out['chisquare']=float(np.sum((scale*((y-T@W@y)@contrasts[weights]))**2))
    return out


if __name__=='__main__':
    print("D1 D2 C1 V1 C2    P43 short odd even tower_cap; absolute errors in parentheses")
    results={}
    for name in data:
        r=data[name]
        for key in ['main','periodic','large','small','less','complex','rawmid','rawq3','rawq2','rawq1']:
            for w in (['primary','early','middle','later'] if key in ['main','periodic'] else ['primary']):
                if w in r[key]:
                    print(name,key,w,numbers(r[key][w]))
        n,d,p,g=load(name)
        z,q=cal(d[:,:,3])
        ns,N=q.shape
        def error(m):
            return jack(np.vstack([m.mean(0), (m.sum(0)-m)/(len(m)-1)]))
        qstats=error(np.column_stack([a.reshape(-1,100).mean(1) for a in
                    [d[:,:,0],q,q*q, (q*q)**2]]))
        print('diagnostic',name,'plaq Q Q2 Q4',qstats['central'],'err',qstats['error'])
        print('changes',np.sum(np.diff(q,axis=1)!=0,axis=1),'tauQ tauQ2',r['tau_Q'],r['tau_Q2'],
              'Q rms residual',r['rms_residual'],'change mid',r['change'],'Z',r['charge_slope'])
        print('per-stream C1',[(round(r['chain'+str(i)]['central'][2],3),
                                round(r['chain'+str(i)]['error'][2],3)) for i in range(ns)])
        # Primary, other windows, all adjacent slopes and their cross-covariances.
        prof=profile(d,g[:,:,1],100,'all')
        blocks=[]
        labels=[]
        for a,b in [(n//2,n),(n,3*n//2),(round(n/3),round(5*n/6)),(round(2*n/3),round(7*n/6))]+[
                (j,j+1) for j in range(1,2*n)]:
            blocks.append(values(prof,n,a,b,'all'))
            labels.append(f'{a}-{b}')
        stat=jack(np.column_stack(blocks))
        assert np.allclose(np.array(stat['cov'])[:5,:5],r['main']['primary']['cov'])
        np.savez_compressed(folder/(name+'-time.npz'),labels=labels,**stat)

    for last in ['l10','repeat10']:
        if last not in data: continue
        for key in ['main','periodic','large','less','rawq3','rawmid','rawq1']:
            for w in (['primary','later','early','middle'] if key in ['main','periodic'] else ['primary']):
                names=['l6','l8',last]
                if not all(w in data[name][key] for name in names): continue
                choices=[('three',names,None)]
                if key=='main' and w=='primary':
                    choices.extend([('fine',names[1:],None),('coarse',names[:2],None),
                                    ('weighted',names,'P43'),('weighted_short',names,'short')])
                for label,idx,weight in choices:
                    y=combine(idx,key,w,weight)
                    title='/'.join([last,key,w,label])
                    results[title]=y
                    print(title,numbers(y),*([y['chisquare']] if 'chisquare' in y else []))
    (folder/'extrapolations.json').write_text(json.dumps(results,indent=2)+'\n')
