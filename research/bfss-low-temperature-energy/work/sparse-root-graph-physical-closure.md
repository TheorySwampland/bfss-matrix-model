# Physical axial heat and graph closure

## Result

This source proves an actual finite physical heat bound on one explicit all-rank family. The [closure task](../msg/live-graph-physical-closure-task18.md) also produced the general graph companion results collected below. The slow graph has no edges; all off-diagonal roots are fast. The coordinate choice is exact diagonalization of the first matrix, rather than the moving nine-dimensional normal fiber. The full Haar denominator and finite-angle numerator cancel to the ordinary Vandermonde weight. Its half-density correction is exactly zero. On this family, the actual physical invariant Dirichlet heat trace has a finite bound with a scalar allowance that vanishes after division by \(N^2\) as the separation grows.

For \(N\ge2\), \(r,b,L,m,\beta>0\), put \(\tau=L/\sqrt r\). The invariant open domain \(\mathcal O_M\) is defined below and is nonempty for sufficiently large finite \(M\). With the Hamiltonian and unshifted positive regulator of the complete [problem](../input/problem.md),

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{\mathrm{sing},\mathcal O_M}
e^{-\beta H_{N,m}}
\le{}&e^{\beta\mathcal R_N}
2^{8(N-1)}
\left[2\sinh\left(\frac{\beta m}{2}\right)\right]^{-9(N-1)}
\left[\frac{1+e^{-\beta r}}{1-e^{-\beta r}}\right]^{8N(N-1)},\\
\mathcal R_N={}&\frac{4N^2b^2}{r}
+\frac{16\sqrt2(N^2-1)L}{\sqrt r}.
\end{aligned}}
\tag{1}
\]

The bound is independent of the diagonal cutoff \(M\), so it also holds on the increasing union \(\mathcal O_\infty\). The weaker base factor \((\beta m)^{-9(N-1)}\) follows immediately. No oscillator or fermion diagonalizer is differentiated, no fermion is removed, and no fractional loss of the fast kinetic coefficient is used.

The [physical slice theorem](sparse-root-graph-slice.md) supplies the preceding geometric context. The sole heat-composition input is its [direct bundle theorem](../msg/live-graph-slice-bundle-heat18.md). This proof promotes the independently checked [axial calculation](../msg/live-graph-closure-example18.md), preserving all twenty-seven numbered displays. The [complete review](sparse-root-graph-physical-closure-review.md) checks this source and the scope of its companion results.

## Explicit invariant domain

Let \(G=SU(N)\) and let \(T\) be its diagonal maximal torus. Write the axial slice as

\[
X_1=\operatorname{diag}(\lambda_1,\ldots,\lambda_N),
\qquad
X_\mu=\operatorname{diag}(b_1^\mu,\ldots,b_N^\mu)+Y_\mu,
\quad 2\le\mu\le9,
\tag{2}
\]

where every \(Y_\mu\) is Hermitian with zero diagonal. Set \(b_i=(b_i^2,\ldots,b_i^9)\in\mathbb R^8\), impose \(\sum_i\lambda_i=0\) and \(\sum_i b_i=0\), and retain all these diagonal variables. Let

\[
\begin{aligned}
\mathcal B_M={}&\left\{(\lambda,b):\quad
|\lambda|<M,\quad \lambda_{i+1}-\lambda_i>r\ (1\le i<N),
\quad |b_i|<b\ (1\le i\le N)\right\},\\
\mathcal C_\tau={}&\left\{Y:
\sum_{\mu=2}^9Y_\mu^2<\tau^2 I\right\},
\qquad
\mathcal Q_M=\mathcal B_M\times\mathcal C_\tau.
\end{aligned}
\tag{3}
\]

All norms use the physical Hilbert--Schmidt metric where appropriate. The Gram cap in (3) is the full Hermitian tuple cap; no additional bound independent of \(N\) is imposed on \(|Y|_{\rm HS}\). It implies \(|Y|_{\rm HS}^2<N\tau^2\). The base and cap are bounded convex open sets in their respective Euclidean spaces. The dimensions are

\[
d_B=9(N-1),\qquad n_Y=8N(N-1).
\tag{4}
\]

