#!/usr/bin/env python3
"""Finite colour and spin checks for the 16 December endpoint registration."""
from itertools import combinations
import sympy as sp

kron=sp.kronecker_product
S=sp.Rational
generators=[]
for a,b in combinations(range(3),2):
    x,y=sp.zeros(3),sp.zeros(3)
    x[a,b]=x[b,a]=S(1,2)
    y[a,b],y[b,a]=-sp.I/2,sp.I/2
    generators.extend([x,y])
generators.extend([sp.diag(1,-1,0)/2,sp.diag(1,1,-2)/(2*sp.sqrt(3))])
f=sum((x**2 for x in generators),sp.zeros(3))
assert f==S(4,3)*sp.eye(3)


def coefficients(conjugate):
    cas=sp.zeros(9)
    for x in generators:
        a=kron(x,sp.eye(3))+kron(sp.eye(3),-x.conjugate() if conjugate else x)
        cas+=a**2/f[0,0]
    inv=(cas+2*sp.eye(9)).inv()
    diff=inv-sp.eye(9)/4
    # The first order antihermitian generator has a rectangular block
    # from the bare state to the 9 shared-link colour components.
    if conjugate:
        singlet=sp.Matrix([int(a==b) for a in range(3) for b in range(3)])
        p=singlet*singlet.T/3
        dress=p/2+(sp.eye(9)-p)*S(4,17)
    else:
        swap=sp.Matrix(9,9,lambda i,j:int(i==3*(j%3)+j//3))
        p=(sp.eye(9)-swap)/2
        dress=p/3+(sp.eye(9)-p)*S(2,9)
    assert (cas+2*sp.eye(9))*dress==sp.eye(9)
    assert dress-sp.eye(9)/4==diff
    return sp.trace(diff**2)/9,sp.trace(diff)/9


def geometry(R):
    line={frozenset([(i,0,0),(i+1,0,0)]) for i in range(R)}
    squares=set()
    for edge in line:
        a,b=sorted(edge)
        for k in (1,2):
            for d in (-1,1):
                shift=lambda u: tuple(t+d*(j==k) for j,t in enumerate(u))
                c,e=shift(a),shift(b)
                squares.add(frozenset([edge,frozenset([a,c]),frozenset([b,e]),
                                       frozenset([c,e])]))
    for p in squares:
        assert len(p&line)==1
    for p,q in combinations(squares,2):
        assert (p-q)-line
    return len(squares)


def spin():
    # Order B_up,B_down, M_uu,M_ud,M_du,M_dd, L_up,L_down.
    q=[]
    for a in range(2):
        w=sp.zeros(8)
        for s in range(2):
            w[2+2*s+a,s]=1
            w[6+s,2+2*s+1-a]=(-1)**a
        q.append(w)
    for a in range(2):
        for b in range(2):
            assert q[a]*q[b]+q[b]*q[a]==sp.zeros(8)
            assert q[a]*q[b].T+q[b].T*q[a]==int(a==b)*sp.eye(8)
    singlet=(sp.eye(8)[:,3]-sp.eye(8)[:,4])/sp.sqrt(2)
    p=singlet*singlet.T
    v=sp.diag(0,0,1,1,1,1,0,0)-p
    assert (q[0]*p*q[0])[6,1]==-S(1,2)
    assert (q[0]*v*q[0])[6,1]==S(1,2)


if __name__=='__main__':
    spin()
    a,b=coefficients(False),coefficients(True)
    for R in [1,2]:
        loss,shift=[geometry(R)*(x+y) for x,y in zip(a,b)]
        assert loss==R*S(5599,140454) and shift==R*S(44,459)
        print(f'{R} bonds: squared loss {loss}, energy coefficient {-shift}')
    print('Both spin paths, adjoints, and first-order dressing pass')
