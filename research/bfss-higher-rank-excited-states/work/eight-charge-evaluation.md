# Eight-charge energy evaluation

**Batch 008 update (2026-10-12).** Deterministic amplitudes for every eight-charge and ninth-charge exterior grade are now implemented. The [complete calculation](eight-charge-full-energy.md) gives $E(3)=94.7047\pm5.1227$ (statistical standard error); neither this result nor the [partial width scan](eight-charge-width-curve.md) supplies a binding candidate. The Gaussian family remains unresolved. The status and body below preserve the historical batch-006 record.

Date: 2026-10-12. Status: constructive algorithms and bounded numerical pilots. The full eight-charge norm and energy now have an implemented finite-matrix stochastic evaluation, but the pilots do **not** resolve a usable energy ratio. Positive calculations determine the first and last norm coefficients, and an exact complex-charge reduction determines the large-width kinetic coefficient. No binding inequality or eigenvalue is claimed.

## Target

Use the [exact local superspin trial](superspin-eight-charge-trial.md)

$$
\mathcal T=\frac1{16}D(v_1)\cdots D(v_8),\qquad
\psi_\omega=e^{-\omega|X|^2/2}s_3,
$$

where the $v_i$ are an orthonormal isotropic basis of the positive-$h$ charge space, $h=e_1+e_2+e_3$. The output is nonzero, has exact superspin $(9,9,9,0)$, and is an ordinary highest vector of type $(10,10,10,0)$. The present task is to evaluate its form, rather than prove its label again.

Put $Y=\sqrt\omega X$ and $g=\omega^{-3/2}$. With the normalized scalar Gaussian understood, write

$$
\mathcal T\psi_\omega
=\omega^4e^{-|Y|^2/2}\sum_{r=1}^8g^rF_r(Y),
\qquad
\mathcal E(\omega)=
\omega\frac{N_T(g)+gN_B(g)+g^2N_V(g)}{N_0(g)}.
\tag{1}
$$

The parity-even denominator and numerator are finite polynomials. Their exact Gaussian coefficients can in principle be obtained by Wick contraction. Dense storage of all eight-fermion exterior coefficients would involve $\binom{64}{8}$ entries and was avoided. The generic derivative expansion has 2,780 coefficient-star diagrams before color or spin indices are expanded, so a direct diagram-pair norm expansion is also costly.

## Ordered Gaussian representation

Let $\varphi$ be the normalized scalar oscillator Gaussian at width one. For a word of $L$ operator insertions, introduce commuting random variables $X_j,P_j$, one pair for each insertion and each of the 72 bosonic coordinates. Their complex covariances must reproduce the oscillator vacuum's ordered Wick contractions:

$$
\mathbb E X_iX_j=\mathbb E P_iP_j=\frac12,\qquad
\mathbb E X_iP_j=\frac i2\operatorname{sgn}(j-i).
\tag{2}
$$

Different spatial/color coordinates are independent. The diagonal mixed covariance is zero. This is harmless here: a single charge insertion contains either one momentum or two commuting coordinates, never a product of momentum and coordinate at the same insertion.

Here is a stable finite construction. Define the real matrix

$$
K_{ij}=
\begin{cases}
1,&i<j,\\
1/2,&i=j,\\
0,&i>j.
\end{cases}
$$

Factor $K=AB^t$ using its real singular-value decomposition, with the square roots of singular values shared between $A$ and $B$. For a standard proper complex Gaussian column $\zeta$, put

$$
a=A\zeta,\qquad b=B\bar\zeta,\qquad
X=\frac{a+b}{\sqrt2},\qquad
P=\frac{a-b}{i\sqrt2}.
\tag{3}
$$

Then $\mathbb E ab^t=K$, $\mathbb E aa^t=\mathbb E bb^t=0$, and (2) follows. These are complex commuting auxiliary variables, not real physical configurations. Wick's theorem implies that their polynomial expectation equals the corresponding ordered quantum Gaussian expectation. This integrates all bosonic derivatives without forming the trial polynomial.

