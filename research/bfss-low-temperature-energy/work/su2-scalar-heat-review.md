# SU(2) scalar heat review

All thirty-four equations in [SU(2) scalar heat asymptotic](su2-scalar-heat.md) pass this independent mathematical audit. The result is an exact infrared heat asymptotic for the scalar fermion-minimum operator on rank-two bosonic singlets,

\[
\lim_{m\downarrow0}m^9\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal H^{\min}_{2,m}}
=\frac12\beta^{-9},\qquad \beta>0.
\tag{1}
\]

The packet construction also proves that \(q_{\mathcal H^{\min}_{2,0}}-\delta q_{H_b}\) is unbounded below on the invariant compact smooth core for every \(\delta>0\). The heat upper bound counts all scalar fast excitations, and the matching lower bound and obstruction use actual scalar singlet trial vectors. Neither assertion concerns a rank-uniform bound.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), scalar source, [scalar fermion heat reduction](scalar-fermion-heat-reduction.md), its [review](scalar-fermion-heat-reduction-review.md), [SU(2) global heat upper bound](su2-global-heat-upper.md), and its [review](su2-global-heat-review.md) were read. The metric, Gaussian, and isometry calculations in [SU(2) infrared count](su2-infrared-count.md) were checked where the source reuses them. A separate audit independently recomputed the packet geometry, normalization, moments, fermion sandwich, and final unboundedness argument.

## Block trace norm

Source (3)–(5) prove the stated lemma for indefinite invertible \(A\) as well as positive \(A\). Splitting its positive and negative spectral subspaces is legitimate even though the two resulting matrices share the lower block: the trace-norm triangle inequality does not require orthogonal supports.

An independent proof uses the rectangular matrix \(L=\binom{I}{C^*A^{-1}}\). Then

\[
\begin{pmatrix}A&C\\C^*&0\end{pmatrix}
=LAL^*-\begin{pmatrix}0&0\\0&C^*A^{-1}C\end{pmatrix}.
\tag{2}
\]

Decomposing \(A\) into its positive and negative parts gives

\[
\begin{aligned}
\|LAL^*\|_1
&\le\operatorname{Tr}(L|A|L^*)
=\operatorname{Tr}|A|+\operatorname{Tr}(C^*|A|^{-1}C),\\
\|C^*A^{-1}C\|_1
&\le\operatorname{Tr}(C^*|A|^{-1}C).
\end{aligned}
\tag{3}
\]

Their sum proves the upper bound. Pinching by \(\operatorname{diag}(I,-I)\) proves the lower bound. No estimate on \(\|C\|/g\) is needed.

For source (7), the principal-color block has dimension \(32\) and absolute value \(\omega I\), where \(\omega=\sqrt2r\). The Cartan-color block has dimension \(16\). The transverse adjoint matrix has only the off-diagonal blocks, and

\[
2\|C\|_{\rm HS}^2
=\operatorname{Tr}\mathscr D(A)^2=64s.
\tag{4}
\]

The physical Majorana normalization gives \(\epsilon_F=-\frac14\|\mathscr D\|_1\), so source (8) has the exact coefficients

\[
-8\omega-\frac{16s}{\omega}
\le\epsilon_F\le-8\omega,
\qquad \frac{16}{\omega}=\frac{8\sqrt2}{r}.
\tag{5}
\]

This calculation uses the complete fermion space only to evaluate the scalar multiplication potential. It introduces no fermion multiplicity into the scalar Hilbert space or its heat trace.

## Normal oscillator

Source (9)–(11) preserve the original quartic coefficient and the exact sixteen-dimensional normal kinetic coefficient. Combining the lower side of the fermion sandwich with \(2r^2s\) changes the oscillator potential coefficient to

\[
\Omega(r)^2=2r^2-\frac{8\sqrt2}{r}.
\tag{6}
\]

At \(r^3\ge8\sqrt2\), this is at least \(r^2\). The ground energy is \(8\Omega(r)\), and rationalizing the frequency difference gives

\[
8(\omega-\Omega)
=\frac{64\sqrt2}{r(\omega+\Omega)}
\le\frac{64}{r^2}.
\tag{7}
\]

Consequently the lower normal comparison is a nonnegative oscillator number operator plus an inverse-square error. The estimate is an all-state form inequality, rather than a restriction to the normal vacuum.

## Scalar geometry

Source (12)–(14) use the correct singlet geometry. The two active eigenvalues of the horizontal angular metric are

\[
\frac{(r^2-\lambda_i)^2}{r^2+\lambda_i},\qquad i=1,2,
\tag{8}
\]

