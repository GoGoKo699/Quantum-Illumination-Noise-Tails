# Which noise budget controls a hidden burst?

Keep the [parallel illumination model](model.md) with N/M tending to zero, fixed reflectivity κ, a = κ/(1−κ), unknown common phase and background independent of the preparation. Let X be total incident bath photons per mode. Require both

```math
\mathbb E X\le B,\qquad\mathbb E X^2\le B a N\tau
```

for fixed positive B and τ. The linear growth of the allowed second moment is the scale on which a burst bright enough to hide the signal can also spend the mean budget. For optimal worst-case equal-prior quantum error,

```math
\lim_{N\to\infty}\frac{aN}{B}P_Q=
\begin{cases}
2\tau e^{-2} & 0<\tau\le 1/2,\\
e^{-1/\tau}/(2\tau)&1/2\le\tau\le1,\\
1/(2e)&\tau\ge1 .
\end{cases}
```

Only the second moment binds strictly below 1/2. At the intermediate optimum the burst uses both budgets. Above one the second moment has slack.

## Spend the mean on a brightness distribution

Put y = X/(aN) and give its law weight X/B. The resulting measure μ has mass at most one and first moment at most τ. Complete it to a probability at zero. Write f(0) = 0 and f(y) = exp(−1/y)/(2y) for y positive. The [idler receiver](receiver.md#uniform-bounds-at-every-brightness) gives normalized error at most

```math
\int f(y)\,d\mu(y)+o(1)
```

uniformly in the bath. To verify this, X below one contributes exponentially little before scaling. For X at least one, divide the conditional error by y. The principal miss bound after including prior one half is exp(−(1−ε)Nβ(X))/(2y), where ε tends to zero and β(X) = ln(1+a/(1+X)). It converges uniformly to f on every compact positive y interval. It is bounded by a constant times exp(−c/y)/y, which vanishes at both ends. The remaining terms are bounded by C exp(−cR/y)/y with R tending to infinity, uniformly O(1/R). These estimates require no further moment or independence between bath modes.

The increasing concave majorant is the line from zero tangent at 1/2, followed by f up to one and then a constant. Indeed f(y)/y peaks at 1/2, f peaks at one, and the second derivative on the middle interval has the sign of 2y²−4y+1. Jensen gives exactly the asserted upper bound.

## A physical bath for each case

Set y₀ equal to τ clipped into [1/2,1], and u = min(1,τ/y₀). Use incident brightness cap x = aN y₀ with probability Bu/x, vacuum otherwise. In the burst branch use the [truncated thermal construction](power-tails.md#one-bath-mixture-supplies-both-converses), at mean brightness v = x−(N/M) to power 1/4 times (1+x), conditioning on total photons at most floor(Mx). This is a valid state for all large N. Its actual brightness variable is bounded by x on this branch, so both constraints hold including photon fluctuations.

Give the receiver the burst label and average the unknown phase for a lower bound. The [thermal comparison](reliability.md), based on [fundamental illumination limits](https://arxiv.org/abs/2002.12252), gives conditional error at least exp(−Nβ(v))/2 minus the negligible truncation cost. The burst is independent of the signal, so conditioning does not raise its energy budget. Since v/x tends to one the normalized contribution tends to u f(y₀), attaining all three pieces. A deterministic fixed brightness of order B would miss this obstruction entirely.

## Check the example

Run `python3 verification/check_two_moments.py` from the repository root using Python 3.10 or later. The test evaluates finite two-burst linear programs on a grid and compares them with the three analytic envelope pieces. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/MILESTONES.md#two-moments) · [Code](../verification/check_two_moments.py)
