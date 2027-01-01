# Thirty questions about detecting a weak reflection

[Learning guide](README.md) · [Main results](../README.md) · [Experiment and theorems](../science/model.md)

The first ten questions build the background from a single optical mode to a complete detection experiment. The next twenty follow the research argument from one photon count to a comparison of two strategies across whole families of noise. This longer second phase gives separate attention to building a receiver and proving how well any receiver could do.

Section numbers for the review refer to Weedbrook et al., [Gaussian Quantum Information, version 1](https://arxiv.org/pdf/1110.3234v1). Each question names the earlier ideas it uses. Try answering it before following the link to the proof.

## Phase 1. Background and preliminaries

### M01. What can a detector count in one mode?

Start with the vacuum and the one-photon state in review §II.B.1. Draw the three ways two photons can occupy two modes. These pictures give the labels for the [paired occupation records](../science/receiver.md#prepare-the-whole-fixed-number-space).

### M02. How much does a mean photon number tell us?

Use M01 and review §§II.B.1–2 to compare a number state, a coherent state and a thermal state with mean one. Find the vacuum probability for each. This explains why a [constraint on average energy](../science/model.md#resources-and-risk) leaves room for very different preparations.

### M03. Which light reaches the receiver?

Using M02 and review §II.B.6, follow a signal and a thermal background through a beam splitter. Replace the signal by vacuum and check how much background still arrives. This is the control experiment in the [matched model](../science/model.md#a-matched-background).

### M04. Why keep an idler?

Combine M01 and M03 with the two-mode squeezed state in review §II.B.7. Trace out one partner, then compare the remaining photon statistics with the joint counts. The distinction explains how a [retained optical system](../science/receiver.md#prepare-the-whole-fixed-number-space) can reveal a correlation invisible in either arm alone.

### M05. What does each measurement report?

From M02 and M04 and review §§II.E.2 and II.E.4, sketch a complex heterodyne sample and an integer photon count for vacuum. Explain why only the former fluctuates. The [decision rule](../science/receiver.md#measure-and-decide) uses both kinds of record.

### M06. How do two possible mistakes become one error probability?

Use M03, M05 and review §III.A to distinguish a false alarm from a miss. Average them for equally likely hypotheses and check the risk of always declaring absence. This supplies the [baseline for every receiver](../science/model.md#resources-and-risk).

### M07. What can the transmitter know before sending light?

With M04 and M06, draw the signal, bath, idler and private preparation record. Mark the parts available at the final measurement. Use review §§V.B and V.G to place the channel in a detection experiment. The [independence assumption](../science/model.md#a-matched-background) will matter when choosing a private waveform.

### M08. How can the background obey a promise for the whole block?

Use M02 and M07 to compare two baths with the same total photon number, one spread across many modes and one concentrated in a single mode. Then mix a bright block with vacuum. Identify which [cap, tail or mean promises](../science/model.md) survive the change.

### M09. How dilute must the transmitted light be?

Starting from M01 and M08, let the mode count equal the photon budget times its rounded-up natural logarithm. Check that photons per mode vanish while the squared budget divided by the mode count grows. This example tests the [joint limit](../science/model.md#resources-and-risk) behind the proofs.

### M10. What would prove that a receiver is optimal?

Combine M06–M09. Explain why one strategy must work for every allowed bath, while a single difficult bath can bound the performance of every strategy. Compare matching the leading negative logarithm with matching the error itself. This distinction separates the [three claims](../science/model.md#what-is-optimized).

## Phase 2. Research narrative and innovations

### M11. How can a source pair every allowed occupation pattern?

Use M01, M04 and M09 to expand two identical squeezed pairs and condition on two signal photons in total. Check that the three paired records have equal amplitudes. Explain which information a [total-number measurement](../science/receiver.md#prepare-the-whole-fixed-number-space) must preserve and which preparation costs the theorem charges.

### M12. How can one return record serve two purposes?

From M05 and M11, split the heterodyne vector into its direction and length. Identify the conjugate idler direction to count, then predict how a longer record changes the threshold. This reconstructs the [receiver](../science/receiver.md#measure-and-decide) without a separate background measurement.

### M13. Why can a single idler photon be too little evidence?

Use M09 and M12. Under absence, count the occupations with at least a chosen number of photons in one mode by first setting those photons aside. For a mode count equal to the squared budget, compare the [one-count false alarm](../science/receiver.md#null-count) with an exponentially small target.

### M14. Why may a proof measure the discarded output?

Combine M03, M05 and M12. Imagine heterodyning both beam-splitter outputs and forgetting one result. Explain why the kept statistics agree with the experiment. Undoing the mixer on paper gives the [two independent input samples](../science/receiver.md#why-an-arbitrary-bath-reduces-to-a-radius) used below.

### M15. Where does the binomial count come from?

Use M11 and M14 to condition the idler on the signal input sample. Expand its common photon direction along the counted mode and the orthogonal complement. Identify the squared overlap that becomes the [success probability](../science/receiver.md#why-an-arbitrary-bath-reduces-to-a-radius) for each photon.

### M16. How can the same calculation handle an entangled bath?

From M08, M14 and M15, first fix the bath sample and rotate the uniform signal direction. Then integrate the bath angles and sum the squared coordinate radii. Explain why the [resulting radius law](../science/receiver.md#why-an-arbitrary-bath-reduces-to-a-radius) describes this receiver even when the original bath has coherence between photon numbers.

### M17. Can a very bright burst spoil the brightness estimate?

Use M09 and M16 to separate fluctuations in each radius from the cross term between the two input samples. Compare the [probability of a large fluctuation](../science/receiver.md#uniform-bounds-at-every-brightness) with the miss probability at the same brightness. This comparison must hold even as the burst grows with the budget.

### M18. How does the threshold control both errors?

Combine M13, M15 and M17. Bound a miss by testing an exponentially decreasing function of the count. Explain why the largest missed count is one below the threshold, including when the threshold is one. This detail keeps the [leading miss coefficient](../science/receiver.md#uniform-bounds-at-every-brightness) intact.

### M19. How do we average over a tail with jumps?

Use M08 and M18 to turn a small conditional detection cost into a large-brightness event. Integrate its probability and check the argument on a bath with just two possible intensities. This [distribution-function calculation](../science/reliability.md#averaging-the-upper-bound) proves a guarantee without assuming a smooth density.

### M20. Why give a hypothetical receiver a cleaner return?

Revisit M03, M07 and M10. Factor a thermal channel into pure loss followed by amplification. Check the signal coefficient and the average noise, then explain how a receiver with the intermediate state could simulate the final one. This establishes the direction of the [thermal lower bound](../science/reliability.md#a-thermal-lower-bound-with-its-prefactor).

### M21. What is left when all transmitted photons are lost?

Use M04, M06 and M20. Average over the unknown common phase and identify which coherences survive within each total number. Compare the two idler operators on the vacuum return. Recover the [factor of one half](../science/reliability.md#a-thermal-lower-bound-with-its-prefactor) and explain how convexity covers random input energies.

### M22. How can a thermal example obey a strict cap?

Use M08 and M21 to identify the forbidden tail of an ordinary thermal bath. Lower its mean slightly and condition on the allowed total. Compare the removed probability with the detection error before mixing in vacuum. This places the [truncation cost](../science/reliability.md#putting-a-thermal-branch-inside-the-class) inside the rare branch.

### M23. Which brightness sets the worst error?

Join M19 and M22. Add the cost of a burst to the cost of missing the reflection during that burst. Explain how a brightness close to the infimum gives a matching example even if no minimum exists. For a [hard cap](../science/model.md#theorem-1-an-arbitrary-tail-bound), locate the worst allowed brightness.

### M24. What changes if only the mean is known?

Using M08, M21 and M23, build a bath that spends its entire mean budget on increasingly rare blocks whose brightness grows in proportion to the transmitted energy. Check its mean and the miss probability on that branch. This explains the [inverse-energy lower bound](../science/reliability.md#why-the-mean-only-constant-is-sharp).

### M25. Why does the exact coefficient survive averaging?

From M18 and M24, split the brightness range at the square root of the photon budget. In the brighter range maximize the miss bound per unit of background energy. Track the prior weight and the false alarm separately to recover the [sharp quantum constant](../science/reliability.md#why-the-mean-only-constant-is-sharp).

### M26. What can a private coherent waveform achieve?

Return to M02, M05 and M07. Pick a random direction, retain its label and combine the return into the matching mode. Draw the half-displacement threshold in the complex plane. Show why either error needs a [large noise amplitude](../science/coherent.md#a-private-random-waveform) even with unknown signal phase.

### M27. Why does rotating the waveform protect a single mode?

Combine M01, M08 and M26. Average the bath over passive rotations at fixed total number, then count occupations of the selected mode. Compare successive probabilities with those of a thermal mode. The [bounded comparison factor](../science/coherent.md#a-single-selected-mode) controls a concentrated bath as well as a diffuse one.

### M28. Could a better detector rescue the coherent strategy?

Using M06, M10 and M26, give the receiver the label, phase and total received coherent amplitude in a thermal mixture. Reduce the decision to a real Gaussian test. Check why convexity in signal energy extends this [high-brightness lower bound](../science/coherent.md#matching-the-high-brightness-constant) to randomized waveforms.

### M29. Why do the two strategies face different worst bursts?

Combine M23, M27 and M28. Balance the increasing rarity cost against the decreasing detection cost for a power of the brightness in the tail exponent. Locate the [two minimizing brightnesses](../science/coherent.md#optimizing-over-burst-brightness) and check that both grow while remaining small compared with the signal budget.

### M30. What should an experimenter expect from a background guarantee?

Use M10, M23, M25 and M29 to reconstruct the [three regimes](../README.md#three-regimes). Explain why an exponential tail gives a factor of two in negative log error, why the mean alone gives inverse-energy error, and why the [mean-only constant](../science/extension.md) leaves the [fixed-cap optimum](../science/coherent.md#which-advantage-survives) open. Finish by naming the [storage and phase assumptions](../README.md#scope) behind those predictions.

Return to the [learning guide](README.md) for the route from the review to the full proofs.

## Apply the final milestone

**Separate phase averaging from noise revelation.** In the bright thermal burst, knowing the signal label and the total returned amplitude leaves a circular Gaussian shift of unknown phase. Show that the likelihood ratio for squared radius x is exp(−s) I₀(2√(sx)) by integrating the phase. Revealing the incident noise separately would instead allow exact subtraction and could remove the intended obstruction.

[Full derivation](../science/extension.md) · [Overview](../README.md)

<a name="two-moments"></a>

## Which noise budget controls a hidden burst?

If τ is 1/4, is a burst at brightness aNτ the most damaging choice for the two moment limits? Compare the alternative aN/2.

**Solution.** A burst at aNτ spends the entire mean and contributes normalized error 2 exp(−4). A burst at aN/2 can spend only half the mean, yet contributes exp(−2)/2. The second number is larger because the stronger burst conceals the signal much more effectively.

[Full argument](../science/two-moments.md) · [Check the calculation](../verification/check_two_moments.py)
