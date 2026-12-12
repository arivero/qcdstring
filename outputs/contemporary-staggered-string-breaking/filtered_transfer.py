"""Full physical spectral sums, as a diagnostic separate from the error proof."""
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2025-where-the-flux-lives/code'))
from staggered_string import construct, source_maps

static, vacuum = construct(4,True), construct(4,False)
F,B=source_maps(static,vacuum,4)


def sum_modes(x,b):
    # Shift before diagonalizing. In particular never phase two absolute
    # low-state energies separately on the long clock.
    H=np.diag(static.field+b*static.pair-4)+x*static.hops
    V=np.diag(vacuum.field+b*vacuum.pair)+x*vacuum.hops
    omega=eigh(V)[1][:,0]
    E,W=eigh(H,driver='evd')
    u,v=W.T@(F@omega),W.T@(B@omega)
    v/=np.linalg.norm(v)
    u/=np.linalg.norm(u)
    filtered=u*np.prod(1-E[:,None]/np.array([8/3,17/3,4,6]),axis=1)
    filtered/=np.linalg.norm(filtered)
    clock=np.pi*32*np.sqrt(3)/(9*x**3)
    phase=np.exp(-1j*(E-E[0])*clock)
    def loss(a):
        state=phase*a
        return np.linalg.norm(state-v*(v@state))**2
    raw,new=loss(u),loss(filtered)
    print(f'{x:.6f} {b:.14f} {clock:.5f} {raw:.10g} {new:.10g} {raw/x**2:.8g} {new/x**4:.8g}')
    return raw,new


if __name__=='__main__':
    print('t/K b/K KT0/hbar loss loss_filtered loss/r^2 loss_filtered/r^4')
    r=.02
    loss,_=sum_modes(r,3.999815200)
    assert .999976293436 < 1-loss < .999988996264
    for r in (.04,.03,.02,.015,.01,.0075,.005):
        raw,new=sum_modes(r,4-377*r*r/816+698588371*r**4/30638254080)
        assert new<raw
