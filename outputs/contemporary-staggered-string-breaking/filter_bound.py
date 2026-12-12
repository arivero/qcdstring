"""Upper certificate for transfer after polynomial preparation, quartic tuning."""
from math import prod
from transfer_certificate import Mat,R,setup,end,a2,graph_bound,root,up

s,v,ops=setup()
a4=R(698588371,30638254080)
G,A=s.solve(a4)
V,B=v.solve(a4)
_,y,e=graph_bound(s,G,A,a4,0)
_,yv,ev=graph_bound(v,V,B,a4,0)
x=y+e
r=end
factors=[R(8,3),R(17,3),R(4),R(6)]
# Orthogonal factor in the canonical graph is close to diagonal.
overlap=2*y*e+e**2
for i in range(2,2*len(G)-1):
    val=sum(G[j][:,0].dot(G[i-j][:,1]) for j in range(1,len(G)) if 0<i-j<len(G))
    overlap+=root(R(1,27))*abs(val)*r**i
print("off diagonal of X*X",up(overlap))
eta=[]
zero=Mat.zeros(s.bare.rows,1)
for k,op in enumerate(ops):
    raw=[op*w for w in V]
    amp=R(1)
    if k==0:
        terms={0:s.H,1:s.V,2:a2*s.N,4:a4*s.N}
        for a in factors:
            new=raw+[zero]*4
            for j,w in enumerate(raw):
                for i,M in terms.items():
                    new[i+j]=new[i+j]-M*w/a
            raw=new
        amp=prod(1+R(67)/a for a in factors)
    coeff=[s.bare[:,k].dot(w)/s.D[k,k] for w in raw]
    assert coeff[0]==1
    extra=sum(abs(a)*r**j for j,a in enumerate(coeff) if j)
    defect=amp*ev+(1+extra)*e
    for i in range(len(raw)+len(G)-1):
        diff=raw[i] if i<len(raw) else zero
        for j in range(len(G)):
            if 0<=i-j<len(coeff):
                diff=diff-coeff[i-j]*G[j][:,k]
        if i<=1:
            assert diff.is_zero_matrix
        defect+=root(diff.dot(diff)/s.D[k,k])*r**i
    assert extra+amp*ev<1 and defect<1-extra
    # Chord to aligned normalized graph column, then to canonical column.
    sine=defect/(1-extra-amp*ev)
    eta.append(root(R(2))*(sine+overlap/2))
    print("F" if k==0 else "B","extra, defect, eta",up(extra),up(defect),up(eta[-1]))
# Use the conservative rounded quartic residual of Section 6.
loss=(sum(eta)+R(355,113)*R('0.000000353'))**2
print("loss at leading clock <=",up(loss,16))