Nonemptiness follows, for example, from \(\lambda_i=2r(i-(N+1)/2)\), \(b_i=0\), and \(Y=0\), whenever \(M>r\sqrt{N(N^2-1)/3}\).

The torus acts on \(Y\) by conjugation and preserves \(\mathcal Q_M\). Define

\[
\mathcal O_M=\{\operatorname{Ad}_g X(p):g\in G, p\in\mathcal Q_M\}.
\tag{5}
\]

Ordered simple eigenvalues of \(X_1\) make \(G\times_T\mathcal Q_M\to\mathcal O_M\) a diffeomorphism. Indeed, an orbit return between two ordered axial representatives has to preserve every eigenline of \(X_1\), hence belongs to \(T\). This is a genuine torus, not a presumed subgroup associated with a non-Lie graph space. The domain is bounded, open, invariant, and nonempty.

## Concrete localizer and full Haar cancellation

Write \(\vartheta(s)=e^{-1/s}\) for \(s>0\), and zero otherwise. On the slice take the nonnegative function

\[
\begin{aligned}
\chi_M(p)={}&\vartheta(M^2-|\lambda|^2)
\prod_{i=1}^{N-1}\vartheta(\lambda_{i+1}-\lambda_i-r)
\prod_{i=1}^N\vartheta(b^2-|b_i|^2)\\
&\times\exp\!\left[-\operatorname{Tr}
\left(\tau^2I-\sum_{\mu=2}^9Y_\mu^2\right)^{-1}\right],
\end{aligned}
\tag{6}
\]

with the last factor zero outside its positive matrix cone. This is smooth after zero extension, is \(T\)-invariant, and is positive exactly on \(\mathcal Q_M\). At the Gram boundary, the exponential decays faster than every derivative of the inverse matrix can grow. Its support is compact and stays a positive distance from eigenvalue collisions.

A concrete flag chart is obtained by taking a strictly lower-triangular complex matrix \(z\), forming \(I+z\), and taking its QR unitary with positive diagonal in the triangular factor. This gives a smooth section of the open full-flag cell in \(G/T\). Choose \(h(z)=\vartheta(1-|z|^2)\), extended by zero outside this chart. Denote normalized quotient Haar measure by \(d\nu\), and put \(c_h=\int_{G/T}h^2\,d\nu>0\).

For \(X=\operatorname{Ad}_g X(p)\), define

\[
\eta_M(X)=h(gT)^2\chi_M(p)^2.
\tag{7}
\]

This is well defined because \(\chi_M\) is torus invariant. It is a compact smooth localizer inside one ambient axial chart; an outer chart can use gap \(r/2\) and larger base and Gram caps to contain its support strictly. Its full-group Haar average is exactly

\[
\bar\eta_M(X)=\int_G\eta_M(\operatorname{Ad}_kX)\,dk
=c_h\chi_M(p)^2.
\tag{8}
\]

No small-angle or partial-group replacement appears in (8).

Let

\[
P(\lambda)=\prod_{i<j}(\lambda_j-\lambda_i)>0.
\]

Weyl diagonalization of \(X_1\), followed by unitary conjugation of the other eight matrices, gives the exact full configuration measure

\[
dX=\mathfrak c_N P(\lambda)^2\,d\nu(gT)\,dp,
\qquad
\mathfrak c_N=
\frac{(2\pi)^{N(N-1)/2}}{\prod_{j=1}^{N-1}j!}.
\tag{9}
\]

Here \(dp\) is physical Euclidean slice measure and the eigenvalues are ordered, so there is no remaining Weyl multiplicity. The constant follows by comparing the physical Gaussian integral \((2\pi)^{(N^2-1)/2}\) with its ordered traceless eigenvalue integral. The latter equals \((2\pi)^{(N-1)/2}\prod_{j=1}^{N-1}j!\), by the determinant integral of the monic Gaussian orthogonal polynomials. At \(N=2\), (9) gives the usual three-dimensional radial measure.

In local flag coordinates the Jacobian is therefore \(j(z,p)=\mathfrak c_NP^2j_\nu(z)\). The finite-angle numerator is

\[
J_{\eta_M}(p)=\mathfrak c_NP(\lambda)^2\chi_M(p)^2c_h.
\]

