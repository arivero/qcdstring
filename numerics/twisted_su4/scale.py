import math
rows=[(6,10.788,.001,10.70,10.85,.3021,.25426,.0005,.00038,.0948,.1146),(8,11.078,.001,11.02,11.20,.21434,.18149,.00028,.00049,.1347,.1524),(10,11.339,.004,11.20,11.40,.18149,.15305,.00049,.00034,.1524,.1710)]
for n,b,db,b1,b2,t1,t2,u1,u2,z1,z2 in rows:
 x=(b-b1)/(b2-b1)
 loga=(1-x)*math.log(t1)+x*math.log(t2)
 l=n*math.exp(loga)
 kappa=math.log(t1/t2)/(b2-b1)
 du=l*math.sqrt(((1-x)*u1/t1)**2+(x*u2/t2)**2+(kappa*db)**2)
 print(n, 'L',l,'err',du, 'linear shift',n*((1-x)*t1+x*t2)-l, 'dlog a/db',-kappa, 'independent beta contribution',kappa*db, 'Zq',z1+x*(z2-z1))
