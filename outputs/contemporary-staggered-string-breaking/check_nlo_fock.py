"""Exact two-sided Fock-space check for issue 17. Python 3, standard library.

Run: python3 check_nlo_fock.py 1 3 5 7 9
A bit block of three colours represents each site. Extra end blocks are a
quark on the left and a hole on the right, with their own fermion signs.
The end blocks do not hop. Shells are simultaneous cut-Casimir eigenvectors.
Only the crossed cut needs spectral projection. The projectors are polynomials
in its actual Fock-space Casimir, retaining all allowed representations.

Conventions: K=1, b=2m, d=4/3, s and h have squared norms 3 and 9 before
normalization. A derivative with respect to z varies E by Az and b by Bz.
All three final terms are divided by the same leading matrix element, or
computed directly from normalized probabilities. No physical input is fitted.
Only the small-chain checks in REGRESSION use the proposed coefficients.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, gcd
import sys

ONE, FUND = (0, 0), (1, 0)

# Published question, columns in the order extra, centre, slope, sum.
REGRESSION = {
    1: (F(1, 3), F(0), F(-209, 864), F(79, 864)),
    3: (F(1047, 1088), F(-709, 1088), F(-415487, 1331712), F(-1775, 1331712)),
    5: (F(7947, 6656), F(-6831, 6656), F(-12214933, 54080000), F(-3147433, 54080000)),
    7: (F(910737, 670208), F(-841917, 670208), F(-626624323, 3509209088),
        F(-266282803, 3509209088)),
}


def move(bits, src, dst):
    """Apply c^dagger_dst c_src, or return None on Pauli blocking."""
    if not bits & (1 << src) or bits & (1 << dst):
        return None
    lo, hi = sorted((src, dst))
    between = (1 << hi) - (2 << lo)
    sign = -1 if (bits & between).bit_count() & 1 else 1
    return bits ^ (1 << src) ^ (1 << dst), sign


def add(y, x, scale=1):
    for bits, amp in x.items():
        value = y.get(bits, 0) + scale * amp
        if value:
            y[bits] = value
        elif bits in y:
            del y[bits]


def hop(x, j, direction):
    """Bond j=0,...,R-1 with light site 0 stored in block 1."""
    src = 3 * (j + 1 + (direction == -1))
    dst = src + 3 * direction
    y = {}
    for bits, amp in x.items():
        for c in range(3):
            edge = move(bits, src+c, dst+c)
            if edge:
                out, sign = edge
                y[out] = y.get(out, 0) + sign*amp
    return {k:v for k,v in y.items() if v}


def start(R):
    sea = sum(7 << (3*(j+1)) for j in range(0, R+1, 2))
    s, h = {}, {}
    for i in range(3):
        for j in range(3):
            # The conjugate basis is c_j |full>, including (-1)^j.
            bits = sea | (1 << i) | ((7 ^ (1 << j)) << (3*(R+2)))
            if i == j:
                s[bits] = (-1)**j
            out, sign = move(bits, 3+i, 3*(R+1)+j)
            h[out] = sign*(-1)**j
    return s, h


def c6(label):
    """Six times the SU(3) quadratic Casimir."""
    p, q = label
    return 2*(p*p+p*q+q*q+3*(p+q))


def children(label, direction):
    """Left prefix gains a 3 on a left hop or a 3bar on a right hop."""
    p, q = label
    offsets = [(1,0), (-1,1), (0,-1)]
    return [(p+i,q+j) for a,b in offsets
            for i,j in [(a,b) if direction < 0 else (b,a)]
            if p+i >= 0 and q+j >= 0]


@lru_cache(maxsize=32768)
def casimir_column(bits, n):
    """6 C2 on n three-colour blocks. Work in a local bit string."""
    sites = range(0, 3*n, 3)
    weights = [sum((bits >> (i+c)) & 1 for i in sites) for c in range(3)]
    y = {bits: 3*sum(w*w for w in weights)-sum(weights)**2}
    for a in range(3):
        for b in range(3):
            if a == b:
                continue
            for i in sites:
                first = move(bits, i+b, i+a)
                if first is None:
                    continue
                temp, sign = first
                for j in sites:
                    second = move(temp, j+a, j+b)
                    if second:
                        out, sgn = second
                        y[out] = y.get(out, 0) + 3*sign*sgn
    return tuple(y.items())


def casimir(x, cut, R):
    # On a global singlet, the complementary Casimir has the same action.
    n = min(cut+2, R+1-cut)
    shift = 0 if n == cut+2 else 3*(R+3-n)
    mask = (1 << (3*n))-1
    y = {}
    for bits, z in x.items():
        base = bits & ~(mask << shift)
        for out, c in casimir_column((bits >> shift) & mask, n):
            idx = base | (out << shift)
            y[idx] = y.get(idx, 0)+c*z
    return {k:v for k,v in y.items() if v}


def project(x, cut, R, target, candidates):
    """Return integer numerator and signed denominator of one projector."""
    y, den = x, 1
    for other in candidates:
        if other == target:
            continue
        z = casimir(y, cut, R)
        add(z, y, -c6(other))
        den *= c6(target)-c6(other)
        y = z
    assert den != 0
    return y, den


def primitive(x):
    """Fix the basis scale for exact merging of different paths."""
    norm = 0
    for z in x.values():
        norm = gcd(norm, z)
    if x[min(x)] < 0:
        norm = -norm
    return {k:v//norm for k,v in x.items()}, norm


def step(shell, R, depth, goal, A=0, B=0):
    """Apply GT, also carrying the derivative for G -> G+zG(BN-A)G."""
    out = {}
    end_current, end_label = goal
    for (current, labels), (vec, value, derivative) in shell.items():
        for j in range(R):
            for direction in (1, -1):
                cur = current[:j] + (current[j]+direction,) + current[j+1:]
                # After the present step at most R+2-depth hops remain.
                # A cut already at target current but wrong irrep needs two.
                need = sum(abs(c-end_current)+2*(c == end_current and label != end_label)
                           for i,(c,label) in enumerate(zip(cur,labels)) if i != j)
                left = R+2-depth-need
                if left < abs(cur[j]-end_current):
                    continue
                moved = hop(vec, j, direction)
                if not moved:
                    continue
                candidates = children(labels[j], direction)
                odd = sum(cur[::2])-sum(cur[1::2])
                for child in candidates:
                    if cur[j] == end_current and child != end_label and left < 2:
                        continue
                    flux = labels[:j]+(child,)+labels[j+1:]
                    denom = 8*R*(1-odd)-sum(map(c6, flux))
                    if denom == 0:  # Remove either member of the degenerate pair.
                        continue
                    y, scale = project(moved, j, R, child, candidates)
                    if not y:
                        continue
                    y, multiple = primitive(y)
                    # Verify the retained colour label against the Fock vector.
                    test = casimir(y, j, R)
                    add(test, y, -c6(child))
                    assert not test
                    g = F(6, denom)
                    factor = g*F(multiple, scale)
                    w = value*factor
                    dw = derivative*factor+w*g*(B*odd-A)
                    key = (cur,flux)
                    if key in out:
                        prev, v, d = out[key]
                        # Every site carries 1, 3 or 3bar, so this coupling
                        # chain has unit multiplicity. Check this explicitly.
                        assert y == prev
                        w += v
                        dw += d
                    out[key] = (y, w, dw)
    return out


def dot(x, y):
    if len(x) > len(y):
        x,y = y,x
    return sum(a*y.get(bits,0) for bits,a in x.items())


def one_hop(shell, seed, R):
    norm = dot(seed,seed)
    shift, slope = F(0), F(0)
    for (current,labels), (x, v, _) in shell.items():
        e0 = F(8*R*(1-sum(current[::2])+sum(current[1::2]))-sum(map(c6, labels)),6)
        square = v*v*dot(x,x)/norm
        shift += e0*square
        slope += square
    return shift, slope


def connect(left, right, R):
    """Contract the two exact shells with one central hop."""
    g, derivative = F(0), F(0)
    for (curr,labels),(x,v,d) in left.items():
        for j in range(R):
            for direction in (1,-1):
                cur = curr[:j]+(curr[j]+direction,)+curr[j+1:]
                moved = None
                for child in children(labels[j],direction):
                    key = cur, labels[:j]+(child,)+labels[j+1:]
                    if key not in right:
                        continue
                    y,w,dw = right[key]
                    if moved is None:
                        moved = hop(x, j, direction)
                    z = dot(moved,y)
                    g += z*v*w
                    derivative += z*(v*dw+d*w)
    return g, derivative


def solve(R):
    if R < 1 or R%2 != 1:
        raise ValueError('positive odd R required')
    k = (R-1)//2
    s,h = start(R)
    assert (dot(s,s), dot(h,h)) == (3,9)
    left = {((0,)*R,(FUND,)*R): (s,F(1),F(0))}
    right = {((1,)*R,(ONE,)*R): (h,F(1),F(0))}
    ls = step(left,R,1,(1,ONE))
    rh = step(right,R,1,(0,FUND))
    A, ns = one_hop(ls,s,R)
    Ah, nh = one_hop(rh,h,R)
    B = A-Ah
    for j in range(1,k+1):
        left = step(left,R,j,(1,ONE),A,B)
        right = step(right,R,j,(0,FUND),A,B)
    g, dg = connect(left,right,R)
    assert abs(g) == 3*F(3,8)**(2*k)/factorial(k)**2
    left = step(left,R,k+1,(1,ONE))
    right = step(right,R,k+1,(0,FUND))
    extra = connect(left,right,R)[0]
    # For R=1 the leading mixing t*g/sqrt(27) is independent of
    # energy and b. At b=d+beta*t^2 the relative t^2 coefficient
    # gains (beta-B)^2/(8*g_phys^2) = 3*(beta-B)^2/8, minimized
    # uniquely at beta=B. The energy slopes still enter at this order.
    # For R>=3 use the exact diagonal crossing through all necessary
    # orders. Its first displacement suffices inside the mixing entry.
    if R == 1:
        assert (A,B,ns,nh) == (F(-8,9), F(-7,18), F(8,27), F(3,16))
        assert g*g == 9 and dg == 0
    terms = (extra/g, dg/g, -(ns+nh)/2)
    if R in REGRESSION:
        assert (*terms, sum(terms)) == REGRESSION[R]
    return terms, sum(terms), A, B


if __name__ == '__main__':
    for R in map(int,sys.argv[1:] or [1,3,5,7,9]):
        terms, c, A, B = solve(R)
        print(f'R={R} extra={terms[0]} centre={terms[1]} slope={terms[2]} c={c} ({float(c):.12g}) A={A} B={B}', flush=True)