Thus the genuine restriction weight from the physical slice theorem is

\[
\boxed{W(p)=\frac{J_{\eta_M}(p)}{\bar\eta_M(X(p))}
=\mathfrak c_NP(\lambda)^2.}
\tag{10}
\]

All derivatives of both chosen cutoffs disappear through exact cancellation. The Haar redistribution is an identity for invariant integrands; it does not multiply the physical wavefunction by a cutoff and introduces no IMS term.

## Isometry, density, and physical domain

A singlet restricts to a slice function \(f\) satisfying the complete residual condition

\[
f(\operatorname{Ad}_t X(p))=R_{\mathcal F}(t)f(p),\qquad t\in T.
\]

Conversely, this condition reconstructs a full singlet by \(\Psi(\operatorname{Ad}_g X(p))=R_{\mathcal F}(g)f(p)\). Hence restriction is unitary onto the \(T\)-equivariant weighted slice space. All stabilizer conditions are included. The full physical Gauss reduction is performed before any orbital kinetic contribution is dropped.

The axial slice in (2) is a fixed linear subspace: diagonal variations in the first matrix and arbitrary traceless variations in the remaining eight matrices. Orthogonal projection of the ambient gradient onto this subspace gives, on the physical compact smooth core,

\[
q_T[\Psi]\ge\frac1{2N}\int_{\mathcal Q_M}
W\left(|\nabla_B f|^2+|\nabla_Y f|^2\right)dp.
\tag{11}
\]

The finite-angle version follows by conjugation. No color-frame derivative is introduced along a slice tangent, and every fast kinetic coefficient is one. The complementary orbital gradient, including its fermionic charge, is nonnegative and is simply retained on the physical side of (11).

The Vandermonde polynomial is harmonic in the physical traceless Cartan metric:

\[
\Delta_{\mathfrak t}P=0.
\tag{12}
\]

Indeed, it is translation invariant in the common eigenvalue direction. The ordinary Euclidean Laplacian of \(P\) is an alternating polynomial of degree two less than \(P\); every alternating polynomial is divisible by \(P\), so that Laplacian vanishes. Thus no center-of-mass correction changes (12).

For \(u=\sqrt{\mathfrak c_N}\,P f\), integration by parts on the compact core gives exactly

\[
\int W\left(|\nabla_Bf|^2+|\nabla_Yf|^2\right)
=\int\left(|\nabla_Bu|^2+|\nabla_Yu|^2\right).
\tag{13}
\]

The fast logarithmic derivative of \(W\) is zero; the Cartan half-density potential is \((2N)^{-1}\Delta P/P=0\). The density allowance is therefore exactly zero, uniformly in rank. The constant \(\mathfrak c_N\) is part of a unitary normalization and produces no trace multiplicity.

Each compactly supported physical core state gives \(u\in C_c^\infty(\mathcal Q_M;\mathcal F)^T\). At fixed \(M,N\), the actual multiplication potential is bounded, and (11)–(13) give the initial zero-extension inclusion in the flat Dirichlet Sobolev domain. The explicit semibounded comparison below supplies a uniform coercive estimate for passage to the closed physical form. This distinguishes the actual physical Dirichlet domain from the maximal weighted comparator considered in the general graph slice theorem.

## Direct full interaction estimate

Write \(D\) for the diagonal tuple in (2), and keep the entire Yukawa operator \(F(D+Y)=F(D)+F(Y)\). Positivity of each bosonic commutator square permits discarding only those with both indices at least two. Since \(Y_1=0\), the retained potential is exactly

\[
V_{\rm ax}(D,Y)=\frac N2\sum_{\mu=2}^9
\|[D_1,Y_\mu]\|_{\rm HS}^2.
\tag{14}
\]

The full Gram cap bounds the entire fast-coordinate Yukawa, including all slow/fast Clifford blocks. Put \(d=N^2-1\). For the Hermitian one-particle Dirac matrix \(\mathscr D(Y)\), Clifford canonical form gives

\[
\|F(Y)\|=\frac14\operatorname{Tr}|\mathscr D(Y)|
\le4d\,\|\mathscr D(Y)\|.
\]

