"""P37. Project the four Weyl fields and compute the two open two-body cuts.

Use photon units and remove the common power of g. No radial identity between
the bosonic and fermionic vertices is used to calculate the cuts.
"""
import json
from math import pi, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.sparse import bmat, block_diag

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"1992-scalar-doublet/code"))
from trace_spectrum import RadialElements, normalized_modes, static_solution

Q = np.array([1., -1., 0., 0.])[:, None, None]


def background(sol, r):
    f, rf, a, ra, s, rs = sol.sol(np.log(r.ravel())).reshape(6, *r.shape)
    return f, rf/r, a, ra/r**2, s, rs/r


def mass(phi, s, w):
    # Both original gauge Yukawa entries are retained, before chi +/- rotation.
    mat = np.zeros((4, 4, *phi.shape), complex)
    mat[0, 1] = mat[1, 0] = s
    mat[0, 2] = mat[2, 0] = mat[0, 3] = mat[3, 0] = phi.conj()
    mat[1, 2] = mat[2, 1] = phi
    mat[1, 3] = mat[3, 1] = -phi
    mat[2, 2] = w
    return mat


def modes(sol, r, phase, w, side):
    # side +1 gives spinor slot 1, side -1 gives slot 2.
    f, df, a, b, s, ds = background(sol, r)
    k = (1-a)*f/r
    deriv = np.array([(df+side*k)*phase**(1-side)/2,
                      (df-side*k)*phase**(-1-side)/2,
                      ds*phase**(-side)/sqrt(2), 0*r*phase])
    aux = np.array([s*f*phase/2, s*f*phase.conj()/2,
                    (f*f-1+2*w*s)*np.ones_like(phase)/(2*sqrt(2)), 0*r*phase])
    aux[3] = -side*b/sqrt(2)
    return np.array([z*deriv+side*1j*z.conjugate()*aux for z in (1., 1j)])


def kernel_residual(sol, phase, w, side):
    r = np.linspace(.08, 12, 193)[:, None]
    step = .008
    f, _, a, _, s, _ = background(sol, r)
    u = modes(sol, r, phase, w, side)
    def diff(h):
        return (modes(sol, r+h, phase, w, side)-modes(sol, r-h, phase, w, side))/(2*h)
    dr = (4*diff(step)-diff(2*step))/3
    n = phase.size
    dt = np.fft.ifft(np.fft.fft(u, axis=-1)*1j*np.fft.fftfreq(n, 1/n), axis=-1)
    lhs = phase**side*(dr+side*(1j*dt+Q*a*u)/r)
    rhs = side*1j*np.einsum("ijrt,kjrt->kirt", mass(f*phase/sqrt(2), s, w).conj(), u.conj())
    return float(np.max(abs(lhs-rhs)))


def check(w, radius, spacing, angles):
    sol = static_solution(w, radius, 0., 1)
    mesh = RadialElements(radius, spacing)
    r = mesh.r
    f, df, a, b, s, ds = background(sol, r)
    k = f*(1-a)/r
    pot = f**2*s**2+(f*f-1+2*w*s)**2/4
    tension = mesh.integrate(df**2+k**2+b**2+ds**2+pot)/2
    van, nat = slice(1, -1), slice(0, -1)
    def op(v, sl):
        return (mesh.kinetic+mesh.multiplication(v))[sl, sl]
    scalar = op((1-a)**2/r**2+(3*f**2-1)/2+w*s+s*s, van)
    gauge = op(1/r**2+f**2, van)
    neutral = op(f**2+w*w, nat)
    hc = mesh.multiplication(-2*k)[van, van]
    hn = mesh.multiplication(f*(w+2*s))[van, nat]
    stiff = bmat([[scalar, hc, hn], [hc.T, gauge, None], [hn.T, None, neutral]],format="csc")
    metric = block_diag([mesh.mass[sl,sl] for sl in (van,van,nat)],format="csc")
    values, vecs = normalized_modes(stiff, metric, 2)
    phase = np.exp(2j*pi*np.arange(angles)/angles)
    rcol = r.reshape(-1, 1)
    weights = mesh.measure.reshape(-1, 1)/angles
    left, right = [modes(sol, rcol, phase, w, side) for side in (1, -1)]
    residual = max(kernel_residual(sol, phase, w, sign) for sign in (1, -1))
    assert residual < 1.e-6
    for basis in (left, right):
        gram = np.einsum("airt,birt,rt->ab", basis.conj(), basis, weights).real
        assert np.allclose(gram, tension*np.eye(2), atol=1e-8, rtol=2e-7)
        basis /= np.sqrt(tension)
    left_right, phonons, hessian = [], [], []
    for vec in vecs.T:
        fields = np.zeros((3,mesh.cells+1))
        fields[0,van],fields[1,van],fields[2,nat] = np.split(vec,[mesh.cells-1,2*(mesh.cells-1)])
        h,c,n = [mesh.interpolate(v) for v in fields]
        dh,dc,dn = [mesh.derivative(v) for v in fields]
        # Independent variation of the two translations' common kinetic norm.
        kinetic = mesh.integrate(2*b*(dc+c/r)+df*dh+k*((1-a)*h/r-f*c)+ds*dn)
        phonons.append(kinetic/(2*tension))
        # Independently integrated Hessian identity on the relaxed profile.
        test = -s*f*h - (f*f-1+2*w*s)*n/2
        hessian.append(mesh.integrate(test)*values[len(hessian)]/(2*tension))
        dm = mass(h.reshape(-1,1)*phase/sqrt(2), n.reshape(-1,1), 0.)
        # Linearized velocity of the first spinor component from the second.
        connection = -1j*phase.conj()*c.reshape(-1,1)
        dv = (1j*np.einsum("ijrt,bjrt->birt", dm.conj(), right.conj())
              -1j*Q*connection*right)
        coupling = np.einsum("airt,birt,rt->ab",left.conj(),dv,weights).real
        left_right.append(coupling.ravel())
    y = np.array(phonons)
    z = np.array(left_right)
    prediction = np.outer(hessian, [0.,1.,1.,0.])
    defect = float(np.max(abs(prediction-z)))
    assert defect < .001, (defect, prediction, z)
    # Dimensionless Gamma/(g^2 E) at one common energy for the matrix.
    # Each labelled L,R Majorana pair occupies one of two momentum assignments.
    energy2 = np.mean(values)
    gy = np.outer(y,y)/2
    gf = z@z.T/(4*energy2)
    strengths = np.linalg.eigvalsh(gy+gf)
    assert np.linalg.eigvalsh(gy)[0] < 1.e-12
    assert min(strengths) > 0
    if not w:
        assert max(abs(strengths/np.trace(gy)-1)) < .01
        assert abs(np.trace(gy)/.0110427-1) < .01
        assert abs(np.trace(gy@gf))/(np.trace(gy)*np.trace(gf)) < 1e-8
    return dict(w=w, radius=radius, spacing=spacing, angles=angles,
                zero_residual=residual, hessian_error=defect, masses=np.sqrt(values).tolist(),
                phonon=gy.tolist(), goldstino=gf.tolist(), eigenvalues=strengths.tolist(),
                on_shell_partial_sum_over_mass=(np.diag(gy)+np.diag(gf)*energy2/values).tolist())


if __name__ == "__main__":
    rows = [check(w,R,h,n) for R,h,n in ((24,.08,8),(28,.04,12),(32,.02,16))
            for w in (0., .005, .01, .02)]
    print(json.dumps(rows, indent=2))
