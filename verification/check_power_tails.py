"""Numerical p=1 risk comparison via Poisson probabilities."""

from math import exp, fsum


def poisson(rate):
    term = exp(-rate)
    masses = [term]
    for k in range(1, 160):
        term *= rate / k
        masses.append(term)
    assert abs(fsum(masses) - 1) < 1e-12
    return masses


def risk(s):
    # At squared radius t the likelihood ratio is the dot product
    # of Poisson(s) and Poisson(t) masses divided by exp(-t).
    source = poisson(s)
    left, right = 0.0, s + 2
    for _ in range(42):
        t = (left + right) / 2
        test = poisson(t)
        if fsum(a*b for a, b in zip(source, test)) < test[0]:
            left = t
        else:
            right = t
    # Miss probability is Pr(Poisson(t) > Poisson(s)).
    below = miss = 0.0
    for a, b in zip(source, test):
        miss += below * b
        below += a
    return (test[0] + miss) / 2


def integral(step):
    return step * fsum(risk((j + 0.5) * step) for j in range(round(32 / step)))


# For p=B=a=1 the variable 1/(1+Y) is uniform. Integrate (1+u)^(-N).
n = 1000
quantum = n * (1 - 2.0**(1 - n)) / (2 * (n - 1))
assert 0.5 < quantum < 0.501
coarse, fine = integral(0.2), integral(0.1)
assert abs(coarse - fine) < 0.001 and fine > quantum
print(f"Quantum envelope {quantum:.6f}, coherent integral to 32 about {fine:.6f}. OK")
