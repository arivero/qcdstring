"""Finite-volume fractional transport. Arithmetic checks only, no Monte Carlo.

From the repository root run python3 numerics/twisted_flux_response.py.
Pass --input file.json for central values, e.g.
{"D":[0,1,1.5,1],"V":[0,0.75,0,-0.75],"C":[0,1.75,1.5,1.75]}
V and C include the N and -N^2 factors in the note. Omit V or C for bounds
alone. The tolerance only handles arithmetic, never statistical errors.
"""
import argparse
import json
from pathlib import Path
from mpmath import mp

mp.dps = 60
tol = mp.mpf("1e-36")


def exact(x, y):
    if abs(x-y) > tol*max(1, abs(x), abs(y)):
        raise ArithmeticError((x, y))


def transform(x, s):
    n = len(x)
    return sum(a*mp.expjpi(-2*s*k/mp.mpf(n)) for k, a in enumerate(x))/n


def moments(d, v=None, c=None):
    """Return residue => (mass, 1st, 2nd raw moment) of signed jump rates."""
    n = len(d)
    if n < 2:
        raise ValueError("at least two sectors required")
    for a,sign in ((d,1),(v,-1),(c,1)):
        if a is None:
            continue
        if len(a)!=n or any(not mp.isfinite(x) for x in a):
            raise ValueError("expected finite values in every oriented sector")
        exact(a[0],0)
        for k in range(1,n):
            exact(a[k],sign*a[-k])
    if d[1]<=0:
        raise ValueError("positive D1 required")
    return {s:(-mp.re(transform(d,s)),
               -mp.im(transform(v,s)) if v is not None else None,
               -mp.re(transform(c,s)) if c is not None else None)
            for s in range(1,n)}


def reconstruct(d, v=None, c=None):
    """Produce a finite positive measure or reject inconsistent central values."""
    n = len(d)
    rates = {}

    def add(r,w):
        rates[r] = rates.get(r,0)+w

    for s,(p,l,q) in moments(d,v,c).items():
        if p < -tol:
            raise ValueError(f"negative rate in residue {s}")
        if abs(p)<=tol:
            if abs(l or 0)>tol or abs(q or 0)>tol:
                raise ValueError(f"massless residue {s} has nonzero moment")
            continue
        if l is None:
            # Mix adjacent absolute radii to realize the specified second moment.
            low = min([s,s-n], key=abs)
            if q is not None:
                if q/p < low**2-tol:
                    raise ValueError(f"curvature below floor in residue {s}")
                high = s+n*(1+int(mp.sqrt(max(0,q/p))/n))
                frac = max(0,(q/p-low**2)/(high**2-low**2))
                add(low,p*(1-frac))
                add(high,p*frac)
            else:
                add(low, p)
            continue
        mean=l/p
        a=s+n*int(mp.floor((mean-s)/n))
        b=a+n
        # The lower second moment is the chord of r^2 at the adjacent lifts.
        floor=(a+b)*mean-a*b
        if q is not None and q < p*floor-tol:
            raise ValueError(f"curvature below chord in residue {s}")
        extra=max(0,q/p-floor) if q is not None else 0
        j=1+int(mp.sqrt(extra)/n)
        frac=extra/(n*n*j*(j+1))
        for shift,weight in [(0,1-frac),(n*j,frac)]:
            lo,hi=a-shift,b+shift
            add(lo,p*weight*(hi-mean)/(hi-lo))
            add(hi,p*weight*(mean-lo)/(hi-lo))
    # Symmetrizing the recovered atoms enforces CP, including the N/2 class.
    out={r:(rates.get(r,0)+rates.get(-r,0))/2 for r in set(rates)|{-r for r in rates}}
    assert all(w>=-tol for w in out.values())
    for listed,found in zip((d,v,c),signals(n,out)):
        if listed is not None:
            for a,b in zip(listed,found):
                exact(a,b)
    return out


def signals(n, rates):
    def one(k,order):
        angle=2*mp.pi*k/n
        return sum(w*r**order*(mp.sin(angle*r) if order==1 else 1-mp.cos(angle*r))
                   for r,w in rates.items())
    return [[one(k,j) for k in range(n)] for j in range(3)]


def floor_all(d):
    n=len(d)
    return sum(p*min(s,n-s)**2*(1-mp.cospi(mp.mpf(2*s)/n))
               for s,(p,_,_) in moments(d).items())/d[1]