The source's local charge at insertion $j$ has coefficient vector

$$
w_j^A=
\sqrt\omega\sum_I\gamma^Iv_j\,P_{j,I}^A
-\omega^{-1}\sum_{I<J}\gamma^{IJ}v_j\,[X_{j,I},X_{j,J}]^A.
\tag{4}
$$

The seed's fermion covariance is $C=I_8\otimes(I+iJ)/2$. Set

$$
\mathsf A_{ij}=w_i^tCw_j\quad(i<j),\qquad
\mathsf A_{ji}=-\mathsf A_{ij}.
\tag{5}
$$

Fermionic Wick contraction is the small Pfaffian $\operatorname{Pf}\mathsf A$. The transpose in (5) is bilinear. At adjoint charge insertions one conjugates $v_j$; one does not conjugate the sampled auxiliary $X_j,P_j$.

For the norm, use the sixteen spinors

$$
(\bar v_8,\ldots,\bar v_1,v_1,\ldots,v_8).
$$

For the energy numerator, insert twice the same unit real spinor $e$ between the two halves. Since $D_e^2=H$ on physical vectors, these give exactly

$$
\boxed{
\frac{\|\mathcal T\psi_\omega\|^2}{\|\psi_\omega\|^2}
=\frac1{256}\mathbb E\operatorname{Pf}\mathsf A_{16},
\qquad
\frac{q[\mathcal T\psi_\omega]}{\|\psi_\omega\|^2}
=\frac1{256}\mathbb E\operatorname{Pf}\mathsf A_{18}.
}
\tag{6}
$$

The sixteen-site norm is evaluated on the appropriate submatrix of a common eighteen-site sample. Its marginal covariances are unchanged, and sharing samples correlates norm and energy errors. The factor $1/256$ is the square of the trial's $1/16$ normalization.

The [implementation](eight_charge_ordered_wick.py) uses $18\times128$ coefficient arrays and Pfaffians of size at most 18. At each point the cost is a few small matrix contractions; no Fock vector is stored. All numerical runs used one numerical-library thread. A complete sample took approximately 2.0 ms without controls and 2.6 ms with parity/free controls on the shared machine. The issue was sampling variance, not memory or pointwise runtime.

## Benchmark

The new ordered representation was checked against actual Gaussian charge moments before interpreting the full word. For $\omega=3$, the exact values supplied by the local-moment derivation are

$$
\langle H\rangle=18\omega+\frac{216}{\omega^2}=78,
$$

$$
\langle H^2\rangle
=333\omega^2+\frac{7632}{\omega}+\frac{52326}{\omega^4}
=6187.
\tag{7}
$$

The two-charge word is $D_eD_e$; the four-charge word is $D_eD_eD_fD_f$, with unit real $e,f$. They preserve physical states and equal $H,H^2$ there.

| Word | Sample count | Real mean | Real Monte Carlo SE | Imaginary mean | Imaginary Monte Carlo SE |
| --- | ---: | ---: | ---: | ---: | ---: |
| Two charges | 4,096 | 77.8914 | 0.2880 | −0.0958 | 0.1199 |
| Four charges | 4,096 | 6173.2314 | 39.2189 | −27.4105 | 26.2425 |

Both agree with (7) within their sampling errors. This tests ordering, source charge normalization, fermion covariance, and the Pfaffian sign in this new algorithm. The SVD covariance-factor residual for eighteen sites was $1.26\times10^{-13}$.

## Variance reduction

The following reductions were implemented and measured.

