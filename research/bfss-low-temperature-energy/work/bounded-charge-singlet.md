# Bounded charge-to-singlet comparison

This note proves an actual rank-uniform comparison between charged multiplicity heat traces and the singlet heat trace of the complete canonical internal BFSS Hamiltonian on a bounded symmetric domain. It uses positivity only for a scalar-boson reference with the complete fermion Fock space. Parity then supplies a lower bound for the interacting singlet trace, without assuming positivity of the interacting gauge-twisted trace or of fermion path weights.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) fix the Hamiltonian and regulator conventions. The [Gauss heat theorem](two-block-gauss-heat.md) supplies the actual two-block application. The resulting comparison closes its charged representation sum into a product of internal singlet traces, at the explicit additional scalar cost \(9M d_{\rm int}\) in physical inverse-temperature units. This restores an amplitude-dependent cost; it does not prove a global singlet recurrence or a prescribed thermal limit.

## Canonical internal statement

Fix a block rank \(n\ge2\), an ambient coefficient \(N\ge n\), and \(d_n=n^2-1\). Let \(\mathcal O\) be a nonempty bounded open subset of the nine traceless Hermitian matrix space \(\operatorname{Herm}_0(n)^{\oplus9}\), such that

\[
g\mathcal O g^{-1}=\mathcal O,
\qquad -\mathcal O=\mathcal O,
\qquad \max_I\|A_I\|_{\rm op}<M
\quad(A\in\mathcal O).
\tag{1}
\]

The first condition holds for every \(g\in SU(n)\). The parity condition is essential to the proof below. The operator-norm amplitude domain in the Gauss heat theorem satisfies all three conditions.

Use the full fermion space \(\mathcal F_n\) of sixteen real adjoint Majoranas, of dimension \(2^{8d_n}\). On \(L^2(\mathcal O)\otimes\mathcal F_n\), define the Dirichlet canonical internal Hamiltonian

\[
\begin{aligned}
H&=H_0+F(A),\\
H_0&=H_B\otimes1_{\mathcal F_n},\\
H_B&=-\frac1{2N}\Delta_A
+\frac N2\sum_{I<J}\|[A_I,A_J]\|_{\rm HS}^2
+\frac{Nm^2}{2}\sum_I\operatorname{Tr}A_I^2.
\end{aligned}
\tag{2}
\]

Here \(F\) is exactly the original internal Yukawa operator, with its prescribed coefficient. In particular, the block's kinetic and quartic coefficients use \(N\), not \(n\). Take \(m\ge0\); heat traces are finite on the bounded Dirichlet domain even when \(m=0\). The application to the prescribed physical trace uses \(m>0\).

Decompose the complete internal gauge representation and its Hamiltonian as

\[
\mathcal H_{\mathcal O}
=\bigoplus_\lambda V_\lambda\otimes\mathcal M_\lambda,
\qquad
H=\bigoplus_\lambda1_{V_\lambda}\otimes h_\lambda.
\]

For \(u>0\), write

\[
Z_\lambda(u)=\operatorname{Tr}_{\mathcal M_\lambda}e^{-u h_\lambda},
\qquad d_\lambda=\dim V_\lambda,
\qquad Z_s(u)=Z_0(u).
\tag{3}
\]

Absent representations contribute zero. The trace \(Z_\lambda\) excludes the representation dimension; \(Z_s\) is the actual interacting singlet trace.

Then every representation satisfies

\[
\boxed{
\frac{Z_\lambda(u)}{d_\lambda}
\le e^{72uM d_n}Z_s(u).
}
\tag{4}
\]

The constant is independent of \(n\), \(N\), \(m\), and \(\lambda\), apart from the explicit dimension \(d_n\). For a rank-one block, take its internal Hilbert space and singlet trace to be one-dimensional and equal to one; there is no nontrivial internal representation.

## Actual Yukawa norm

The bound used here retains every internal fermion vector. For a fixed spatial index \(I\), diagonalize \(A_I\) with eigenvalues \(a_1,\ldots,a_n\), and diagonalize the real symmetric \(\Gamma^I\). Each positive color root has sixteen independent fermionic modes with single-mode eigenvalues \(\pm(a_a-a_b)/2\), up to the common Yukawa sign. Consequently

\[
\|F_I(A_I)\|
=8\sum_{a<b}|a_a-a_b|
\le8n(n-1)M
\le8d_nM.
\]

The Yukawa coefficient has no additional ambient-rank factor. Summing the nine spatial terms gives the bounded multiplication operator estimate

\[
\boxed{\|F(A)\|\le72M d_n=:L.}
\tag{5}
\]

