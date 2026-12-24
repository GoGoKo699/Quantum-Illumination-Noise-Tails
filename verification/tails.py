"""Finite threshold, thermal truncation and tail-law checks. Use Python without -O."""

from math import ceil, comb, exp, floor, fsum, log, log1p, sqrt

import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.special import gammaincc, logsumexp, xlogy
from scipy.stats import binom, nbinom

K = .6
A = K/(1-K)
LAMBDA = .7


def false_alarm(n, m, t):
    """Negative log of the exact uniform occupation tail, with K >= t."""
    return fsum(log((m+n-1-j)/(n-j)) for j in range(t))


def truncation_rate(m, b, delta):
    """Chernoff cost for total thermal occupation above floor(m*b)."""
    mu = (1-delta)*b
    return m*(b*log(b/mu) - (1+b)*log1p((b-mu)/(1+mu)))


def check_adaptive_rounding():
    """Pointwise false alarm at fixed normalized return intensity y."""
    for n in (8, 16, 32, 128):
        m = n*n
        spacing = log((m+n-1)/n)
        previous = n
        for y in (0., .8, 1., 1.1, 2., 10., 100., 1e4):
            estimate = max(0., (y-1)/(1-K))
            beta = log1p(A/(1+estimate))
            t = ceil(n*beta/sqrt(spacing))
            assert 1 <= t <= previous
            assert t-1 < n*beta/sqrt(spacing) <= t
            assert false_alarm(n, m, t) >= n*beta*sqrt(spacing)-1e-12
            previous = t
        assert previous == 1


def check_finite_distributions():
    for n in (1, 3, 17):
        for m in (3, 7, 20):
            occupation = np.array([comb(n-i+m-2, m-2)/comb(n+m-1, m-1)
                                   for i in range(n+1)])
            for t in range(n+1):
                assert abs(false_alarm(n, m, t) + log(sum(occupation[t:]))) < 1e-12
            # A Haar-selected bath mode at fixed total n. Compare its exact
            # occupation law to the geometric upper bound before attenuation.
            mean = n/(m-2)
            ratio = (m-1)/(m-2)
            geom = (mean/(1+mean))**np.arange(n+1)/(1+mean)
            assert np.all(occupation <= ratio*geom + 1e-14)
            j = np.arange(n+1)
            attenuated = sum(prob*binom.pmf(j, i, 1-K)
                             for i, prob in enumerate(occupation))
            for r2 in (.5, 2, 8):
                exact = attenuated @ gammaincc(j+1, r2)
                assert exact <= ratio*exp(-r2/(1+(1-K)*mean)) + 1e-14
    # Each thermal photon count is geometric. Include a noninteger m*b.
    gaps = []
    for n in (8, 32, 64):
        m, delta = n*n, n**(-.25)
        for b in (.37, 2, 30):
            mu = (1-delta)*b
            log_tail = nbinom.logsf(floor(m*b), m, 1/(1+mu))
            gap = -log_tail - truncation_rate(m, b, delta)
            assert np.isfinite(gap) and gap >= -1e-9
            gaps.append(gap)
    print(f"Finite shape checks passed. Thermal log-bound slack {min(gaps):.3f} to {max(gaps):.3f}.")


def leading(n, p, a):
    """Minimum of lambda*b**p + a*N/b."""
    b = (a*n/(p*LAMBDA))**(1/(p+1))
    return b, LAMBDA*b**p + a*n/b