The commutator column satisfies \(\sum_{\mu=2}^9\|[Y_\mu,Z]\|_{\rm HS}^2\le4\tau^2\|Z\|_{\rm HS}^2\), also for spin-valued \(Z\). The eight gamma matrices form a row operator of norm \(\sqrt8\). Consequently

\[
\boxed{\|F(Y)\|\le16\sqrt2(N^2-1)\tau.}
\tag{15}
\]

This is a full-Fock norm estimate; no one-particle norm is used in place of it.

Let \(A_m\) be the scalar Dirichlet base oscillator on \(\mathcal B_M\), and let \(h_D\) be the actual capped fiber operator

\[
A_m=-\frac1{2N}\Delta_B+\frac{Nm^2}{2}|D|^2,
\qquad
h_D=-\frac1{2N}\Delta_Y+V_{\rm ax}(D,Y)+F(D)
\quad\text{on }\mathcal C_\tau.
\tag{16}
\]

Discarding only the nonnegative fast mass, (11)–(15) give the complete physical core inequality

\[
q_{H_{N,m},\mathcal O_M}^{\rm sing}[\Psi]
\ge q_{A_m+ h_D}[u]
-16\sqrt2(N^2-1)\tau\,\|u\|^2.
\tag{17}
\]

No graph supercharge is inserted into a weighted projected potential in this step. Equation (17) follows directly from the original BFSS Hamiltonian after the exact physical restriction.

## Frozen fiber and closed sum

For each positive root \(i<j\), set

\[
e_{ij}=\lambda_j-\lambda_i\ge r,
\qquad
\omega_{ij}=\sqrt{e_{ij}^2+|b_j-b_i|^2}.
\tag{18}
\]

The axial bosonic operator has sixteen real oscillators per root, each with frequency \(e_{ij}\), and ground energy \(8e_{ij}\). The complete fast fermion block has sixteen complex modes per root, each with excitation energy \(\omega_{ij}\), and ground energy \(-8\omega_{ij}\). All sixteen Majoranas per Cartan color remain and contribute the exact multiplicity \(2^{8(N-1)}\).

The vacuum mismatch obeys

\[
8\sum_{i<j}(\omega_{ij}-e_{ij})
\le\frac4r\sum_{i<j}|b_i-b_j|^2
=\frac{4N}{r}\sum_i|b_i|^2
\le\frac{4N^2b^2}{r}=:\mathcal E_D.
\tag{19}
\]

Dirichlet zero extension from \(\mathcal C_\tau\) to the complete oscillator fiber therefore gives \(h_D\ge-\mathcal E_D\) and

\[
\begin{aligned}
\operatorname{tr}e^{-\beta h_D}
&\le2^{8(N-1)}
\prod_{i<j}e^{8\beta(\omega_{ij}-e_{ij})}
\left[\frac{1+e^{-\beta\omega_{ij}}}
{1-e^{-\beta e_{ij}}}\right]^{16}\\
&\le e^{\beta\mathcal E_D}2^{8(N-1)}
\left[\frac{1+e^{-\beta r}}{1-e^{-\beta r}}\right]^{8N(N-1)}.
\end{aligned}
\tag{20}
\]

This fixed-parameter diagonalization evaluates only the fiber trace. The total operator keeps its original fixed axial coordinates and full fixed Clifford space.

At finite \(M,N\), the Dirichlet sum in (16) is closed on the product cap. Equations (17) and (19) give the explicit coercive inequality

\[
q_{H_{N,m},\mathcal O_M}^{\rm sing}[\Psi]
+\mathcal R_N\|\Psi\|^2
\ge q_{A_m}[u]+q_{h_D+\mathcal E_D}[u]\ge0.
\tag{21}
\]

Apply this to differences of physical-core approximants. Closedness of the nonnegative right side proves that the physical Dirichlet form image belongs to the closed base-plus-fiber sum domain. Its fast component has the actual zero-extended Dirichlet cap realization. Thus (17) passes to closure with the explicit allowance in (1), rather than with unquantified cutoff derivatives.

The separate [physical closure note](../msg/live-graph-closure-domain18.md) records the threshold-domain mechanism and an independent version of this axial closed-form argument.

