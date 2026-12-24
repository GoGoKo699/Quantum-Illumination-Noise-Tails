# The coherent benchmark and the burst scale

[Theorems](model.md) · [Quantum proof](reliability.md) · [Checks](../verification/README.md)

## A private random waveform

Choose a uniform complex unit vector $`u`$ in $`M`$ modes, retain its classical description and transmit the coherent amplitude $`\sqrt N u`$. Rotate the return to collect the matched mode and heterodyne just that mode. Decide presence when its modulus reaches $`\sqrt{\kappa N}/2`$. Under absence the sample contains only noise. Under presence it is displaced by $`e^{i\phi}\sqrt{\kappa N}`$. Either error requires noise modulus at least half the displacement, by the triangle inequality.

The random direction is private and fresh for this block. An adversary who learned the actual direction could concentrate the bath into it. Only the distribution of the direction is public. The energy of each coherent preparation is a mean, as allowed in the [comparison class](model.md).

### A single selected mode

Complete the direction to a Haar random passive mixer. Averaging its action on the bath makes it uniform in each total photon-number sector, with weights given by the original number probabilities. To see why, the average commutes with all passive transformations. Independent phase rotations make it diagonal in the occupation basis. Its commutator with infinitesimal two-mode rotations then forces equal diagonal entries for occupations joined by moving one photon. Every pair of occupations at fixed total is connected by such moves. This argument applies on each finite sector, and overall phase rotations remove inter-sector terms.

For total $`l=Mb`$, the probability of finding $`j`$ incident bath photons in the selected mode is

```math
p_j=\frac{D_{M-1,l-j}}{D_{M,l}},\qquad
0\le j\le l .
```

For $`M\gt2`$, consecutive probabilities obey

```math
\frac{p_{j+1}}{p_j}=\frac{l-j}{l-j+M-2}
\le\frac{l}{l+M-2}.
```

Also $`p_0=(M-1)/(M+l-1)`$. Thus as positive operators the selected state is bounded by $`(M-1)/(M-2)`$ times a thermal state of mean $`l/(M-2)`$, including the vacuum case. This single-mode comparison avoids a prefactor growing with the total energy. It is applied after rotating the **signal** into the same known mode, so its displacement no longer depends on the private draw.

Loss, displacement and any measurement preserve the probability bound. An attenuated thermal state of mean $`\mu`$ gives a circular complex Gaussian heterodyne result with mean squared modulus $`1+\mu`$. Its squared modulus is exponential. Both conditional errors are therefore bounded by

```math
\frac{M-1}{M-2}\exp[-N g_M(b)],\qquad
g_M(b)=\frac{\kappa}{4[1+(1-\kappa)b M/(M-2)]}.
```

For the mean-only class use $`e^{-x}\le1/(ex)`$. Averaging gives order at most $`(1+B)/N`$. Since $`P_C\ge P_Q`$, the quantum lower bound proves the classical order in Theorem 3 for fixed positive $`B`$.

## Matching the high-brightness constant

First consider a thermal product of incident brightness $`v\gt0`$. Grant the receiver the preparation label and the true phase. Conditioned on a transmitted amplitude $`\alpha`$, the two states are mixtures of coherent returns. The mixing distributions are complex Gaussians of common variance $`\mu=(1-\kappa)v`$ per mode with means zero and $`e^{i\phi}\sqrt\kappa\,\alpha`$. This follows by using the coherent-state mixture of thermal light and the passive transformation of coherent inputs.

Go further and supply the classical vector of **total received amplitudes** in that mixture. A receiver can simulate the actual return by preparing the indicated coherent state. The vector does not separately reveal which part was noise. Projecting onto the real displacement direction gives a real Gaussian test of variance $`\mu/2`$ and distance $`\sqrt\kappa\Vert\alpha\Vert`$. With $`\Phi`$ the standard normal distribution function its error is

