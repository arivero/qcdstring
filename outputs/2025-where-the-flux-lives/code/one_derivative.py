"""One spatial derivative on a colour singlet. Exact highest weights and CAR tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod

# Twice the spin and isospin weights, and intrinsic parity.
quark = list(product((-1,1), repeat=3))


def count(order):
    weights = Counter()
    for rest in combinations_with_replacement(quark, 3-order):
        for slot in (quark if order else [(0,0,1)]):
            for m in ((-2,0,2) if order else [0]):
                spins, isos, parities = zip(*rest, slot)
                weights[sum(spins)+m,sum(isos),(-1)**order*prod(parities)] += 1
    assert sum(weights.values()) == (120,864)[order]
    return weights


def mult(w, spin, parity):
    return sum(sign*w[spin+i,1+j,parity]
               for i,j,sign in ((0,0,1),(2,0,-1),(0,2,-1),(2,2,1)))


def basis():
    # Independently enumerate coupled pair labels. iso and spin are doubled.
    for parity in (-1,1):
        labels = []
        for a,b in combinations_with_replacement((-1,1),2):
            for s,i in product((0,2),repeat=2):
                if a==b and s!=i:
                    continue
                for j in range(abs(s-1),s+2,2):
                    labels.append((a,b,-parity*a*b,s,i,j))
        w0,w1 = count(0),count(1)
        descendants = mult(w0,1,-parity)+mult(w0,3,-parity)
        assert mult(w0,1,parity)==3
        assert mult(w1,1,parity)==len(labels)==12 and descendants==4
        print('parity',parity, 'labels (p1,p2,p3,2s,2i,2j)', labels)


def apply(state, ops, create):
    sign = 1
    for i in ops:
        if bool(state & (1<<i)) == create:
            return 0,state
        sign *= (-1)**(state & ((1<<i)-1)).bit_count()
        state ^= 1<<i
    return sign,state


def check_orders():
    # Non-diagonal test on seven modes. Products that share one or two modes
    # interfere. The disjoint pair checks cancellation of six-field terms.
    triples = list(combinations(range(7),3))
    def matrix(ops,create):
        import numpy as np
        M = np.zeros((128,128), dtype=np.int64)
        for col in range(128):
            sign,row = apply(col,ops,create)
            M[row,col] = sign
        return M
    coeff = {g:(7*j+2)%13-6 for j,g in enumerate(triples)}
    Q = sum(c*matrix(g,False) for g,c in coeff.items())
    # Determine the normal-ordered expansion on the 0-, 1-, 2-particle
    # subspaces and test it unchanged on every higher occupation number.
    import numpy as np
    gram = Q@Q.T + Q.T@Q
    fit = np.zeros_like(gram)
    for k in range(3):
        slots = list(combinations(range(7),k))
        for g in slots:
            for h in slots:
                i,j = [sum(1<<l for l in a) for a in (g,h)]
                w = gram[i,j]-fit[i,j]
                if w:
                    fit += w*matrix(g[::-1],True)@matrix(h,False)
    assert np.array_equal(fit,gram)
    print('both CAR orders, all 128 occupations and off-diagonal entries: pass')


def test_polarization():
    # Two disjoint packets, with two d legs and one u leg in each monomial.
    # Coefficients include numerical factors from arbitrary lattice stencils.
    # Product sea probabilities, independent of the test packet additions.
    coeff = {(0,1,2):3,(0,1,3):-2,(0,4,2):5,(1,4,2):1,
             (6,7,8):3,(6,7,9):2,(6,10,8):-2,(7,10,8):-4}
    d_pairs = ((0,1),(6,7))
    u_pairs = ((2,3),(8,9))
    for kappa in [F(-1,4),F(0),F(1,4)]:
        sea = [F(1,2)+(-1)**i*kappa for i in range(12)]
        h = F(1,8)
        def orders(n):
            return [sum(c*c*prod(n[i] if occupied else 1-n[i] for i in g)
                        for g,c in coeff.items()) for occupied in (True,False)]
        vac = orders(sea)
        def contrast(a,b):
            out = [0,0]
            for species, sign in ((d_pairs,1),(u_pairs,-1)):
                for swap in (0,1):
                    n = sea.copy()
                    n[species[a][swap]] += h
                    n[species[b][1-swap]] += h
                    for j,v in enumerate(orders(n)):
                        out[j] += sign*(v-vac[j])/2
            return out
        mixed = [sum((-1)**(a+b)*contrast(a,b)[j] for a,b in product((0,1),repeat=2))/h**2
                 for j in (0,1)]
        assert sum(mixed)==3**2+2**2+2**2+3**2
        print('kappa',kappa,'mixed differences in both orders',*mixed,'sum',sum(mixed))
    # Control proving the split test sees a term connecting the two packets.
    coeff[(0,7,2)] = 6
    cross = [sum((-1)**(a+b)*contrast(a,b)[j] for a,b in product((0,1),repeat=2))/h**2
             for j in (0,1)]
    assert sum(cross)==26-36
    print('cross-packet control',sum(cross))


if __name__ == '__main__':
    basis()
    check_orders()
    test_polarization()
