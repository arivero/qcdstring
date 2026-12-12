"""Continuum cross-check for the base potential of P42.

Run with OPENBLAS_NUM_THREADS=1 python3 code/bo_check.py >results/bo-ode.txt
from the article folder. Only the starting guesses, constants and static
input table are shared with the finite-difference calculation.
"""
import numpy as np
from scipy.integrate import solve_ivp, solve_bvp, simpson
from scipy.optimize import root
from bo_poles import FM, S, T, MASSES, ROWS, Grid


def frame(Y):
    """Orthonormalize without changing the phase of a matching determinant."""
    Q, R = np.linalg.qr(Y)
    d = R.diagonal()
    if min(abs(d)) < 1.e-14:
        raise ArithmeticError("lost rank during propagation")
    return Q*(d/abs(d))


class Radial:
    def __init__(self,row):
        v,e1,e2,sig,gam,g1,g2 = ROWS[row]
        self.thresholds = np.array([T+(v-e1)/S,T,T+(e2-e1)/S])
        self.C = MASSES[0]*gam
        self.D = MASSES[0]*sig/S**2
        # The unknowns are the original three reduced waves, without rescaling.
        g = np.array([np.sqrt(2.)*g1,g2])/S
        V = np.array([[0.,g[0],g[1]],[g[0],0.,0.],[g[1],0.,0.]])
        self.A = MASSES[:,None]*V

    def regular(self,r):
        # Taylor expansion of three regular columns. The Laurent coefficients
        # in u'' are L/r^2, diag(C,0,0)/r, diag(b), and H*r.
        L = np.array([0.,2.,2.])
        H = self.A*(FM/.95)
        H[0,0] = self.D
        c = np.zeros((19,3,3),complex)
        c[1,0,0] = 1.
        c[2] = np.diag([self.C/2,1.,1.])
        for j in range(3,len(c)):
            d = self.b[:,None]*c[j-2]+H@c[j-3]
            d[0] += self.C*c[j-1,0]
            c[j] = d/(j*(j-1)-L[:,None])
        j = np.arange(len(c))
        return frame(np.vstack((np.einsum('n,nij->ij',r**j,c),
                                np.einsum('n,nij->ij',j*r**(j-1),c))))

    def outgoing(self,r,op):
        # At radius r the slope of the decaying string is set by the
        # first two terms of the forbidden-region WKB log derivative.
        z = self.b[0]+self.C/r+self.D*r
        slope = -np.sqrt(z)-(self.D-self.C/r**2)/(4*z)
        k = np.array([np.sqrt(-self.b[i]) if i<=op else
                      1j*np.sqrt(self.b[i]) for i in [1,2]])
        f = k+1j/r
        df = 1j*k*f-1j/r**2
        return frame(np.vstack((np.diag([1,*f]),np.diag([slope,*df]))))

    def rhs(self,r,y):
        fm = FM*r
        if fm<.95:
            w = fm/.95
        elif fm<=1.72:
            w = 1.
        elif fm<2.22:
            w = .5*(1+np.cos(np.pi*(fm-1.72)/.5))
        else:
            w = 0.
        B = np.asarray(self.A*w,dtype=complex)
        B[0,0] = self.b[0]+self.C/r+self.D*r
        B[1,1] = self.b[1]+2/r**2
        B[2,2] = self.b[2]+2/r**2
        dy = np.empty_like(y)
        dy[:9] = y[9:]
        dy[9:] = (B@y[:9].reshape((3,3))).ravel()
        return dy

    def advance(self,Y,knots,tol):
        for a,b in zip(knots,knots[1:]):
            sol = solve_ivp(self.rhs,(a/FM,b/FM),Y.ravel(),method='DOP853',
                            rtol=tol,atol=tol*.01)
            if not sol.success:
                raise ArithmeticError(sol.message)
            Y = frame(sol.y[:,-1].reshape((6,3)))
        return Y

    def match(self,energy,op,box,mid,tol,r0):
        self.b = MASSES*(self.thresholds-energy)
        knots = [.25,.5,.75,.95,1.15,1.45,1.72,1.97,2.22,2.6,3.]
        inner = [r0*FM]+[r for r in knots if r<mid]+[mid]
        left = self.advance(self.regular(r0),inner,tol)
        outer = [box]+[r for r in reversed(knots) if mid<r<box]+[mid]
        right = self.advance(self.outgoing(box/FM,op),outer,tol)
        return np.column_stack((left,right))

    def refine(self,op,seed,box,mid,tol,r0):
        def match(e):
            return self.match(e,op,box,mid,tol,r0)
        def fun(x):
            z = np.linalg.det(match(complex(*x)))
            return np.array([z.real,z.imag])
        out = root(fun,[seed.real,seed.imag],tol=1.e-12)
        val = complex(*out.x)
        sigma = np.linalg.svd(match(val),compute_uv=False)[-1]
        if (not np.isfinite(val) or sigma>5.e-9 or abs(val-seed)>.0005
                or np.count_nonzero(self.thresholds[1:]<val.real)!=op):
            raise ArithmeticError((op,seed,val,sigma,out.message))
        return val,sigma


    def weights(self,energy,op):
        # Real-energy driven problem. At the outer endpoint subtract the
        # exact light incident wave before imposing outgoing conditions.
        r0,box = .001,3.5/FM
        self.b = MASSES*(self.thresholds-complex(energy))
        inner = self.regular(r0)
        outer = self.outgoing(box,op)
        k = np.sqrt(-self.b[1].real)

        def rhs(r,y):
            w = np.minimum(FM*r/.95,1.)*.5*(1+np.cos(
                np.pi*np.clip((FM*r-1.72)/.5,0.,1.)))
            b = self.b.real[:,None]+np.zeros((3,len(r)))
            b[0] += self.C/r+self.D*r
            b[1:] += 2/r**2
            def ode(x):
                return np.vstack((x[3:],b*x[:3]+w*(self.A@x[:3])))
            return np.vstack((ode(y[:6]),ode(y[6:])))

        def free(r):
            u = k*r
            return np.sin(u)/u-np.cos(u)

        inc = np.zeros(6)
        inc[1] = free(box)
        inc[4] = k*np.sin(k*box)-inc[1]/box

        def endpoints(v1,v2):
            first = v1[:6]+1j*v1[6:]
            last = v2[:6]+1j*v2[6:]-inc
            left = first[3:]-inner[3:]@np.linalg.solve(inner[:3],first[:3])
            # The outgoing frame is diagonal. Use the bilinear Wronskian,
            # without conjugation, also for the closed strange channel.
            right = outer[:3].T@last[3:]-outer[3:].T@last[:3]
            d = np.r_[left,right]
            return np.r_[d.real,d.imag]

        grid = np.unique(np.r_[np.linspace(r0,box,400),np.array([.95,1.72,2.22])/FM])
        sol = solve_bvp(rhs,endpoints,grid,np.zeros((12,len(grid))),tol=1.e-8,max_nodes=50000)
        if not sol.success:
            raise ArithmeticError(sol.message)
        result = []
        for R in [1.8,2.4,3.]:
            r = np.linspace(r0,R/FM,5001)
            y = sol.sol(r)
            u = y[:3]+1j*y[6:9]
            u[1] -= free(r)
            weights = simpson(abs(u)**2,x=r)
            result.append(1-weights[0]/weights.sum())
        return np.array(result)


