"""Rational bounds in Section 6, using the printed Appendix A enclosures.

Run after transfer_certificate.py, from this directory. Standard library only.
"""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt


def sqrt_upper(x):
    assert x >= 0
    return F(1 + isqrt((x * 10**60).__floor__()), 10**30)


def atan_bounds(d):
    # Alternating sum for atan(1/d) after an even number of terms.
    a = sum(F((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(24))
    return a, a + F(1, 49*d**49)


lo5, hi5 = atan_bounds(5)
lo239, hi239 = atan_bounds(239)
pi_low = 16*lo5 - 4*hi239
pi_high = 16*hi5 - 4*lo239
sqrt3 = sqrt_upper(F(3))
alpha_low, alpha = 9/(32*sqrt3), 9/(32*(sqrt3-F(1, 10**30)))
r = F(1, 50)
G = F(8, 3)
L, nu, rho = 6, 9, 3
w, u = F('.01'), F('.025')
W = nu*r+(L+1)*w
assert 2*(nu*r+L*w) < G
assert rho*r + W*u + rho*r*u*u <= G*u
q = W+2*rho*r*u
assert q < G
sv = sqrt_upper(1+u*u)
dmax = 2*sv*(w/2 + rho*r*u)
y = (L+1)*u/(G-q)
yy = (2*(L+1)*y+2*rho*r*y*y)/(G-q)
j1 = y+sv*u*y
j2 = yy+2*u*y*y+sv*(y*y+u*yy+3*(u*y)**2)
conn = u*y*(1+sv)
beta = 2*((L+1)*u*u+dmax*conn)
p2 = 2*(2*L*j1+2*(1+beta)*conn+dmax*(j1*j1+j2))
assert y < F('.07251') and yy < F('.421')
assert conn < F('.00363') and dmax < F('.01301')
assert beta < F('.009') and p2 < F('1.81')
assert (1-beta)**2-dmax*p2 > F('.958')
endpoint_error = 2*rho*r*u+2*u*u*(w/2+rho*r*u)
assert endpoint_error < F('.00301') and endpoint_error+dmax*beta < w
gamma = min(4-w+F(4,3), F(3,2)*(4-w))
assert 2*nu*r < gamma
eta = 2*(u+rho*r/(gamma-nu*r))
assert eta < F('.0734') and 1-(eta+beta)**2 > F('.9932')

lines = Path('transfer_certificate.txt').read_text().splitlines()


def column(prefix, i):
    return [F(line.split()[i]) for line in lines if line.startswith(prefix)]


residuals = column('eps / Delta0 ', -1)
ef = column('F raw difference', -2)
eb = column('B raw difference', -2)
loss = column('state error at T0', -1)
lossfloor = column('all-time loss / r^2 lower', -1)
assert len(residuals) == len(ef) == len(eb) == len(loss) == len(lossfloor) == 3
assert max(ef) < F('.003627812') and max(eb) < F('.000231139')
assert min(lossfloor) > F('.02750934')
assert column('a4 ', -1) == [F(698588371, 30638254080)]
eps = F('.000000353')
assert residuals[1] < eps
assert 1-beta*beta-2*eps > 0
ref = F(377,816)*r*r+F(698588371,30638254080)*r**4
assert ref < w
dist = (2*eps+beta*(1+2*eps))/(1-beta)
assert dist < F('.0091')
wc = F('.00019')
assert ref + dist*alpha*r**3 < wc

x1sq = 2*(F(1,3)*F(3,8)**2+F(8,3)*F(3,17)**2)+F(1,4)**2+2*F(1,6)**2
assert max(x1sq,7*F(3,16)**2) < F('.615')**2
u0, uc = F('.0123'), F('.0133')
assert F('.615')*r == u0
assert u0/(1-(nu*r+7*wc+rho*r*u)/G) < uc
du = F('.00092')
assert (nu*r+7*wc+rho*r*uc)*uc/G < du
b1 = (7+6*u0**2)*(uc+u0)*du
assert b1 < F('.000165')
assert 2*(b1+2*sqrt_upper(1+uc**2)*(wc/2+rho*r*uc)*conn) < F('.000344')
# Use the refined local frame and gap bounds in the same interval.
conn_c = uc*7*uc/(G-q)*(1+sqrt_upper(1+uc**2))
d_c = 2*sqrt_upper(1+uc**2)*(wc/2+rho*r*uc)
assert conn_c < F('.00103') and d_c < F('.00179')
assert 2*(b1+d_c*conn_c) < F('.000336')
slope = F('.000341')
assert F('.000336')/(1-beta) < slope
assert ((slope*(1+2*eps)+2*eps)/(1-beta))*alpha < F('.000057')
cmin = F('.99999923')
assert 1-slope*slope/2-2*eps > cmin
assert 1+2*eps < F('1.00000071')
assert pi_low/(alpha*r**3*(1+2*eps)) > 2418397
assert pi_high/(alpha_low*r**3*cmin) < 2418402
assert F('2418399.15') < pi_low/(alpha*r**3)
assert pi_high/(alpha_low*r**3) < F('2418399.16')

for i, (bound0, boundstar) in enumerate([
        ('.99993158', '.99993156'),
        ('.99998509', '.99998508'),
        ('.99997629', '.99997628')]):
    assert 1-loss[i] > F(bound0)
    err = ef[i]+eb[i]+pi_high*(residuals[i]+eps+slope*slope/4)/cmin
    assert 1-err*err > F(boundstar)
    print('P lower bounds at T0, T*:', bound0, boundstar)
assert 1-(ef[2]+eb[2]+slope)**2 > F('.99998235')
assert 1-F('.02750934')*r*r < F('.999988997')
print('Interval, derivative, localization and clock inequalities passed.')