def floor_two(n, ratio):
    """Exact floor from D1 and D2 on the finite residue grid."""
    coords=[(2+2*mp.cospi(mp.mpf(2*s)/n),s*s) for s in range(1,n//2+1)]
    for x,y in coords:
        if abs(x-ratio)<=tol:
            return mp.mpf(y)
    for (x,y),(xx,yy) in zip(coords,coords[1:]):
        if xx < ratio < x:
            return y+(yy-y)*(x-ratio)/(x-xx)
    raise ValueError("D2/D1 outside the support of the center characters")


def branch_gap(n,d,f,k,theta):
    # Minimal lift in each residue, fraction f/r^2 from independent jumps.
    return sum(p*(1-mp.cospi(mp.mpf(2*s*k)/n))*
               (1+f*(mp.cos(min(s,n-s)*theta/n)-1)/min(s,n-s)**2)
               for s,(p,_,_) in moments(d).items())


def check():
    for n in (2,3,4,5,6,9,12):
        rates={j:mp.mpf(1)/(j*j+1) for j in range(-2*n-1,2*n+2) if j%n}
        d,v,c=signals(n,rates)
        reconstruct(d,v,c)
        reconstruct(d,None,c)
        reconstruct(d,v,None)
        for pattern in ("Casimir","sine"):
            if pattern=="Casimir":
                d=[mp.mpf(k*(n-k))/(n-1) for k in range(n)]
            else:
                d=[mp.sinpi(mp.mpf(k)/n)/mp.sinpi(mp.mpf(1)/n) for k in range(n)]
            recovered=reconstruct(d)
            _,_,curv=signals(n,recovered)
            floor=floor_all(d)
            exact(curv[1],floor)
            for s,(p,_,_) in moments(d).items():
                if pattern=="Casimir":
                    exact(p,1/(2*(n-1)*mp.sinpi(mp.mpf(s)/n)**2))
                else:
                    exact(p,1/(2*n*mp.sinpi((s+mp.mpf('.5'))/n)*mp.sinpi((s-mp.mpf('.5'))/n)))
            if pattern=="Casimir":
                exact(floor,mp.mpf(n*(n+1))/12 if n%2 else mp.mpf(n*(n*n+2))/(12*(n-1)))
            ratio=d[2%n]
            discrete=floor_two(n,ratio)
            smooth=(n*mp.acos(ratio/2-1)/(2*mp.pi))**2
            assert floor+tol>=discrete and discrete+tol>=smooth
            if n==4:
                exact(floor,4-3*ratio/2)
            if n in (3,4,6,12):
                print(pattern,n,"D2/D1, two-gap floor, full floor",
                      *(mp.nstr(x,10) for x in (ratio,discrete,floor)))
            f=mp.mpf(".4644")
            for k in range(1,n//2+1):
                g=lambda theta: branch_gap(n,d,f,k,theta)/d[k]
                exact(-n*n*mp.diff(g,0,2),f)
                exact(n**4*mp.diff(g,0,4),f*curv[k]/d[k])
    # SU(3) with zero odd slope needs R>=2. SU(4) with equal positive
    # gaps and R=1 in both channels passes the one-sector test only.
    for d,v,c in [([0,1,1],[0,0,0],[0,1,1]),
                  ([0,1,1,1],None,[0,1,1,1])]:
        try:
            reconstruct(d,v,c)
        except ValueError as err:
            assert "curvature below" in str(err)
        else:
            raise AssertionError("inconsistent spectra admitted")
    assert reconstruct([0,1,1],[0,0,0],[0,2,2])
    s2=mp.mpf("-0.0258")
    print("Ordinary SU(3) bulk curvature proxy:",-18*s2,"+/-",18*mp.mpf(".0014"))
    print("All algebraic checks passed. No twisted ensemble was tested.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path)
    args=parser.parse_args()
    if args.input:
        data=json.loads(args.input.read_text(),parse_float=mp.mpf,parse_int=mp.mpf)
        d=data["D"]
        rates=reconstruct(d,data.get("V"),data.get("C"))
        print("R1 minimum from all zero-angle gaps",mp.nstr(floor_all(d),14))
        print("One set of signed jump rates",
              {r:mp.nstr(w,14) for r,w in sorted(rates.items()) if w>tol})
    else:
        check()