def run():
    errors = []
    print("P42 independent ODE. All masses and widths in MeV.")
    print("FD=4800 intervals on [0,3 fm]. ODE columns M, Gamma=-2Im(E) at 3.5 fm.")
    print("row sheet M_FD Gamma_FD M_ODE Gamma_ODE |E_ODE-E_FD| "
          "|E_3.5-E_3| sigma_min")
    for row in ROWS:
        solver = Radial(row)
        fine = Grid(row,n=4800)
        details = []
        for op,seed in Grid(row,n=2400).scan():
            mid = .45 if seed.real<10.55 else 1.15
            v,s1 = solver.refine(op,seed,3.,mid,2.e-10,.02)
            u,s2 = solver.refine(op,seed,3.5,mid+.1,2.e-12,.01)
            fd = fine.polish(seed,op)
            details.append((u,op,fd))
            errs = (1000*abs(u-fd),1000*abs(u-v),max(s1,s2))
            errors.append(errs)
            print(row,op,*(f'{1000*x:.8f}' for x in
                  (fd.real,-2*fd.imag,u.real,-2*u.imag)),
                  *(f'{x:.4e}' for x in errs),flush=True)
        u,op,fd = min(details,key=lambda a:abs(a[0].real-10.75))
        bvp = solver.weights(u.real,op)
        f = 1-fine.fraction(fd,op)[:,0]
        print("nearest",row,"M_ODE",f'{1000*u.real:.8f}',"ODE MM(1.8,2.4,3 fm)",
              *(f'{z:.8f}' for z in bvp),"max |ODE-FD|",f'{max(abs(bvp-f)):.5e}',flush=True)
    print("count",len(errors),"maxima",*(f'{x:.6e}' for x in np.max(errors,axis=0)))


if __name__ == '__main__':
    run()