and the other six are \(r^2\), where \(\lambda_i\) are the eigenvalues of \(G\). Hence the horizontal inverse metric dominates the Euclidean slow inverse metric in the cone, while the normal inverse metric remains exactly Euclidean. The determinant is \(r^{12}\det(r^2I-G)^2\) before removing the slow polar measure, so the stated Jacobian is

\[
J=\frac{\det(r^2I-G)}{r^2}.
\tag{9}
\]

The natural fast-frame connection preserves \(G\) and must remain in the slow kinetic form. Scalar gauge invariance sets the fermionic mechanical connection to zero. Flattening the density by \(J^{1/2}\) gives the scalar correction

\[
V_J=-\frac1{r^2}\left[
\frac32+\frac14\sum_{i=1}^2
\frac{1+\lambda_i/r^2}{(1-\lambda_i/r^2)^2}\right]
\ge-\frac{C_\eta}{r^2}.
\tag{10}
\]

This verifies the constant and sign in source (12), including \(V_J=-2/r^2\) at \(A=0\). Dirichlet closure and extension by zero have the stated comparison direction. Removing continuous residual \(SO(2)\) invariance enlarges the auxiliary Hilbert space; retaining the involution \(f(z,a,b)\mapsto f(-z,a,-b)\) preserves the Weyl restriction needed for the leading coefficient.

## Complete fiber trace

Source (15)–(19) retain every oscillator level. The exact normal trace is \((1-e^{-\beta\Omega})^{-16}\), bounded by \((1-e^{-\beta R})^{-16}\). There is no residual zero-frequency fermion space in this scalar problem.