def optimize(n, p, quantum):
    """Derivative root and direct minimization for the tested powers p=1 and p=2."""
    m = n*n
    b0, asym = leading(n, p, A if quantum else A/4)
    c = (1-K)*m/(m-2)
    if quantum:
        rate = lambda b: log1p(A/(1+b))
        slope = lambda b: -A/((1+b)*(1+b+A))
    else:
        rate = lambda b: K/(4*(1+c*b))
        slope = lambda b: -K*c/(4*(1+c*b)**2)
    cost = lambda b: LAMBDA*b**p + n*rate(b)
    deriv = lambda b: p*LAMBDA*b**(p-1) + n*slope(b)
    upper = 2*b0
    opt = 0. if deriv(0) >= 0 else brentq(deriv, 0, upper)
    scalar = minimize_scalar(cost, bounds=(0, upper), method="bounded")
    assert scalar.success and abs(scalar.fun-cost(opt)) < 1e-6*max(1, cost(opt))
    return opt, cost(opt), asym


def average_bound(n, p, quantum, scale, t=None, intervals=8192):
    """Lower bound on -log(error) from upper endpoints in h space."""
    m = n*n
    # h(X) is dominated by a mean-one exponential variable. For each
    # monotone error bound use the right endpoint, then bound the tail by 1.
    step = 2*scale/intervals
    h = step*np.arange(1, intervals+1)
    b = (h/LAMBDA)**(1/p)
    log_mass = -(h-step) + log(-np.expm1(-step))
    if quantum:
        d = n**(-.25)
        x2 = A/(1+b)
        # Control the gamma radii and the angular overlap |u| <= d*sqrt(x2).
        # On success, the parallel/perpendicular intensity ratio is >= odds.
        odds = x2*max(0., sqrt((1-d)/(1+d))-d)**2
        prob = odds/(1+odds)
        q = (t-1)/n
        active = q < prob
        u = prob[active]
        log_miss = np.zeros_like(prob)
        kl = xlogy(q, q/u) + (1-q)*np.log((1-q)/(1-u))
        log_miss[active] = -n*kl
        log_miss = np.logaddexp(log_miss, -(m-1)*d*d*x2)
        log_miss = np.logaddexp(log_miss, -(m+n)*(-log1p(-d)-d))
        log_miss = np.logaddexp(log_miss, -m*(d-log1p(d)))
        err = np.minimum(0., log_miss)
    else:
        # The received noise magnitude must exceed half the signal amplitude
        # for either false alarm or miss under the heterodyne magnitude test.
        err = np.minimum(0., log((m-1)/(m-2)) - K*n/(4*(1+(1-K)*m*b/(m-2))))
    assert np.all(np.diff(err) >= -1e-10)
    total = np.logaddexp(logsumexp(log_mass+err), -h[-1])
    if quantum:
        total = np.logaddexp(total, -false_alarm(n, m, t)) - log(2)
    return max(log(2), -total)  # guessing is also allowed


def main():
    check_adaptive_rounding()
    check_finite_distributions()
    for p in (1, 2):
        limit = 4**(p/(p+1))
        print(f"p={p}, limiting ratio {limit:.6f}")
        print("        N      t   FA/Lq   Lq/Q0   Lc/C0   Lq/Lc   Qlb/Q0  Clb/C0  cut/N")
        for n in (16, 256, 4096, 65536, 1048576, 16777216):
            m = n*n
            bq, lq, q0 = optimize(n, p, True)
            bc, lc, c0 = optimize(n, p, False)
            assert abs(q0/c0 - limit) < 1e-12
            t = ceil(lq/log((m+n-1)/n))
            assert 1 <= t <= n and (t-1)*log((m+n-1)/n) < lq <= t*log((m+n-1)/n)
            fa = false_alarm(n, m, t)
            assert fa >= lq-1e-10
            cut = min(truncation_rate(m, b, n**(-.25)) for b in (bq, bc))
            qlb = average_bound(n, p, True, lq, t)
            clb = average_bound(n, p, False, lc)
            print(f"{n:9d} {t:6d} {fa/lq:7.3f} {lq/q0:7.3f} {lc/c0:7.3f}"
                  f" {lq/lc:7.3f} {qlb/q0:8.3f} {clb/c0:7.3f} {cut/n:6.1f}")
        assert abs(lq/lc/limit-1) < .025 and cut > 100*n


if __name__ == "__main__":
    main()
