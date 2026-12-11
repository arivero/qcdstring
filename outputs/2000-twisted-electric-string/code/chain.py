"""Two angular sites, exact spatial gradient. Run with OPENBLAS_NUM_THREADS=1."""
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh


class Sector:
    """Product of two Haar-normalized Wigner matrices. Double all spins and charges."""
    def __init__(self, cutoff, M, P):
        self.M, self.P = M, P
        self.cutoff = cutoff
        rows = []
        for j in range(cutoff+1):
            for k in range((j+M) % 2, cutoff+1, 2):
                ms = range(max(-j,M-k), min(j,M+k)+1, 2)
                ps = range(max(-j,P-k), min(j,P+k)+1, 2)
                rows.extend((j,k,m,p) for m in ms for p in ps)
        self.j, self.k, self.m, self.p = np.array(rows,dtype=int).T
        self.keys = self.index(self.j,self.k,self.m,self.p)
        assert np.all(np.diff(self.keys)>0)

    def index(self,j,k,m,p):
        n = self.cutoff
        return (((n+1)*j+k)*(2*n+1)+m+n)*(2*n+1)+p+n


def product(j,m,p,s,t,r):
    """Multiply by g_{st}, output spin (j+r)/2, r=+/-1."""
    if r == 1:
        return np.sqrt((j+2+s*m)*(j+2+t*p)/(4*(j+1)*(j+2)))
    return s*t*np.sqrt((j-s*m)*(j-t*p)/(4*(j+1)*np.maximum(1,j)))


def operator(src,dst,s,t,pair=False):
    """g_{st} on site 1 plus site 2, or g_{st}(1) conjugate(g_{st}(2))."""
    j,k,m,p = src.j,src.k,src.m,src.p
    result = []
    signs = (-1,1)
    terms = ([(a,b) for a in signs for b in signs] if pair
             else [(a,0) for a in signs] + [(0,b) for b in signs])
    for a,b in terms:
        c = product(j,m,p,s,t,a) if a else np.ones(len(j))
        if b:
            u,v = (-s,-t) if pair else (s,t)
            c *= product(k,src.M-m,src.P-p,u,v,b)
            if pair:
                c *= s*t
        keep = np.flatnonzero((c!=0)&(j+a<=src.cutoff)&(k+b<=src.cutoff))
        keys = dst.index(j[keep]+a,k[keep]+b,m[keep]+(s if a else 0),p[keep]+(t if a else 0))
        pos = np.searchsorted(dst.keys,keys)
        assert np.array_equal(dst.keys[pos],keys)
        result.append(np.stack((c[keep],pos,keep)))
    data,rows,cols = np.concatenate(result,axis=1)
    return coo_matrix((data,(rows.astype(int),cols.astype(int))),
                      shape=(len(dst.j),len(src.j))).tocsr()


def solve(space,K,q):
    # Equal angles sqrt(q)/K distributed evenly between the bonds.
    j,k = space.j,space.k
    A = operator(space,space,1,1,True)
    B = operator(space,space,1,-1,True)
    T = A + np.cos(np.sqrt(q)/K)*B
    H = diags(j*(j+2) + k*(k+2) + 4*K*K) - 2*K*K*(T+T.T)
    e,v = eigsh(H,k=1,which="SA",tol=2e-12,v0=np.random.default_rng(128).normal(size=len(j)))
    residual = np.linalg.norm(H@v[:,0]-e[0]*v[:,0])
    assert residual < 1.e-8
    return e[0],v[:,0],residual


def measure(K,cut,q):
    ground = Sector(cut,0,0)
    e,g,r = solve(ground,K,q)
    row = []
    for t in (1,-1):
        vector = Sector(cut,1,t)
        E,v,w = solve(vector,K,q)
        # One real component has half the spectral strength of a complex coordinate.
        x = (operator(ground,vector,1,t)@g)/2
        weight = (x@v)**2/2
        row.extend([E-e,weight,x@x/2-weight])
        r = max(r,w)
    print(f"{K:2} {cut:2} {q:2} {len(g):7} {len(v):7}", *(f"{a:.9f}" for a in row),
          f"{r:.1e}",flush=True)
    return row


if __name__ == "__main__":
    print(" K  N  q   dim00   dim1t  gap+ W+ rest+ gap- W- rest- max_residual")
    runs = {q: [] for q in (0,1,4)}
    for K,cut in [(4,12),(8,16),(16,22),(24,26),(32,30)]:
        for q in (0,1,4):
            runs[q].append(measure(K,cut,q))
        measure(K,cut+4,4)
    # Extrapolate in reciprocal stiffness. All four columns are determined
    # by the spatially resolved chain. No rotor values enter this step.
    for q,rows in runs.items():
        for degree in (1,2,3):
            values = np.polyfit(1/np.array([4.,8.,16.,24.,32.])[-degree-1:],
                                rows[-degree-1:],degree)[-1]
            print(f"q={q} degree={degree} limit",*(f"{a:.9f}" for a in values))
