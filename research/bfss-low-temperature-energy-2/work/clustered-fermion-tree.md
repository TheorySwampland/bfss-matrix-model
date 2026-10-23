# Clustered fermion tree

At a fixed holonomy whose eigenangles lie in an arc of length \(L<\pi\), the actual finite-Fock twisted trace has an exact single-trace matrix vertex and a dimension-independent chronological Pfaffian bound. The bound survives the positive replica weakening used in a fermionic tree expansion.

These foundations do not yet give a rank-uniform connected expansion. Bounding the residual Pfaffian before retaining its color constraints leaves a factor \(n^k\) at order \(k\). Expanding all residual Wick contractions restores the ribbon power \(n^2\), but loses the factorial cancellations. The remaining estimate is precisely a color-preserving bound for the chronologically ordered matrix rosette.

The [entry](../ENTRY.md) was reread in full. The application has \(L\le5/2\), as in [angular clustering](fermion-angular-clustering.md). This note treats a fixed holonomy in that region; it makes no estimate of the interacting measure outside it. The new local deductions await independent review.

## Matrix vertex

Use a trace-orthonormal Hermitian basis \(t_A\), \(A=0,\ldots,n^2-1\), of \(\mathfrak u(n)\), with \(t_0=I/\sqrt n\). Add sixteen central real Majoranas to the physical traceless module and put

\[
\Psi_\alpha=\sum_A t_A\psi_{\alpha A},
\qquad
\{\psi_{\alpha A},\psi_{\beta B}\}
=\delta_{\alpha\beta}\delta_{AB}.
\]

The completeness relation gives the double-line CAR

\[
\boxed{
\{(\Psi_\alpha)_{ij},(\Psi_\beta)_{kl}\}
=\delta_{\alpha\beta}\delta_{il}\delta_{jk}.
}
\tag{1}
\]

The added central modes decouple from \(C\). Their character is the constant \(2^8\), so normalized twisted insertions are unchanged by this extension.

The real symmetric gamma matrices have zero trace. Their symmetry, the fermionic anticommutation, and
\([t_b,t_c]=if_{bca}t_a\) imply

\[
\mathcal B_I:=\sum_{\alpha,\beta}
\Gamma^I_{\alpha\beta}\Psi_\alpha\Psi_\beta
=\sum_{a=1}^{n^2-1}t_a B_{Ia},
\qquad \operatorname{tr}_{\mathrm c}\mathcal B_I=0.
\tag{2}
\]

Indeed the antisymmetric color part of the left side has coefficient
\((i/2)f_{abc}\Gamma^I_{\alpha\beta}\psi_{\alpha b}\psi_{\beta c}=B_{Ia}\).
The CAR contact term and the central-central term vanish after multiplication by \(\operatorname{tr}\Gamma^I\); the mixed central terms cancel.

Thus the actual operator, including its scalar Clifford component, is exactly

\[
\boxed{
C=\sum_{I=1}^9
\sum_{\alpha,\beta,\gamma,\delta}
\Gamma^I_{\alpha\beta}\Gamma^I_{\gamma\delta}
\operatorname{tr}_{\mathrm c}
(\Psi_\alpha\Psi_\beta\Psi_\gamma\Psi_\delta).
}
\tag{3}
\]

No commuting-field replacement is made in (3). The four factors retain their displayed order. The sum of absolute flavor coefficients is bounded by a fixed constant, for example
\[
\sum_I\left(\sum_{\alpha,\beta}|\Gamma^I_{\alpha\beta}|\right)^2
\le 36864.
\tag{4}
\]

