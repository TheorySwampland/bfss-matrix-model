# Positive evaluation of the eight-potential coefficient

Date: 2026-10-12. Status: exact matrix reduction with a bounded exploratory quadrature, pending review. The calculation evaluates the leading all-potential coefficient \(F_8\) of the [eight-charge trial](superspin-eight-charge-trial.md). It does not evaluate the complete trial or establish a threshold inequality.

## Result

The full pointwise norm of \(F_8\), including exterior degrees zero, two, four, six, and eight, requires only eight pure-Gaussian covariance updates or one \(16\times16\) Pfaffian. Its gradient norm requires the same small Pfaffian kernel and its mixed derivatives. Dense arrays indexed by \(\binom{64}{8}\) are unnecessary.

The [prototype](eight_potential_probe.py) evaluates these expressions and removes the radial Gaussian fluctuation analytically. A 1,024-point uniform-sphere calculation took 3.96 seconds on one core after initialization. With normalized Gaussian measure \(\pi^{-36}e^{-|Y|^2}dY\), it gave

| Quantity | Estimate | Bootstrap standard deviation |
| --- | ---: | ---: |
| \(n_{16}=\mathbb E\|F_8(Y)\|^2\) | \(2.87535\times10^{16}\) | \(0.09321\times10^{16}\) |
| \(t_{16}/n_{16}\) | 25.1011 | 0.0706 |
| \(v_{16}/n_{16}\) | 472.903 | 2.264 |
| Fraction of norm in the eight-creation component | 0.84610 | 0.00240 |

Here \(t_{16}\) and \(v_{16}\) are the \(g^{16}\) coefficients of \(N_T\) and \(N_V\), respectively. The normalized measure multiplies all original integral coefficients by the same factor \(\pi^{-36}\). The retained [sample and summary record](eight-potential-result.jsonl) uses seed 690608 and 400 bootstrap resamples. These are statistical estimates, not certified bounds. The importance-weight effective sample size on the sphere was about 483.

The determinant of the eight creation projections misses approximately 15.4% of the integrated \(F_8\) norm in this sample. Keeping the lower exterior components is necessary even for this leading coefficient.

## Pointwise Gaussian state

Let \(U\) be the \(128\times64\) annihilator frame of the seed, with

\[
C=\langle\theta\theta^t\rangle=\bar U U^t,
\qquad L_w=w^t\theta.
\]

For the eight positive-h charge spinors \(v_i\), write

\[
w_i(X)_{A\alpha}=-\sum_{I<J}[X_I,X_J]^A(\gamma^{IJ}v_i)_\alpha.
\]

Then

\[
F_8(X)=\frac1{16}L_{w_1(X)}\cdots L_{w_8(X)}s_3.
\tag{1}
\]

The positive-h basis may be any fixed Hermitian orthonormal basis of that eight-dimensional subspace. A basis change alters (1) only by a unit determinant phase, since the eight potential operators anticommute.

There is a stable positive calculation of the entire norm. Initially take an orthonormal covariance frame \(B=\bar U\), so \(C=BB^\dagger\). Process \(w_8,w_7,\ldots,w_1\). At each step compute

\[
b=B^\dagger w,\qquad f=b^\dagger b,
\qquad v=Bb/\sqrt f.
\]

The unnormalized squared norm gains a factor f, and the normalized new covariance is

\[
C_{\mathrm{new}}=C-vv^\dagger+\bar v\bar v^\dagger.
\tag{2}
\]

If f is zero, the state vanishes. Otherwise, rotate the frame by a Householder matrix taking its first column to the line v, then complex-conjugate that column. This realizes (2) while preserving an orthonormal frame. The pointwise answer is

\[
\boxed{n(X)=\|F_8(X)\|^2=\frac1{256}\prod_{j=1}^8f_j.}
\tag{3}
\]

Each operation linear in Majorana fermions maps a pure Gaussian state to another pure Gaussian state when its output is nonzero. Equation (2) follows either by Wick contraction of four Majoranas or by rotating the active annihilation/creation combination to a single mode. Thus the update includes all exterior degrees, rather than truncating to the highest wedge.

