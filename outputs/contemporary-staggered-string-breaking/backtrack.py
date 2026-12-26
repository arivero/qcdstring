"""One repeated bond on an odd open SU(3) chain, K=1. Exact arithmetic."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

d = F(4,3)


def move(bits, i, j):
    if not bits>>j & 1 or bits>>i & 1:
        return None
    mask = (1<<max(i,j))-(2<<min(i,j))
    return bits^(1<<i)^(1<<j), (-1)**(bits & mask).bit_count()


def hop(state, bond, sign=1):
    out = defaultdict(int)
    for (bits, a, b), c in state.items():
        for i in range(3):
            dst = 3*bond+i if sign>0 else 3*(bond-1)+i
            z = move(bits,dst,dst-3*sign)
            if z:
                out[z[0],a,b] += c*z[1]
    return out


def unit(state, cut, i, j):
    out = defaultdict(int)
    for (bits, a, b), c in state.items():
        if j==a:
            out[bits,i,b] += c
        for x in range(cut):
            z = move(bits,3*x+i,3*x+j)
            if z:
                out[z[0],a,b] += c*z[1]
    return out


def project(state, cut, value, other):
    """Spectral projector (Casimir - other)/(value - other) after event one."""
    out = defaultdict(F)
    for (bits, a, b), c in state.items():
        n = [int(a==i)+sum((bits>>(3*x+i))&1 for x in range(cut)) for i in range(3)]
        diag = (sum(x*x for x in n)-F(sum(n)**2,3))/2
        out[bits,a,b] += (diag-other)*c
    for i,j in permutations(range(3),2):
        for label,c in unit(unit(state,cut,i,j),cut,j,i).items():
            out[label] += F(c,2)
    return {s:c/(value-other) for s,c in out.items() if c}


def raw(r,j,sequence,word,val=None,other=None):
    sea = sum(7<<(3*x) for x in range(0,r+1,2))
    state = {(sea,i,i):1 for i in range(3)}
    for t in range(1,r+1):
        if abs(t-j)>1:
            assert t%2
            state = hop(state,t)
    for event in sequence:
        if event in 'LR':
            state = hop(state,j+(-1 if event=='L' else 1))
        else:
            state = hop(state,j,word[int(event)-1])
            if event=='1' and val is not None:
                state = project(state,j,val,other)
    total = 0
    for a,b in product(range(3),repeat=2):
        bits,s = move(sea,3*r+b,a)
        total += s*state.get((bits,a,b),0)
    return total


@lru_cache(None)
def table(left,right,odd):
    j = (3 if left else 1) if odd else 2
    r = j+(2 if right else 0) if odd else 3
    neighbors = 'L'*left+'R'*right
    base = raw(r,j,'1'+neighbors if odd else neighbors+'1',(1,))
    assert base
    terms = defaultdict(F)
    for perm in permutations('123'+neighbors):
        seq = ''.join(perm)
        if not seq.index('1') < seq.index('2') < seq.index('3'):
            continue
        for word in [(1,1,-1),(1,-1,1),(-1,1,1)]:
            # first hop: 1 + 8, or 3bar + 6
            vals = (F(0),F(3)) if word[0]==1 else (d,F(10,3))
            for val,other in permutations(vals):
                n = raw(r,j,seq,word,val,other)
                terms[seq,word,val] += F(n,base)
        # Subtract an independent s loop before the primary and an h loop after.
        if all((seq.index('3')<seq.index(c))==odd for c in neighbors):
            for val,wt in ([(0,F(1,3)),(3,F(8,3))] if odd else [(d,1),(F(10,3),2)]):
                terms[seq, (1,-1,1) if odd else (-1,1,1),val] -= wt
        if all((seq.index('1')<seq.index(c))==odd for c in neighbors):
            terms[seq, (1,1,-1) if odd else (1,-1,1),0] -= 3-(not left)-(not right)
    return {z:v for z,v in terms.items() if v}


def increments(r,j,word,val):
    z = 1 if j%2 else -1
    a = z*word[0]*r*d+val-d
    b = z*word[1]*r*d+d-val
    c = z*word[2]*r*d-d
    left = (-(j-1) if z==1 else r-j+1)*d
    return dict(zip('123LR',(a,b,c,left,-left-a-b-c)))


# The local identity and the independent total use the same ordering sum.
@lru_cache(maxsize=64)
def connected(r,j):
    total = F()
    for (seq,word,val),wt in table(j>1,j<r,j%2).items():
        e = increments(r,j,word,val)
        weight = wt*prod(abs(e[k]) for k in seq if k in 'LR')
        cost = 0
        for s in seq[:-1]:
            cost += e[s]
            assert cost>0,(r,j,seq,word,val,wt,cost)
            weight /= cost
        total += weight
    return total


def self_energy(r,j,p):
    base = (r-1)*d
    s = (1/(3*base**p)+8/(3*(base+3)**p) if j%2 else
         1/(r*d)**p+2/(base+F(10,3))**p)
    h = (3-(j==1)-(j==r))/((r+1)*d)**p
    return s,h


def correction(r):
    assert r>=3 and r%2==1
    bonds = range(1,r+1)
    diff = [h-s for s,h in (self_energy(r,j,1) for j in bonds)]
    B = sum(diff)
    folded = -sum(sum(self_energy(r,j,2)) for j in bonds)/2
    shift = sum((sum(diff[:i])-B*(i%2))/((r*(i%2)-i)*d) for i in range(1,r))
    local = sum(connected(r,j) for j in bonds)
    return (local,shift,folded,local+shift+folded)


def closed(r):
    """Sum the four local residues and all disconnected pieces for K=1."""
    if r==1:
        return F(79,864)
    assert r>=3 and r%2==1
    k = (r-1)//2
    harmonic = sum(F(1,j) for j in range(1,k+1))
    odd = F(108*r-81,16*(r-1)*(r+1)*(4*r+5))
    even = F(54*r+27,16*r*(r+1)*(2*r+3))
    end = F(9*(4*r-7),8*(r-1)*(r+1)*(4*r+5))
    rational = (-F(21,4*(4*r+5)) + F(3,2*(4*r+5)**2)
                +F(9,4*(2*r+3)) + F(45,16*(2*r+3)**2)
                +F(27,32*(r+1)) + F(45,32*(r+1)**2)
                +F(3,64*(r-1)) - F(3,32*(r-1)**2)
                -F(45,64*r) + F(9,64*r*r))
    for j in range(1,r+1):
        if j in (1,r):
            local = end
        elif j%2:
            local = odd-F(9,16*(r+1))*(F(1,j-1)+F(1,r-j))
        else:
            local = even-F(9*(2*r-3),16*r*(2*r+3))*(F(1,j)+F(1,r+1-j))
        assert connected(r,j)==local
    return rational-F(9*(2*r-3),16*r*(2*r+3))*harmonic


if __name__=='__main__':
    for r in range(3,44,2):
        terms = correction(r)
        assert closed(r) == terms[-1]
        if r in (3, 5, 7, 9, 11, 13, 31):
            print(r, *terms)
    for q in [(True,True,1),(True,True,0),(False,True,1)]:
        print(q, len(table(*q)))
    print('Local identity and harmonic sum agree for all odd lengths 3 to 43.')
