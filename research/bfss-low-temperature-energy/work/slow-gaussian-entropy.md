# Slow Gaussian entropy

This note extends the [adaptive Gaussian entropy obstruction](adaptive-gaussian-entropy.md) to arbitrary quantum mixtures of slow eigenvalue envelopes, including arbitrary entanglement between the slow coordinates and the fermion labels. The transverse bosons still use one common conditional pure Gaussian field. The exact singlet compression retains the slow oscillator and a positive matrix potential. A heat-trace estimate then gives the same planar \(u^{3/4}\) entropy upper bound as before. At fixed positive scalar mass, the entropy of the slow marginal alone is at most \(O(N\log N)\).

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [reviewed adaptive construction](adaptive-gaussian-review.md) were read. This is a result about a precisely specified class of actual singlet trial states of the original Hamiltonian. It is not an upper bound on the full BFSS heat trace or spectral entropy. In particular, different Gaussian labels at the same slow coordinate, normal-coordinate-dependent fermion factors, and non-Gaussian transverse bosons remain outside the class. The complete theorem passed the [independent review](slow-gaussian-review.md), with a separate check of the heat-trace, arbitrary-density entropy, and ordered-limit arguments.

## Hilbert space

Fix \(N\ge2\), \(m>0\), and the trace-free ordered Weyl chamber

\[
\mathcal W_N=\left\{\lambda\in\mathbb R^N:
\sum_a\lambda_a=0,\quad\lambda_1<\cdots<\lambda_N\right\}.
\tag{1}
\]

Write \(\Lambda=\operatorname{diag}\lambda\), \(\omega_{ab}=\lambda_b-\lambda_a>0\) for \(a<b\), and

\[
\Delta(\lambda)=\prod_{a<b}(\lambda_b-\lambda_a).
\tag{2}
\]

Let \(\mathcal F_N\) be the complete BFSS fermion space and \(\mathcal F_N^T\) its subspace fixed by the diagonal gauge torus. This is a fixed finite-dimensional subspace in the diagonal matrix frame. Define

\[
\mathcal H_{\rm red}
=L^2(\mathcal W_N,d\lambda)\otimes\mathcal F_N^T.
\tag{3}
\]

No common scalar envelope or fixed conditional fermion spectrum is imposed on this Hilbert space.

Choose one smooth field \(b_\lambda(Y)\) of normalized positive real Gaussians in the other eight matrices \(Y=(X_2,\ldots,X_9)\). The off-diagonal roots are independent, with precision \(\sigma_{ab}(\lambda)>0\) on each root's sixteen real transverse coordinates. The Cartan factor is any centered real Gaussian independent of those roots; correlations among its Cartan coordinates are allowed. The covariance is smooth and nondegenerate on every compact subset of \(\mathcal W_N\). Each Gaussian is torus invariant.

The exact singlet isometry is

\[
(\mathcal I_b f)(g\Lambda g^{-1},gYg^{-1})
=c_N^{-1/2}\Delta(\lambda)^{-1}
U_F(g)b_\lambda(Y)f(\lambda).
\tag{4}
\]

The torus condition in (3) makes this independent of the residual diagonalizer. The ordered chamber fixes the Weyl multiplicity. The matrix coarea measure is \(c_N\Delta^2d\lambda\,d\mu\), and all conditional Gaussians have unit norm. Consequently

\[
\|\mathcal I_b f\|=\|f\|.
\tag{5}
\]

For every density matrix \(\rho\) on \(\mathcal H_{\rm red}\), the physical state \(\widehat\rho=\mathcal I_b\rho\mathcal I_b^*\) is supported on gauge singlets and has exactly the same nonzero spectrum:

\[
S(\widehat\rho)=S(\rho).
\tag{6}
\]

The density matrix \(\rho\) may have arbitrary off-diagonal slow-coordinate kernels and arbitrary slow–fermion entanglement. The field \(b_\lambda\) is shared by the whole density matrix. Mixing distinct Gaussian fields at the same \(\lambda\) does not satisfy this assumption merely because every individual component is Gaussian.

Start with \(f\in C_c^\infty(\mathcal W_N;\mathcal F_N^T)\) and close the pulled-back physical quadratic form. Denote its Friedrichs operator by \(H_b\). The statements below apply to every density matrix of finite \(H_b\)-energy in this form closure. This convention includes the already established regular-support construction and its finite-rank Gaussian-block form approximants. It does not assume a boundary condition at an internal eigenvalue collision without form-domain justification.

## Positive compression

