"""Diagnostic continuation between the three static fits at fixed sheet signs."""
import csv
import numpy as np
from bo_poles import Grid,ROWS,ROOT,T

data=list(csv.DictReader((ROOT/'results/bo-poles.csv').open()))
def base(row):
    return [r for r in data if r['input']==row and r['model']=='base' and int(r['open'])]

def pole(r):
    return complex(float(r['M_MeV']),-float(r['width_MeV'])/2)/1000

def follow(a,b,n,steps):
    roots=[pole(rec) for rec in base(a)]
    op=[int(rec['open']) for rec in base(a)]
    slope=[0j]*len(roots)
    for t in np.linspace(0,1,steps+1)[1:]:
        ROWS['mid']=(1-t)*ROWS[a]+t*ROWS[b]
        g=Grid('mid',n)
        for i,k in enumerate(op):
            z=g.polish(roots[i]+slope[i],k)
            slope[i]=z-roots[i]
            assert abs(slope[i])<.010
            roots[i]=z
    return roots

for a,b in [('D200','N200'),('N200','N203'),('N203','N200')]:
    print('From',a,'to',b,'(masses and widths in MeV)')
    lo=follow(a,b,2400,16)
    hi=follow(a,b,4800,32)
    for rec,x,y in zip(base(a),lo,hi):
        k=int(rec['open'])
        g=Grid(b,4800)
        adj=k==sum(y.real>t for t in [T,g.ts])
        print('%.2f -> %.3f, %.3f; open signs %d; adjacent %s; change %.3f'%(
            1000*pole(rec).real,1000*y.real,-2000*y.imag,k,adj,1000*abs(x-y)))

print('Squared overlaps of the ground states, identity transport, 17a to 21a')
for row,t0 in zip(('D200','N200','N203'),(5.1802,5.1590,5.1433)):
    v,d1,d2,slope,gamma,g1,g2=ROWS[row]
    def ground(n,sign):
        r=n/np.sqrt(t0)
        x=.1443*r
        H=np.array([[v+slope*r+gamma/r,np.sqrt(2)*g1,g2],[np.sqrt(2)*g1,d1,0],[g2,0,d2]])
        a=sign*np.pi/4*np.sin(np.pi*np.clip((x-.95)/.55,0,1))**2
        O=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
        return O@np.linalg.eigh(H)[1][:,0]
    print(row,'base, +, -',*(f'{(ground(17,j)@ground(21,j))**2:.8f}' for j in (0,1,-1)))

# k=0 is regular in the chosen exterior normalization. The P-wave tail is 1/r.
from scipy.optimize import brentq
print('Extrapolated row, varying the positive rotation. n, threshold scale, peak rad')
for n in [1200,2400,4800]:
    def threshold(scale):
        g=Grid('physical',n,'turn',rotation_scale=scale)
        return g.det([T],0)[0].real
    scales=np.linspace(0,1,65)
    det=np.array([threshold(u) for u in scales])
    for i in np.flatnonzero(det[:-1]*det[1:]<0):
        s=brentq(threshold,scales[i],scales[i+1],xtol=1.e-9)
        print(n,round(s,8),round(s*np.pi/4,8))
        if n==4800:
            for a in [s-.01,s+.01]:
                g=Grid('physical',n,'turn',rotation_scale=a)
                op=int(a>s)
                z=g.polish(T+(1 if op else -1)*.0001-.000001j,op)
                print('scale, opening sign, E minus T (MeV), width (MeV)',
                      a,op,1000*(z.real-T),-2000*z.imag)
