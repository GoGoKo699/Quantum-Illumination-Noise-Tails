# From a brightness bound to minimax error

[Theorems](model.md) · [Detector analysis](receiver.md) · [Coherent benchmark](coherent.md)

There are two different costs. At brightness $`b`$, the detector can miss with probability roughly $`e^{-N\beta(b)}`$. A burst at this brightness can have weight at most $`e^{-h(b)}`$. The proof must justify adding the costs even for discontinuous tail bounds and for a single correlated quantum bath.

## Averaging the upper bound

Use the radial representation of the detector and put $`A=N\beta(X)`$. For $`0\lt s\lt N\beta(0)`$ let $`b_s`$ solve $`N\beta(b_s)=s`$. Monotonicity and the definition of $`L`$ give

```math
\Pr(A\le s)=\Pr(X\ge b_s)\le e^{s-L}.
```

At zero the left side vanishes. For larger $`s`$ the same bound is trivial since $`L\le N\beta(0)`$. For any $`0\lt r\le1`$ integrate the distribution function up to $`L`$ and use probability one above it. This gives

```math
\begin{aligned}
\mathbb E e^{-rA}
&=\int_0^\infty r e^{-rs}\Pr(A\le s)\,ds\\
&\le (1+rL)e^{-rL}.
\end{aligned}
```