Total Hermite projections at a fixed oscillator frequency are globally defined on the fast bundle and commute with its natural connection and Weyl involution. The compressed nonnegative oscillator potential has heat trace bounded by the complete fiber trace by min–max. Finite-bundle Feynman–Kac applies to each compression: the required hypotheses of [Güneysu, Theorem 2.11](https://arxiv.org/pdf/1109.0151) were checked directly for a finite Hermitian bundle on the open exterior and a nonnegative locally integrable matrix potential. Its Friedrichs realization gives killing at the inner boundary.

Schatten Hölder controls the matrix product along each path, including its unitary endpoint identification. The ordinary spatial factor is the nine-dimensional oscillator trace \([2\sinh(\beta m/2)]^{-9}\). The Weyl-twisted factor is bounded by

\[
\int_{\mathbb R^9}(\pi\beta)^{-9/2}e^{-4|z|^2/\beta}\,dz=2^{-9}.
\tag{11}
\]

Thus the even trace is bounded by one half of the sum of these two quantities, times the uniform normal factor. This proves the Weyl coefficient; dividing an unrestricted trace by two without estimating its twisted part would not prove it.

On compact base sets, Hermite projections approximate the fast derivative and oscillator-moment forms. Their commutation with the natural connection gives convergence in the slow form as well. Compact-base exhaustion and positive trace lower semicontinuity pass the uniform bound to the full fiber. No convergence or monotonicity assertion for signed twisted traces is used in this passage.

## Global cover

Source (20)–(24) make the cone result global. The partition is smooth even at a degenerate largest singular value, because its angular factors are constant there. Its transition region has a fixed relative eigenvalue gap, and the central cutoff handles the origin. Thus the IMS error is uniformly \(O(R^{-2})\).

The global one-particle estimate is \(\operatorname{Tr}\mathscr D^2=64\rho^2\) in dimension \(48\), giving \(\epsilon_F\ge-8\sqrt3\rho\). On the noncone region the quartic bound is \(V\ge\varepsilon^2\rho^4/9\). Absorbing the linear subtraction gives finite scalar Dirichlet heat traces uniformly in \(m\), for each fixed \(R\). The scalar comparison has no factor \(2^{24}\).

The IMS map into the direct sum is an isometry and preserves singlets. Its form comparison implies \(\lambda_k(\mathcal H_m)+C/R^2\ge\lambda_k(\bigoplus_j\mathcal H_m^{D,j})\), which gives the heat inequality in source (23) by min–max. First taking \(m\downarrow0\) removes the finite bad-region traces and twisted term after multiplication by \(m^9\). Then taking \(R\to\infty\) removes the inverse-square shift and sends the complete normal factor to one. This proves the coefficient \(\frac12\beta^{-9}\) without interchanging these limits.

## Scalar packet

Source (25)–(30) give a valid common-core obstruction. The half-space convention \(z_1>0\) removes the principal-axis sign double cover, so integration over the color sphere contributes area \(4\pi\), and the amplitude \((4\pi)^{-1/2}\) is correct. The fast cutoff and compact slow support avoid the tube boundary, principal degeneracy, and sign-selection boundary. Residual frame invariance makes the resulting function a smooth scalar singlet, including after zero extension.

The Gaussian is normalized with sixteen real coordinates. Direct Gaussian integration gives

\[
\langle s\rangle=\frac4\omega=\frac{2\sqrt2}{r},\qquad
\langle s^2\rangle=\frac{18}{\omega^2}=\frac9{r^2},\qquad
\|\partial_rg_r\|^2=\frac2{r^2}.
\tag{12}
\]

As an additional check, \(\langle2\det G\rangle=7/\omega^2\). The cutoff errors are exponentially small. The exact normal kinetic block is essential: multiplying its leading oscillator energy by a nonunit constant would spoil cancellation. The source keeps this block intact and applies its coarse inverse-metric bound only to the angular and color block. Its Jacobian derivatives and slow amplitude derivatives produce the stated inverse-power errors. Cauchy with parameter \(R^{-1/2}\) therefore proves source (28), with an asymptotically exact slow kinetic coefficient.

For the packet centered at \(2Re_1\), the upper fermion sandwich cancels the oscillator zero point and source (28) bounds the scalar energy above uniformly. The previously proved lower bound \(\mathcal H_0\ge-3C_*\), together with \(\epsilon_F\le-8\sqrt2r\), gives the bosonic lower bound in source (29). Hence the difference of forms tends to \(-\infty\) for every fixed \(\delta>0\). This is a statement of unboundedness on the invariant compact core, not a claim of a Friedrichs realization for that unbounded-below difference.

## Matching lower count

Source (31)–(34) prove the matching lower heat coefficient with no positivity assumption for the scalar operator. Let \(K\) be a fixed finite union of cubes in the slow half-space, away from its equator and the origin, and put \(c_K=\inf_K|s|>0\). With \(s=mz\) and \(R=c_K/(2m)\), source (28) becomes an upper comparison with slow operator

\[
(1+O(m^{1/2}))\left(-\frac{m^2}{4}\Delta_s\right)
+|s|^2+O(m^{3/2})+O(m^3).
\tag{13}
\]

The kinetic error is a coefficient bound on the entire envelope space, and the other errors are bounded scalar multiples of its norm. The isometry and source (28), together with the common scalar lower bound, extend by form closure from compact smooth envelopes to the Dirichlet form space. They therefore apply to the complete finite-dimensional Laplacian spectral subspaces used in the cube count.

Each cube contributes one scalar component. Bounding its slow potential by its supremum and keeping a fixed energy margin gives actual singlet trial subspaces below \(u\). Min–max applies to \(\mathbf1_{(-\infty,u]}(\mathcal H_m)\), including any negative eigenvalues. The cube lattice count, refinement, and half-space exhaustion produce

\[
\liminf_{m\downarrow0}m^9\mathscr N_m^{\min}(u)
\ge\frac1{(2\pi)^9}
\int_{s_1>0}\!\int
\mathbf1\{\tfrac14|p|^2+|s|^2\le u\}\,dp\,ds
=\frac{u^9}{2\,9!}.
\tag{14}
\]

The factor \(1/2\) again comes from the slow half-space. The excluded origin and equator have zero phase volume.

The lower spectral interval in source (31) is essential because positivity of the scalar Hamiltonian was not established. For each fixed positive mass, Tonelli gives exactly

\[
\beta\int_0^\infty e^{-\beta u}\mathscr N_m^{\min}(u)\,du
=\sum_{\lambda_j\le0}1+\sum_{\lambda_j>0}e^{-\beta\lambda_j}
\le Z_m^{\min}(\beta).
\tag{15}
\]

Thus the scalar lower bound and compact resolvent suffice. Fatou and the count yield \(\liminf m^9Z_m^{\min}(\beta)\ge\frac12\beta^{-9}\). Together with the independently checked global upper bound, this proves the full mass limit in source (2). It does not assert a spectral-count limit or infer a heat upper bound from the trial states.

## Scope

The source establishes the exact fixed-rank infrared heat asymptotic for the scalar model and rules out domination by any fixed positive bosonic fraction up to an additive constant. It does not prove a bound uniform in rank, the ordered rank-first thermal limits, or the black-D0 coefficient. The block structure used in the proof is specific to the rank-two color algebra; its use for general rank would require an additional argument.
