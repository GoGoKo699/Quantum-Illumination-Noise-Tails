"""Two-mode test of the conjugate-mode receiver. Run without Python -O."""

from collections import defaultdict
from math import comb, factorial as fact, sqrt

import numpy as np


def splitter(n, m, r, k):
    """Real amplitude for r photons in port 1, n+m-r in port 2."""
    a, b = sqrt(k), sqrt(1-k)
    return sqrt(fact(r)*fact(n+m-r)/(fact(n)*fact(m))) * sum(
        comb(n, j)*comb(m, r-j)*a**j*b**(n-j)*b**(r-j)*(-a)**(m-r+j)
        for j in range(max(0, r-m), min(n, r)+1)
    )


def direct(n, bath, k):
    """Fock expansion with integrations over the two return phases and radius."""
    out = np.zeros(n+1)
    nodes, weights = np.polynomial.legendre.leggauss(20)
    for x, weight in zip((1+nodes)/2, weights/2):
        # x is the first component's fraction of the heterodyne intensity.
        sectors = defaultdict(complex)
        for (u, v), c in bath.items():
            for s in range(n+1):
                t = n-s
                for i in range(s+u+1):
                    for j in range(t+v+1):
                        lost = (s+u-i, t+v-j)
                        # The conjugate idler mode gives +s,+t in its bra.
                        fourier = (s-i, t-j)
                        amp = c*splitter(s, u, i, k)*splitter(t, v, j, k)/sqrt(n+1)
                        # Within a sector i+j is fixed. Integrate the common
                        # squared radial amplitude before the x quadrature.
                        amp *= sqrt(fact(i+j+1)/fact(i)/fact(j)*x**i*(1-x)**j)
                        for a in range(n+1):
                            sectors[lost, fourier, a] += amp*splitter(a, n-a, s, x)
        for (_, _, a), amp in sectors.items():
            out[a] += weight*abs(amp)**2
    assert abs(out.sum()-1) < 2e-12
    return out


def virtual(n, bath, k, rng):
    """Conditional binomial probabilities averaged over independent Q radii and angle."""
    states = list(bath)
    probs = [abs(c)**2 for c in bath.values()]
    shapes = np.array([2+sum(pair) for pair in states])
    out = np.zeros(n+1)
    for _ in range(10):
        count = 100_000
        v = rng.gamma(2+n, size=count)
        w = rng.gamma(rng.choice(shapes, size=count, p=probs))
        u = np.sqrt(rng.random(count))*np.exp(2j*np.pi*rng.random(count))
        z = abs(np.sqrt(k*v) + np.sqrt((1-k)*w)*u)**2
        p = z/(z+(1-k)*w*(1-abs(u)**2))
        for a in range(n+1):
            out[a] += comb(n, a)*np.mean(p**a*(1-p)**(n-a))/10
    return out


def main():
    rng = np.random.default_rng(16357)
    baths = [{pair: 1.0} for pair in [(0, 0), (1, 1), (2, 0), (0, 5)]]
    baths.append({(0, 0): .5, (1, 1): .5j, (2, 0): -1/sqrt(2)})
    for n, k in [(2, .6), (3, .25)]:
        exact = []
        for bath in baths:
            row = direct(n, bath, k)
            exact.append(row)
            err = np.max(abs(row - virtual(n, bath, k, rng)))
            print(f"N={n} kappa={k} bath={list(bath)} P(K)={row} max diff={err:.6f}")
            assert err < .003
        np.testing.assert_allclose(exact[1], exact[2], rtol=0, atol=2e-12)
        np.testing.assert_allclose(exact[-1], .25*exact[0]+.75*exact[1], rtol=0, atol=2e-12)


if __name__ == "__main__":
    main()
