"""Reconstruct the least closed lift from abelian periodic link products.

Run from repository root with OPENBLAS_NUM_THREADS=1 python3 numerics/locked_closed.py.
Use ordinary integer-flux line bundles. Chern numbers use integrated principal
plaquette phases, not a reconstruction from the desired total charges.
"""
from itertools import product
import numpy as np

# Basis a,a',a'',b,b',b'' ordered so each spatial-temporal pair is positive.
PLANES = ((1, 2), (2, 3), (3, 1), (0, 3), (0, 1), (0, 2))


def line(shape, charges):
    """Four periodic links, with one seam for each oriented coordinate plane."""
    angles = np.zeros((4, *shape))
    sites = np.ogrid[tuple(slice(n) for n in shape)]
    for (u, v), k in zip(PLANES, charges, strict=True):
        if k:
            angles[v] += k * sites[u] / (shape[u]*shape[v])
            angles[u] -= k * (sites[u] == shape[u]-1) * sites[v] / shape[v]
    return np.exp(2j*np.pi*angles)


def plaquettes(links, u, v):
    return links[u] * np.roll(links[v], -1, u) * np.conj(
        np.roll(links[u], -1, v) * links[v])


def pf(f):
    return int(np.dot(f[:3], f[3:]))


def indices(E, W):
    L = E.sum(axis=0)
    return [[pf(h) for h in hs] for hs in (
        [e+w for e, w in product(E, W)], [w-L for w in W],
        E+L, E-L, [0*L], [-2*L])]


def inspect(N, full_flux, ratio):
    shape = (ratio*N, N, N, N)
    # Stream individual planes of the links. Fields are diagonal in this test.
    volume = np.prod(shape)
    flux = []
    action = np.zeros(3)
    err = 0.
    fields = [line(shape, q) for q in full_flux]
    for u, v in PLANES:
        angles = np.stack([np.angle(plaquettes(A, u, v)) for A in fields])
        assert np.max(abs(angles)) < np.pi/2
        k = angles.mean(axis=(1, 2, 3, 4))*shape[u]*shape[v]/(2*np.pi)
        flux.append(k)
        scales = 2*np.pi*k/(shape[u]*shape[v])
        err = max(err, np.max(abs(angles-scales[:, None, None, None, None])))
        f = angles[:3].mean(axis=0)
        # 1-cos(x) = 2*sin(x/2)^2, with no colour trace factors discarded.
        for j, a in enumerate((angles[:3]-f, angles[3:], f)):
            action[j] += 2*np.sum(np.sin(a/2)**2)/((8 if j==2 else 4)*np.pi**2)
    assert err < 1.e-11
    flux = np.array(flux).T
    assert np.max(abs(flux-np.rint(flux))) < 1.e-10
    flux = np.rint(flux).astype(int)
    assert np.array_equal(flux, full_flux)
    E, W = flux[:3], flux[3:]
    assert np.all(W.sum(axis=0)==0)
    # Reconstruct the determinant lift of a full period from temporal plaquettes.
    for i, spatial in enumerate((3, 1, 2)):
        temporal = sum(np.angle(plaquettes(A, 0, spatial)) for A in fields[:3])
        winding = temporal.mean()*shape[0]*shape[spatial]/(2*np.pi)
        assert abs(np.exp(-2j*np.pi*winding/3)-np.exp(2j*np.pi*(i==0)/3))<1.e-10
    h = 2 * pf(E.sum(axis=0))
    n, w = h//2 - sum(map(pf, E)), -sum(map(pf, W))
    X, Y = n-2*h-w, -10*n+11*h-5*w
    ix = indices(E, W)
    Q, lepton, up, down, nu, electron = map(sum, ix)
    B = Q - up - down
    lep = 3 * (lepton - nu - electron)
    assert (h, n, w, X, Y, 3*n-h, B, lep)==(-40, -56, 24, 0, 0, -128, 48, 48)
    print("lattice",shape,"volume",volume,"max angle spread",f"{err:.2g}")
    print("reconstructed fluxes",flux.tolist())
    print("h n w X Y 3Qc deltaB deltaL", h,n,w,X,Y,3*n-h,B,lep)
    print("line Pfaffians in Q L u d nu e", ix)
    print("Wilson S_i g_i^2 / (8 pi^2), colour weak central",*(f"{v:.10f}" for v in action))
    return action


def compare(ratio, flux, target):
    # For constant fields the leading correction is proportional to N^-4.
    lo = inspect(10,flux,ratio)
    hi = inspect(20,flux,ratio)
    fit = (16*hi-lo)/15
    rel = abs(fit/np.asarray(target)-1)
    print("Richardson S_i g_i^2 / (8 pi^2)",*(f"{v:.10f}" for v in fit))
    print("relative errors",*(f"{v:.3g}" for v in rel))
    assert np.max(rel)<1.e-4


def classes():
    # Exhaust both anomaly constraints by eliminating n exactly with X=0.
    rows = []
    for m in range(-150,151):
        for w in range(-1000,1001):
            h = 8*m
            n = 2*h+w
            if (m-1)%3==0 and -10*n+11*h-5*w==0:
                rows.append((m,n,w,3*n-h))
    assert all((m+5)%15==0 for m, *_ in rows)
    assert [row[0] for row in rows] == list(range(-140,151,15))
    print("m n w 3Qc, four smallest |m| in search", sorted(rows,key=lambda r:abs(r[0]))[:4])
    assert min(rows,key=lambda r:abs(r[0]))==(-5,-56,24,-128)


if __name__=="__main__":
    classes()
    compare(1,[(6,0,0,2,0,0),(-2,0,0,-6,0,0),(-2,0,0,-6,0,0),
               (2,2,2,-2,-2,-2),(-2,-2,-2,2,2,2)],
            [128/3,24,26/9])
    compare(2,[(3,0,0,1,0,0),(-3,0,0,-11,0,0),(2,0,0,0,0,0),
               (1,1,2,-2,-2,-4),(-1,-1,-2,2,2,4)],
            [128/3+1/6,24,29/18])
