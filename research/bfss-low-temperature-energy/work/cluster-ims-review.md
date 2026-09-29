# Spectral-cluster IMS localization

This note establishes an exact gauge-invariant localization of the full BFSS quadratic form by the adjacent eigenvalue gaps of one matrix. The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read before the derivation. The localization has an energy cost bounded independently of rank and only exponentially many regions in \(N\), rather than in \(N^2\). It supplies the localization step of a possible cluster trace upper bound; it does not estimate the local traces or prove a mass-uniform thermal bound.

## Partition

Let \(R>0\), let

\[
\lambda_1(X_1)\le\cdots\le\lambda_N(X_1),
\qquad g_i(X_1)=\lambda_{i+1}(X_1)-\lambda_i(X_1),
\]

and choose the bounded Lipschitz function

\[
\theta_R(s)=\frac\pi2\min\!\left\{1,\max\!\left\{0,\frac{s-R}{R}\right\}\right\}.
\tag{1}
\]

For each subset \(S\subseteq\{1,\ldots,N-1\}\), define

\[
\chi_S(X_1)=
\prod_{i\in S}\sin\theta_R(g_i(X_1))
\prod_{i\notin S}\cos\theta_R(g_i(X_1)).
\tag{2}
\]

These are real bounded globally Lipschitz functions, invariant under \(SU(N)\), with

\[
\sum_S\chi_S^2=1.
\tag{3}
\]

The eigenvalue map is Lipschitz from the Hermitian Hilbert–Schmidt norm to the Euclidean norm of the ordered spectrum. Consequently every gap, and then every finite product in (2), is Lipschitz. No choice of eigenvector or smoothness at a repeated eigenvalue is assumed.

Each \(S\) specifies an ordered composition \(N=n_1+\cdots+n_\ell\): its elements are the cumulative ranks at which a cluster is cut. On the nonzero set of \(\chi_S\), a cut gap is strictly greater than \(R\), and a gap inside a cluster is strictly less than \(2R\). The corresponding weak inequalities hold on its support. In particular all eigenvalues in different clusters are separated by at least \(R\). A cluster of rank \(n_j\) has spectral diameter at most \(2R(n_j-1)\).

There are exactly \(2^{N-1}\) labels, including empty regions if any. Ordering the eigenvalues and clusters already fixes the discrete labels; there is no additional \(N!\) factor.

## Exact gradient identity

On the simple-spectrum set, let \(P_i\) be the rank-one spectral projection of \(X_1\). In the traceless Hermitian tangent space,

\[
\nabla g_i=P_{i+1}-P_i,
\qquad \|\nabla g_i\|_{\mathrm{HS}}^2=2.
\tag{4}
\]

The trace correction in each individual eigenvalue derivative cancels in the gap. The simple-spectrum set has full Lebesgue measure.

For independent scalar variables \(\vartheta_i\), the vector with entries

\[
v_S(\vartheta)=
\prod_{i\in S}\sin\vartheta_i
\prod_{i\notin S}\cos\vartheta_i
\]

is the tensor product of the unit vectors \((\cos\vartheta_i,\sin\vartheta_i)\). Its coordinate derivatives have inner products

\[
\sum_S\partial_{\vartheta_i}v_S\,
\partial_{\vartheta_j}v_S=\delta_{ij}.
\tag{5}
\]

Thus cross terms cancel before any inner products between distinct gap gradients are used. Applying the chain rule almost everywhere gives the exact identity

\[
\boxed{
\sum_S\|\nabla_{X_1}\chi_S\|^2
=2\sum_{i=1}^{N-1}|\theta_R'(g_i)|^2
\le\frac{\pi^2(N-1)}{2R^2}.
}
\tag{6}
\]

