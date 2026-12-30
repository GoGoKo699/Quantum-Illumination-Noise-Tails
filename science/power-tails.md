# When the quantum advantage survives only in the error ratio

Keep the [parallel experiment](model.md), including the unknown common target phase, equal priors and $`N/M\to0`$. Write $`a=\kappa/(1-\kappa)`$ and let $`X`$ be incident photon number per mode. Assume for fixed $`p,B\gt0`$

```math
\Pr(X\ge b)\le (1+b/B)^{-p},\qquad b\ge0 .
```

Let $`r(s)`$ be the [scalar coherent risk](extension.md) for a standard circular complex Gaussian versus its shift by $`\sqrt s`$ in a uniform unknown direction. The exact leading constants are

```math
\begin{aligned}
\lim (aN/B)^p P_Q&=\tfrac12\Gamma(p+1),\\
\lim (aN/B)^p P_C&=p\int_0^\infty s^{p-1}r(s)\,ds .
\end{aligned}
```

The coherent constant is finite because $`r(s)\le e^{-s/4}`$. It is strictly larger than the quantum constant. Under the null the likelihood ratio is $`e^{-s} I_0(2\sqrt{s}|Z|)`$, strictly greater than $`e^{-s}`$ almost surely for $`s\gt0`$. The Bayes error is half the expectation of the smaller of one and that ratio.

## The worst brightness envelope

Let $`Y`$ be a continuous variable with survival function equal to the stated bound. Expectations of increasing nonnegative functions of $`X`$ are bounded by those of $`Y`$. Under the substitution $`s=aN/Y`$, its probability density multiplied by $`(aN/B)^p`$ is

```math
p s^{p-1}(1+Bs/(aN))^{-p-1}.
```

Write $`\beta(b)=\ln(1+a/(1+b))`$. For every $`u_N\to u\gt0`$,

```math
(aN/B)^p\mathbb E e^{-u_N N\beta(Y)}
\longrightarrow \Gamma(p+1)u^{-p}.
```

Indeed $`Y\le1`$ contributes an exponentially small term. Above one the integrand after substitution is dominated by $`p s^{p-1}e^{-c s}`$ for a fixed $`c\gt0`$ and the exponent tends to $`-us`$. If $`u_N\to\infty`$ the same limit is zero by comparison with arbitrarily large fixed $`u`$. The [receiver bounds](receiver.md) have a principal miss term with $`u_N\to1`$ and all other terms with $`u_N\to\infty`$. The miss has prior one half. This proves the quantum upper bound.

## One bath mixture supplies both converses

Draw $`Y=b`$. Prepare the product thermal state of incident brightness $`v=\max\{0,b-\delta(1+b)\}`$ with $`\delta=(N/M)^{1/4}`$ and condition it on total photon number at most $`\lfloor Mb\rfloor`$. The resulting brightness is at most $`Y`$ in this coupling. The [truncation estimate](reliability.md) costs at most $`e^{-M\delta^2/2}`$ in trace distance for each branch, negligible after multiplication by $`N^p`$.

Give the receiver the branch label and average the common phase. The [thermal converse](reliability.md) gives at least $`e^{-N\beta(v)}/2`$ before truncation. For coherent transmitters the [Gaussian observation converse](extension.md) gives at least $`r(aN/v)`$ by convexity in the signal energy and independence of the burst label. Use zero as a lower bound when $`v=0`$ for the latter. At $`Y=aN/s`$ the two terms tend to $`e^{-s}/2`$ and $`r(s)`$. Fatou's lemma with the displayed density gives both lower bounds. One burst chosen at one brightness would miss the contribution of the other scales.

## A coherent receiver without a mean assumption

Use the private random waveform and radial threshold in the [coherent calculation](extension.md). Conditional on the normalized squared noise radius $`V`$ the risk is $`R_M(\kappa N/V)`$. It converges uniformly to $`r`$ on compact subsets of positive arguments and is at most $`e^{-s/32}`$ for sufficiently large argument $`s`$. Given incident brightness $`b`$, the gamma radii and uniform angle in the [radial representation](receiver.md) imply

```math
V=(1+(1-\kappa)b)(1+O(\delta))
```

outside probability $`C e^{-cM\delta^2}`$, uniformly in $`b`$. For the cross term it suffices to bound the inner product of the two unit directions by $`\delta`$, since twice the product of the lengths is at most the sum of their squares. This multiplicative estimate requires no first moment of $`X`$.

For $`b/N`$ in any compact subinterval of the positive axis, the conditional risk is thus $`r(aN/b)+o(1)`$ uniformly. The mass of that interval is $`O(N^{-p})`$. For $`b/N\gt H`$ the scaled contribution is $`O(H^{-p})`$. Below $`b/N=l`$ for small fixed $`l`$, the risk is at most $`C e^{-cN/(1+b)}`$ plus the exponentially small exception. Its truncated expectation is bounded using the increasing function $`C e^{-cN/(1+\min(Y,lN))}`$. The scaled upper limit tends to zero with $`l`$, by the same substitution and the bound $`O(l^{-p}e^{-c'/l})`$ on the capped tail. Finally $`r(aN/b)`$ increases with $`b`$, so the main expectation is at most the one under $`Y`$. Sending $`l`$ to zero and $`H`$ to infinity proves the coherent upper bound.

For instance at $`p=1`$ the quantum error is asymptotic to $`B/(2aN)`$, whereas the [mean-only constraint](model.md) gave $`B/(2eaN)`$. The two classes of baths differ. The calculation uses the [thermal-channel bound](https://arxiv.org/abs/2002.12252) and the receivers already costed here. It does not allow the bath to know the private waveform or supply feedback during transmission.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_power_tails.py) with `python3 verification/check_power_tails.py`. Its final line ends in `OK`. The finite quadrature ends at signal-to-noise parameter 32. It illustrates the coefficient and does not certify its digits or the minimax bounds.

[Learning route](../learning/README.md) · [Project overview](../README.md)
