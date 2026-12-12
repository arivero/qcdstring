"""Finite matrices in the grade-one angular current comparison, Section 8."""
import numpy as np


def generators(j):
    m=np.arange(-j,j+1)
    up=np.diag(np.sqrt((j-m[:-1])*(j+m[:-1]+1)),k=-1)
    return [(up+up.T)/2,(up-up.T)/(2j),np.diag(m)]


def projector(C,j):
    q=np.eye(9,dtype=complex)
    for k in range(3):
        if k!=j:
            q=q@(C-k*(k+1)*np.eye(9))/(j*(j+1)-k*(k+1))
    return q


if __name__=='__main__':
    a=[np.kron(x,np.eye(3)) for x in generators(1)]
    b=[np.kron(np.eye(3),x) for x in generators(1)]
    C=sum((x+y)@(x+y) for x,y in zip(a,b))
    p=[projector(C,j) for j in range(3)]
    weights=np.array([[sum(np.linalg.norm(t@(x-y)@s)**2 for x,y in zip(a,b))/(2*J+1)
                       for t in p] for J,s in enumerate(p)])
    np.testing.assert_allclose(weights,[[0,8,0],[8/3,0,10/3],[0,2,0]],atol=1.e-12)
    print("Ward strengths from open J (rows) to total j (columns)")
    print(weights.round(10))
    for J in [1,2]:
        A=sum(np.kron(x,y) for x,y in zip(generators(1),generators(J)))
        d=3*(2*J+1)
        for N in [12,24,48,96]:
            G=(N-2)/2*np.eye(d)-A
            observed=np.linalg.eigvalsh(G)
            expected=np.repeat([(N-2)/2-J,N/2,N/2+J],[2*J+3,2*J+1,2*J-1])
            np.testing.assert_allclose(observed,expected,atol=1.e-12,rtol=0.)
            print('J, N, Gram eigenvalues',J,N,np.unique(np.round(observed,10)))

    # Keep disk quantum dimensions, unit boundary two-point conversion,
    # insertion positions and inverse Gram factors until the final quotient.
    from disk import amplitude
    for N in [12,24,48,96]:
        ratios=[]
        x=np.pi/N
        d=lambda spin: np.sin((2*spin+1)*x)/np.sin(x)
        S00=np.sqrt(2/N)*np.sin(x)
        S10=S00*d(1)
        for k in [N//3,N//4]:
            a=(k-1)/2.
            group=[]
            U2=amplitude(N,k)
            for J in [1,2]:
                raw2=d(1)*d(a)/d(J)*float(U2[J])
                two=1/d(J)
                # Raw bulk two-point coefficient 1/S10, boundary vacuum d(a).
                normalized2=raw2*S10/two/d(a)
                position2=2**(2*(J*(J+1)-4)/N)
                ward=sum(weights[J,j]/((N-2)/2+(2+J*(J+1)-j*(j+1))/2)
                         for j in [J-1,J+1] if j<=2)
                group.append(normalized2*position2*ward*(2*J+1)/9)
            print('N,k, two group factors (unit intertwiner)',N,k,*np.round(group,11))
            ratios.append(group[0]/group[1])
        u=np.sin(2*x)**2
        assert abs(ratios[0]/ratios[1]-(1-2*u)/(3-4*u))<1.e-12
        print("normalized double ratio",ratios[0]/ratios[1])