The weak derivative of a Lipschitz function has no singular measure at the collision set. Hence (6) is also the relevant global weak-gradient bound. A smooth transition can replace (1), with the right side of (6) replaced by \(2(N-1)\|\theta_R'\|_\infty^2\).

## Form identity

Write \(q_{N,m}\) for the quadratic form of the prescribed unshifted singlet Hamiltonian, and set

\[
W_{N,R}(X_1)=\frac1{2N}\sum_S\|\nabla\chi_S(X_1)\|^2.
\]

Then

\[
0\le W_{N,R}\le
c_{N,R}:=\frac{\pi^2(N-1)}{4NR^2}
\le\frac{\pi^2}{4R^2},
\tag{7}
\]

and, for every vector in the full singlet form domain,

\[
\boxed{
\sum_Sq_{N,m}[\chi_S\Psi]
=q_{N,m}[\Psi]
+\int W_{N,R}(X_1)\|\Psi(X)\|_{\mathcal F}^2\,dX.
}
\tag{8}
\]

This statement includes \(m=0\), for which the operator and form are those specified in the problem. To justify the domain assertion, first work on the invariant compactly supported smooth core. A product \(\chi_S\Psi\) is compactly supported and in \(H^1\); invariant mollification approximates it in the quadratic form because all polynomial multiplication coefficients are bounded on the fixed compact support. The ordinary kinetic IMS calculation proves (8) there, while every bosonic, fermionic, and mass multiplication term cancels using (3). Positivity of each singlet form and the bounded error (7) show that multiplication by \(\chi_S\) extends continuously from the core to the closed form domain. Taking a form-core approximation proves (8) in that domain. This argument does not require identifying the massless form domain with a global \(H^1\) space or estimating the indefinite fermionic potential separately.

Gauge invariance of \(\chi_S\) is essential: it preserves the singlet space on which the unregulated Hamiltonian is positive. The partition has no action on the fermion factor and requires no averaging of states.

## Dirichlet trace reduction

Use the slightly enlarged gauge-invariant open regions

\[
U_S=\{X:g_i(X_1)>R/2\ \text{for }i\in S,
\quad g_i(X_1)<3R\ \text{for }i\notin S\}.
\tag{9}
\]

The support of \(\chi_S\) stays a positive Euclidean distance from the complement of \(U_S\). This follows from the fixed margins \(R/2\) and \(R\), and the global gap Lipschitz constant \(\sqrt2\). Let \(H_{N,m}^{(S)}\) be the Dirichlet form restriction to singlet wavefunctions supported in \(U_S\), namely the closure of invariant compactly supported smooth functions in that region. Multiplication by \(\chi_S\) maps the global form domain into this local domain; compact approximation and invariant mollification preserve the support margin.

For \(m>0\), all these local heat traces are finite. Indeed a Dirichlet form restriction embeds into the full form domain, so its eigenvalues are bounded below by the corresponding full eigenvalues. Define

\[
J\Psi=(\chi_S\Psi)_S,
\qquad A=\bigoplus_SH_{N,m}^{(S)}.
\]

Equation (3) makes \(J\) an isometry, and (8) gives

\[
q_A[J\Psi]\le q_{N,m}[\Psi]+c_{N,R}\|\Psi\|^2.
\tag{10}
\]

Applying the min–max principle to the images under \(J\) of global trial subspaces yields \(\lambda_j(A)\le\lambda_j(H_{N,m})+c_{N,R}\). Consequently, for every \(\beta>0\),

\[
\boxed{
Z_{N,m}(\beta)
\le e^{\beta c_{N,R}}
\sum_S\operatorname{Tr}_{\mathrm{singlet},U_S}
e^{-\beta H_{N,m}^{(S)}}.
}
\tag{11}
\]

In particular, if a uniform local estimate \(\log Z_{N,m}^{(S)}(\beta)\le N^2B_{N,m,R}(\beta)\) is available for every label, then

\[
p_{N,m}(\beta)
\le B_{N,m,R}(\beta)
+\frac{(N-1)\log2}{N^2}
+\frac{\beta\pi^2(N-1)}{4N^3R^2}.
\tag{12}
\]

The localization and label-count overhead vanish as \(N\to\infty\) at any fixed positive \(R\). Equation (11) does not by itself furnish the hypothesized local estimate.

## Local geometry and limitation

On \(U_S\), the spectral projectors onto its separated clusters are smooth even at collisions within a cluster. The associated bundle has stabilizer \(S(\prod_jU(n_j))\). The exact partial Weyl measure, harmonic cross-Vandermonde conjugation, and angular kinetic form in the [multiple-block geometry review](dilute-geometry-review.md#multiple-block-extension) therefore apply, with every intercluster eigenvalue gap bounded below by \(R/2\). The local operator retains arbitrary internal cluster configurations, arbitrary transverse matrices, and the full compatible fermion space.

The construction does not uniformly bound the diameter of a large cluster by a constant times \(R\). A chain of \(N\) consecutive gaps below the transition threshold can span order \(NR\). Rescaling the threshold to \(R/N\) would bound every cluster diameter by \(2R\), at the expense of the still explicit estimate \(c_{N,R/N}\le\pi^2N^2/(4R^2)\) and only \(R/N\) intercluster separation. Neither choice supplies a lower bound for the interacting local Hamiltonian that preserves boson–fermion cancellation. That lower bound remains the substantive missing step in the cluster thermal route.

## Independent check

A delegated independent audit checked the tensor-product cancellation, the traceless spectral derivatives, the repeated-eigenvalue and weak-derivative issue, and the closed-form extension. It confirmed (6)–(8), including the rank-dependent cluster-diameter limitation. A follow-up audit independently checked (9)–(12), including the support margin, local Dirichlet domain, min–max orientation, and pressure normalization. The trace reduction uses the explicit isometry and min–max argument above; it makes no assumed operator-monotonicity claim for the exponential.
