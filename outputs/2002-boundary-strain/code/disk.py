"""SU(2) recoupling in the diagonal Cardy theory. N = bosonic level + 2."""
import mpmath as mp
mp.mp.dps = 60


def amplitude(N, k):
    angle = mp.pi/N
    def q(n):
        return mp.sin(n*angle)/mp.sin(angle)

    def fac(n):
        n = int(n)
        assert 0 <= n < N
        return mp.fprod(q(i) for i in range(1, n+1))

    def triangle(a,b,c):
        assert a+b+c <= N-2
        return mp.sqrt(fac(a+b-c)*fac(b+c-a)*fac(c+a-b)/fac(a+b+c+1))

    def racah(a,b,c,d,e,f):
        D = triangle(a,b,c)*triangle(a,e,f)*triangle(d,b,f)*triangle(d,e,c)
        lower = [a+b+c,a+e+f,d+b+f,d+e+c]
        upper = [a+b+d+e,a+c+d+f,b+c+e+f]
        return D*mp.fsum((-1)**z*fac(z+1)/mp.fprod(
            [fac(z-i) for i in lower]+[fac(i-z) for i in upper])
            for z in range(int(max(lower)),int(min(upper))+1))

    spin = mp.mpf(k-1)/2
    F = mp.matrix(3,3)
    braid = mp.matrix(3,3)
    for col in range(3):
        b = spin+col-1
        braid[col,col] = mp.exp(2j*angle*(b*(b+1)-spin*(spin+1)-2))
        for j in range(3):
            F[j,col] = mp.sqrt(q(2*j+1)*q(2*b+1))*racah(1,1,j,spin,spin,b)
    assert mp.norm(F*F.T-mp.eye(3)) < 1.e-50
    U = F*braid*F.T
    weights = [abs(U[i,0])**2 for i in range(3)]
    y, c, d = [mp.sin(i*angle)**2 for i in (k,1,2)]
    expected = [((3-4*y)/q(3))**2, 8*(1-y)*(y-c)/(q(3)*mp.cos(2*angle)),
                8*(y-c)*(y-d)/(q(3)**2*mp.cos(2*angle))]
    assert max(abs(u-v) for u,v in zip(weights,expected)) < 1.e-48
    return weights


if __name__ == '__main__':
    print("N   k    opening weights j=0, 1, 2")
    for N in [12,24,48,96]:
        ratios = []
        for k in [N//3,N//4,N//2]:
            w = amplitude(N,k)
            print(N,k,*(mp.nstr(x,12) for x in w))
            ratios.append(w[1]/w[2])
            if 3*k == N:
                assert w[0]<1.e-45
        d = mp.sin(2*mp.pi/N)**2
        val = ratios[0]/ratios[1]
        assert abs(val*(3-4*d)/(1-2*d)-1)<1.e-9
        print("double ratio",mp.nstr(val,14),"scaled drift",mp.nstr(N**2*(1/mp.mpf(3)-val),12))
