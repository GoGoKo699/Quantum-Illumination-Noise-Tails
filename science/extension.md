# A sharp coherent-state benchmark for a mean noise bound

## Result and scope

Keep the [parallel illumination model](model.md). The common target phase is unknown. The incident bath is the same under both hypotheses, independent of the preparation and its private randomness. Its mean photon number per mode is at most B > 0. With fixed 0 < κ < 1 set a = κ/(1−κ). Take N → ∞ and N/M → 0 together. The coherent class allows arbitrary mixtures of multimode coherent signals with label-dependent retained states, even a perfect record of the label. The total **mean** signal energy is at most N. The receiver can use any joint measurement. Both errors have equal priors.

For a circular complex Gaussian Z with density exp(−|z|²)/π define r(s) to be the optimal equal-prior error for Z versus Z+√s exp(iΦ), where Φ is independent and uniform. Define

    C = max_(s>0) s r(s).

**Theorem.** N P_C tends to B C/a. Together with the [quantum limit](reliability.md), this gives P_C/P_Q → 2eC. In particular

    0.57265 < C < 0.57268,       3.113 < 2eC < 3.114.

This compares error probabilities. The [exponential-tail comparison](coherent.md) concerns their logarithms and uses a different scale of worst bursts. The constant here needs the unknown common phase, a sharp decision rule and control over randomized transmit energies.

## 1. A scalar decision problem

Write I₀,I₁ for modified Bessel functions. Squared radius x has density exp(−x) under absence and exp(−x−s) I₀(2√(sx)) under presence, by averaging the Gaussian density over phase. For s > 0 decide presence above t = t(s) given by

    I₀(2√(st)) = exp(s).
    2 r(s) = exp(−t) + ∫₀ᵗ exp(−x−s) I₀(2√(sx)) dx.

The likelihood ratio increases strictly from below one to infinity. Set r(0) = 1/2 by continuity. Testing at radius √s/2 instead gives error at most exp(−s/4) by the triangle inequality. Thus s r(s) has an interior maximum. Also t(s)/s → 1/4 as s grows, since ln I₀(u)/u → 1. The latter follows by bounding the phase integral by exp(u) and restricting it from below to any fixed small arc around zero.

### Why energy mixing cannot improve the scalar lower bound

We prove r is decreasing and convex. Put u = 2√(st), R = I₁(u)/I₀(u), so s = ln I₀(u) and ds/du = R. Differentiating the risk cancels the moving-boundary terms by threshold equality. The derivative of the shifted density in s is minus the x derivative of exp(−x−s)√(x/s) I₁(2√(sx)), as follows by its power series. Consequently

    −r′(s) = exp(−t) u R/(4s).

The function R/u decreases. Indeed as a ratio of power series in u²/4 its numerator and denominator have positive coefficients with ratio 1/[2(j+1)] at degree j. Cross-multiplying derivatives and pairing unequal indices proves monotonicity. Therefore s = ∫₀ᵘ R(v) dv ≥ uR/2, and t = u²/(4s) increases.

To control the remaining factor, the Bessel equation gives R′ = 1−R²−R/u, with 0 < R < 1 by the integral representation. We claim

    u ≥ 2R/(1−R⁴).

The difference starts positive since R = u/2 − u³/16 + O(u⁵). At any positive zero the derivative of the difference is 2R²(1−R²)/(1+R²)² > 0, using the equation for R′. A first crossing from above is impossible. This implies R′ ≥ (1−R²)²/2. Comparing derivatives of R²/(1−R²) and s and integrating from zero gives s ≤ R²/(1−R²). Now

    d(uR/s)/du = u [s(1−R²)−R²]/s² ≤ 0.

Both factors in −r′ are positive and nonincreasing, proving the claim.

## 2. A burst that forces the constant

Fix any s > 0. Use a product thermal bath of incident brightness b = aN/s with probability B/b, and vacuum otherwise, for N large enough. This admissible random burst is common to both hypotheses. Average the target phase uniformly, which lower bounds the worst-phase risk.

Give a hypothetical receiver the burst indicator, the transmitter label and, in the burst branch, the **resultant coherent amplitude** of the return. Indeed the incident thermal state is a Gaussian mixture of coherent amplitudes, and the mixer maps products of coherent states to products. From that classical observation one can prepare the actual return and the label-dependent retained state. The hypothetical receiver does not get the separate incident noise amplitude or target phase.

Given a label with energy E, the observed vector has independent circular Gaussian noise of variance (1−κ)b per complex component and a possible signal of squared length κE with random phase. Only the projection along the known signal direction matters, giving error r(aE/b), including the case E = 0. By convexity and monotonicity, averaging over E costs at least r(aN/b) = r(s). Dropping the other branch's error yields N P_C ≥ B s r(s)/a. Maximize over s.

## 3. A receiver with no background training sample

Draw a private Haar unit vector u in the M complex modes and send coherent amplitude √N u. Keep u. Heterodyne the collected modes to obtain Y. The [heterodyne mixing identity](receiver.md) gives the following representation under absence and presence, respectively,

    Y = G,     Y = G + √(κN) exp(iφ) u,
    G = √κ ξ + √(1−κ) w.

