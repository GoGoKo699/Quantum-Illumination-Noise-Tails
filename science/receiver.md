# A photon count that adapts to the background

[Experiment](model.md) · [Reliability proof](reliability.md) · [Finite checks](../verification/README.md)

## Prepare the whole fixed-number space

Write $`D_{M,n}=\binom{M+n-1}{n}`$ for the number of ways to place $`n`$ indistinguishable photons in $`M`$ modes. Prepare

```math
|\Psi\rangle=\frac{1}{\sqrt{D_{M,N}}}
\sum_{\sum_j n_j=N}|\mathbf n\rangle_S|\mathbf n\rangle_I .
```

Each marginal is maximally mixed on its fixed-number space. The sum includes repeated occupations. For two photons in two modes the paired records are 20, 11 and 02, with equal amplitudes. Keeping just 11 would remove all entanglement in this example. Dilute mean occupation alone does not justify discarding collisions.

One ideal preparation starts with a product of identical two-mode squeezed vacua, one per mode pair, with mean $`N/M`$ per signal mode. Measure only the total signal number without destroying the photons. All components with the requested total have equal amplitude. A successful preparation has probability

```math
D_{M,N}\left(\frac{M}{M+N}\right)^M
\left(\frac{N}{M+N}\right)^N .
```

Stirling's formula gives order $`N^{-1/2}`$ in the stated limit. Prepare before transmission and discard failed preparations locally. This route requires a collective nondemolition measurement and order $`\sqrt N`$ attempts on average. The theorem charges transmitted energy and presumes ideal storage. It makes no claim that the source overhead is negligible.

## Measure and decide

Heterodyne all returns to obtain $`z\in\mathbb C^M`$. In our convention vacuum gives one unit of mean squared modulus per complex sample. Use the passive idler combiner with first row $`z^T/\Vert z\Vert`$ and count photons $`K`$ at that output. Equivalently, the selected one-particle ket points along $`\bar z`$. A sequence of at most $`M-1`$ two-mode rotations with phases can concentrate this direction. The zero vector has probability zero.

For $`M\ge2`$ compute

```math
y=\frac{\Vert z\Vert^2}{M},\qquad
\widehat b=\max\left\{0,\frac{y-1}{1-\kappa}\right\},
```

```math
d=\log\frac{M+N-1}{N},\qquad
t=\left\lceil\frac{N\beta(\widehat b)}{\sqrt d}\right\rceil .
```

Declare presence exactly when $`K\ge t`$. Here $`\beta`$ is the decreasing rate in [Theorem 1](model.md). A large return norm suggests a bright background. It then takes fewer correlated idler photons to trigger the test. The length estimate need only be accurate on a relative scale including the vacuum unit. No individual mode temperature is inferred.

## Null count

Under absence the idler is independent of the return and invariant under passive optics. Counting compositions with at least $`t`$ photons in the chosen mode gives, conditionally on any nonzero record,

```math
\Pr_0(K\ge t\mid z)
=\frac{D_{M,N-t}}{D_{M,N}}
=\prod_{j=0}^{t-1}\frac{N-j}{M+N-1-j}
\le e^{-dt}.
```

Use probability zero when $`t\gt N`$. A fixed one-count threshold would have false alarm $`N/(M+N-1)`$. For example, at $`M=N^2`$ this is only inverse linear even with a hard energy cap. At $`M=N\lceil\log N\rceil`$ even the product of the average error and the budget would diverge for this fixed trigger, since false alarms alone contribute at least $`N^2/[2(M+N-1)]`$ to that product.

## Why an arbitrary bath reduces to a radius

The heterodyne density of a state $`\rho`$ is $`\langle v|\rho|v\rangle/\pi^M`$ in coherent-state notation. In a proof one can heterodyne the unobserved mixer output and discard the answer. Completeness of the coherent-state measurement leaves the state of the retained systems unchanged. Passive mode mixing takes a product coherent ket to the ket with its amplitudes mixed by the same unitary. Changing variables back through that unitary has Jacobian one. Thus one can instead draw independent input heterodynes $`v,w`$ and use

```math
z=\sqrt{\kappa}\,e^{i\phi}v+\sqrt{1-\kappa}\,w .
```

Under presence, contracting the signal with a coherent bra gives occupation amplitudes proportional to $`\prod_j\bar v_j^{n_j}/\sqrt{n_j!}`$. The multinomial identity gives a squared norm proportional to $`e^{-\Vert v\Vert^2}\Vert v\Vert^{2N}/N!`$. Hence the signal direction $`u=v/\Vert v\Vert`$ is uniform on the complex unit sphere, independent of its radius, with

```math
\Vert v\Vert^2\sim\mathrm{Gamma}(M+N,1).
```