```math
\Phi\left(-\sqrt{\frac{\kappa\Vert\alpha\Vert^2}{2\mu}}\right).
```

This is convex and decreasing in energy. Its derivative at positive energy is a negative constant times an inverse square root times a decaying exponential. Jensen's inequality allows replacement by the budget $`N`$ in a lower bound even for unbounded randomized energies. When $`N/v\to\infty`$, the negative log of this lower bound is

```math
\frac{aN}{4v}+O(\log(2+N/v)).
```

For instance, integration of the normal density from $`x`$ to $`x+1/x`$ and the usual Gaussian upper tail give the logarithmic remainder for $`x\ge1`$. This argument only needs the hot, growing-brightness regime. It does not identify the exact classical coefficient at a fixed hard cap.

For a useful check, fix the cap at a positive $`B`$. The coherent heterodyne rate gives a lower bound on the achievable negative log error per photon, and applying the Gaussian comparison to a thermal state truncated just below the cap gives an upper bound. More precisely, for $`E_N=-\log(P_C)/N`$ under that cap,

```math
\frac{\kappa}{4[1+(1-\kappa)B]}
\le\liminf E_N\le\limsup E_N\le\frac{a}{4B}.
```

The truncation cost is negligible by the same estimate as in the quantum proof. Taking the high-brightness limit after the dilute limit makes both bounds asymptotic to $`a/(4B)`$, while $`\beta(B)\sim a/B`$. Thus the hard-cap comparison recovers the factor of four in this order of limits.

## Optimizing over burst brightness

Let $`h(b)=\lambda b^p`$ with fixed $`p,\lambda\gt0`$. For $`c\gt0`$ minimize the sum of a burst cost and a conditional detection cost,

```math
\lambda b^p+\frac{caN}{b},\qquad
b_*=\left(\frac{caN}{p\lambda}\right)^{1/(p+1)}.
```

The derivative changes sign once at $`b_*`$. The minimum is $`F(c)`$ from [Theorem 2](model.md). The same leading minimum holds for the actual quantum rate $`N\beta(b)`$ with $`c=1`$ and for the coherent upper error bound with $`N g_M(b)`$ and $`c=1/4`$. Both rates per photon are uniformly comparable to $`1/(1+b)`$ for large $`M`$. The trial point $`b_*`$ costs order $`N^{p/(p+1)}`$. Spending at most twice that amount on each nonnegative term forces $`b`$ between constant multiples of $`N^{1/(p+1)}`$. There the relative errors in replacing the rates by $`ca/b`$ vanish uniformly.

The quantum result now follows from Theorem 1. For coherent achievability apply the [distribution-function integral](reliability.md#averaging-the-upper-bound) to $`N g_M(X)`$ in place of $`N\beta(X)`$. Its monotonicity gives the same argument. The bounded prefactor does not affect the leading cost.

For the classical converse choose $`b=b_*`$ with $`c=1/4`$. Use the [truncated thermal mixture](reliability.md#putting-a-thermal-branch-inside-the-class) with $`v=b-\delta(1+b)`$, positive for sufficiently large $`N`$. The cost of its weight is $`\lambda b^p`$. Apply the Gaussian lower bound to the unconditioned thermal branch, then subtract at most $`\exp(-M\delta^2/2)`$ for conditioning. This subtraction is negligible relative to the Gaussian tail because $`v\sim b`$ and $`M\delta^2/N\to\infty`$. The total cost is at most $`(1+o(1))F(1/4)`$. Both bounds match.

## Which advantage survives?

The negative log error ratio tends to $`4^{p/(p+1)}`$. A fixed thermal background and a random block burst are different physical promises. Under an exponential tail the unfavorable brightness is twice as large for the quantum strategy as for the coherent one. The additional brightness and its lower probability together reduce the ratio to two. For $`p=2`$ it is about 2.52. These are asymptotic ratios at fixed $`p`$. Taking a limit of that formula as $`p`$ grows is not a proof of a fixed-cap classical optimum.