The harmonic Vandermonde removes the scalar Jacobian term from the radial kinetic form, as proved in the preceding adaptive note. After this flattening,

\[
\begin{aligned}
\int dY\,\bigl|\partial_{\lambda_j}(b_\lambda f)\bigr|^2
&=|\partial_{\lambda_j}f|^2
+\|\partial_{\lambda_j}b_\lambda\|_{L^2(dY)}^2|f|^2\\
&\ge|\partial_{\lambda_j}f|^2.
\end{aligned}
\tag{7}
\]

Here \(b_\lambda\) is real and normalized, so \(\int b_\lambda\partial_{\lambda_j}b_\lambda\,dY=0\). The identity is componentwise in the full fixed fermion frame; parameter-dependent fermion rotations are part of \(f\) and their derivative cost is retained. There is no need to replace a varying fermion subbundle by an uncontrolled connection. The remaining gauge-orbit kinetic squares are nonnegative.

Keep the complete distinguished-matrix regulator together with the derivative term in (7):

\[
L_m=-\frac1{2N}\Delta_\lambda+\frac{Nm^2}{2}|\lambda|^2
\tag{8}
\]

with Dirichlet realization on \(\mathcal W_N\). The flat trace-free dimension is \(d_s=N-1\). On the full trace-free hyperplane, (8) is an oscillator of frequency \(m\), independent of its kinetic mass \(N\).

Choose a fixed spin complex structure commuting with \(\Gamma^1\). Since all ordered root gaps have fixed sign, the background fermion ground polarization is independent of \(\lambda\). Let \(\widehat n^F_{ab}\) be the associated root excitation-number operators, with spectrum in \(\{0,\ldots,16\}\). They commute with the gauge torus. Define

\[
K_\sigma(\lambda)=\sum_{a<b}\sigma_{ab}(\lambda)\widehat n^F_{ab},
\qquad
A(\lambda)=\frac1{N^2}\sum_{a<b}\sigma_{ab}(\lambda)^{-1}.
\tag{9}
\]

The exact conditional transverse calculation from the adaptive note applies as an operator inequality on the fermion fiber. Its ingredients are the rootwise bound

\[
\frac{4(\sigma-\omega)^2}{\sigma}
+\omega\widehat n^F
\ge\frac\sigma4\widehat n^F,
\qquad 0\le\widehat n^F\le16,
\tag{10}
\]

and the Gaussian quartic expectation

\[
\langle V_4\rangle_{b_\lambda}
\ge\frac7N\sum_a\left(\sum_{b\ne a}\sigma_{ab}^{-1}\right)^2
\ge28N^2A(\lambda)^2.
\tag{11}
\]

The independent centered Cartan Gaussian only adds nonnegative quartic variance. Its kinetic and scalar-mass terms are nonnegative. The transverse Yukawa expectation is zero because the Gaussian is centered and every fermion vector is independent of \(Y\). These facts hold for each vector \(f(\lambda)\); no product assumption between \(\lambda\) and its fermion value is used.

Equations (7)–(11) yield the actual physical compression bound

\[
\boxed{
H_b\ge\mathcal K_{b,m}
:=L_m\otimes1
+\frac14K_\sigma(\lambda)
+28N^2A(\lambda)^2\,1.}
\tag{12}
\]

This is a quadratic-form statement on the stated closure. All terms on the right are nonnegative. Unlike a frozen-fiber comparison with a negative scalar remainder, (12) retains the full slow oscillator with no such remainder. It uses the pure Gaussian factorization and exact single-matrix spectral coordinates; it is not a form inequality for unrestricted BFSS states.

## Fiber trace

Put \(V(\lambda)=K_\sigma(\lambda)/4+28N^2A(\lambda)^2\). Enlarging only the comparison fiber trace from \(\mathcal F_N^T\) to \(\mathcal F_N\), while leaving the physical density matrix unchanged, gives

\[
\operatorname{tr}_{\mathcal F_N^T}e^{-\beta V(\lambda)}
\le256^{N-1}e^{-28\beta N^2A(\lambda)^2}
\prod_{a<b}(1+e^{-\beta\sigma_{ab}(\lambda)/4})^{16}.
\tag{13}
\]

The Cartan fermion multiplicity is \(256^{N-1}\). The full count \(16\binom N2+8(N-1)=8(N^2-1)\) agrees with the given Clifford Hilbert space. The operators in (9) preserve the torus-fixed fiber, so the trace enlargement is legitimate; no assertion that a gauge-invariant density is supported on singlets is involved.

