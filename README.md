# Quantum illumination under background bursts

**How much does an experiment need to know about the background light?** A cap on the total number of background photons preserves exponential detection reliability, even if the modes are entangled. A bound on their mean alone allows rare bursts that reduce the best guarantee to inverse signal energy.

Send $`N`$ photons across $`M`$ modes with $`N\to\infty`$ and $`N/M\to0`$. The power reflectivity $`\kappa`$ is fixed and the common phase is unknown. The same independent background enters both experiments. With no target, the signal input to the mixer is vacuum.

## A sharp coherent-state benchmark for a mean noise bound

With only a positive mean bound B, the [optimal coherent-state error](science/extension.md) is asymptotic to C B/(aN), where 0.57265 < C < 0.57268. The best coherent transmitter therefore incurs between 3.113 and 3.114 times the asymptotic quantum error. A private random waveform and heterodyne receiver attain the classical constant without knowing the burst brightness.

[Worked exercise](learning/MILESTONES.md) · [Finite check](verification/check_extension.py)

## Three regimes

Let $`X`$ be the total bath photon number divided by $`M`$ before mixing. Write $`a=\kappa/(1-\kappa)`$ and $`P_Q`$ for the optimal worst-case equal-prior quantum error.

| Information about the bath | Leading behavior |
| --- | --- |
| Hard cap $`X\le B`$ | $`-\log P_Q\sim N\log(1+a/(1+B))`$ |
| Exponential tail $`\Pr(X\ge b)\le e^{-\lambda b}`$ | $`-\log P_Q\sim 2\sqrt{\lambda aN}`$ |
| Mean only $`\mathbb E X\le B`$, positive $`B`$ | $`P_Q\sim B/(2eaN)`$ |

For the exponential tail, mixtures of coherent waves attain only half the leading negative log error. For a tail bounded by $`\exp(-\lambda b^p)`$ the quantum-to-classical ratio of negative log errors tends to

```math
4^{p/(p+1)}, \qquad p,\lambda\gt0.
```

A brighter burst hides the signal better but occurs less often. The two receivers face different worst burst sizes. This is why a factor of four at a given high brightness becomes two under an exponential tail.

## One receiver for all three

Prepare equal amplitudes for every way to distribute the photons, keeping a matching occupation record coherently in an idler. Heterodyne the return. Its direction selects one idler mode to count, and its length sets the decision threshold. The apparatus uses neither a background training run nor the tail parameters.

[Model and theorems](science/model.md) · [Proof route](science/README.md) · [Receiver](science/receiver.md) · [Classical comparison](science/coherent.md)

[Learning guide](learning/README.md) · [30 milestones](learning/MILESTONES.md) · [Related work](references/RELATED_WORK.md) · [Reader guide](llms.txt)

## When the quantum advantage survives only in the error ratio

Under a power-law bound with index $`p\gt0`$ on background brightness, both the best quantum transmitter and the best mixture of coherent transmitters have error of order $`N^{-p}`$. Coherent error divided by quantum error tends to a constant strictly greater than one, even when the mean background is unbounded. [Proof and example](science/power-tails.md)

## Reproduce the checks

Follow the [verification instructions](verification/README.md) for the two-mode beam-splitter calculation and the finite bounds. These check specific identities and constants. The proofs control the joint limit, including sequences where the number of modes per photon grows very slowly.

## Scope

The comparison charges transmitted photons. The construction also uses $`N`$ stored idler photons, ideal state preparation, coherent storage, mode matching and conditional linear optics. The optimality statement covers parallel probes with arbitrary retained systems and collective reception. The noise may correlate all the modes but must be independent of the preparation, including private randomness. Apparatus cost, transmitter feedback and a drifting target phase lie outside the guarantee.

## Which noise budget controls a hidden burst?

A combined mean and second-moment bound yields an exact three-regime quantum illumination risk, including an interval in which both moment budgets bind.

[Derivation and scope](science/two-moments.md) · [Worked example](learning/MILESTONES.md#two-moments) · [Finite check](verification/check_two_moments.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