## Physical heat bound

Min--max first compares the physical singlet image to the sum form in (16), and then relaxes only residual torus equivariance. The direct bundle theorem, applied to the base oscillator kernel and the family \(h_D+\mathcal E_D\), gives

\[
\operatorname{Tr}_{\mathrm{sing},\mathcal O_M}e^{-\beta H_{N,m}}
\le e^{\beta\mathcal R_N}2^{8(N-1)}
\left[\frac{1+e^{-\beta r}}{1-e^{-\beta r}}\right]^{8N(N-1)}
\operatorname{Tr}_{\mathcal B_M}e^{-\beta A_m}.
\tag{22}
\]

The base kernel already includes the scalar regulator. Dirichlet domination by the full \(d_B\)-dimensional oscillator kernel implies

\[
\operatorname{Tr}_{\mathcal B_M}e^{-\beta A_m}
\le\left[2\sinh\left(\frac{\beta m}{2}\right)\right]^{-9(N-1)}.
\tag{23}
\]

Only this scalar integral is enlarged outside \(\mathcal B_M\), after the uniform fiber bound has been applied. The separated fiber family is not extended to backgrounds where its gap hypothesis fails. Equations (22)–(23) prove (1), including finiteness of its right side.

As \(M\uparrow\infty\), the invariant domains increase, and every compact physical core state in their union lies in one finite member. Monotone Dirichlet form convergence and trace Fatou therefore give the same bound on \(\mathcal O_\infty\). The estimates are uniform because \(\mathcal R_N\) and the fiber factor do not depend on \(M\).

## Scope and check

The normalized scalar allowance satisfies

\[
\frac{\mathcal R_N}{N^2}
\le\frac{4b^2}{r}+\frac{16\sqrt2L}{\sqrt r}\longrightarrow0
\quad(r\to\infty),
\tag{24}
\]

uniformly in \(N\). The density part is exactly zero, and the remaining Cartan multiplicity and base oscillator exponent have order \(N\).

This family also has a substantial regulator cost in the prescribed rank-first limit. Tracelessness and the adjacent gap give

\[
\sum_i\lambda_i^2
=\frac1N\sum_{i<j}(\lambda_j-\lambda_i)^2
\ge\frac{r^2N(N^2-1)}{12}.
\tag{25}
\]

Consequently the original physical mass potential is at least

\[
\frac{Nm^2}{2}|X|^2
\ge\frac{m^2r^2N^2(N^2-1)}{24}.
\tag{26}
\]

Retaining half the base regulator for this lower bound and integrating the other half gives the additional estimate

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{\mathrm{sing},\mathcal O_M}e^{-\beta H_{N,m}}
\le{}&
\exp\!\left[\beta\mathcal R_N
-\frac{\beta m^2r^2N^2(N^2-1)}{48}\right]
2^{8(N-1)}\\
&\times\left[2\sinh\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(N-1)}
\left[\frac{1+e^{-\beta r}}{1-e^{-\beta r}}\right]^{8N(N-1)}.
\end{aligned}}
\tag{27}
\]

It also holds on \(\mathcal O_\infty\). The minimum of (1) and (27) retains both useful estimates. At fixed \(m,r>0\), (26) has order \(N^4\), so this explicit all-separated family lies far out in the regulated configuration space. Its successful local closure is not a cover of the planar thermal region.

The independent density/domain branch checked the full Haar cancellation, Weyl constant, physical Cartan harmonicity, zero-extension inclusion, and base oscillator heat step. The independent fermion branch checked the complete Clifford normalization, root counts, both scalar errors, and the full thermal factor. Further independent checks confirmed the Gram-cap norm estimate and the closed sum argument. No correction was needed. The detailed axial audit is recorded in [the independent example review](../msg/live-graph-closure-example-review18.md); the [canonical review](sparse-root-graph-physical-closure-review.md) also checks the companion distinctions below.

This is an actual local physical result for the empty slow graph and exact axial gauge. When the transverse diagonal tuple varies, this axial fiber is not the moving normal fiber of the general graph theorem. Its weight must not be transferred to that fiber without the corresponding Jacobian and interaction comparison. The construction provides one nonempty invariant family and its increasing exhaustion; it supplies no global cover, graph entropy estimate, or conclusion about the prescribed full thermal limits.


