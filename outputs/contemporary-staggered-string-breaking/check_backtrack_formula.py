"""Sum each finite local ordering table as a rational function (SymPy)."""
import sympy as sp
from backtrack import table, d


r, j = sp.symbols("r j", positive=True)
k = (r-1)/2


def connected_sum(left, right, odd):
    total = 0
    for (seq,word,val),coef in table(left,right,odd).items():
        z = 1 if odd else -1
        a = z*word[0]*r*d+val-d
        b = z*word[1]*r*d+d-val
        c = z*word[2]*r*d-d
        ll = (-(j-1) if z==1 else r-j+1)*d if left else sp.Integer(0)
        e = dict(zip('123LR',(a,b,c,ll,-ll-a-b-c)))
        cost = 0
        weight = coef*sp.prod(-z*e[t] for t in seq if t in 'LR')
        for s in seq[:-1]:
            cost += e[s]
            weight /= cost
            # Affine costs on the whole indicated j,R domain.
            if not left:
                assert sp.expand(cost.subs({r:3+2*X})).is_polynomial()
                aff = sp.Poly(cost.subs({r:3+2*X}), X, Y)
            else:
                u = (3 if odd else 2)+2*X
                aff = sp.Poly(cost.subs({r:u+(2 if odd else 1)+2*Y, j:u}), X, Y)
            assert aff.total_degree() <= 1 and aff.TC()>0 and min(aff.coeffs())>=0, aff
        total += weight
    return sp.factor(total)


X,Y = sp.symbols("X Y")
odd = (108*r-81)/(16*(r-1)*(r+1)*(4*r+5))
even = (54*r+27)/(16*r*(r+1)*(2*r+3))
end = 9*(4*r-7)/(8*(r-1)*(r+1)*(4*r+5))
A = 9/(16*(r+1))
B = 9*(2*r-3)/(16*r*(2*r+3))
assert sp.cancel(connected_sum(True,True,True)-odd+A*(1/(j-1)+1/(r-j))) == 0
assert sp.cancel(connected_sum(True,True,False)-even+B*(1/j+1/(r+1-j))) == 0
assert sp.cancel(connected_sum(False,True,True)-end) == 0
h = 1/(d*(r+1))


def su(p):
    return 1/(3*((r-1)*d)**p)+8/(3*((r-1)*d+3)**p), 1/(r*d)**p+2/((r-1)*d+sp.Rational(10,3))**p


fold = -((k+1)*su(2)[0]+k*su(2)[1]+(3*r-2)*h**2)/2
base = (k-1)*odd+k*even+2*end+A/k-k*(6*h-sum(su(1)))/d+fold
print("rational",sp.apart(base,r))
assert sp.limit(base*r**2,r,sp.oo)==sp.Rational(45,32)
assert sp.limit(B*r,r,sp.oo)==sp.Rational(9,16)
print("All local identities, prefix positivity and large-R constants passed.")
