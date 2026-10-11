# Leading eight-charge norm

Date: 2026-10-12. Status: new exact reduction and bounded statistical evaluation, pending independent review. This note supplies a positive numerical anchor for the leading interaction coefficient. It does not evaluate the full trial energy or establish binding.

## Result

Write the trial of [the eight-charge construction](superspin-eight-charge-trial.md) as

$$
\Phi_g=e^{-|Y|^2/2}\sum_{r=1}^8g^rF_r(Y),
\qquad
n_2=\frac{\|e^{-|Y|^2/2}F_1\|^2}{\|e^{-|Y|^2/2}s\|^2}.
$$

The [complex-charge reduction](eight-charge-complex-reduction.md) fixes the normalization

$$
\Phi_1=-\frac{3i}{16}K_1\cdots K_6\bigl(W(Y)e^{-|Y|^2/2}s\bigr).
$$

The bounded positive estimator below gives, with 1,024 sphere samples and seed `691021`,

$$
\boxed{n_2=95\,166\,412\ \pm\ 3\,070\,598\quad\text{(Monte Carlo standard error)}.}
$$

The exact kinetic ratio is $N_{T,2}/N_{0,2}=45/2$, so the corresponding kinetic coefficient in the same normalization is

$$
2\,141\,244\,267\ \pm\ 69\,088\,447.
$$

The normal-approximation 95% interval for $n_2$ is $[89\,148\,040,101\,184\,783]$. This interval is an exploratory statistical summary, not a rigorous enclosure. All 1,024 point values were positive; their coefficient of variation was $1.0325$. The computation took approximately $0.11$ seconds after import and setup on the available machine.

The [script](eight_charge_leading_norm.py) and [sample record](eight-charge-leading-norm.npz) retain the calculation. Run from the unit root:

```sh
uv run --with numpy --with scipy python work/eight_charge_leading_norm.py --samples 1024 --seed 691021 --output work/eight-charge-leading-norm.npz
```

The scalar Gaussian normalization is explicit: $\|e^{-|Y|^2/2}s\|^2=\pi^{36}$ for a unit fermion seed. Thus $n_2=N_{0,2}/\pi^{36}$.

## Positive kernel

Fourier transformation sends the six free charges to six linear Clifford factors. The resulting Fourier polynomial is homogeneous of degree nine. The position-space polynomial generally also has lower-degree terms, because kinetic derivatives hit $W$ and other coefficients. No harmonicity of that position-space polynomial is used or claimed. Define

$$
\ell_j(P)=\sum_{I,A,\alpha}P_I^A(\gamma^Iv_j)_\alpha\theta_\alpha^A,
\qquad
G(P)=\|\ell_1(P)\cdots\ell_6(P)s\|^2.
$$

Then $G(P)\ge0$ is homogeneous of degree twelve. With the standard unitary Fourier transform, harmonicity and degree three of $W$ give

$$
n_2=\frac9{256}\,\mathbb E_{P\sim N(0,I_{72}/2)}\left[|W(P)|^2G(P)\right].
\tag{1}
$$

There is no oscillatory auxiliary average in (1). At each point $G$ is the vacuum expectation of twelve ordered Clifford factors, hence a $12\times12$ Pfaffian. If $U$ is the seed annihilator frame and $w_1,\ldots,w_{12}$ are the coefficient vectors in bra-reversed, ket-forward order, its upper-triangular entries are

$$
M_{ij}=w_i^t\bar U U^t w_j\quad(i<j),
\qquad M_{ji}=-M_{ij}.
$$

The Pfaffian is real and nonnegative because it equals the displayed norm squared. The implementation uses the Hermitian-normalized Cartan frame from the complex-charge calculation, with no extra $\sqrt2$ factor.

## Color average

The free kernel $G$ is invariant under a common real orthogonal transformation of the eight color coordinates. The Gaussian measure has the same invariance. Put

$$
Z_j=P_{2j-1}+iP_{2j},\qquad
\mathcal G_{ij}=Z_i\cdot\bar Z_j\quad(1\le i,j\le3).
$$

