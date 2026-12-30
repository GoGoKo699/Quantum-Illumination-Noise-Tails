# From an optical mode to a rare burst

[Thirty questions](MILESTONES.md) · [Main results](../README.md) · [Full arguments](../science/README.md)

The [milestone map](MILESTONES.md) organizes the material into ten questions about the experiment and twenty about the argument. The worked examples here connect those questions to one review.

## What to read

Use Christian Weedbrook and colleagues, [*Gaussian Quantum Information*, arXiv:1110.3234v1](https://arxiv.org/pdf/1110.3234v1), published in *Reviews of Modern Physics* **84**, 621 (2012). Section numbers follow the linked version. Start with Figure 4 in Section V.G. Follow the signal through the unknown channel and trace the idler line that bypasses it. The final box must guess which experiment was run.

| Questions | Review sections | Step into this project |
| --- | --- | --- |
| M01–M05 | II.B.1–2, II.B.6–7 and II.E.2,4 | Replace a collection of squeezed pairs by its fixed-total component. Keep the two different kinds of measurement record. |
| M06–M10 | III.A, V.B and V.G | Start with equal prior probabilities. Then ask which joint background makes the decision hardest. |
| M11–M19 | II.B.7 and II.E.2 | Condition a number-state expansion on a complex observation. This takes the calculation beyond Gaussian covariance matrices. |
| M20–M25 | V.B and III.A | Give the receiver a cleaner state, then find an allowed background for which even that receiver makes mistakes. |
| M26–M30 | II.B.2, II.B.6 and V.G | Compare coherent signals under the same uncertainty, optimizing the burst size separately in each case. |

## Translate the symbols

In the review, $`\bar n`$ is a thermal mean and $`\alpha`$ is a complex coherent amplitude. Here $`b`$ measures incident background photons per mode for a whole block. If the incident bath is thermal with mean $`b`$ per mode, the mean contributed to the return is $`(1-\kappa)b`$. The coefficient multiplying signal **amplitude** is $`\sqrt\kappa`$. A coherent signal vector has mean energy $`\Vert\alpha\Vert^2`$ in photon units.

The review's number of idlers and our cost $`L`$ play different roles. We use $`M`$ idler modes in the construction, while $`L`$ is a negative log error scale. The variable $`N`$ counts transmitted photons for the fixed-number probe. It is a mean budget in the converse.

## Work through a pair of modes

Two identical squeezed pairs have amplitudes proportional to the same power of a squeezing parameter whenever their total is the same. Measuring a signal total of two leaves three paired labels with equal amplitude. Writing only the idler after a virtual signal heterodyne $`(v_1,v_2)`$, its amplitudes in the order 20, 11, 02 are proportional to

```math
\bar v_1^2,\qquad \sqrt{2}\,\bar v_1\bar v_2,\qquad \bar v_2^2 .
```

These are precisely the coefficients of two photons sharing the direction $`\bar v`$. Counting in direction $`\bar z`$ sends each photon to the counted port with the squared overlap of those directions. If the overlap squared is one half, the probabilities of counts zero, one and two are one quarter, one half and one quarter. Under absence, an unrelated direction instead sees the maximally mixed idler, with all three probabilities equal to one third.

As a check on normalization, the heterodyne outcome of one vacuum mode has density $`e^{-|z|^2}/\pi`$ with respect to ordinary area in the complex plane. Its mean squared radius is one, even though a photon counter reports zero. Summing over many modes explains the vacuum subtraction in the [threshold](../science/receiver.md#measure-and-decide). The proof's virtual signal record is never available in the laboratory.

## From a fixed temperature to a promise

Try an exponential tail and power reflectivity one half. A burst of brightness $`b`$ can occur with weight at most $`e^{-b}`$. Conditional on such a bright burst, the leading quantum miss cost is $`N/b`$. The combined cost obeys

```math
b+\frac{N}{b}-2\sqrt N
=\frac{(b-\sqrt N)^2}{b}.
```

The square identifies the most troublesome brightness. The [upper bound](../science/reliability.md#averaging-the-upper-bound) shows why a continuum of possible bursts cannot change this leading cost. The [lower bound](../science/reliability.md#putting-a-thermal-branch-inside-the-class) constructs a physical bath close enough to that brightness. Both steps are needed to pass from a calculation at one brightness to an optimal guarantee.

Finally, take away the tail promise. One burst of brightness $`BN`$ with probability $`1/N`$ can consume the entire mean budget $`B`$. Read the [mean-only argument](../science/reliability.md#why-the-mean-only-constant-is-sharp) to see where the equal prior contributes its factor of one half. The review supplies the optical language. The fixed-number receiver, uniform probability estimates and optimization over allowed backgrounds are developed in the linked proofs.

## When the quantum advantage survives only in the error ratio

At tail index one, put brightness on every admissible scale. Compare the integral of missed returns against a single rare bright pulse. Which part of the coherent observation still carries an unknown phase?

[Work through the argument](../science/power-tails.md) · [Check a finite case](../verification/check_power_tails.py)
