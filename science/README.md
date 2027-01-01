# Why the rare blocks matter

[Overview](../README.md) · [Learning route](../learning/README.md) · [Literature](../references/RELATED_WORK.md)

Imagine two optical backgrounds with the same energy budget. One shares its energy evenly across observation blocks. The other is dark most of the time and very bright on an occasional block. The second background can hide an entire transmission at once. Sending more modes during that same block need not provide independent trials against the burst.

## Reading the proof

| Question | Starting point | What the step supplies |
| --- | --- | --- |
| What can the experimenter control? | [Experiment and theorems](model.md) | Common noise under both hypotheses, private preparation, the order of limits and three distinct promises |
| How can one detector handle every promise? | [Receiver](receiver.md) | The return direction selects a count and its norm selects a threshold. A radial calculation controls arbitrary coherent bath states. |
| Can another transmitter evade a burst? | [Minimax proof](reliability.md) | A thermal branch hidden inside the uncertainty class gives a lower bound against every parallel strategy. |
| How does coherent light compare? | [Coherent benchmark](coherent.md) | Randomize the transmitted mode for achievability. Give away the received coherent amplitude for a converse. |
| Which steps can be checked at small size? | [Verification](../verification/README.md) | Two optical calculations and finite probability bounds, including the difference between a cost estimate and a proved guarantee |

## An example with no tunable brightness scale

Take power reflectivity one half and the tail promise $`\Pr(X\ge b)\le e^{-b}`$. Then $`a=1`$. For quantum illumination the leading burst cost is $`b+N/b`$. A burst near $`\sqrt N`$ has a probability cost and a conditional miss cost each near $`\sqrt N`$. Together they give negative log error near $`2\sqrt N`$.

With coherent light the corresponding cost is $`b+N/(4b)`$. The most damaging burst is now near $`\sqrt N/2`$. It need not be as bright to conceal the signal, so the noise class permits it to occur more often. The total cost is near $`\sqrt N`$. The two optimizations range over the same allowed baths. They need not select the same bath.

This is a leading-order calculation. The [finite table](../verification/README.md#reading-the-finite-size-table) shows how slowly some explicit detector bounds approach their leading terms.

## Which promise would an experiment have to justify?

A bound on average background flux could be consistent with a bright event affecting a whole block. Exponential reliability needs enough information to suppress that possibility on the signal-energy scale. For example, if the probability of exceeding some fixed brightness is at most $`e^{-cN}`$ with $`c\gt0`$, the proof of Theorem 1 gives exponential reliability by separating that event. Conversely, for classes defined solely by the stated tail bounds, if $`L\ge cN`$, any fixed $`b`$ with $`\beta(b)\lt c/2`$ must satisfy $`h(b)\ge cN/2`$.

The theory treats a specified uncertainty class. It does not infer a tail bound from a finite calibration record. Brightness drift during a block, reference leakage to the environment, and loss in idler storage each require care. Arbitrary correlations *within the independent bath* are already allowed. Feedback to the transmitter, a bath coupled to the chosen private waveform, and an unknown changing phase are separate models.

## A sharp coherent-state benchmark for a mean noise bound

With only a positive mean bound B, the [optimal coherent-state error](extension.md) is asymptotic to C B/(aN), where 0.57265 < C < 0.57268. The best coherent transmitter therefore incurs between 3.113 and 3.114 times the asymptotic quantum error. A private random waveform and heterodyne receiver attain the classical constant without knowing the burst brightness.

## [Which noise budget controls a hidden burst?](two-moments.md)

A combined mean and second-moment bound yields an exact three-regime quantum illumination risk, including an interval in which both moment budgets bind.
