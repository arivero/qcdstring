"""Enumerate temporal lifts and compare with the P47 five candidate actions."""
from itertools import product
import numpy as np


def costs(j,n,r=0,s=0):
    # Reconstruct the classes in the parallel weak split.
    h=8*j
    weak=-h
    X=n-2*h-weak
    Y=-10*n+11*h-5*weak
    return (abs(3*n-h)/3,1+j*j+r*r+s*s,abs(Y),abs(X))


if __name__=='__main__':
    candidates=[(1,3),(1,8),(1,12),(1,13),(-5,-64)]
    expected=np.array([costs(*v) for v in candidates])
    print("j,n: colour |Qc|, harmonic cost, electric, magnetic")
    for item,y in zip(candidates,expected):
        print(*item,*y)
    # Choose the least of the off-axis lifts by direct comparison, before
    # applying the remaining weights. It is the only term involving r,s.
    lifts=[]
    for j in range(-50,51):
        if j%3!=1:
            continue
        r,s=min(product(range(-9,10,3),repeat=2),key=lambda p:costs(j,0,*p)[1])
        assert r==0 and s==0
        lifts.extend((j,n,r,s) for n in range(-800,801))
    values=np.array([costs(*v) for v in lifts])
    for m,scan in [(2.,[.1,.2,.4,1.,100]),(.5,[.01,.1,.2,1.,100])]:
        for e,ans in zip(scan,candidates):
            weights=[1.,1.,e,m]
            v=values@weights
            i=v.argmin()
            print('electric,magnetic cost',e,m,'least',v[i],lifts[i][:2],
                  'forecast',ans, 'match',lifts[i][:2]==ans)
            if m==.5:
                assert lifts[i][:2]==ans
    rng=np.random.default_rng(20261212)
    for _ in range(512):
        weights=10**rng.uniform(-4,4,size=4)
        assert np.isclose(min(expected@weights),np.min(values@weights),rtol=1.e-13)
    print("All five revised choices and 512 positive probes passed.")