* Parity averaging replaces the same sample's value at $g$ by its average at $g$ and $-g$. Both target polynomials are even.
* The purely kinetic eight-charge vector is zero. Its sampled word can therefore be subtracted as a zero-mean control.
* Choosing a Cartan eigenbasis and placing the two $h=3/2$ charges rightmost makes that purely kinetic cancellation pointwise: their kinetic symbols are seed annihilators for every complex auxiliary momentum. This reduced variance relative to the arbitrary eigenspace basis used in the initial pilot.
* In that ordered basis, the coefficient of $g^2$ in each full word requires potential symbols at the first and last insertion and kinetic symbols elsewhere. The [leading-coefficient control](eight_charge_leading_control.py) subtracts this noisy coefficient and adds an independently sampled positive expression for the same coefficient, with the proper powers of $\omega$. The replacement is unbiased and includes the positive sample's own uncertainty.

The last control did not reduce the full-word variance substantially. At this width, noise from intermediate polynomial coefficients dominates the already tractable $g^2$ coefficient.

A different [real-anchor representation](eight_charge_anchor_wick.py) was also tested on 512 samples at each of three amplitudes. It writes the site variables as a common real Gaussian coordinate/momentum plus complex correction fields. Conditional averaging makes the all-potential coefficient an exactly positive common-coordinate expression, which can be used as a control. Its proof and amplitude rule are in [the potential-coefficient note](eight-potential-pfaffian.md).

That representation was unsuccessful for the full word. At its best tested amplitude, $a=1$, the scaled norm/energy standard errors were $0.05214/0.20421$, far larger than with the SVD representation. Subtracting the all-potential noise had negligible benefit there. No larger anchor run was started.

## Full-word pilot

All full-word pilots below use $\omega=3$ and $E_0=78$. To keep coefficients numerically moderate, the script reports

$$
z_0=\frac{\|\mathcal T\psi_\omega\|^2}{\|\psi_\omega\|^2E_0^8},
\qquad
z_1=\frac{q[\mathcal T\psi_\omega]}{\|\psi_\omega\|^2E_0^9}.
$$

The desired energy would be $E_0z_1/z_0$. The listed errors are empirical Monte Carlo standard errors, not rigorous bounds.

| Pilot | Samples | $\operatorname{Re}z_0$ | SE | $\operatorname{Re}z_1$ | SE |
| --- | ---: | ---: | ---: | ---: | ---: |
| Initial arbitrary charge basis | 256 | $0.0005993$ | $0.0026508$ | $0.0002187$ | $0.0041368$ |
| Parity/free control, arbitrary basis | 4,096 | $0.0005205$ | $0.0004569$ | $0.0009065$ | $0.0008970$ |
| Parity/free control, highest-charge ordering | 4,096 | $-0.0000071$ | $0.0002961$ | $-0.0001914$ | $0.0005160$ |
| Positive leading-coefficient replacement | 4,096 | $0.0008059$ | $0.0003311$ | $0.0013064$ | $0.0006796$ |

The final pilot's imaginary norm was $-0.0000487\pm0.0003189$, and its imaginary energy numerator was $-0.0006609\pm0.0006349$. Its norm mean was only 2.43 real standard errors above zero. The ratios of absolute complex mean to mean absolute sample weight were approximately $0.078$ and $0.080$. The real norm/energy sample correlation was approximately $0.73$.

These diagnostics do not support a stable ratio estimate. Ratios printed by the exploratory scripts are retained as raw diagnostics and are not interpreted as trial energies. In particular, no comparison with the [superspin-nine threshold upper certificate](superspin-nine-channel-trial.md) is justified by these pilots. Continuing with a large blind sample count was not warranted within this batch.

## Positive coefficient

The two extreme norm coefficients are much more accessible.

The [complex-charge reduction](eight-charge-complex-reduction.md) evaluates the two $h=3/2$ charges first:

$$
q_0q_1(A_\omega s_3)
=A_\omega\left(-3i\omega g\,W(Z)s_3+g^2u_0\wedge u_1\right),
\qquad
W(Z)=\operatorname{Tr}\bigl(Z_1[Z_2,Z_3]_{\mathbb R}\bigr),
\tag{8}
$$