For \(x>0\), \(\log(1+e^{-x})\le1/(ex)\). Therefore the root product contributes at most \(64N^2A/(e\beta)\) to its logarithm. Completing the scalar square gives

\[
\sup_{A\ge0}\left[-28\beta A^2+\frac{64A}{e\beta}\right]
=\frac{256}{7e^2\beta^3},
\qquad A_{\rm max}=\frac8{7e\beta^2}.
\tag{14}
\]

Consequently the pointwise bound is uniform in the Gaussian field and in the eigenvalues:

\[
\boxed{
\operatorname{tr}_{\mathcal F_N^T}e^{-\beta V(\lambda)}
\le256^{N-1}
\exp\!\left(\frac{256N^2}{7e^2\beta^3}\right).}
\tag{15}
\]

## Complete comparison trace

The form version of Golden–Thompson, or the finite-fiber heat argument in the [regular-tube theorem](regular-tube-heat.md#finite-bundle-heat-estimate), gives

\[
\operatorname{Tr}e^{-\beta\mathcal K_{b,m}}
\le\int_{\mathcal W_N}
k_{\beta,m}(\lambda,\lambda)
\operatorname{tr}_{\mathcal F_N^T}e^{-\beta V(\lambda)}\,d\lambda,
\tag{16}
\]

where \(k_{\beta,m}\) is the scalar Dirichlet heat kernel of (8). The finite-dimensional fermion fiber and the nonnegative locally bounded matrix potential allow exhaustion and form approximation. There is no infinite-dimensional fiber or moving Gaussian basis left in (16): the Gaussian derivative contribution has already been kept as a nonnegative term and discarded in (12).

A direct alternative follows from the fact that the number operators in (9) are fixed commuting matrices. Decompose into their common occupation basis, apply scalar Feynman–Kac to each potential, and use convexity along a closed scalar path:

\[
\sum_\eta\exp\!\left[-\int_0^\beta V_\eta(\lambda_s)\,ds\right]
\le\frac1\beta\int_0^\beta
\sum_\eta e^{-\beta V_\eta(\lambda_s)}\,ds.
\tag{17}
\]

Equation (15) bounds the last expression uniformly. This also proves the needed product of the fiber bound and the scalar trace, without any operator-monotonicity assertion for the exponential. If desired, one first truncates the nonnegative potentials and exhausts the base, then takes the monotone form limits.

The scalar Dirichlet domain can be enlarged to the entire trace-free hyperplane, whose oscillator trace is \([2\sinh(\beta m/2)]^{-(N-1)}\). Combining this with (12), (15), and (16) proves

\[
\boxed{\begin{aligned}
\operatorname{Tr}_{\mathcal H_{\rm red}}e^{-\beta H_b}
&\le\operatorname{Tr}_{\mathcal H_{\rm red}}e^{-\beta\mathcal K_{b,m}}\\
&\le256^{N-1}[2\sinh(\beta m/2)]^{-(N-1)}
\exp\!\left(\frac{256N^2}{7e^2\beta^3}\right).
\end{aligned}}
\tag{18}
\]

The first inequality uses min–max for the form ordering. The finite trace estimate also establishes compact resolvent for the comparison and compressed operators. The trace on the left is the Gaussian trial compression, not the complete singlet BFSS trace.

## Arbitrary density entropy

Let \(\rho\) be any density matrix of finite compressed energy and put

\[
u=\frac1{N^2}\operatorname{Tr}(\rho H_b)
=\frac1{N^2}\operatorname{Tr}(\widehat\rho H_{N,m}).
\tag{19}
\]

The Gibbs entropy inequality for \(\mathcal K_{b,m}\), followed by (12) and (18), gives for every \(\beta>0\)

\[
\boxed{
\frac{S(\widehat\rho)}{N^2}
\le\beta u+\frac{256}{7e^2\beta^3}
+\frac{N-1}{N^2}
\left[8\log2-\log(2\sinh(\beta m/2))\right].}
\tag{20}
\]

This also proves finiteness of the entropy whenever the mean energy is finite. It does not use conditional von Neumann entropy, a position-measurement entropy, or a continuity estimate. Thus arbitrary slow–fermion entanglement and arbitrary rank of the slow density matrix are already included.

For fixed \(u>0\), write

\[
C_P=\frac{256}{7e^2},\qquad
\beta_u=(3C_P/u)^{1/4},\qquad
C_S=\frac{4C_P^{1/4}}{3^{3/4}}
=\frac{16}{3^{3/4}7^{1/4}\sqrt e}.
\tag{21}
\]

For every state with energy density at most \(u\), equation (20) at \(\beta_u\) gives the explicit finite-rank bound

\[
\frac{S(\widehat\rho)}{N^2}
\le C_Su^{3/4}
+\frac{N-1}{N^2}
\left[8\log2-\log(2\sinh(\beta_um/2))\right].
\tag{22}
\]

The leading constant equals the improved allocation constant in the adaptive Gaussian note. Allowing all slow envelopes changes only the subplanar oscillator term at fixed positive mass.

## Slow marginal

Let \(\rho_s=\operatorname{Tr}_{\mathcal F_N^T}\rho\). From (12), its scalar oscillator energy satisfies

\[
E_s:=\operatorname{Tr}(\rho_sL_m)
\le\operatorname{Tr}(\rho H_b)=N^2u.
\tag{23}
\]

Extend the Dirichlet state by zero to the full trace-free hyperplane. This preserves its entropy and scalar quadratic form. For every \(\eta>0\), the scalar oscillator Gibbs bound gives

\[
S(\rho_s)
\le\eta E_s-(N-1)\log(2\sinh(\eta m/2))
\le\eta E_s-(N-1)\log(\eta m).
\tag{24}
\]

Since \(E_s\ge(N-1)m/2>0\), choosing \(\eta=(N-1)/E_s\) is legitimate. Thus

\[
\boxed{
S(\rho_s)
\le(N-1)\left[1+\log\frac{E_s}{(N-1)m}\right]
\le(N-1)\left[1+\log\frac{N^2u}{(N-1)m}\right].}
\tag{25}
\]

For fixed \(m>0\) and bounded mean energy density, this is \(O(N\log N)\), uniformly over the number of slow envelopes and their entanglement with fermions. It rules out planar entropy carried solely by those slow eigenvalue modes within the retained-oscillator class. The full entropy bound (20) is stronger than merely adding this marginal estimate to the dimension of the fermion space: it also uses the quartic cost of inexpensive fermion channels.

The same elementary oscillator estimate applies to any genuine collection of \(d_s\) orthonormal slow coordinates for which the complete trial compression retains \(-\Delta/(2N)+Nm^2|q|^2/2\) as a positive summand. If \(d_s\le9(N-1)\), energy \(O(N^2)\) still gives entropy \(O(N\log N)\). A hierarchy of disjoint block partitions has only \(\sum_v(c_v-1)=L-1\le N-1\) independent relative-center directions per spatial component, where \(c_v\) is the number of children of an internal node and \(L\) the number of leaves. Counting a relative center again at successive levels does not create new canonical coordinates. Applying this observation to a particular interacting hierarchy still requires its positive retained-oscillator estimate; the coordinate count alone is not an energy comparison.

## Ordered limit

For precision, let \(\mathfrak S_{N,m}^{G}(u)\) be the supremum of \(S(\widehat\rho)/N^2\) over all admissible common Gaussian fields and all reduced densities in their stated form closures with mean energy at most \(N^2u\), with the supremum of an empty class defined as \(-\infty\). The preceding bound is uniform in that field and density. For every fixed \(u,m>0\),

\[
\limsup_{N\to\infty}\mathfrak S_{N,m}^{G}(u)
\le C_Su^{3/4},
\qquad
\boxed{
\limsup_{m\downarrow0}\limsup_{N\to\infty}
\mathfrak S_{N,m}^{G}(u)
\le C_Su^{3/4}.}
\tag{26}
\]

One can equivalently apply (26) directly to any family of admissible states; no existence of a supremum-attaining state or thermal limit is asserted. The vanishing slow contribution follows in the same order from (25):

\[
\limsup_{m\downarrow0}\limsup_{N\to\infty}
\frac{S(\rho_s)}{N^2}=0
\tag{27}
\]

for every such family with a fixed uniform energy-density bound. Entropies are nonnegative, so the upper bound implies equality to zero for the displayed upper limits.

The order matters. The finite-rank correction in (20) contains a term of order \(\log(1/m)/N\) at small mass. It vanishes when rank tends to infinity at each fixed positive mass. It need not vanish along a simultaneous sequence with \(\log(1/m_N)\) of order \(N\). The result therefore does not discard the known fixed-rank infrared entropy or interchange the limits in the problem.

The new conclusion is that independent slow eigenvalue envelopes, even entangled with the fermions, do not provide a route around the Gaussian \(u^{3/4}\) obstruction in the prescribed rank-first order. A stronger entropy mechanism must leave at least one of the explicitly retained class assumptions. No statement about the entropy of unrestricted BFSS states follows from (26).