The trace-orthonormal SU(3) structure constants satisfy

$$
\sum_{a,b,c}f_{abc}^2=48,
\qquad
\|f\|^2_{\Lambda^3\mathbb R^8}=8.
$$

The real representation $\Lambda^3\mathbb R^8$ is irreducible and has dimension $\binom83=56$. Averaging the squared cubic contraction $W=f(Z_1,Z_2,Z_3)$ over the orthogonal color orbit therefore gives

$$
\mathbb E_{O(8)}|W|^2
=\frac8{56}\|Z_1\wedge Z_2\wedge Z_3\|^2
=\frac17\det\mathcal G.
$$

Consequently

$$
\boxed{n_2=\frac9{1792}\,
\mathbb E\left[\det(ZZ^\dagger)G(P)\right].}
\tag{2}
$$

Both factors in the integrand are nonnegative. This conditional average removes fluctuations in the direction of the fixed SU(3) three-form while preserving the exact mean. It uses the larger color invariance of the free kernel and Gaussian measure; it does not assert that the interacting Hamiltonian is O(8) invariant.

## Radius average

The integrand in (2) is homogeneous of degree eighteen. Under the normalized Gaussian, $R^2=|P|^2$ has distribution $\operatorname{Gamma}(36,1)$. Sample a uniform sphere direction $\Omega\in S^{71}$, evaluate at $P=6\Omega$, and multiply by the exact factor

$$
\frac{\mathbb E R^{18}}{6^{18}}
=\frac{\Gamma(45)}{\Gamma(36)36^9}
=2.5330525059493643\ldots.
$$

This integrates radius fluctuations analytically. The same radial integration proves the already stated kinetic ratio $45/2$ in Fourier space.

## Differential-symbol side result

A general Gaussian-conjugated charge has the form

$$
\widetilde D_i=A_i^{\mu,a}\theta_a\partial_\mu+b_i^a(X)\theta_a,
\qquad \deg b_i\le2.
$$

In its ordered product acting on $1$, a derivative can hit only a later multiplication coefficient, and can hit each such coefficient at most twice. The abstract coefficient diagrams are set partitions into blocks of sizes one, two, or three, centered at the rightmost label. Their count obeys

$$
R_n=R_{n-1}+(n-1)R_{n-2}+\binom{n-1}{2}R_{n-3},
\qquad R_8=2780.
$$

This count alone does not make a deterministic contraction cheap: the pair and triple blocks carry nonseparable fermion tensors, and Clifford order remains global.

There is also an exact auxiliary-Gaussian symbol formula. Let independent circular complex $w_i\in\mathbb C^{72}$ have covariance $\mathbb E w_i\bar w_j=\delta_{ij}I$, and set

$$
P_i=\rho w_i,\qquad Z_j=\rho^{-1}\sum_{i<j}\bar w_i.
$$

Then the expectation of the ordered linear factors

$$
\prod_i\theta\cdot\left(A_iP_i+b_i(X+Z_i)\right)
$$

implements $\exp(\sum_{i<j}\partial_{p_i}\cdot\partial_{x_j})$ and therefore the exact differential product. The final momentum can be set to zero. Independent bra and ket samples produce a Pfaffian estimator for the norm; one additional real charge supplies the form energy through $\|D_\alpha\Phi\|^2=q[\Phi]$.

The bounded [prototype](eight-charge-wick-probe.py) checked the symbol identity by exact finite Gaussian quadrature in a noncommuting toy system, with relative discrepancy $1.2\times10^{-15}$, and checked its Pfaffian against explicit Clifford matrices. Its short full-product probes had severe cancellation, including negative sample energy means; no quotient is inferred from them. The positive coefficient estimator (2) is the useful numerical result here.

## Limit

The value of $n_2$ anchors the weak-coupling expansion $N_0(g)=\pi^{36}n_2g^2+O(g^4)$. The quartic, Yukawa, and higher interaction coefficients still remain to be evaluated. The coefficient $\Phi_1$ by itself is not asserted to belong to the required superspin sector at finite positive coupling. These data do not supply a subthreshold Rayleigh quotient.