The conditional idler is the normalized state of $`N`$ photons all in direction $`\bar u`$. Expansion in the counted mode and its orthogonal complement gives the exact law

```math
K\mid v,w\sim\mathrm{Bin}(N,q),\qquad
q=\frac{|u^\dagger z|^2}{\Vert z\Vert^2}.
```

Under absence, $`v`$ is a vacuum heterodyne with squared radius of shape $`M`$, and the separate null law above applies.

For **either** hypothesis the joint law needed by the decision depends on the bath sample only through $`\Vert w\Vert`$. This follows by rotating the uniform signal direction for each fixed $`w`$. To integrate that radius, expand the bath coherent-state density in occupation vectors. Independent angular phase integrations kill all off-diagonal terms. Given a diagonal term of occupation $`\mathbf l`$, the squared coordinate radii have independent unit-scale gamma laws of shapes $`1+l_j`$. Their sum has shape $`M+\sum_j l_j`$. Consequently we may draw $`b=X`$ from the bath number law and then

```math
\Vert w\Vert^2\mid b\sim\mathrm{Gamma}(M(1+b),1).
```

This is an exact representation of the receiver statistics. It does not assert a classical decomposition of the input bath or require measuring its photon number. The phase of the overlap with $`u`$ is uniform, so the error is independent of the common target phase.

## Uniform bounds at every brightness

Use $`\delta=(N/M)^{1/4}`$. Constants below may depend on the fixed reflectivity. Outside probability at most $`C e^{-c M\delta^2}`$ both squared radii are within relative $`\delta`$ of their means. Indeed the unit-scale gamma moment generating function of shape $`r`$ is $`(1-s)^{-r}`$. Optimizing the exponential Markov bounds gives rates $`r(\delta-\log(1+\delta))`$ and $`r(-\delta-\log(1-\delta))`$.

The squared overlap of a uniform complex unit vector with a fixed direction has tail $`(1-x)^{M-1}`$ on the unit interval. Normalize independent complex Gaussians and divide the first exponential intensity by their sum to see this. Also impose $`|u^\dagger w|\le\delta\sqrt M`$. Combining the three bounds, the probability that any condition fails at brightness $`b`$ is at most

```math
C\exp\left(-\frac{c M\delta^2}{1+b}\right).
```

Here and below conditioning on brightness refers to the radial representation. On the good event the cross term in $`y`$ is of order $`\delta`$, and the signal energy correction $`N/M`$ is smaller. Thus, uniformly for all $`b\ge0`$,

```math
y=[1+(1-\kappa)b](1+O(\delta)),\qquad
1+\widehat b=(1+b)(1+O(\delta)).
```

The second statement includes clipping near zero. The logarithm in $`\beta`$ is concave with value zero at zero argument of $`\log(1+x)`$, so $`\beta(\widehat b)=(1+O(\delta))\beta(b)`$. Under presence, the parallel amplitude satisfies $`|u^\dagger z|/\sqrt M=\sqrt\kappa+O(\delta)`$. It follows that

```math
q=(1+O(\delta))q_b,\qquad
q_b=\frac{\kappa}{1+(1-\kappa)b},\qquad
-\log(1-q_b)=\beta(b).
```

The last logarithm has bounded derivative on the relevant range since $`\kappa\lt1`$ is fixed. Also $`\beta(b)`$ lies between two positive constant multiples of $`1/(1+b)`$.

For the miss, put $`s=\log(d)/4`$ once $`d\gt1`$. Markov's inequality applied to $`e^{-sK}`$ gives

```math
\Pr(K\lt t\mid v,w)
\le e^{s(t-1)}(1-q+qe^{-s})^N .
```

Crucially $`t-1\lt N\beta(\widehat b)/\sqrt d`$, even when $`t=1`$. The logarithm of the second factor is at most $`-N\beta(b)+O(N\beta(b)(\delta+e^{-s}))`$ by the preceding bounds. Since $`s/\sqrt d\to0`$, all losses are relative, even if the cost is small.

Write $`A=N\beta(b)`$. Combining the null bound, the miss calculation and the bad-event probability gives sequences $`\epsilon_N\to0`$ and $`R_N\to\infty`$ independent of brightness such that

```math
\begin{aligned}
P_{\mathrm{FA}}(b)&\le C e^{-R_N A},\\
P_{\mathrm{miss}}(b)&\le e^{-(1-\epsilon_N)A}+C e^{-R_N A}.
\end{aligned}
```

One may take $`R_N`$ to be a sufficiently small constant times the minimum of $`\sqrt d`$ and $`M\delta^2/N`$. Keeping the coefficient one on the main miss term will give the [exact mean-only constant](reliability.md).
