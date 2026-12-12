"""P47, effective spin surfaces. Run with python3 numerics/locked_sheet.py.

The anomaly check expands the signed weights of each 2d fermion. The
zero-mode calculation is on one fibre with constant independent root
coefficients. The obstruction check enumerates integral background data.
"""
import sympy as sp

x1,x2,x3,u,t,y1,y2 = sp.symbols("x1 x2 x3 v t y1 y2")
x = [x1,x2,x3]
l = sum(x)
n = x1*x2+x1*x3+x2*x3
half = sp.Rational(1,2)
X = u**2+n-2*l**2
Y = 7*u**2-10*n+11*l**2-half*(t**2+y1**2+y2**2)


def vortex():
    # Order pairs by slope on the unit fibre; retain all charged fields.
    return [u+l,u-l,0], [2*u,l,-l]


def anomaly(left,right):
    def w(z):
        return z**2/2-t**2/24 if z!=0 else -t**2/24
    return sp.expand(sum(map(w,left))-sum(map(w,right)))


def frame():
    # Weights of the two chiral normal bundles of Spin(4).
    return [(e*y1+f*y2)/2 for e in (-1,1) for f in (-1,1)]


def modes(left,right,copies):
    # Positive degrees contribute H^0(O(q-1)) on a weak fibre.
    deg=lambda weights: [int(sp.sympify(z).coeff(u)) for z in weights]
    nl,nr=deg(left),deg(right)
    assert min(nl+nr)==0
    assert sum(nl)==sum(nr)==2*copies
    assert nl.count(1)==2*copies and nr.count(2)==copies
    return sum(nl),sum(nr),sum(a*a for a in nl)-sum(a*a for a in nr)


def surface(label,left,right,expected,copies):
    a=anomaly(left,right)
    assert sp.expand(a+expected)==0
    print(label, "Weyl dimensions L,R", len(left),len(right))
    print(" I4",a)
    nl,nr,charge=modes(left,right,copies)
    print(" fibre kernels L and conjugate R",nl,nr,"marked charge",charge)
    assert charge==-2*copies
    # In a degree-one monomial basis, multiply by each of two root sections.
    a,b,c,d=sp.symbols('p q r s')
    block=sp.Matrix([[a,b],[c,d]])
    matrix=sp.diag(*([block]*copies))
    assert sp.expand(matrix.det()-(a*d-b*c)**copies)==0
    independent=matrix.subs({a:2,b:-1,c:1,d:3})
    aligned=matrix.subs({a:2,b:4,c:1,d:2})
    assert independent.rank()==nl and aligned.rank()==copies
    print(" independent and collinear ranks",independent.rank(),aligned.rank())
    return charge


def insertion():
    L,R=vortex()
    electric=surface("electric",L+x+[-l,-l,0,l],R+[0]*7,X,1)
    magnetic=surface("magnetic",7*L+[0]*26+frame(),7*R+10*x+[l]*12,Y,7)
    assert sp.expand(anomaly(7*L+[0]*30,7*R+10*x+[l]*12)+Y) == -(y1*y1+y2*y2)/2
    print(" control: replacing normal spinors by singlets leaves -(y1^2+y2^2)/2")
    ne,nm=58,-13
    assert ne*electric+nm*magnetic==66
    print(" marked system, w=0: defect charge",ne*electric+nm*magnetic)
    ne,nm=98,-5
    alpha,te,tm,U,V=sp.symbols('alpha theta_e theta_m u v_m')
    phase=ne*(alpha-te)+nm*(7*alpha-tm)
    assert sp.expand(phase.subs({alpha:U+te,tm:V+7*te}))==63*U+5*V
    print(" neutral system, w=-8: unit roots and oppositely oriented roots",ne,-7*nm)
    print(" phase",phase,"=",63*U+5*V)


def search():
    # Coarse checks of the congruence arguments in the text, not their proof.
    values=[]
    for h in range(-400,401,8):
        for n in range(-800,801):
            q3=3*n-h
            if (q3-1)%3: continue
            w=-h
            X,Y=n-2*h-w,-10*n+11*h-5*w
            pu,pv=3*(n-3*h),X
            assert pu-3*pv==-6*h and (pu-3*pv+48)%144==0
            values.append((h,n,w,q3,X,Y))
    for label,selected in [('literal',lambda r:r[3]==1),
                           ('Y zero',lambda r:r[5]==0),
                           ('X zero',lambda r:r[4]==0)]:
        result=min(filter(selected,values),key=lambda r:abs(r[0]))
        print("neutral",label,"smallest |h| found (h,n,w,3Q,X,Y)",result)


if __name__=="__main__":
    insertion()
    search()
