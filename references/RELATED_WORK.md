# Related work and attribution

[Science guide](../science/README.md) · [Bibliography](bibliography.bib) · [Learning guide](../learning/README.md)

## The thermal benchmark

[Tan et al.](https://arxiv.org/abs/0810.0534) derived the bright thermal, weak-reflection illumination advantage for Gaussian probes. The familiar factor of four concerns the error exponent in that regime. [Nair and Gu](https://arxiv.org/pdf/2002.12252) give a transmitter-independent lower bound at fixed returned thermal brightness in Eqs. (10)–(13). With incident brightness $`b`$ their return noise parameter is $`(1-\kappa)b`$. The [coefficient](../science/model.md) $`\beta(b)`$ is the corresponding thermal coefficient.

Our [converse](../science/reliability.md) uses their loss–amplifier decomposition. Averaging the common phase makes it possible to calculate the pre-amplifier vacuum-sector error directly. We need its prefactor for the mean-only result. Conditioning a slightly colder thermal product on its total occupation and mixing it with vacuum gives a bath satisfying the whole tail promise.

## Receiver ingredients

[Pannu, Helmy and El Gamal](https://arxiv.org/html/2407.08005v1) use a single-photon Bell state. Their Eq. (2) assumes independent identically distributed photon-number-diagonal background modes. [Shapiro](https://arxiv.org/html/2409.08574v2) analyzes the finite-dimensional repeated Bell scheme for thermal modes. See Eqs. (2)–(10) for the channel and limiting comparison. Agreement with a thermal bound in an infinite-dimensional trial does not establish a guarantee against one burst shared by all trials.

[Shi, Zhang and Zhuang](https://arxiv.org/abs/2207.06609) developed correlation conversion by return heterodyne and passive optics. [Chen and Zhuang](https://arxiv.org/html/2212.08190v1), Sections III–IV and Appendix D, derive a conditional displaced thermal state and single-mode counting for a random common phase. The optical alignment principle is inherited. Here we project the source onto a fixed total photon number. The [conditional count](../science/receiver.md) becomes binomial in a random overlap, which permits a norm-dependent threshold. The radius argument works directly on the joint bath.

[Lopaeva et al.](https://arxiv.org/abs/1303.4304) demonstrate robustness experimentally with photon-number correlations. Our ideal collective source and memory assumptions differ from the hardware and statistics of that experiment.

## Where the uncertainty sits

- [Zhuang, Zhang and Shapiro](https://arxiv.org/abs/1706.05561) and Nair and Gu (Appendix A) analyze weak returns from a fading reflector. We keep the reflectivity fixed. A large realization of incident noise can itself produce subexponential reliability.
- [Shiraiwa and Kukita](https://arxiv.org/abs/2608.13997) study an unknown return phase with independent identical measurements. Our count combines the whole idler after processing all returns.
- [Nötzel and Seitz](https://arxiv.org/abs/2507.18259) study data transmission under semiclassical injection at a beam splitter. The common feature is an uncertain second input port. The objective here is a binary decision under a photon-number tail constraint allowing quantum correlations in that port.

## Related detection problems

[Quantum Illumination Feedback](https://github.com/GoGoKo699/Quantum-Illumination-Feedback/tree/2b47472b7930168b5aab53f040c6730a4bbb4cf9/science) analyzes a phase update between separate optical amplifier measurements. We use its broad classical preparation convention with randomized energies. The [coherent converse here](../science/coherent.md) uses a different proof tailored to bright bursts.

[Quantum Illumination Memory Calibration](https://github.com/GoGoKo699/Quantum-Illumination-Memory-Calibration/tree/dedcc93ef56ea8a6f92a6f11aa4edff6b9276f96/science) uses an internal idler reference to handle unknown Gaussian storage noise. Its conditional Gaussian formulas assume a thermal return model. Here storage is ideal and the uncertainty is in the incident multimode bath.

The specific claim is simultaneous dilute-limit reliability over an entire background class, with a receiver independent of the tail, a matching class of difficult baths and an optimized coherent comparison for Weibull tails. The comparisons above concern these hypotheses and do not establish exhaustive priority.