Here ξ is an independent standard circular Gaussian vector and w is an incident-bath heterodyne sample. Both are independent of u. The vacuum fluctuation in the signal heterodyne can absorb the fixed phase. In particular G has the same law on both hypotheses.

Compute from Y

    v̂ = ‖Y − (u†Y)u‖²/M,      ŝ = κN/v̂.

Declare presence when |u†Y|² ≥ κN t(ŝ)/ŝ. A zero denominator has probability zero for M ≥ 2 and can use the limiting threshold. The receiver uses a single waveform of energy N and the complete return. The independent direction is essential for a uniform guarantee over nonisotropic incident states.

### Conditional risk at arbitrary radii

Fix G and put v = ‖G‖²/M, s = κN/v and X = u†G/√v. Then v̂ = v(1−|X|²/M) on both hypotheses. The variable X is rotationally invariant with

    Pr(|X|² ≥ x) = (1−x/M)^(M−1),   0 ≤ x ≤ M.

This follows by normalizing independent complex Gaussians. Divide the tested amplitude by √v. Its null and alternative values are X and X+√s exp(iφ), and the decision radius is √(s t(ŝ)/ŝ). Let R_M(s) be the conditional equal-prior risk. It is independent of the fixed phase by rotational symmetry.

On every compact subinterval of positive s, R_M(s) → r(s) uniformly. To verify uniformity, take any sequence s_M converging to a positive limit s₀. The displayed tail yields X converging in law to Z and |X|²/M tending to zero in probability. The test radius converges to √t(s₀), and the limit laws assign no mass to either decision circle. Thus the risks converge to r(s₀). Compactness and continuity yield the uniform statement.

At large s, since ŝ ≥ s, the test radius lies between √s/2 and 3√s/4 by the Bessel limit and ln I₀(u) ≤ u. Either error then requires |X| ≥ √s/4. The spherical tail bounds R_M(s) by exp(−s/32) uniformly for M ≥ 2. At small s use R_M(s) ≤ 1. We conclude

    sup_(s>0) s R_M(s) ≤ C + o(1).

### Removing the vacuum contribution

The estimate on s R_M(s) alone would charge the unit heterodyne noise even to vacuum. Split at v = A with A > 1 fixed. On v ≤ A the risk is at most exp(−κN/(32A)) for large N. Elsewhere use the preceding uniform estimate. Hence

    N P_C ≤ o(1) + (C+o(1)) E[v 1_(v>A)]/κ

uniformly after taking the supremum over allowed baths on the right.

The bath's total photon-number distribution defines incident brightness b in this paragraph. The [radial heterodyne calculation](receiver.md) says ‖w‖² can be sampled conditionally as Gamma(M(1+b),1), even for a bath with number coherences. Only the radius is required because ξ is isotropic. Expanding ‖G‖², the absolute mean fluctuation of v around 1+(1−κ)b is at most

    [κ + (1−κ)√(1+b) + √(2κ(1−κ)(1+b))] / √M

conditionally on b. The first two terms use the gamma variances, the last the conditional variance of the real cross term given w. Thus the averaged fluctuation is o(1) uniformly by E b ≤ B. It follows that

    E[v 1_(v>A)] ≤ (1−κ)B + Pr(v>A) + o(1)
                 ≤ (1−κ)B + [1+(1−κ)B]/A + o(1).

Take the large-block limit before A → ∞. The upper constant is C(1−κ)B/κ = C B/a as required.

## 4. A reproducible enclosure

The [integer check](../verification/check_extension.py) uses Python's standard library. For any squared-radius threshold t the risk is

    [exp(s) + Σ_(j>k≥0) (tʲ/j!) (sᵏ/k!)] / [2 exp(s) exp(t)].

Expand the shifted density and integrate the integer-shape gamma terms to obtain the sum, equivalently the probability that an independent Poisson(t) variable exceeds a Poisson(s) variable in the missed-detection term. The numerator and denominator increase separately in t.

For s ≤ 1 and s ≥ 24 the trivial and midpoint bounds give s r(s) ≤ 1/2. On [1,24] the script upper-bounds r at each grid point by the risk of any chosen threshold. Convexity places r below the interpolating chord. If A₀,A₁ are two successive risk upper bounds at distance h, multiplying that chord by s adds at most h max(0,A₀−A₁)/4 to the larger endpoint product. For a lower bound the script brackets the optimal threshold at s = 3.4075 by the increasing Bessel series, using the lower endpoint for the numerator and upper endpoint for the denominator.

All series enclosures round positive terms outwards using integer arithmetic. Beyond term 120 the remaining sum is bounded by twice the next term, since each succeeding ratio is below 1/2 at the tested arguments. For the double sum, the omitted outer tail is multiplied by the full upper exponential for s. Floating-point arithmetic only proposes thresholds. Run `python verification/check_extension.py` to check the two stated intervals.

The [background comparison](../references/RELATED_WORK.md) concerns several illumination settings. The result here uses a parallel coherent mixture with labels, a phase-independent bath and a common unknown phase. It does not cover a correlated phase reference or a feedback transmitter.