This is the same complete-state normalization used in [coherent block stability](coherent-block-stability.md#internal-coefficient-retained). Since the domain is bounded, all scalar potentials in (2) are bounded there, and (5) is a bounded perturbation of the Dirichlet operator \(H_0\). Its full and restricted heat traces are finite.

## Reference character positivity

The reference \(H_0\) retains the complete fermion space but has no Yukawa interaction. Let

\[
\Theta_0(g;u)
=\operatorname{Tr}\bigl(U(g)e^{-uH_0}\bigr).
\tag{6}
\]

The scalar Dirichlet Schrödinger heat kernel \(k_{B,u}(A,A')\) is nonnegative. Gauge conjugation preserves its domain and measure, so the scalar bosonic twisted trace is an integral of the nonnegative off-diagonal kernel \(k_{B,u}(g^{-1}Ag,A)\). Kernel Cauchy–Schwarz and covariance bound this integrand by \(k_{B,u}(A,A)\), making the formula integrable. It is therefore nonnegative for every \(g\).

Choose a gauge-invariant complex polarization pairing the sixteen real spin copies into eight complex adjoint species. The complete fermion representation is

\[
\mathcal F_n\cong\Lambda\bigl(\mathfrak{sl}_n(\mathbb C)^{\oplus8}\bigr),
\qquad
\chi_F(g)=\det\nolimits_{\mathfrak{sl}_n(\mathbb C)}(1+\operatorname{Ad}_g)^8\ge0.
\tag{7}
\]

There is no extra normal-ordering character: the infinitesimal adjoint representation is traceless. The determinant in (7) is real; alternatively, conjugate eigenvalue pairs of the real orthogonal adjoint action contribute \(4\cos^2(\theta/2)\), with any \(-1\) eigenvalue giving zero. Thus the complete reference character is

\[
\Theta_0(g;u)
=\chi_F(g)\operatorname{Tr}_{B}\bigl(U_B(g)e^{-uH_B}\bigr)
\ge0.
\tag{8}
\]

This is a statement about the reference operator only. It asserts no such sign for \(\operatorname{Tr}(U(g)e^{-uH})\).

Let \(Z_{\lambda,0}\) and \(Z_{s,0}\) denote its multiplicity and singlet traces. Normalized Haar projection gives

\[
Z_{\lambda,0}(u)
=\int_{SU(n)}\overline{\chi_\lambda(g)}\Theta_0(g;u)\,dg,
\qquad
Z_{s,0}(u)=\int_{SU(n)}\Theta_0(g;u)\,dg.
\]

Using \(|\chi_\lambda(g)|\le d_\lambda\) and (8) proves

\[
\boxed{
\frac{Z_{\lambda,0}(u)}{d_\lambda}\le Z_{s,0}(u).
}
\tag{9}
\]

No fermion-dimension factor is lost in this step. All fermionic multiplicities are already included in the nonnegative reference character.

## Parity and the interacting singlet

Let \(\Pi\) invert every internal bosonic coordinate, acting as the identity on fermions. Domain symmetry in (1) makes it unitary on the Dirichlet Hilbert space. It commutes with the gauge action and obeys

\[
\Pi H_0\Pi^*=H_0,
\qquad \Pi F\Pi^*=-F.
\tag{10}
\]

Restrict to the physical internal singlet space and use the reference Gibbs density

\[
\rho_{s,0}=Z_{s,0}(u)^{-1}e^{-uH_0|_s}.
\]

It is parity invariant. Since \(F\) is bounded,

\[
\operatorname{Tr}(\rho_{s,0}F)
=-\operatorname{Tr}(\rho_{s,0}F)=0.
\tag{11}
\]

The Gibbs variational principle for the actual singlet operator therefore gives

\[
\begin{aligned}
\log Z_s(u)
&\ge S(\rho_{s,0})-u\operatorname{Tr}\bigl(\rho_{s,0}(H_0+F)\bigr)\\
&=\log Z_{s,0}(u).
\end{aligned}
\tag{12}
\]

All quantities are finite: the bounded-domain reference heat trace also has a finite energy moment, and the perturbation is bounded. Equivalently, choose a simultaneous energy and parity eigenbasis of \(H_0|_s\); the diagonal Yukawa expectation vanishes in each vector, and spectral Jensen followed by summation proves the same inequality.

On every fixed representation's multiplicity space, (5) gives the form inequality \(h_\lambda\ge h_{\lambda,0}-L\). The variational eigenvalue principle then gives

\[
Z_\lambda(u)\le e^{uL}Z_{\lambda,0}(u).
\tag{13}
\]

This is a trace consequence of min–max, not an operator-monotonicity assertion for the exponential. Combining (9), (12), and (13) proves (4). Parity avoids paying a second perturbation factor on the singlet side.

The same parity trial works in every multiplicity space. There is also a slightly sharper finite-rank prefactor: the trace Golden–Thompson inequality on that space, averaged under parity, gives

\[
Z_{\lambda,0}(u)\le Z_\lambda(u)
\le\operatorname{Tr}_{\mathcal M_\lambda}
\bigl(e^{-u h_{\lambda,0}}\cosh(uF_\lambda)\bigr)
\le\cosh(uL)Z_{\lambda,0}(u).
\]

The odd \(\sinh(uF_\lambda)\) trace vanishes, and spectral calculus gives \(\cosh(uF_\lambda)\le\cosh(uL)I\). Thus \(e^{uL}\) in (4) may be replaced by \(\cosh(uL)\). The simpler exponential is retained below to display the additive amplitude cost.

## Two-block singlet product

Apply the theorem to both internal amplitude domains in the [actual Gauss heat comparison](two-block-gauss-heat.md), with

\[
N=n_1+n_2,\qquad
d=N^2-1,\qquad
d_{\rm int}=(n_1^2-1)+(n_2^2-1).
\]

Keep exactly its hypotheses

\[
M\le R/64,\qquad r=R-6M\ge16,
\qquad \max_I\|Y_I\|_{\rm op}<r/4096,
\tag{14}
\]

and its selected injective branch. Write \(Z^D_{s,n_i\mid N,m}(u;M)\) for the complete canonical internal singlet heat trace of block \(i\), on its amplitude domain, with the ambient coefficient \(N\).

The internal domain is a product. Each internal residual type is a pair of block types, its dimension is the product of their dimensions, and its multiplicity trace factors. Equation (4) therefore gives

\[
\frac{Z_\lambda(u)}{d_\lambda}
\le e^{72uM d_{\rm int}}
\prod_{i=1}^2 Z^D_{s,n_i\mid N,m}(u;M).
\tag{15}
\]

The Gauss theorem retains the exact sum \(\mathcal Z_M^H(u,s)=\sum_\lambda Z_\lambda(u)w_{\lambda^*}(s)\). All summands are nonnegative, and

\[
\sum_{\lambda\ {\rm internal}}d_\lambda w_{\lambda^*}(s)
\le\operatorname{Tr}_{\rm fast}e^{-sQ_{\rm ref}}
=\coth(s/2)^{16n_1n_2}.
\]

Consequently

\[
\mathcal Z_M^H(u,s)
\le e^{72uM d_{\rm int}}
\coth(s/2)^{16n_1n_2}
\prod_{i=1}^2 Z^D_{s,n_i\mid N,m}(u;M).
\tag{16}
\]

Taking \(u=\beta/8\), \(s=\beta r/16\) in the actual tube bound proves, for \(m,\beta>0\),

\[
\boxed{
\begin{aligned}
Z^{D,\rm singlet}_{\Omega_{\rm tube},N,m}(\beta)
\le{}&
\exp\!\left[\beta\left(\frac{56000d}{r^2}+9M d_{\rm int}\right)\right]
\frac{256}{[2\sinh(\beta m/2)]^9}\\
&\times\coth(\beta r/32)^{16n_1n_2}
\prod_{i=1}^2Z^D_{s,n_i\mid N,m}(\beta/8;M).
\end{aligned}
}
\tag{17}
\]

Every internal and fast state present in the original ordinary singlet trace has been accounted for by this upper bound. The product on its right contains the complete interacting internal singlet traces. A rank-one internal factor equals one. Equivariant Dirichlet enlargement can further replace a bounded-domain singlet factor by its full-coordinate positive-mass singlet trace, with the same ambient coefficient; no full-coordinate charged-to-singlet comparison is inferred.

## Scope

The comparison is uniform in rank, representation, and positive mass with its explicit \(72uM d_n\) exponent. It is not a subquadratic-rank error estimate. The amplitude cost in (17) grows linearly with \(M\), and does not decay when the block separation grows at fixed internal domain. The sharper charged information in the exact Gauss sum may still be needed to avoid that cost.

The proof requires the symmetric bounded domain for its reference parity argument and Yukawa norm bound. It neither proves positivity of the actual BFSS heat character nor controls the proposed integrated-character defect on an unbounded internal domain. The local singlet-product bound does not construct a global injective collision cover, control localization overlap, or establish the prescribed ordered thermal limits or low-temperature coefficient.

All seventeen numbered equations, the parity refinement, and the actual two-block corollary passed the [complete independent review](bounded-charge-singlet-review.md), including a separate full-source fermionic-operator audit.
