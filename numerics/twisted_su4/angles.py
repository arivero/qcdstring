"""P48. Tilt a centre translation matrix and inspect the measured phase at two angles."""
import json
from pathlib import Path
import numpy as np
from reduce import SETS, cal, jack, load, profile, values

folder = Path("data")
angles = (0.5, 1.0)


def test_function(d, u, eta):
    h = eta/4
    return (np.cosh(h)*d + np.sinh(h)*u)/np.cosh(2*h)


def translation(eta, relative, f=1.0):
    # The forward translation has eigenvalue i in the k=1 sector.
    # Absolute jump rates split equally between the two signs.
    d1, d2 = 0.84, 1.12
    rates = {r: v*d2/2 for r, v in relative.items()}
    rates[2] = (d1 - d2/2)/2
    eye = np.eye(4)
    shift = np.roll(eye, 1, axis=1)
    H = np.zeros_like(eye)
    for r, a in rates.items():
        for s in (-r, r):
            # For the tower only shortest representatives are used.
            fraction = f if f == 1 else f/r**2
            factor = 1 - fraction + fraction*np.exp(-s*eta/4)
            H += (a/2)*(eye - factor*np.linalg.matrix_power(shift, s))
    W = (1j)**np.outer(np.arange(4), np.arange(4))/2
    sectors = W.conj().T@H@W
    E = np.diag(sectors)
    assert np.max(abs(H@W - W*E)) < 1e-12
    assert abs(E[1] - E[3].conjugate()) < 1e-12
    d = (E[2]-E[0]).real
    u = (E[1]-E[3]).imag
    return E, d, u, test_function(d, u, eta)


def filtered(E, u, x, delta, b):
    # One state per sector. An arbitrary ratio of the two overlap products.
    def g(t):
        initial = np.exp(-(b-t)*E)
        final = np.exp(-t*np.roll(E, -2))
        return np.dot([1., 3.2, 1., 3.2], initial*final).real
    def H(t):
        return g(t+delta) + g(t-delta) - 2*np.cos(u*delta)*g(t)
    return np.arccosh((H(x+delta)+H(x-delta))/(2*H(x)))/delta


def matrix_check():
    short = {1: .85, 3: .15}
    augmented = {1: .75, 3: .20, 5: .05}
    test = [("one_three", short, 1.), ("include_five", augmented, 1.),
            ("tower", {1: 1.}, .5)]
    print("tilted transfer: model eta LD2 LU LF filtered_LD2")
    for name, mix, f in test:
        y = []
        for eta in angles:
            E, d, u, F = translation(eta, mix, f)
            fit = filtered(E, u, 1.5, .5, 6.)
            print(name, eta, *(f"{v:.10f}" for v in (d, u, F, fit)))
            assert abs(fit-d) < 1e-10
            y.append(F)
        h = np.array(angles)/4
        expected = {"one_three": 0.,
                    "include_five": .05*1.12*np.diff(np.cosh(6*h)/np.cosh(2*h))[0],
                    "tower": .5*1.12*np.diff(np.cosh(h)/np.cosh(2*h))[0]}[name]
        print("change and forecast %.10f %.10f" % (y[1]-y[0], expected))
        assert abs(y[1]-y[0]-expected) < 1e-10
    eta = 4*np.arccosh(1/np.sqrt(.6))
    signs = [translation(eta+t, short)[2] for t in (-.1, 0, .1)]
    print("phase zero at %.10f with LU at offsets -0.1,0,+0.1" % eta,
          *(f"{u:.10f}" for u in signs))
    assert signs[0] > 0 > signs[2] and abs(signs[1]) < 1e-10


def reweight(raw, g, eta):
    # Charge conjugate orientation and q -> -q under reflection.
    # Within each deletion the overall normalization is constant in time.
    b = raw.size//100
    raw = raw.reshape(b, 100)
    _, q = cal(raw)
    g = g.reshape(b, 100, 2, -1)

    def products(q, g):
        z = eta*q[:, :, None, None]
        return (np.cosh(z)*g.real - 1j*np.sinh(z)*g.imag).mean(axis=1)
    blocks = products(q, g)
    total = blocks.sum(axis=0)
    means = np.concatenate([total[None]/b, (total-blocks)/(b-1)])
    for i in range(b):
        keep = np.arange(b) != i
        _, other = cal(raw[keep])
        if not np.array_equal(other, q[keep]):
            means[i+1] = products(other, g[keep]).mean(axis=0)
    w = np.cosh(eta*q)
    ess = w.sum()**2/np.sum(w*w)/w.size
    largest = w.sum(axis=1).max()/w.sum()
    return means, (float(ess), float(largest))


def fit(means, n, start, end, eta):
    t = np.arange(start, end+1)/n
    x = t-t.mean()
    w = x/(x@x)
    m = means[:, :, start:end+1]
    if np.any(m[:, 1].real <= 0) or np.any(m[:, 0].real <= 0):
        return None
    d = -np.log(m[:, 1].real)@w
    u = -2*np.unwrap(np.angle(m[:, 0]), axis=-1)@w
    return np.column_stack((d, u, test_function(d, u, eta)))


def measurement(name):
    n, data, _, g = load(name)
    g = g[:, :, 1]
    raw = data[:, :, 3]
    records = [reweight(raw, g, eta) for eta in angles]
    out = {"weights": [r[1] for r in records]}
    print(name, "nominal effective weight fractions and largest block fractions",
          *("%.4f %.4f" % r[1] for r in records))
    # In the small-angle limit 2(F(h)-D2)/h^2 -> C2-3D2+4V1.
    eta0 = .01
    zero = reweight(raw, g, 0.)[0]
    near = reweight(raw, g, eta0)[0]
    prof = profile(data, g, 100, "all")
    for label, a, b in [("primary", n//2, n), ("later", n, 3*n//2)]:
        check = values(prof, n, a, b, "all")
        small = fit(near, n, a, b, eta0)
        base = fit(zero, n, a, b, 0.)
        odd = check[:, 4]-3*check[:, 1]+4*check[:, 3]
        extrap = 2*(small[:, 2]-base[:, 2])/(eta0/4)**2
        assert np.allclose(extrap, odd, rtol=.003, atol=.005)
        est = [fit(r[0], n, a, b, eta) for r, eta in zip(records, angles)]
        if any(e is None for e in est):
            out[label] = None
            print(name, label, "unresolved phase or sign")
            continue
        joint = np.column_stack([*est, est[1][:, 2]-est[0][:, 2]])
        out[label] = jack(joint)
        print(name, label, *(f"{v:.5f}({s:.5f})" for v, s in
              zip(out[label]["central"], out[label]["error"])))
    return out


if __name__ == "__main__":
    matrix_check()
    print("reweighted: LD2 LU LF at eta=.5, then at 1, then LF(1/4)-LF(1/8)")
    result = {name: measurement(name) for name in SETS}
    (folder/"angles.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