The alternative \(J_2=\Gamma^{12}\) polarization in [effective color structure](effective-color-structure.md#adjoint-sector) conserves fermion number. Normal ordering there gives a scalar \(16nd\), a quadratic term \(10n\mathsf N_{J_2}\), and a quartic term. Equation (3) is convenient because it retains pure double-line color bookkeeping without a traceless-propagator subtraction.

## Twisted covariance

Let \(g\) have eigenangles \(\theta_i\), with real lifts spanning an interval of length at most \(L<\pi\). Fix the field convention
\[
U(g)(\Psi_\alpha)_{ij}U(g)^*
=e^{i(\theta_i-\theta_j)}(\Psi_\alpha)_{ij}.
\]

Write \(\omega_g(X)=\operatorname{Tr}(U(g)X)/\operatorname{Tr}U(g)\).
The denominator is nonzero in this region. Cyclicity and (1) give

\[
\omega_g((\Psi_\alpha)_{ij}(\Psi_\beta)_{kl})
=\delta_{\alpha\beta}\delta_{il}\delta_{jk}\,\nu_{ij},
\qquad
\nu_{ij}=\frac{e^{i(\theta_i-\theta_j)}}
{1+e^{i(\theta_i-\theta_j)}}.
\tag{5}
\]

In particular \(\nu_{ji}=1-\nu_{ij}\), and
\(|\nu_{ij}|\le[2\cos(L/2)]^{-1}\).
With a fixed ordering for fields at coincident times, the chronological covariance is

\[
\boxed{
K_{\alpha ij,\beta kl}(\tau,\sigma)
=\delta_{\alpha\beta}\delta_{il}\delta_{jk}
\left[\nu_{ij}-1_{\{\tau<\sigma\}}\right].
}
\tag{6}
\]

Replacing the convention for \(U(g)\) by its inverse conjugates the phase factors. The following bounds are unchanged.

The normalized functional \(\omega_g\) is quasifree but generally not positive. Its correlations can nevertheless be represented as vacuum expectations of nonadjoint fields in a positive doubled Fock space.

## Weakened Pfaffian bound

For one complex mode with phase \(e^{i\phi}\), set
\[
\nu=\frac{e^{i\phi}}{1+e^{i\phi}},
\qquad x^2=1-\nu,\qquad y^2=\nu.
\]

On two independent vacuum modes \(c,d\), introduce
\[
\widetilde a=xc+yd^\dagger,
\qquad
\widetilde b=xc^\dagger+yd.
\tag{7}
\]

These are not presumed to be adjoints. They satisfy
\(\{\widetilde a,\widetilde b\}=1\), and their two vacuum contractions are \(1-\nu\) and \(\nu\). Hence their ordered vacuum correlators reproduce the original quasifree ones.

In real-Majorana coordinates the corresponding pair is
\[
\widetilde\psi_1=x\psi_{c,1}+y\psi_{d,1},
\qquad
\widetilde\psi_2=x\psi_{c,2}-y\psi_{d,2}.
\]

The coefficient map has orthogonal columns and squared column norms
\[
|x|^2+|y|^2=\sec(\phi/2)\le s_L,
\qquad s_L:=\sec(L/2).
\]

For any complex coefficient vector \(f\), a linear combination of normalized Majoranas has norm at most the Euclidean norm of its coefficients, by
\(\{F,F^\dagger\}=\|f\|^2I\). Diagonalizing the one-particle gauge rotation and realifying that change of basis preserves these Euclidean norms. The doubled field therefore obeys
\[
\|\widetilde\psi(f)\|\le\sqrt{s_L}\,\|f\|.
\tag{8}
\]

Now let \(w_{vw}\) be any real positive semidefinite replica matrix with \(w_{vv}=1\). Choose real Gram vectors \(r_v\) of norm one with
\(\langle r_v,r_w\rangle=w_{vw}\). Replace a field \(f\) at vertex \(v\) by \(f\otimes r_v\), and extend the one-particle gauge rotation by the identity on the replica space. This multiplies every covariance between vertices by \(w_{vw}\) while preserving (8).

Taking the norm of the chronologically ordered product on the doubled vacuum proves

\[
\boxed{
\left|\operatorname{Pf}K^{(w)}(f_1,\ldots,f_{2m})\right|
\le s_L^m\prod_{\ell=1}^{2m}\|f_\ell\|.
}
\tag{9}
\]

There is no color-rank, replica-count, or time-discretization factor. Equal-time fields use the original within-vertex order, so their contact contractions are retained.

In particular, (9) applies to the usual tree weakening matrix: its entries are the minimum edge parameter along the tree path, with diagonal one. It is positive semidefinite because it is an integral of matrices that are one within the connected components of a thresholded tree and zero between them. The connected fermionic tree formula and the role of such weakening are given in [Abdesselam–Rivasseau, *Explicit Fermionic Tree Expansions*](https://arxiv.org/abs/cond-mat/9712055).

## Exact color count

Consider the coefficient of order \(k\) in
\[
\log\omega_g(e^{uC/n}).
\tag{10}
\]

A complete connected Wick contraction of the \(k\) single-trace quartic vertices is an orientable ribbon graph with \(2k\) edges. Its number of color faces is
\[
F=k+2-2h,
\]
where \(h\ge0\) is the genus. Bounding the holonomy factor on each edge leaves at most \(n^F\) color assignments. The factor \(n^{-k}\) from the vertices consequently gives \(n^{2-2h}\le n^2\). This correct fixed-graph power does not control the number of Wick pairings.

A spanning-tree extraction retains only \(k-1\) explicit propagators. The root vertex starts with four color indices. Each further vertex has two indices fixed by its tree edge and contributes two new indices. Thus the tree alone leaves exactly
\[
4+2(k-1)=2k+2
\tag{11}
\]
free color indices before the residual Pfaffian is used.

The residual has \(2k+2\) fermionic fields. Applying (9) pointwise and then summing all remaining indices therefore costs
\[
\boxed{n^{-k}n^{2k+2}=n^{k+2},}
\tag{12}
\]
not \(n^2\). The bounded flavor sum, tree propagators, residual Pfaffian, and tree-leg choices each contribute only a constant to the \(k\)-th power. Cayley's tree count divided by \(k!\) also contributes only an exponential factor. This procedure therefore gives a coefficient bound of the form
\[
n^2(K_L n)^k,
\tag{13}
\]
with a rank-dependent convergence scale. It does not prove a small-\(u\) disk uniform in \(n\).

The distinction between tree-only color counting for vector and matrix interactions is also explained in [Rivasseau, *Constructive Matrix Theory*](https://arxiv.org/abs/0706.1224). Its bosonic intermediate-field theorem is not being applied to the present twisted finite-Fock problem.

## Ordinary matrix norm and ordering gap

There is a useful positive matrix-norm estimate. For one ordinary \(\mathfrak u(n)\) Majorana matrix, the one-species highest-weight bound \(\mu\le\rho\) and the fundamental-current interval give
\[
\|\Psi\|^2\le2n.
\tag{14}
\]

The central mode contributes \(1/(2n)\) to its square; the traceless part is bounded by \(c_{\mathbf n}/2+3(n-1)/2\). A normalized real replica combination has the same CAR and the same bound.

The doubled fields retain this scale. After centering \(H=\operatorname{diag}\theta_i\), one has \(\|H\|\le L/2\). Their root multipliers are branches of
\[
x(z)=\frac{e^{-iz/4}}{\sqrt{2\cos(z/2)}},
\qquad
y(z)=\frac{e^{iz/4}}{\sqrt{2\cos(z/2)}}.
\]

Their Taylor series are absolutely summable on \(|z|\le L<\pi\). Since
\(\|\operatorname{ad}_H\|\le L\) on operator-valued matrices, their Schur multipliers have bounded completely bounded norms, independently of \(n\) and of the Fock representation. Thus
\[
\|\widetilde\Psi\|\le M_L\sqrt n
\tag{15}
\]
for a finite constant \(M_L\), also under replica weakening.

An ordinary product of \(2m\) such matrices consequently obeys
\[
\left\|\operatorname{tr}_{\mathrm c}
(\widetilde\Psi_1\cdots\widetilde\Psi_{2m})\right\|
\le M_L^{2m}n^{m+1}.
\tag{16}
\]

For \(m=k+1\), this is the power needed after contracting a tree into a single boundary. However, the actual residual Pfaffian is chronologically ordered, while the matrix indices follow the ribbon boundary. Permuting the doubled fermionic fields into that boundary order is not free: their anticommutators are nonzero and generate contact terms. Neither (9) nor (16) bounds that shuffle. A uniform color-preserving chronological-rosette estimate remains the missing step.

## Exact Brownian representation

At each fixed rank there is also a stochastic representation of the actual finite-Fock exponential. Let \(W_{Ia}\) be independent real Brownian motions, and solve

\[
d\mathcal U_t
=\sqrt{\frac2n}\sum_{I,a}B_{Ia}\mathcal U_t\circ dW_{Ia}(t),
\qquad \mathcal U_0=I.
\tag{17}
\]

Its Itô drift is \((C/n)\mathcal U_t\). Finite-dimensional linear stochastic evolution therefore gives
\[
\boxed{\mathbb E\,\mathcal U_u=e^{uC/n}.}
\tag{18}
\]

On the one-particle Majorana space, use the compatible Hermitian generators
\(h_{Ia}=\pm i\Gamma^I\otimes f_a\). They satisfy
\(\sum_{I,a}h_{Ia}^2=18nI\). The induced process obeys
\[
dT_t=\sqrt{\frac2n}\sum_{I,a}h_{Ia}T_t\,dW_{Ia}(t)
+18T_t\,dt.
\tag{19}
\]

The sign convention is fixed by the chosen spin lift. The Stratonovich generators are traceless, so \(\det T_t=1\). The twisted Fock character is evaluated on the continuous spin lift of the path, whose square is \(\det(I+G_gT_t)\). It cannot in general be replaced by a principal square root.

Equations (17)–(19) are exact fixed-rank identities. No rank-uniform Brownian operator-norm bound, inverse-determinant estimate, or large-field control is asserted here.

## Remaining connected estimate

The required local constructive result would be a bound
\[
|\kappa_k^{(g)}(C/n)|\le n^2 k! K_L^k
\tag{20}
\]
for all \(k\), uniformly in rank and in the clustered holonomy. The single-trace vertex, weakened Pfaffian estimate, ordinary matrix norm, and Brownian identity above are established positive ingredients. Their present combination still yields the explicit loss (12). No uniform connected-tree theorem, finite-source capture estimate, or interacting holonomy-tail bound follows from this note.
