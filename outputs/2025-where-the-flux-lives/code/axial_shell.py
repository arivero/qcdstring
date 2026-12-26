"""Static-line spin tests. Exact finite representations, no gauge ensemble."""
import sympy as s
I = s.I
sigma = [s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
tensor = s.kronecker_product
dag = lambda x: x.conjugate().T


def creators():
    # Order the exterior algebra as empty, up, down, up wedge down.
    result = []
    for i in [0,1]:
        a = s.zeros(4)
        for mask in range(4):
            if (mask>>i)&1:
                continue
            sign = (-1)**sum((mask>>j)&1 for j in range(i))
            a[mask|(1<<i),mask] = sign
        result.append(a)
    for i,a in enumerate(result):
        for j,b in enumerate(result):
            assert a*b+b*a == s.zeros(4)
            assert dag(a)*b+b*dag(a)==int(i==j)*s.eye(4)
    return result


def strength(matrix):
    return s.trace(dag(matrix)*matrix)


def check():
    f = creators()
    q = [tensor(t,s.eye(2)) for t in f]
    J = [tensor(s.eye(4),p) for p in sigma]
    A,U = s.eye(8)[:,0:2],s.eye(8)[:,6:8]
    D = (q[0]*A[:,1]-q[1]*A[:,0])/s.sqrt(2)
    V = s.Matrix.hstack(*(j*D for j in J))
    basis = s.Matrix.hstack(A,D,V,U)
    assert dag(basis)*basis==s.eye(8)
    for j in J:
        assert all(j*t==t*j for t in q)
    assert all(strength(dag(D)*t*A)==s.Rational(1,2) for t in q)
    assert sum(strength(dag(V)*t*A) for t in q)==3
    assert all(strength(t*D)==s.Rational(1,2) for t in q)
    for i,j in enumerate(J):
        assert dag(U)*j*U == dag(A)*j*A == sigma[i]
        assert dag(V)*j*D == s.eye(3)[:,i]
        assert dag(V)*j*V == s.Matrix(3,3,lambda a,b:I*s.LeviCivita(a,i,b))
    # Scalar-top quartet with unit projected axial matrix on A only.
    A0,D0 = s.eye(4)[:,1:3],s.eye(4)[:,3]
    for p in sigma:
        o=A0*p*dag(A0)
        defect=[dag(D0)*(o*t-t*o)*A0 for t in f]
        assert sum(strength(v) for v in defect)==2
    print('Scalar strength 1/2 per spin, triplet sum 3, upper strength 1/2.')
    print('Three axial matrices and scalar-top squared defects 2 checked.')


if __name__ == '__main__':
    check()