The implementation costs \(O(8\cdot128\cdot64)\) arithmetic operations per norm and stores a \(128\times64\) frame. It does not form a many-body fermion vector.

## Pfaffian kernel

For two configurations X and Y, concatenate coefficient columns in operator order:

\[
\xi(X,Y)=(\bar w_8(X),\ldots,\bar w_1(X),w_1(Y),\ldots,w_8(Y)).
\]

Define the antisymmetric matrix A by

\[
A_{ij}=\xi_i^tC\xi_j\quad(i<j),\qquad A_{ji}=-A_{ij}.
\]

Fermionic Wick contraction gives

\[
K(X,Y)=\langle F_8(X),F_8(Y)\rangle=\frac1{256}\operatorname{Pf}A(X,Y).
\tag{4}
\]

The use of Pfaffians for Gaussian Majorana correlations is standard; see, for example, [*Quantum impurity models using superpositions of fermionic Gaussian states: Practical methods and applications*](https://doi.org/10.1103/PhysRevResearch.3.033188). All matrices and order conventions needed here are fixed explicitly in (4).

At points where A is invertible, the mixed derivative is

\[
\partial_{X_a}\partial_{Y_a}K
=K\left[
\frac12\operatorname{tr}\left(A^{-1}A_{X_aY_a}-A^{-1}A_{Y_a}A^{-1}A_{X_a}\right)
+\frac14\operatorname{tr}(A^{-1}A_{X_a})\operatorname{tr}(A^{-1}A_{Y_a})
\right].
\tag{5}
\]

Consequently

\[
G(X)=\sum_{a=1}^{72}\|\partial_aF_8(X)\|^2
=\left.\sum_a\partial_{X_a}\partial_{Y_a}K(X,Y)\right|_{Y=X}.
\]

The implementation constructs the 72 derivatives of the eight one-particle coefficient vectors, followed by small matrix products in (5). At singular A, replace this inverse formula by the corresponding sum of replacement Pfaffians; (4) itself remains polynomial and nonsingular.

The final covariance Q from (2) also yields the Yukawa insertion directly. If \(B_{\mathrm Y}=(i/2)\theta^tM\theta\), then

\[
\frac{\langle F_8,B_{\mathrm Y}F_8\rangle}{\|F_8\|^2}
=-\frac i2\operatorname{tr}(MQ).
\]

For \(F_8\) alone its Gaussian integral vanishes by parity. This does not supply the full trial's leading Yukawa coefficient, which involves interference with \(F_7\).

## Canonical normalization

Let W have columns \(w_i\). The potential part of the supersymmetry algebra gives the pointwise identities

\[
W^tW=0,\qquad W^\dagger W=2V_4(X)I_8.
\tag{6}
\]

One direct derivation expands the square of \(\sum_{I<J}[X_I,X_J]^A\gamma^{IJ}\), sums over color A, and uses the color Jacobi identity to cancel the gamma four-form coefficient. In particular, for a unit real spinor e,

\[
(D_e^{\mathrm{pot}})^2=V_4(X)I.
\tag{7}
\]

No derivative or Gauss-domain argument is needed in (7).

After dividing the eight potential operators by \(\sqrt{2V_4}\), they are canonical mutually anticommuting annihilation operators. Thus

\[
\boxed{n(X)=V_4(X)^8\,p(X),\qquad 0\le p(X)\le1,}
\tag{8}
\]

where p is the probability that all eight relevant canonical modes are occupied in the seed. This is a useful positive normalization for both the frame update and the Pfaffian.

Across the retained 1,024 real configurations, the frame norm and Pfaffian norm agreed to relative error at most \(3.6\times10^{-15}\). The largest condition number of the normalized \(16\times16\) matrix was 18.88. A mixed finite-difference check of the complete 72-coordinate gradient contraction agreed with (5) to relative error \(6.3\times10^{-10}\); Euler's derivative identity held to \(5.2\times10^{-16}\). These are implementation checks of the finite expressions, not error bounds for the quadrature.

## Radial integration

The polynomial \(F_8\) is homogeneous of degree 16 in 72 real variables. For normalized Gaussian measure, write \(Y=R\Omega\), with \(R^2\sim\operatorname{Gamma}(36,1)\) and \(\Omega\) uniform on the unit sphere. Sample at the fixed radius \(r_0=6\). Then

\[
n_{16}=\frac{\Gamma(52)}{\Gamma(36)6^{32}}\mathbb E_{|Y|=6}n(Y),
\tag{9}
\]

\[
\frac{v_{16}}{n_{16}}
=\frac{52\cdot53}{6^4}\frac{\mathbb E_{|Y|=6}[V_4(Y)n(Y)]}{\mathbb E_{|Y|=6}n(Y)}.
\tag{10}
\]

For the kinetic term, Euler homogeneity and Gaussian integration give

\[
\frac{t_{16}}{n_{16}}
=10+\frac6{17}\frac{\mathbb E_{|Y|=6}G(Y)}{\mathbb E_{|Y|=6}n(Y)}.
\tag{11}
\]

Indeed \(\mathbb E[R^2n]=52\mathbb E[n]\), \(Y\cdot\nabla F_8=16F_8\), and \(\mathbb E[G]/\mathbb E[n]=(36/51)\mathbb E_{|Y|=6}[G]/\mathbb E_{|Y|=6}[n]\). Equations (9)–(11) integrate the high radial moments exactly and leave only angular quadrature.

The isolated polynomial-Gaussian state \(e^{-|Y|^2/2}F_8\) has a computable scale-optimized energy, recorded by the prototype as a diagnostic. It is not the full eight-charge image and is not asserted to retain its exact superspin. The full trial's smaller powers of g and their interference are still required.

## Real-anchor control for the full word

The full ordered-supercharge norm or energy can be sampled by a bosonic Gaussian Wick representation. The following version exposes a positive control variable. Let L be the ordered word length: 16 for the norm and 18 for the energy. For each of the 72 coordinate indices independently, take common real random variables x and p of variance \(1/2\), together with independent proper complex standard Gaussians \(z_1,\ldots,z_L\), satisfying \(\mathbb Ez_i\bar z_j=\delta_{ij}\) and \(\mathbb Ez_i z_j=0\). For any \(a>0\), define

\[
X_i=x+az_i,\qquad
P_j=p+\frac{i}{2a}\sum_{i=1}^L\operatorname{sgn}(j-i)\bar z_i.
\tag{12}
\]

Then

\[
\mathbb E X_iX_j=\mathbb E P_iP_j=\frac12,
\qquad
\mathbb E X_iP_j=\frac i2\operatorname{sgn}(j-i).
\tag{13}
\]

These are precisely the ordered vacuum contractions between distinct charge vertices. The zero diagonal of the sign matrix sets same-vertex XP covariance to zero; a single charge vertex contains either one momentum or two coordinates, so this does not omit an XP ordering term.

Evaluate the fermions by a Pfaffian of the ordered one-particle vectors

\[
\gamma\mathbin{\cdot}P_jv_j-g\sum_{I<J}\gamma^{IJ}v_j[X_{j,I},X_{j,J}].
\]

The adjoint charge changes the spinor coefficients at the bra vertices. It does not complex-conjugate the sampled bosonic X or P, which are analytic Wick variables.

Let \(A_L(X_1,\ldots,X_L)\) denote the all-potential coefficient of this normalized ordered-word estimator. It is holomorphic in all the proper complex z variables. Therefore

\[
\mathbb E_z[A_L\mid x,p]=A_L(x,\ldots,x).
\tag{14}
\]

For L=16 the right side is exactly the positive \(n(x)\) in (3). For L=18, the two middle potential charges square by (7), so it is \(V_4(x)n(x)\). Consequently the replacements

\[
Z_{16}\longmapsto Z_{16}-g^{16}[A_{16}-n(x)],
\]

\[
Z_{18}\longmapsto Z_{18}-g^{18}[A_{18}-V_4(x)n(x)]
\tag{15}
\]

are exactly unbiased and remove the leading coefficient's auxiliary complex noise. They do not require knowing the integrated \(n_{16}\) in advance. A coefficient other than one can multiply each zero-mean bracket; selecting that coefficient on an independent pilot preserves unbiasedness and may improve variance. Reduction of the total variance is not guaranteed by (15) alone because the lower-degree terms can be correlated with the control.

Both the norm and energy are even polynomials in g. Averaging the same Wick sample at g and -g eliminates every odd coefficient before quadrature. This can be combined with (15).

The subsequent [full-word anchor pilot](eight_charge_anchor_wick.py), retained in [its data file](eight-charge-anchor-pilot.npz), tested 512 samples at each of \(a=0.5,1,1.5\), with \(\omega=3\). This covariance representation performed substantially worse than the balanced ordered-Wick factorization already being used for the full word. At the best of these three values, \(a=1\), the controlled scaled norm and energy had real standard errors 0.05214 and 0.20421. The all-potential control barely changed those errors. Thus (12)–(17) provide a valid representation and control identity, but this bounded pilot did not produce a practical variance reduction for the full trial at that scale. No additional a scan was undertaken.

## Noise-scale choice

There is a simple principled choice for the free parameter a in (12). Put \(u=a^2\). At a fixed vertex,

\[
\sigma=\mathbb E|X|^2=\frac12+u,
\qquad
\tau=\mathbb E|P|^2=\frac12+\frac{L-1}{4u}.
\]

The coordinate and momentum vectors at that vertex are independent, since the sign matrix has zero diagonal. For a Hermitian-unit spinor v and the trace-orthonormal SU(3) color convention, the exact one-particle second moment is

\[
\begin{aligned}
R(u)&=\mathbb E\left\|\gamma\mathbin{\cdot}Pv
-g\sum_{I<J}\gamma^{IJ}v[X_I,X_J]\right\|^2\\
&=72\tau+1728g^2\sigma^2\\
&=36+\frac{18(L-1)}u+1728g^2(u+1/2)^2.
\end{aligned}
\tag{16}
\]

The kinetic–potential cross moment vanishes by Gaussian parity. The constant 1728 is \(\binom92\cdot8\cdot6\), using \(\sum_{b,c}f_{bca}^2=6\).

For \(g\ne0\), the unique minimizing u satisfies

\[
\boxed{u^2(u+1/2)=\frac{L-1}{192g^2}.}
\tag{17}
\]

This minimizes a second-moment proxy, not necessarily the estimator's actual variance. It also minimizes a rigorous but very loose noise bound. Indeed \(\|L_w\|\le\|w\|\), each coefficient vector is a real-Gaussian polynomial of degree at most two, and degree-two Gaussian hypercontractivity followed by Hölder gives

\[
\mathbb E|Z_L|^2
\le2^{-16}(2L-1)^{2L}R(u)^L
\tag{18}
\]

for either normalized ordered word. The factor \(2^{-16}\) is the square of the common \(1/256\) prefactor. The bound is too large for error certification, but its a dependence is explicit. For small \(|g|\), (17) gives \(a\) proportional to \(|g|^{-1/3}\); for large \(|g|\), it gives \(a\) proportional to \(|g|^{-1/2}\).

## Reproduction and use

Run the bounded coefficient calculation from the research-unit root:

```sh
uv run --with numpy==2.5.4 --with scipy==1.18.1 python work/eight_potential_probe.py --samples 1024 --seed 690608 --bootstrap 400
```

For the control in (15), instantiate `PotentialEight` once and call `norm, potential = model.anchor(x)` for a real array of shape `(9, 8)`. The returned norm includes the \(1/256\) normalization and every exterior degree. The existing arbitrary orthonormal positive-h basis gives the same norm as a joint Cartan eigenbasis.

The unresolved computational task is the complete finite polynomial with the derivative branches generated by kinetic charges. The present result supplies a positive leading-coefficient evaluation, an inexpensive control variable, and a noise-scale rule for that calculation. It does not replace the missing full energy evaluation.
