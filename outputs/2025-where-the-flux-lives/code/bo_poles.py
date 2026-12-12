"""Reproduce the registered three-channel pole calculation. See bottomonium.md."""
from pathlib import Path
import tempfile
import subprocess
import ctypes
import csv
import numpy as np
from scipy.optimize import root
from scipy.special import spherical_jn
from scipy.integrate import trapezoid
from scipy.linalg import solve_banded

ROOT=Path(__file__).resolve().parents[1]
FM=.1973269804
S=.1443/FM
T=10.627
MASSES=np.array([4.977,5.313,5.403])
ROWS={row[0]:np.array(row[1:],float) for row in
      list(csv.reader((ROOT/'data/bo-static.csv').open()))[1:]}
BUILD=tempfile.TemporaryDirectory()
so=Path(BUILD.name)/'bo_det.so'
subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared',
                str(ROOT/'code/bo_det.cpp'),'-o',str(so)],check=True)
lib=ctypes.CDLL(str(so))
C,D=ctypes.c_int,ctypes.c_double
A=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib.compute.argtypes=[C,D,A,A,D,D,C,C,C,A,A]
lib.compute.restype=None


class Grid:
    def __init__(self,row,n=600,model='base',box=3.0,rotation_scale=1.):
        self.row,self.n,self.model=row,n,model
        v0,d1,d2,slope,gamma,g1,g2=ROWS[row]
        ts=T+(d2-d1)/S if model!='shift' else 10.807
        self.ts=ts
        self.m=MASSES.copy()
        self.box=box
        h=self.h=box/(n*FM)
        r=self.r=h*np.arange(1,n)
        fm=r*FM
        lo=.50 if model=='rise' else .95
        hi=1.40 if model=='tail' else 1.72
        w=np.minimum(1,fm/lo)*(.5+.5*np.cos(np.pi*np.clip((fm-hi)/.50,0,1)))
        v=np.zeros((n-1,3,3))
        v[:,0,0]=T+(v0-d1)/S+slope*r/S**2+gamma/r
        v[:,1,1]=T
        v[:,2,2]=ts
        v[:,1,0]=v[:,0,1]=np.sqrt(2)*g1*w/S
        v[:,2,0]=v[:,0,2]=g2*w/S
        if model in ('turn','reverse'):
            # Preserve every eigenvalue and both asymptotic channel bases.
            angle=rotation_scale*(1 if model=='turn' else -1)*np.pi/4*np.sin(np.pi*np.clip((fm-.95)/.55,0,1))**2
            o=np.zeros_like(v)
            o[:,0,0]=o[:,1,1]=np.cos(angle)
            o[:,1,0]=np.sin(angle)
            o[:,0,1]=-np.sin(angle)
            o[:,2,2]=1.
            b=o@v@o.transpose(0,2,1)
            assert abs(np.linalg.eigvalsh(v)-np.linalg.eigvalsh(b)).max()<1.e-12
            v=b
        self.V=v
        diag=np.arange(3)
        B=v*h*h*np.sqrt(self.m[:,None]*self.m[None,:])
        B[:,diag,diag]+=2+np.array([0,2,2])*(h/r[:,None])**2
        self.B=B
        self.data=np.ascontiguousarray(B[:,[0,1,2,0,0,1],[0,1,2,1,2,2]])

    def det(self,E,opens):
        arg=np.ascontiguousarray(E,dtype=np.complex128).ravel()
        z=np.empty_like(arg)
        lib.compute(self.n,self.h,self.data,self.m,T,self.ts,opens,int(self.model=='wrong'),len(arg),
                    arg.view(float),z.view(float))
        return z

    def wind(self,box,opens,step=.002,info=False):
        a,b,c,d=box
        corners=[a+1j*c,b+1j*c,b+1j*d,a+1j*d,a+1j*c]
        grid=np.concatenate([np.linspace(u,v,max(6,int(np.ceil(abs(v-u)/step))),endpoint=False)
                             for u,v in zip(corners,corners[1:])])
        f=self.det(grid,opens)
        for rep in range(16):
            delta=np.angle(np.roll(f,-1)/f)
            refine=np.flatnonzero(abs(delta)>.75)
            if not len(refine):
                break
            mid=(grid[refine]+grid[(refine+1)%len(grid)])/2
            grid=np.insert(grid,refine+1,mid)
            f=np.insert(f,refine+1,self.det(mid,opens))
        else:
            raise RuntimeError('unresolved contour')
        turns=delta.sum()/(2*np.pi)
        assert abs(turns-round(turns))<1.e-6
        if info:
            print('contour',self.row,self.model,opens,box,len(grid),round(turns),max(abs(delta)))
        return int(round(turns))

    def locate(self,box,opens,number,depth=0):
        if not number:
            return []
        a,b,c,d=box
        if number==1 and (b-a)<.026 and (d-c)<.026:
            try:
                pole=self.polish(complex((a+b)/2,(c+d)/2),opens)
                if a<pole.real<b and c<pole.imag<d:
                    return [pole]
            except ArithmeticError:
                pass
        assert depth<32 and number>0,(box,number)
        if b-a>d-c:
            mid=a+.487*(b-a)
            left,right=(a,mid,c,d),(mid,b,c,d)
        else:
            mid=c+.487*(d-c)
            left,right=(a,b,c,mid),(a,b,mid,d)
        count=self.wind(left,opens)
        assert 0<=count<=number,(count,number)
        return self.locate(left,opens,count,depth+1)+self.locate(right,opens,number-count,depth+1)

    def polish(self,guess,opens):
        norm=max(abs(self.det([guess+.001,guess-.001],opens)))
        def fun(x):
            z=self.det([complex(*x)],opens)[0]/norm
            return [z.real,z.imag]
        res=root(fun,[guess.real,guess.imag],tol=1.e-11)
        val=complex(*res.x)
        if not np.isfinite(val) or np.linalg.norm(fun(res.x))>3e-6:
            # For wide poles use a central complex derivative. A tiny real
            # difference can be dominated by the cancellation of growing waves.
            val=complex(guess)
            for _ in range(12):
                f,u,v=self.det([val,val+1.e-5,val-1.e-5],opens)
                dz=2.e-5*f/(u-v)
                if abs(dz)<1.e-7:
                    return val
                if not np.isfinite(dz) or abs(dz)>.01:
                    break
                val-=dz
            raise ArithmeticError(res.message)
        return val

    def scan(self,fine=False,report=False):
        gaps=1.e-6 if not fine else 1.e-7
        bounds=[(8.7,T-gaps,-.004,.004),(T+gaps,self.ts-gaps,-.1,.002),
                (self.ts+gaps,11.1,-.1,.002)]
        roots=[]
        for op,box in enumerate(bounds):
            count=self.wind(box,op,.00065 if fine else .002,report)
            rr=sorted(self.locate(box,op,count),key=lambda z:z.real)
            roots+=[(op,z) for z in rr]
        return roots

    def fraction(self,z,op,pole=False,incident=1):
        """For scattering use the real energy and remove the free incident wave.
        For a homogeneous outgoing solution excite a boundary row near its pole.
        """
        E=z+1.e-10j if pole else z.real
        n=self.n
        h=self.h
        r=h*np.arange(1,n+1)
        m=self.m
        t=np.array([T,self.ts])
        k=np.array([np.sqrt(m[j+1]*(E-th)) if j<op
                    else 1j*np.sqrt(m[j+1]*(th-E)) for j,th in enumerate(t)])
        # Restore original channels; solve with left Dirichlet and last
        # two equations imposing the exterior derivative on the reduced wave.
        mat=np.zeros((7,3*n),complex)
        rhs=np.zeros(3*n,complex)
        for i in range(3):
            for j in range(3):
                mat[3+i-j,j:3*(n-1):3]=self.B[:,i,j]-(m[i]*h*h*E if i==j else 0)
        mat[0,3:]=-1
        mat[6,:-3]=-1
        mat[3,-3]=1
        mat[6,-6]=0
        ratio=np.exp(-1j*k*h)*(k+1j/r[-2])/(k+1j/r[-1])
        mat[3,-2:]=ratio
        inc=np.zeros((n,3),complex)
        if pole:
            rhs[-2]=1.
        else:
            assert op>=incident
            kr=k[incident-1].real*r
            inc[:,incident]=kr*spherical_jn(1,kr)
            rhs[-3+incident]=(ratio[incident-1]*inc[-1,incident]-inc[-2,incident])/np.sqrt(m[incident])
        y=solve_banded((3,3),mat,rhs)
        full=y.reshape(n,3)*np.sqrt(m)
        u=full-inc
        if not pole:
            # Discrete current on the final link using the same two independent
            # exterior waves as in the matching conditions.
            arg=k[None,:op]*r[-2:,None]
            f=(1+1j/arg)*np.exp(1j*arg)
            j=(np.conj(f[0])*f[1]).imag/m[1:op+1]
            outgoing=u[-1,1:op+1]/f[1]
            outgoing[incident-1]-=.5
            assert abs(sum(j*abs(outgoing)**2)/(.25*j[incident-1])-1)<1.e-7
        out=[]
        for R in [1.8,2.4,3.0]:
            stop=int(round(R/self.box*n))
            assert abs(stop*h*FM-R)<1.e-10
            p=abs(u[:stop])**2
            weights=h*(p.sum(axis=0)-p[-1]/2)
            out.append(weights/weights.sum())
        return np.asarray(out)