with the precise basis convention in that note. This proves $F_1\ne0$. Its Fourier polynomial is homogeneous of degree nine, which gives the exact kinetic ratio

$$
\frac{N_{T,2}}{N_{0,2}}=\frac{45}{2},
\qquad
\mathcal E(\omega)=22.5\omega+O(\omega^{-2})
\quad(\omega\to\infty).
\tag{9}
$$

The [positive leading-norm calculation](eight-charge-leading-norm.md) integrates the radius analytically and uses an exact color-orientation average. Its 1,024-sample result, normalized by the scalar Gaussian norm, is

$$
N_{0,2}=(9.5166\pm0.3071)\times10^7.
\tag{10}
$$

The error in (10) is a Monte Carlo standard error. At $\omega=3$, this coefficient contributes only about $1.69\times10^{-5}$ to the scaled full norm $z_0$, illustrating why the full-word estimator must control severe cancellation. The positive sampler evaluates the Fourier-space norm. Multiplying it by $V_4(P)$ would not give the position-space quartic expectation; that insertion requires momentum derivatives and was not performed.

The [positive all-potential calculation](eight-potential-pfaffian.md) uses eight Gaussian-state frame updates, or a sixteen-dimensional overlap Pfaffian, including all lower exterior degrees. In 1,024 sphere samples with exact radial integration it obtained

$$
N_{0,16}=(2.8754\pm0.0932)\times10^{16},\qquad
\frac{N_{T,16}}{N_{0,16}}=25.1011\pm0.0706,\qquad
\frac{N_{V,16}}{N_{0,16}}=472.903\pm2.264.
\tag{11}
$$

The errors in (11) are bootstrap standard deviations, not certified integration errors. The all-potential coefficient is one term of the exact trial. Optimizing its stand-alone quotient would not evaluate (1) or preserve the full finite-width superspin construction.

## Artifact

The complete full-word pilot data, including complex per-sample values and metadata, are preserved:

| Artifact | Role |
| --- | --- |
| [eight_charge_ordered_wick.py](eight_charge_ordered_wick.py) | SVD ordered Gaussian representation, pivoted Pfaffian, two/four-charge checks, parity/free controls |
| [eight-charge-ordered-pilot.npz](eight-charge-ordered-pilot.npz) | Initial 256-sample full-word pilot and two-charge check |
| [eight-charge-controlled-pilot.npz](eight-charge-controlled-pilot.npz) | 4,096-sample parity/free pilot and 4,096-sample benchmark words |
| [eight-charge-highest-pilot.npz](eight-charge-highest-pilot.npz) | 4,096-sample highest-charge-order pilot |
| [eight_charge_leading_control.py](eight_charge_leading_control.py) | Positive $g^2$ replacement in the full estimator |
| [eight-charge-leading-control.npz](eight-charge-leading-control.npz) | Final 4,096-sample control pilot, with every control component |
| [eight_charge_anchor_wick.py](eight_charge_anchor_wick.py) | Common-real-anchor covariance and all-potential control |
| [eight-charge-anchor-pilot.npz](eight-charge-anchor-pilot.npz) | Failed 512-sample, three-amplitude anchor comparison |

The three companion notes linked above retain their own coefficient scripts, checks, and data. The generic derivative-forest and alternative Wick construction are recorded in [the leading-norm note](eight-charge-leading-norm.md), with its [bounded prototype](eight-charge-wick-probe.py). All runs were bounded before execution. No computation remains running for this evaluation.

For reproduction from the unit root, the full estimator accepts, for example:

    uv run --with numpy==2.5.4 --with scipy==1.18.1 python work/eight_charge_ordered_wick.py --samples 4096 --check-samples 4096 --omega 3 --control-free --output <new-output.npz>

Existing data are retained and should not be overwritten by a new run. The concrete remaining computational problem is controlling the intermediate coefficients of the full finite polynomial, or evaluating the six remaining charges after (8) by a representation with substantially less phase cancellation.
