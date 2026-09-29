# Full fast cancellation

This note proves a vacuum-energy and heat-trace estimate for the complete frozen quadratic cross-block model, with the internal background included in both its bosonic and fermionic operators. In a precise small-amplitude regime, its vacuum defect is bounded by a rank-independent constant times the squared background commutator norm divided by the cube of the separation. Thus this model does not need the \(m^{-2}\) separation used when the transverse Yukawa term is absorbed separately into the regulator.

The model is the principal quadratic oscillator in the exact one-matrix gauge. Its bosonic kinetic metric includes the gauge-orbit contribution. It is not obtained by simply discarding slow derivatives in a lower bound for the full BFSS operator. The actual chart contains mixed slow–fast derivatives, and the nonlinear potential contains further interactions; neither is controlled by the theorem below. Consequently this result does not remove the mass-dependent separation condition from the actual [cluster trace theorem](cluster-local-trace.md).

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. An independent collaborator checked the axial-gauge Hessian, the real/complex mode normalization, the analytic word estimate, the fermion trace inequality, the heat-trace exponent, and the distinction from the full chart. The exact chart geometry used here is recorded in [the geometry review](dilute-geometry-review.md#exact-local-metric).

## Frozen model

Consider two block-diagonal Hermitian backgrounds \(B_I\) and \(C_I\), of ranks \(k\) and \(l\). On

\[
\mathcal H=\operatorname{Hom}(\mathbb C^l,\mathbb C^k),
\qquad q=kl,
\]

with its complex Hilbert–Schmidt inner product, define the self-adjoint operators

\[
D_I Z=B_IZ-ZC_I,
\qquad e=D_1>0,
\qquad S=\sum_{I=1}^9D_I^2.
\tag{1}
\]

The positivity of \(e\) fixes the ordering of the two separated spectral blocks. In the one-matrix gauge the cross component of \(X_1\) is zero, leaving eight complex cross coordinates \(z_i\in\mathcal H\), \(2\le i\le9\).

The frozen principal bosonic kinetic and potential matrices on \(\mathcal H^8\) are

\[
\begin{aligned}
G_{ij}&=\delta_{ij}1+D_i e^{-2}D_j,\\
L_{ij}&=\delta_{ij}S-D_jD_i+[D_i,D_j]\\
&=\delta_{ij}S-D_iD_j+2[D_i,D_j].
\end{aligned}
\tag{2}
\]

Both matrices are self-adjoint, and \(G\ge1\). The \(G-1\) term is the principal fast-momentum part of the gauge-orbit kinetic form. The term \(2[D_i,D_j]\) in \(L\) includes the background commutator paired with the quadratic cross commutator. It must not be omitted when retaining the full quadratic Hessian.

Let \(G_{\mathbb R},L_{\mathbb R}\) be the realifications of these operators on \(16q\) real orthonormal cross coordinates \(y\), and let \(p=-i\nabla_y\). If \(L>0\), define

\[
H_b^{\mathrm{quad}}
=\frac1{2N}p^TG_{\mathbb R}p
+\frac N2y^TL_{\mathbb R}y.
\tag{3}
\]

Its positive frequencies are the eigenvalues of

\[
\Omega_b=\sqrt{G^{1/2}LG^{1/2}}
\quad\text{on }\mathcal H^8,
\tag{4}
\]

each repeated twice in the real oscillator. In particular, the bosonic ground energy is

\[
E_b=\operatorname{Tr}_{\mathcal H^8}\Omega_b.
\tag{5}
\]

The factor in (5) is one, not one half: each complex coordinate contains two real oscillators.

The cross fermions have \(16q\) complex modes in the fixed oriented-color polarization. Their one-particle operator is

\[
h=\sum_{I=1}^9\Gamma^I\otimes D_I
\quad\text{on }\mathbb C^{16}\otimes\mathcal H.
\tag{6}
\]

Since \(\operatorname{Tr}h=0\), their quadratic Hamiltonian is \(F^{\mathrm{quad}}=d\Gamma(h)\), with ground energy

\[
E_f=-\frac12\operatorname{Tr}|h|.
\tag{7}
\]

This formula does not require exact \(\lambda,-\lambda\) pairing in the spectrum of \(h\). It follows by filling its negative eigenvalues and using zero trace. The model studied below is

\[
H_{\mathrm{fast}}^{\mathrm{quad}}=H_b^{\mathrm{quad}}+F^{\mathrm{quad}}.
\tag{8}
\]

## Commuting check

If all \(D_I\) commute, then direct multiplication gives

\[
GL=S1_8,
\qquad h^2=1_{16}\otimes S.
\tag{9}
\]

Hence \(E_b=8\operatorname{Tr}\sqrt S\), \(E_f=-8\operatorname{Tr}\sqrt S\), and the vacuum energy is exactly zero.

The orbit kinetic term in \(G\) is essential even in this simplest case. For scalar operators \(D_1=r>0\), \(D_2=a\), and all other \(D_I=0\), omitting it gives bosonic ground energy

\[
r+7\sqrt{r^2+a^2}
\]

against fermionic ground energy \(-8\sqrt{r^2+a^2}\). The resulting defect is

\[
r-\sqrt{r^2+a^2}<0\quad(a\ne0),
\tag{10}
\]

although every background commutator vanishes. Thus a commutator-squared defect estimate is false for that reduced kinetic model. With the correct \(G\), all eight bosonic frequencies are \(\sqrt{r^2+a^2}\).

## Fermion estimate

Write

\[
\begin{aligned}
\mathcal C&=\sum_{I<J}\Gamma^I\Gamma^J\otimes[D_I,D_J],\\
J^2&=\sum_{I<J}\|[D_I,D_J]\|_{\mathrm{HS}(\mathcal H)}^2.
\end{aligned}
\tag{11}
\]

Then

\[
h^2=1_{16}\otimes S+\mathcal C,
\qquad
\operatorname{Tr}_{\mathrm{spin}}\mathcal C=0,
\qquad
\operatorname{Tr}\mathcal C^2=16J^2.
\tag{12}
\]

The last identity follows from orthogonality of the distinct Clifford two-forms; both \(\Gamma^I\Gamma^J\) and \([D_I,D_J]\) are anti-Hermitian, so their tensor product is Hermitian.

The scalar function \(A\mapsto\operatorname{Tr}\sqrt A\) is concave on positive matrices. Its tangent at \(1_{16}\otimes S\), in the direction \(\mathcal C\), has zero linear term by the middle identity in (12). Consequently,

\[
\boxed{\quad
E_f\ge-8\operatorname{Tr}_{\mathcal H}\sqrt S.
\quad}
\tag{13}
\]

This bound is valid without a small-commutator assumption. Possible zero eigenvalues at the endpoint are handled by continuity.

There is also a two-sided quantitative comparison. If \(D_1\ge r1\) and \(c=\|\mathcal C\|_{\mathrm{op}}<r^2\), the trace-square-root Hessian estimate from [signed curvature](cluster-amplitude-review.md#signed-curvature) gives

\[
0\le E_f+8\operatorname{Tr}\sqrt S
\le\frac{\operatorname{Tr}\mathcal C^2}
{4r\bigl(r+\sqrt{r^2-c}\bigr)^2}.
\tag{14}
\]

For example, this follows by integrating the second derivative along \(1_{16}\otimes S+t\mathcal C\ge(r^2-tc)1\). For a Hermitian perturbation \(K\) and a positive matrix with eigenvalues at least \(a\), that second derivative is bounded below by \(-\operatorname{Tr}K^2/(4a^{3/2})\). Formula (14) has the desired \(J^2/r^3\) scale when \(c/r^2\) stays below one.

## Boson estimate

Assume a scalar longitudinal separation \(R>0\) and write

\[
D_1=R1+A_1,
\qquad D_i=A_i\quad(2\le i\le9),
\qquad
\max_I\|A_I\|_{\mathrm{op}}\le M\le R/20.
\tag{15}
\]

These norms are norms of operators on \(\mathcal H\). A bound \(M_0\) on the individual traceless matrices in each of the two blocks gives a bound \(2M_0\) on their left-minus-right operators. Transverse relative scalar centers must also satisfy (15) when they are included in the \(A_i\). No reduction of arbitrarily oriented, large relative centers to this hypothesis is asserted here.

Under (15),

\[
\boxed{\quad
\left|\operatorname{Tr}_{\mathcal H^8}\sqrt{G^{1/2}LG^{1/2}}
-8\operatorname{Tr}_{\mathcal H}\sqrt S\right|
\le\frac{C_*}{R^3}
\sum_{I<J}\|[A_I,A_J]\|_{\mathrm{HS}(\mathcal H)}^2,
\quad C_*=11\,000\,000.
\quad}
\tag{16}
\]

The deliberately loose constant is independent of both block ranks. The proof below controls analytic noncommutative words, including the noncommutation of the kinetic and potential matrices. It does not replace their product by commuting frequencies.

Put \(x_I=A_I/R\) and \(t=M/R\). The absolute coefficient row-sum majorants for \(G\) and \(L/R^2\), as formal word series, are

\[
g(u)=1+\frac{8u^2}{(1-u)^2},
\qquad
\ell(u)=1+2u+29u^2.
\tag{17}
\]

For the second formula, a diagonal entry has majorant \(1+2u+8u^2\), and each of the seven off-diagonal entries has majorant \(3u^2\). The first formula uses the absolutely convergent word expansion of \((1+x_1)^{-2}\). Define

\[
e(u)=g(u)\ell(u)-1,
\qquad s(u)=2u+9u^2.
\tag{18}
\]

Then \(e(u)\) bounds the coefficient row sum of \(GL/R^2-1\), and \(s(u)\) bounds that of \(S/R^2-1\). At \(\rho=1/10\), \(e(\rho)<0.638\), so all square-root series used below converge absolutely. Moreover,

\[
\|L/R^2-1\|\le2t+29t^2\le0.1725,
\tag{19}
\]

which proves \(L>0\). Similarity of \(GL\) to \(G^{1/2}LG^{1/2}\) identifies their principal square-root traces.

Take the trace over the eight vector indices in the difference

\[
\sqrt{GL/R^2}-1_8\sqrt{S/R^2},
\]

but do not take the color trace yet. This gives a word series \(P(x)=\sum_w c_ww(x)\) with real coefficients. Setting the letters to commuting scalar variables makes it identically zero by (9). Thus the sum of \(c_w\) over every fixed multiset of letters is zero. An absolute coefficient majorant for \(P\) is

\[
\mathcal B(u)
=8\left[4-\sqrt{1-e(u)}-\sqrt{1-s(u)}\right],
\qquad \mathcal B(1/10)<21.
\tag{20}
\]

The factor eight counts vector indices only; it does not count color dimension. The identity \(\sum_{k\ge0}|\binom{1/2}{k}|v^k=2-\sqrt{1-v}\) gives (20).

Here is the trace-word estimate that supplies two commutators. Let \(w\) have length \(n\), and let \(w_{\mathrm{sort}}\) put the same letters in a fixed canonical order. For Hermitian letters with operator norms at most \(t\),

\[
\left|\operatorname{Re}\operatorname{Tr}
\bigl(w-w_{\mathrm{sort}}\bigr)\right|
\le\frac{n(n-1)(n-2)(n-3)}8\,
t^{n-4}J_x^2,
\qquad
J_x^2=\sum_{I<J}\|[x_I,x_J]\|_{\mathrm{HS}}^2.
\tag{21}
\]

The right side is interpreted as zero for \(n<4\). To prove it, sort the word using at most \(n(n-1)/2\) adjacent swaps. A single swap has the form \(\operatorname{Tr}U[x_I,x_J]V\). Since the commutator is anti-Hermitian,

\[
\operatorname{Re}\operatorname{Tr}U[x_I,x_J]V
=\frac12\operatorname{Tr}[x_I,x_J]
\bigl(VU-(VU)^\dagger\bigr).
\]

Reverse the word \(VU\), of length \(n-2\), using at most \((n-2)(n-3)/2\) adjacent swaps. Each resulting trace contains two basic commutators; Schatten Hölder bounds it by \(t^{n-4}J_x^2\). Multiplication of the two swap counts and the factor one half proves (21).

Let \(f(u)=\sum_w|c_w|u^{|w|}\). The vanishing coefficient sum for each multiset permits replacing every word by \(w-w_{\mathrm{sort}}\) before taking its real color trace. Therefore

\[
|\operatorname{Tr}P(x)|
\le\frac{J_x^2}{8}f^{(4)}(t)
\le\frac{3\mathcal B(\rho)}{(\rho-t)^4}J_x^2
\le10\,080\,000\,J_x^2.
\tag{22}
\]

The second inequality is the elementary Cauchy derivative bound on the circle centered at \(t\) of radius \(\rho-t\), using \(|f(z)|\le\mathcal B(\rho)\). The trace in (22) is real because it is the difference of the two positive-frequency traces. Finally, multiply by \(R\) and use \(J_x^2=R^{-4}\sum_{I<J}\|[A_I,A_J]\|_{\mathrm{HS}}^2\). This proves (16), with room in the stated constant.

## Vacuum and trace consequence

In (15), commutators of the \(A_I\) equal those of the \(D_I\). Combining (13) and (16) gives

\[
E_{\mathrm{vac}}:=E_b+E_f
\ge-\frac{C_*J^2}{R^3}.
\tag{23}
\]

This is an all-state lower bound for the specified quadratic Hamiltonian, not merely an expectation in a chosen fast vacuum. Diagonalizing its two commuting bosonic and fermionic sectors gives the exact decomposition

\[
H_{\mathrm{fast}}^{\mathrm{quad}}
=E_{\mathrm{vac}}+\sum_{a=1}^{16q}\omega_a n_a^{(b)}
+\sum_{b=1}^{16q}\nu_b n_b^{(f)},
\qquad \omega_a,\nu_b\ge R/2.
\tag{24}
\]

For the bosons, (19) and \(G\ge1\) give \(\omega_a\ge\sqrt{0.8275}\,R\). For the fermions, \(\|h-R\Gamma^1\|\le9M\) gives \(\nu_b=|\lambda_b(h)|\ge R-9M\ge0.55R\). Thus the common lower gap in (24) is conservative. It follows that

\[
\boxed{\quad
\operatorname{Tr}e^{-\beta H_{\mathrm{fast}}^{\mathrm{quad}}}
\le\exp\!\left(\frac{\beta C_*J^2}{R^3}\right)
\coth(\beta R/4)^{16q}.
\quad}
\tag{25}
\]

The trace in (25) includes every bosonic and fermionic excitation of this quadratic model. No fast-vacuum restriction is imposed.

The defect has the correct internal potential scale. For genuine left-minus-right operators, tracefreeness of matrix commutators gives

\[
J^2
=l\sum_{I<J}\|[B_I,B_J]\|_{\mathrm{HS}}^2
+k\sum_{I<J}\|[C_I,C_J]\|_{\mathrm{HS}}^2.
\tag{26}
\]

If the ambient rank is \(N\ge k+l\) and \(V_{\mathrm{int}}\) denotes the complete internal block quartic with coefficient \(N/2\), then \(J^2\le2V_{\mathrm{int}}\). Thus (23) costs at most \((2C_*/R^3)V_{\mathrm{int}}\). This is a small fractional quartic loss at large separation. It does not by itself preserve all internal BFSS coefficients, or prove stability after that coefficient loss.

## Exact-chart limitation

The exact reduced kinetic form contains, schematically and with the known cross-gap metric,

\[
\frac1{2N}\left(
|P_A|^2+|P_Z|^2
+\left\|e^{-1}\left\{
\sum_{i=2}^9[A_i,P_{Z_i}]
+\sum_{i=2}^9[Z_i,P_{A_i}]
+Q_{F,\mathrm{cross}}\right\}\right\|^2
\right).
\tag{27}
\]

Formula (2) retains the principal \(P_Z^2\) contribution at \(Z=0\) and freezes the backgrounds. The complete square (27) is nonnegative, but its \([Z,P_A]\) term can interfere with the \([A,P_Z]\) term. Minimizing over a slow momentum can reduce the effective fast kinetic coefficient. It is therefore invalid to drop the slow kinetic energy and retain \(G\) as an automatic operator lower bound. The fermionic gauge charge also enters the same square. For more than two blocks, cross–cross commutators additionally have cross components.

Likewise, (2) is the quadratic potential expansion. Mixed higher-order terms in the full transverse quartic have not been bounded by (16). A background-gauge normal Hessian cannot silently replace the axial Hessian: on a noncommuting, nonstationary background, the force in a gauge direction contributes to the change of quadratic coordinates.

What is now established is a dimension-free, commutator-squared vacuum estimate and a complete excitation trace bound for the correctly normalized frozen principal model. The missing step is a comparison from the actual localized BFSS form to this model that controls the mixed derivatives and nonlinear interactions without restoring an uncontrolled negative term proportional to the background amplitude squared. Neither the full thermal limit nor the mass-removal limit follows from the frozen theorem.

## Finite verification

A NumPy calculation executed through \(\texttt{uv run}\) checked the normalizations on two rank-two blocks, so \(\dim_{\mathbb C}\mathcal H=4\), with longitudinal scalar separation \(R=20\). Independent traceless Hermitian backgrounds had individual block operator norms at most \(0.35\), giving \(M/R=0.035\) for the induced left-minus-right operators. The calculation used NumPy generator seed \(91827\) and the standard four-Pauli-factor construction of nine Clifford generators.

The actual \(32\)-dimensional complex bosonic frequency matrix and \(64\)-dimensional Dirac matrix gave bosonic defect approximately \(2.0661\times10^{-5}\), fermionic defect approximately \(8.1887\times10^{-4}\), and vacuum energy approximately \(8.3953\times10^{-4}\). The relative error in \(\operatorname{Tr}\mathcal C^2=16J^2\) was \(6.8\times10^{-16}\); the smallest bosonic and fermionic gaps exceeded \(19.75\). The heat-trace inequality, the scalar commuting counterexample (10), and the bound \(\mathcal B(1/10)=20.44019\ldots<21\) all passed. These checks test finite-matrix coefficients and normalizations, not the missing comparison to the complete BFSS operator.