def name(grid):
    return grid.row+'-'+grid.model


def run():
    # Keep every numerical pole, including broad and unmatched ones.
    base=ROOT/'results'
    with (base/'bo-poles.csv').open('w',newline='') as pf,(base/'bo-counts.csv').open('w',newline='') as cf:
        poles=csv.writer(pf,lineterminator='\n')
        counts=csv.writer(cf,lineterminator='\n')
        poles.writerow(['input','model','open','M_MeV','width_MeV','move_MeV',
                        'chosen','MM18','MM24','MM30','light24','strange24','poleMM24','strangeIncidentMM24'])
        counts.writerow(['input','model','nodes','bound','one_open','two_open'])
        for model in ['base','rise','tail','shift','turn','reverse']:
            for row in ROWS:
                # Coarse scan and independent count with smaller threshold exclusions.
                fine=Grid(row,2400,model)
                co=Grid(row,1200,model)
                old=co.scan()
                found=fine.scan()
                def tally(n,rr):
                    return [row,model,n,*(sum(op==k for op,_ in rr) for k in range(3))]
                counts.writerow(tally(1200,old))
                counts.writerow(tally(2400,found))
                if model=='base':
                    check=fine.scan(fine=True)
                    assert len(check)==len(found)
                    for (a,x),(b,y) in zip(check,found):
                        assert a==b and abs(x-y)<1.e-7
                    counts.writerow(tally('2400-finer-contour',check))
                refined=Grid(row,4800,model)
                # Recount each full contour on the output grid, rather than
                # assuming every coarse root persists under refinement.
                final=[]
                for op,(a,b,lo,hi) in enumerate([(8.7,T,-.004,.004),(T,fine.ts,-.1,.002),(fine.ts,11.1,-.1,.002)]):
                    rect=(a+1.e-7,b-1.e-7,lo,hi)
                    final.append(refined.wind(rect,op,step=.0015))
                counts.writerow([row,model,4800,*final])
                if final!=tally(2400,found)[3:]:
                    print("changed count",row,model,final,flush=True)
                    raise ArithmeticError("unresolved grid dependence")
                out=[]
                for op,z in found:
                    try:
                        new=refined.polish(z,op)
                    except ArithmeticError:
                        new=z
                        print('needs refinement',row,model,z,flush=True)
                        raise
                    assert abs(new-z)<.003
                    assert op==sum(new.real>v for v in [T,fine.ts]) and new.imag<1.e-8
                    assert op>0 or abs(new.imag)<1.e-8
                    out.append((op,new,1000*abs(new-z)))
                assert len(set((a,round(x.real,6),round(x.imag,6)) for a,x,_ in out))==len(out)
                near=min(out,key=lambda item:abs(item[1].real-10.75))
                for op,z,move in out:
                    extra=[]
                    chosen=z==near[1]
                    if op:
                        f=refined.fraction(z,op)
                        g=refined.fraction(z,op,pole=True)
                        extra=[*list(1-f[:,0]),*list(f[1,1:]),1-g[1,0]]
                        if op==2:
                            extra.append(1-refined.fraction(z,op,incident=2)[1,0])
                        if chosen:
                            a= fine.fraction(z,op)
                            print(name(fine),'nearest',z,'fraction',1-f[1,0],
                                  'max fraction change',np.max(abs(a-f)),flush=True)
                    poles.writerow([row,model,op,f'{z.real*1000:.7f}',f'{-2000*z.imag:.7f}',f'{move:.7f}',
                                    int(chosen)]+[f'{x:.8f}' for x in extra]+['']*(7-len(extra)))
                pf.flush()
                cf.flush()
    for row in ROWS:
        wrong=Grid(row,600,'wrong').scan()
        print('omitted 1/r',row,'counts',[sum(j==op for j,_ in wrong) for op in range(3)])


if __name__=='__main__':
    run()
