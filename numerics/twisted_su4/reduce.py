"""Stages for P43. Run from numerics/twisted_su4; see protocol.md."""
import argparse
import json
from pathlib import Path
import numpy as np

SETS={'l6':(6,36,4,4800),'l8':(8,48,4,2500),'l10':(10,60,2,1600),'long6':(6,60,4,2400),'repeat10':(10,60,2,800)}
NAMES=['D1','D2','C1','V1','C2'] # in spatial length units


def archive(root,name):
    n,T,nstream,count=SETS[name]
    rows=np.loadtxt(Path(root)/name)
    assert rows.shape==(nstream*count,6+6*T) and np.isfinite(rows).all()
    assert np.all(rows[:,0]==np.arange(count).repeat(nstream))
    assert np.all(rows[:,1]==np.tile(np.arange(nstream),count))
    # Keep plaquette, charge diagnostics and time-resolved lines, both smoothings.
    series=rows[:,2:].reshape(count,nstream,-1).transpose(1,0,2).astype('float32')
    np.savez_compressed('data/'+name+'.npz',series=series)


def load(name):
    n,T,ns,count=SETS[name]
    a=np.load('data/'+name+'.npz')['series'].astype(float)
    assert a.shape==(ns,count,4+6*T)
    v=a[:,:,4:].reshape(ns,count,2,T,3)
    p=np.stack([v[:,:,:,:,0]+1j*v[:,:,:,:,1],v[:,:,:,:,2]],axis=-2)
    # P(t+u)*P(t)^*, with P the transverse average on one time slice.
    g=np.fft.ifft(abs(np.fft.fft(p,axis=-1))**2,axis=-1)/T
    return n,a[:,:,:4],p,g[:,:,:,:,:2*n+1]


def jack(data):
    center=data[0]
    v=data[1:]-data[1:].mean(axis=0)
    cov=(len(v)-1)/len(v)*v.T@v
    return {'central':center.tolist(),'error':np.sqrt(cov.diagonal()).tolist(),
            'cov':cov.tolist(),'bias':((len(v)-1)*(data[1:].mean(axis=0)-center)).tolist()}


def cal(q):
    z=1.
    for _ in range(50):
        label=np.rint(q/z)
        y=np.sum(q*label)/np.sum(label**2)
        if abs(y-z)<1.e-12:
            return z,label
        z=y
    raise ArithmeticError('unstable charge calibration')


def profile(data,g,block,stage,defn='int',sym=True):
    # Return full mean and all single-block deletions simultaneously.
    ns,N,T=g.shape[0],g.shape[1],g.shape[-1]
    assert N%block==0
    b=ns*N//block
    g=g.reshape(b,block,2,T)
    def jk(x):
        a=x.mean(axis=1)
        return np.concatenate([a.mean(axis=0,keepdims=True),(a.sum(axis=0)-a)/(b-1)])
    G=jk(g)
    if sym:
        G=G.real
    if np.any(G.real<=0):
        raise ArithmeticError('Unresolved logarithm; narrow range or enlarge sample')
    out=[np.log(G.astype(complex)).real]
    if stage=='gaps':
        return out
    # Compute only the fundamental charge-weighted correlators in stage 'first'.
    active=1 if stage=='first' else 2
    g=g[:,:,:active]
    G=G[:,:active]
    qraw=data[:,:,3].reshape(b,block)
    qmid=data[:,:,2].reshape(b,block)
    if defn in ('q3','q2','q1'):
        q=data[:,:,int(defn[1])].reshape(b,block)
        _,label=cal(qraw)
        # Re-evaluate the linear regression on each jackknife deletion.
        scale=jk(q*label)/jk(label*label)
        mom=jk(g*q[:,:,None,None])/scale[:,None,None]
        mom2=jk(g*q[:,:,None,None]**2)/scale[:,None,None]**2
        vac=jk(q)/scale
        vac2=jk(q*q)/scale**2
    else:
        q=qmid if defn=='mid' else qraw
        z,label=cal(q)
        mom=jk(g*label[:,:,None,None])
        mom2=jk(g*label[:,:,None,None]**2)
        vac=jk(label)
        vac2=jk(label**2)
        # Repeat the integer labels for each deletion. Most are unchanged.
        for j in range(b):
            mask=np.arange(b)!=j
            _,w=cal(q[mask])
            if np.array_equal(w,label[mask]):
                continue
            mom[j+1]=np.einsum('batd,ba->td',g[mask],w)/w.size
            mom2[j+1]=np.einsum('batd,ba->td',g[mask],w**2)/w.size
            vac[j+1]=w.mean()
            vac2[j+1]=(w**2).mean()
    if sym:
        mom=1j*mom.imag
        mom2=mom2.real
        vac=np.zeros_like(vac)
    s=mom/G
    k2=(mom2/G-s*s).real-(vac2-vac**2)[:,None,None]
    out.extend([k2,s.imag])
    return out


