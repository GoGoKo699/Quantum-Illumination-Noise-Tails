# The experiment and its limits

[Science guide](README.md) · [Receiver](receiver.md) · [Reliability proof](reliability.md) · [Coherent light](coherent.md)

## A matched background

An absent reflector should leave no passive signature. Mix a signal port and a bath port, keep one output and discard the other. The collected annihilation operator in mode $`j`$ is

```math
r_j=\sqrt{\kappa}\,e^{i\phi}s_j+\sqrt{1-\kappa}\,w_j .
```

Under $`H_1`$ the signal port receives the transmitted state. Under $`H_0`$ discard the signal and feed vacuum into that port. The idler remains available in both cases. The background port receives the same state in the two cases. In particular an incident thermal bath of brightness $`b`$ contributes $`(1-\kappa)b`$ photons per collected mode under either hypothesis. Sending vacuum makes the hypotheses identical.

The known power reflectivity satisfies $`0\lt\kappa\lt1`$. A single unknown phase $`\phi`$ applies to the whole block. There is no reference correlated with that phase or with the bath. The bath is any density operator on the $`M`$ modes independent of the transmitter, its retained system and its private random seed. It may depend on the strategy. It may have entanglement across modes and coherence between photon numbers.

## Resources and risk

The transmitter prepares an arbitrary joint state of the signals and a retained system before the interaction. Its total mean signal photon number is at most the positive integer $`N`$. Reception can use any joint measurement. Randomized strategies include the preparation label in the retained system. No return is available when preparing a later signal. With equal priors define

```math
P_Q=\inf_{\text{strategy}}\ \sup_{\rho_W,\phi}
\frac{\Pr_0(\text{declare }1)+\Pr_1(\text{declare }0)}{2}.
```

The bath in the supremum belongs to the stated class. Define $`P_C`$ by restricting preparation to positive mixtures of multimode coherent signals with arbitrary label-dependent retained states, including perfect records of the labels. Only the mean of the random signal energy is constrained. The receiver remains unrestricted. A classical signal marginal alone does not imply this joint preparation condition.

Use natural logarithms throughout. Take $`N\to\infty`$ and $`N/M\to0`$ together at fixed reflectivity. In particular there is no assumption that $`N^2/M`$ vanishes. All asymptotic equivalents below have ratio tending to one.

## Theorem 1. An arbitrary tail bound

Let $`X`$ denote the outcome of measuring the total *incident* bath photon number divided by $`M`$. This defines the constraint without requiring an actual measurement. Give a nondecreasing function $`h`$ on the nonnegative axis with values from zero to positive infinity and $`h(0)=0`$. Allow every state satisfying

```math
\Pr(X\ge b)\le e^{-h(b)}\quad (b\ge0).
```

The function may change with the experiment. Define

```math
a=\frac{\kappa}{1-\kappa},\qquad
\beta(b)=\log\left(1+\frac{a}{1+b}\right),
```

```math
L=\inf_{b\ge0}\{h(b)+N\beta(b)\}.
```

Whenever $`L\to\infty`$, the [quantum negative log error](reliability.md) satisfies $`-\log P_Q\sim L`$. One [receiver](receiver.md) works without knowing $`h`$. For a hard cap, set $`h=0`$ through $`B`$ and $`h=+\infty`$ above it. Then $`L=N\beta(B)`$. The cap is on a block total, so all the energy could occupy a single mode.

## Theorem 2. The price of a burst

For $`h(b)=\lambda b^p`$ with fixed positive $`p,\lambda`$, write

```math
F(c)=(p+1)\lambda^{1/(p+1)}
\left(\frac{c aN}{p}\right)^{p/(p+1)} .
```

Then $`-\log P_Q\sim F(1)`$ and $`-\log P_C\sim F(1/4)`$. The [comparison](coherent.md) includes a private random coherent waveform and a converse even if the classical receiver learns the phase. The ratio compares negative logs at the same energy. It does not compare error probabilities directly.

## Theorem 3. A mean constraint

Replace the entire family of probability bounds by $`\mathbb E X\le B`$ for fixed $`B\gt0`$. The same quantum receiver gives the [sharp limit](reliability.md)

```math
\lim N P_Q=\frac{B}{2ea}.
```

Also $`P_C=\Theta(1/N)`$. The [sharp coherent benchmark](extension.md) gives the prefactor C B/a with 0.57265 < C < 0.57268. Applying Theorem 1 to the Markov tail would give a different admissible class and would lose the prefactor. If $`B=0`$ the bath is vacuum and the hard cap applies.

## What is optimized

Each theorem gives a guarantee uniform over an uncertainty class. The difficult baths used in the proofs can be mixtures of vacuum and very bright light shared across a block. The results do not identify every admissible bath with a thermal one. A promise of independent modes, a fixed thermal marginal at every site, or a side channel that reveals the realized noise could change the answer.