## Companion graph result

The finite trace theorem above uses the empty slow graph and the fixed axial fiber. Three separately checked companion results apply to the preceding physical graph construction. Their full proofs and checks are part of this source's supporting record; they do not identify a general graph operator with the axial comparator.

The [moving normal density construction](../msg/live-graph-closure-density18.md), supported by the [associated-bundle proof](../msg/live-graph-closure-angle18.md) and [independent Haar calculation](../msg/live-graph-closure-haar18.md), constructs another nonempty invariant empty-graph family. It keeps all nine diagonal coordinates and the original moving normal fiber, inside a small Hilbert--Schmidt tube about a collinear separated reference. The full orbit-return argument proves a genuine torus associated bundle before evaluating the Haar ratio. The resulting actual weight is \(C_Nj_0(D)\det V(D,Y)\). On that family, the physical kinetic form controls the flat normal Dirichlet kinetic with coefficient one, the normal-connection base kinetic with coefficient \(a_*/2\), and scalar allowance \(20N^2/R^2\), where \(R\) is the actual uniform gap lower bound and \(a_*=(1+4\tau^2/R^2)^{-1}\). Its stronger Hilbert--Schmidt cap is explicit. This is an actual density and physical domain theorem; a coherent interacting-fiber comparison is still required to obtain a finite heat theorem for that moving-normal realization. This family also has a regulator cost of order \(N^4\) in the rank-first limit: Weyl's bound supplies the actual first-matrix eigenvalue gap \(g_{\rm ax}=r-2(s+\tau)>0\), and the proof of (25)–(26) applies with \(g_{\rm ax}\) in place of \(r\). This axial eigenvalue gap is distinct from the nine-vector root-gap bound \(R\).

For a general admitted chart, the [normalized Haar IMS lemma](../msg/live-graph-normalized-ims18.md) and [domain synthesis](../msg/live-graph-closure-domain18.md) choose an invariant threshold domain on which the full Haar average is bounded below. They prove an actual physical image inclusion in the zero-extended moving-cap sum domain, while retaining fast kinetic coefficient one. The allowance is the explicitly defined \((C_1^2/\delta+\Lambda_j)/(2N)\): it contains the full Haar-normalization derivative and the actual finite-angle Jacobian. These constants are finite at fixed rank; no useful general rank scaling has been proved. The [domain check](../msg/live-graph-closure-domain-check18.md) and [complete domain review](../msg/live-graph-closure-domain-review18.md) verify the core and closure steps. The threshold \(\delta\) here is unrelated to the adjustable Young parameter in the density companion.

The [ordered Gauss completion](../msg/live-graph-closure-gauss18.md) and its [independent review](../msg/live-graph-closure-gauss-check18.md) solve the full longitudinal momentum equation with inverse \(V^{-*}\), preserving every coefficient ordering and all slow and normal momentum terms. The full Clifford Casimir is exactly \(24N(N^2-1)\). Its charge-only kinetic allowance has order \(N^2/r^2\) when the chart inverse is uniformly bounded, and its normal kinetic coefficient remains one. Applying the coherent estimate to the invariant full-supercharge norm before Haar redistribution gives the actual closed physical graph inequality in that proof's equation (19), with scalar error \(\theta N^2(2\Delta\sigma^2\tau^2+\tau^4)/(1-\theta)\) and unchanged mass. The graph column maps the physical image into the full weighted column space; it need not preserve the residual constraint image. Half-density and affine-translation terms remain in the ordered first-order expression.

These generic statements are compatible but do not by themselves finish the general sparse-graph heat comparison. The remaining task is to compare the complete reduced graph column, including its orbital momentum and cross terms, with the accepted frozen interacting-fiber operator on a justified common domain and with a rank-uniform allowance. The generic threshold constants are not yet controlled at that scale. The maximal weighted graph trace is only an extended positive trace and is not asserted finite. In contrast, (1) and (27) are finite inequalities for the actual invariant axial Dirichlet family proved here. Neither result provides a global cover, graph entropy bound, mass-removal theorem, or the requested full low-temperature limit.