def values(p,n,a,b,stage):
    t=np.arange(a,b+1)/n
    coef=(t-t.mean())/sum((t-t.mean())**2)
    def slope(x):
        return x[...,a:b+1]@coef
    L=list(-slope(p[0]).T)
    if stage!='gaps':
        L.extend([-16*slope(p[1][:,0]),4*slope(p[2][:,0])])
    if stage=='all':
        L.append(-16*slope(p[1][:,1]))
    return np.stack(L,axis=1)


def report(samples):
    D1,D2=samples.T[:2]
    base=jack(samples)
    base['labels']=NAMES[:samples.shape[1]]
    derived={'gapratio':D2/D1,'floor':4*D1-1.5*D2}
    if samples.shape[1]>=4:
        C,V=samples.T[2:4]
        derived.update(C1ratio=C/D1,P43=C-4*D1+1.5*D2,odd_floor=C-4*D1+D2/2+2*V,
                       C2_pred=C*D2/D1)
    if samples.shape[1]==5:
        B=samples[:,4]
        derived.update(tower=B-C*D2/D1,even=C-B/2-4*D1+2*D2,
                       evensign=C-B/2,odd=B-3*D2+4*V,oddvar=D2*B-4*V*V)
    base['derived']={k:[a,b] for k,v in derived.items() for a,b in
        [(v[0],jack(v[:,None])['error'][0])]}
    return base



def periodic(prof,n,Ta,lo,hi,stage):
    # Match the slope on exactly the same interval to the periodic two-leg form.
    t=np.arange(lo,hi+1)/n
    T=Ta/n
    x=t-t.mean()
    w=x/(x@x)
    log=prof[0][:,:,lo:hi+1]
    obs=log@w
    if np.any(obs>=0):
        return None
    low=np.zeros_like(obs)
    high=np.full_like(obs,20.)
    for _ in range(55):
        d=(high+low)*.5
        pred=np.logaddexp(-d[:,:,None]*t,-d[:,:,None]*(T-t))@w
        low=np.where(pred>obs,d,low)
        high=np.where(pred>obs,high,d)
    D=(low+high)*.5
    L=list(D.T)
    if stage=='gaps':
        return np.stack(L,axis=1)
    for k in range(2 if stage=='all' else 1):
        backward=1/(1+np.exp(D[:,k,None]*(T-2*t)))
        tau=t+backward*(T-2*t)
        var=0.
        if k==0:
            # i<GQ>/G = (1-2b) a' - (t-bT) E'
            mat=np.stack((1-2*backward,T*backward-t),axis=2)
            v=-prof[2][:,0,lo:hi+1]
            fit=(np.linalg.pinv(mat)@v[:,:,None])[:,:,0]
            slope=fit[:,1]
            var=backward*(1-backward)*(2*fit[:,0]-T*slope)[:,None]**2
        tau=tau-tau.mean(axis=1,keepdims=True)
        K2=prof[1][:,k,lo:hi+1]+var
        L.append(-16*(K2*tau).sum(axis=1)/(tau*tau).sum(axis=1))
        if k==0:
            L.append(4*slope)
    return np.stack(L,axis=1)