The [two conditional error bounds](receiver.md#uniform-bounds-at-every-brightness) therefore give $`-\log P_Q\ge (1-o(1))L`$ whenever $`L\to\infty`$. This proof uses no density for $`X`$ and makes no smoothness assumption on $`h`$.

## A thermal lower bound with its prefactor

Consider a product thermal bath of input brightness $`u`$. Define

```math
G=1+(1-\kappa)u,\qquad \eta=\kappa/G .
```

For either signal input the channel is pure loss of transmissivity $`\eta`$ followed by the same quantum-limited amplifier of gain $`G`$, with the phase applied at the input. This is the thermal-channel decomposition used by [Nair and Gu](../references/RELATED_WORK.md). To verify it, the composed output has signal coefficient $`\sqrt{G\eta}`$ and noise

```math
\sqrt{G(1-\eta)}\,v_1+\sqrt{G-1}\,v_2^\dagger
```

from independent vacuum modes. Dividing this noise by $`\sqrt{1-\kappa}`$ gives a canonical mode with zero mean, zero anomalous moment and occupation $`u`$. It is Gaussian, hence thermal. The construction is modewise and also applies when the signal has a reference.

A receiver supplied with the state before amplification can simulate the amplifier. Also average the unknown phase uniformly to lower bound the worst-phase risk. This removes cross terms between distinct **total** signal photon numbers. Write $`\rho_{I,n}`$ for the subnormalized idler marginal of the input block of total number $`n`$. Its trace is the input number probability.

After pure loss, the null has vacuum on the return and idler marginal $`\sum_n\rho_{I,n}`$. The alternative is block diagonal in total surviving number, since lost sectors of different number are orthogonal. Its vacuum block has idler part

```math
T=\sum_n(1-\eta)^n\rho_{I,n}
\le\sum_n\rho_{I,n}.
```

Indeed when all photons are lost, the lost port carries the original signal state with an amplitude factor depending only on the total number. Inside the vacuum sector the null dominates the alternative in positive order. Outside it the null has no support. The best pre-amplification decision therefore has error $`\mathrm{Tr}(T)/2`$. Convexity in $`n`$ and the mean energy budget imply

```math
P_{\mathrm{thermal}}\ge \tfrac12(1-\eta)^N
=\tfrac12 e^{-N\beta(u)} .
```

This bound holds for arbitrary parallel probes. The unknown common phase supplies the dephasing used for the factor one half. A fidelity bound with a smaller prefactor would establish the exponent but would lose the sharp mean-only constant.

To check the phase assumption, take vacuum noise, one unit of mean energy, reflectivity one half and a coherent input. If the phase were supplied, the two pure returns would have squared overlap $`e^{-1/2}`$. The equal-prior Helstrom error would be

```math
\tfrac12\left(1-\sqrt{1-e^{-1/2}}\right)
\simeq 0.1864 .
```

This is below the unknown-phase lower bound of one quarter. The vacuum-sector comparison uses the actual information available to the detector.

## Putting a thermal branch inside the class

An untruncated product thermal state generally violates even a simple hard cap. For any finite $`b`$ of finite cost, take

```math
\delta=(N/M)^{1/4},\qquad
u=\max\{0,b-\delta(1+b)\}.
```

Condition the thermal product at $`u`$ on total number at most $`\lfloor Mb\rfloor`$. If $`u=0`$ there is no truncation error. Otherwise the sum of $`M`$ independent geometric photon counts exceeds the cap with probability at most $`e^{-M J}`$, where

```math
J=b\log(b/u)-(1+b)\log\frac{1+b}{1+u}.
```

For one count the moment generating function is $`[1-u(e^t-1)]^{-1}`$. Substituting $`e^t=b(1+u)/(u(1+b))`$ in the exponential upper bound gives this expression. Moreover

```math
J=\int_u^b\frac{b-v}{v(1+v)}\,dv
\ge\frac{(b-u)^2}{2b(1+b)}
\ge\frac{\delta^2}{2}.
```

This uniform choice of slack also covers very small $`b`$. The trace distance to the conditioned bath is its removed probability because the states commute and conditioning rescales the retained probabilities. Neither hypothesis can change a test probability by more than this distance.

Mix that conditioned bath with vacuum, assigning the conditioned branch weight $`e^{-h(b)}`$. The same mixture goes into both hypotheses. For a positive threshold through $`b`$ the tail is at most the branch weight, and above $`b`$ it vanishes. The mixture is admissible even at jumps of $`h`$. Dropping the nonnegative vacuum-branch risk yields

```math
P_Q\ge e^{-h(b)}
\left(\tfrac12 e^{-N\beta(u)}-e^{-M\delta^2/2}\right).
```

Here $`M\delta^2/N\to\infty`$ and $`\beta(u)\le\beta(0)`$. Also $`1+u\ge(1-\delta)(1+b)`$, so concavity of the logarithm gives $`\beta(u)\le\beta(b)/(1-\delta)`$. Choose a finite $`b`$ within one unit of the infimum. The negative log of this lower bound is at most $`(L+1)/(1-\delta)+O(1)`$. Together with the upper bound this proves Theorem 1. The truncation error is paid **inside** the rare branch.

## Why the mean-only constant is sharp

Under the [mean constraint](model.md) there is no need to truncate a thermal state. Use input brightness $`aN`$ on a branch of probability $`B/(aN)`$ and vacuum otherwise for sufficiently large $`N`$. The mean is exactly $`B`$. Since $`N\beta(aN)\to1`$ the thermal bound gives

```math
\liminf N P_Q\ge\frac{B}{2ae}.
```

For the reverse bound, the receiver's bad-event and false-alarm terms are at most $`C\exp[-c R_N N/(1+X)]`$. Their expectations are $`O((1+B)/(R_N N))`$ by $`e^{-x}\le 1/(ex)`$ for positive $`x`$. This is negligible even if the mode count per photon grows arbitrarily slowly.

For $`X\le\sqrt N`$ the principal miss term is at most $`e^{-c\sqrt N}`$. Above that range $`\beta(X)\ge a/(1+X+a)`$, hence uniformly $`\beta(X)\ge(1-o(1))a/X`$. The elementary maximum

```math
\sup_{x\gt0}\frac{\exp(-D/x)}{x}=\frac{1}{eD}
```

with $`D=(1-o(1))aN`$ bounds the remaining expected miss by $`(1+o(1))B/(eaN)`$. Only the miss contributes at leading order and has prior one half. This proves the quantum part of Theorem 3. The worst branch concentrates its budget near the maximizing brightness. Most blocks in this example are vacuum.
