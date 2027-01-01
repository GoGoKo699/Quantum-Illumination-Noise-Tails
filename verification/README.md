# Reproducing the numerical checks

Run these commands from the repository root in a Python 3 environment with NumPy and SciPy. The examples used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Keep assertions enabled. Neither script needs data files or writes results to disk.

    python -B verification/fock.py
    python -B verification/tails.py

## Two independent calculations of the idler count

The first script works with two mode pairs. It tests signal photon counts 2 and 3 at reflectivities 0.6 and 0.25 respectively. Four baths are number states. The last bath is a coherent superposition with amplitudes 1/2, i/2 and minus 1/sqrt(2) on occupations (0,0), (1,1) and (2,0).

The direct calculation expands both beam splitters in the number basis. It sums amplitudes within each lost-output and phase Fourier sector, integrates the radius analytically and uses 20-point Gauss–Legendre integration for the angular intensity fraction. The virtual calculation instead draws the two squared radii from gamma laws and the complex overlap uniformly in the unit disk. It averages the conditional binomial probabilities over one million draws per case with seed 16357.

For two signal photons and bath (1,1), the direct probabilities of zero, one and two counts are 0.1152, 0.29013333 and 0.59466667. The script checks normalization, equality between (1,1) and (2,0), and cancellation of the superposition cross terms to absolute tolerance 2e-12. The separate simulation tolerance is 0.003 per probability. This checks selected states and receiver conventions. The simulation has sampling error.

## Reading the finite-size table

The second script uses M = N squared, reflectivity k = 0.6 and h(b) = 0.7 times b to power p. Brightness b is the pre-mixer photon count divided by M. All logs are natural. The script checks the exact null occupation tail against direct counting, geometric domination of a random bath mode, and the corresponding heterodyne noise bound after loss. It also checks the adaptive threshold rounding and conditional false-alarm inequality on a grid of observed intensities.

The table uses the simpler deterministic threshold for a known tail envelope. Its quantum bound does not evaluate the full adaptive receiver.

- Q0 and C0 are the minima of h(b) + a N / b. The quantum coefficient is a = k / (1 − k). The classical coefficient is one quarter as large.
- Lq replaces a / b with the quantum rate beta(b) = log(1 + a / (1 + b)). Lc uses the classical heterodyne noise exponent per photon k / (4 (1 + (1 − k) b M / (M − 2))). The script checks each cost minimum by solving the derivative equation and independently minimizing the cost.
- t rounds Lq / log((M + N − 1) / N) upward. FA is the exact negative log false-alarm probability at t. A miss includes counts through t − 1.
- Qlb and Clb are lower bounds on the optimal negative log error obtained from explicit receiver bounds and the option to guess. The ratios to Q0 and C0 show the slack in these estimates.
- cut is the smaller Chernoff cost for thermal truncation at the two optimizing brightnesses. Each thermal mean is reduced by the relative amount N to power −1/4. This finite example uses a smaller subtraction than the [uniform truncation proof](../science/reliability.md#putting-a-thermal-branch-inside-the-class), which also handles brightness near zero. On a separate small grid the code checks the cost against the exact negative binomial survival function above the integer photon cap.

For the quantum bound, allow relative gamma deviations d = N to power −1/4 and angular overlap at most d times sqrt(a / (1 + b)). The code adds the three bad-event bounds to the binomial lower-tail bound. For the coherent receiver either error requires heterodyne noise at least half the signal amplitude. A geometric envelope for the selected bath mode gives a Gaussian radial tail after loss with prefactor (M − 1) / (M − 2).

Both conditional upper bounds increase with brightness. The tail assumption makes h of the random brightness stochastically smaller than a unit-mean exponential variable. The script sums the exponential masses of 8192 intervals times right-endpoint bounds and charges the remaining tail probability in full. The calculations use floating-point arithmetic without certified rounding.

At N = 16777216 the cost ratio Lq/Lc is about 2.001 for p = 1 and 2.534 for p = 2. The limiting ratios are 2 and 2.519842. The quantum bound Qlb/Q0 is still only about 0.781 and 0.752 respectively. Agreement of the optimized costs with their leading terms does not establish a finite-size advantage or prove the asymptotic theorem.

## A sharp coherent-state benchmark for a mean noise bound

From the repository root run `python3 verification/check_extension.py`. The [script](check_extension.py) checks finite instances of the [argument](../science/extension.md). Its assertions do not certify the general theorem.

## Which noise budget controls a hidden burst?

[Proof](../science/two-moments.md)

Run `python3 verification/check_two_moments.py` from the repository root using Python 3.10 or later. The test evaluates finite two-burst linear programs on a grid and compares them with the three analytic envelope pieces. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.