def thermal_constant(prof,n,T):
    # Three equally spaced charge-two times t/L=1/2,1,3/2. For a single
    # exponential pair and a constant the ratio of adjacent differences is
    # sinh[D*(T/2-3/4)]/sinh[D*(T/2-5/4)].
    G=np.exp(prof[0][:,1,[n//2,n,3*n//2]])
    ratio=(G[:,0]-G[:,1])/(G[:,1]-G[:,2])
    a,b=T/(2*n)-.75,T/(2*n)-1.25
    if np.any(ratio<=a/b) or np.any(G[:,1]<=G[:,2]):
        return None
    l=np.zeros_like(ratio)
    h=l+20
    for _ in range(55):
        d=.5*(l+h)
        value=np.sinh(a*d)/np.sinh(b*d)
        l=np.where(value<ratio,d,l)
        h=np.where(value<ratio,h,d)
    return jack(d[:,None])

def describe(name,stage):
    n,d,p,g=load(name)
    N=d.shape[1]
    z,q=cal(d[:,:,3])
    z2,q2=cal(d[:,:,2])
    def rho(x):
        # Within-stream lag products using a common mean.
        x=x-x.mean()
        f=abs(np.fft.rfft(x,n=2*N,axis=1))**2
        c=np.fft.irfft(f,n=2*N,axis=1).mean(axis=0)[:N]/np.arange(N,0,-1)
        r=c/c[0]
        stop=next((k for k in range(1,N//2) if r[k]+r[k+1]<0),N//2)
        return [float(.5+r[1:stop].sum()),int(stop)]
    ans={'plaq':d[:,:,0].mean(),'Pmean':[[x.real,x.imag] for x in p[:,:,1].mean((0,1,3))],
         'charge_slope':z,'mid_slope':z2,'switch':(q[:,1:]!=q[:,:-1]).mean(),
         'change':(q2!=q).mean(),'rms_residual':np.sqrt(np.mean((d[:,:,3]/z-q)**2)),
         'Q':q.mean(axis=1).tolist(),'Q2':(q**2).mean(axis=1).tolist(),
         'tau_Q':rho(q),'tau_Q2':rho(q**2),'tau_plaq':rho(d[:,:,0])}
    windows={'primary':(n//2,n),'early':(round(n/3),round(5*n/6)),
             'later':(n,3*n//2),'middle':(round(2*n/3),round(7*n/6))}
    for key,smear,block,defn,sym in [('main',1,100,'int',True),('less',0,100,'int',True),
        ('small',1,50,'int',True),('large',1,250 if N==2500 else 200,'int',True),
        ('complex',1,100,'int',False)]+(
        [('raw'+i,1,100,i,True) for i in ['mid','q3','q2','q1']] if stage!='gaps' else []):
        prof=profile(d,g[:,:,smear],block,stage,defn,sym)
        sl={w:values(prof,n,*interval,stage) for w,interval in windows.items()}
        ans[key]={w:report(samp) for w,samp in sl.items()}
        ans[key]['drift']=jack(sl['later']-sl['primary'])
        if key=='main':
            ans['periodic']={}
            for w,interval in windows.items():
                samples=periodic(prof,n,p.shape[-1],*interval,stage)
                if samples is not None:
                    ans['periodic'][w]=report(samples)
            ans['constant']=thermal_constant(prof,n,p.shape[-1])
            ans['step']={str(i):report(values(prof,n,i,i+1,stage)) for i in range(1,2*n)}
            ans['G']=[jack(np.exp(prof[0][:,i])) for i in range(2)]
            for j in range(d.shape[0]):
                profj=profile(d[j:j+1],g[j:j+1,:,smear],block,stage)
                ans['chain'+str(j)]=report(values(profj,n,*windows['primary'],stage))
    return ans


if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('stage',choices=['archive','gaps','first','all'])
    args.add_argument('names',nargs='*')
    args.add_argument('--root',default='/tmp/flux7/production')
    options=args.parse_args()
    file=Path('data')/(options.stage+'.json')
    result=json.loads(file.read_text()) if file.exists() else {}
    for name in options.names or SETS:
        if options.stage=='archive':
            archive(options.root,name)
        else:
            r=describe(name,options.stage)
            result[name]=r
            print(name,'Q means',np.round(r['Q'],3),'Q^2',np.round(r['Q2'],3),
                  'tau Q, Q^2',r['tau_Q'],r['tau_Q2'],'chargeSlope',r['charge_slope'])
            for k,v in r['main'].items():
                print(k,np.round(v['central'],4),np.round(v['error'],4))
            file.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
