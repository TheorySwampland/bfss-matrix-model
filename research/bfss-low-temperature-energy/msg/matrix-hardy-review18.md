# Matrix Hardy refinement review

Lacia independently checked the complete new [matrix-Hardy derivation](matrix-hardy-derivation18.md), including the regularized differential identity, form-domain passage, expectation argument, and constants. The eigenvalue inequality, pointwise bracket comparison, and physical Gaussian sharpness test are reused from the completed [Gram quartic floor check](gram-quartic-floor-check18.md). Their earlier proofs and the conditioning argument were not reaudited. The entry, problem, and continuation instruction were read for the preceding continuation-18 work.

A separate [independent regularization check](matrix-hardy-regularization-check18.md) also passes every differential coefficient, the ground-state identity, the singular limit, and the full kinetic-domain and mixed-state extension.

**Verdict: passed.** For every normalized ambient or physical singlet state with finite kinetic and bracket-quartic expectations, the new unconditional bound is

\[
\left(\frac{\langle T\rangle}{N^2}\right)^2
\frac{\langle W\rangle}{N^2}
\ge\frac{729}{16}\frac{N}{N+2}
\left(1-\frac{11}{N^2}\right)^4,
\qquad N\ge4.
\]

The coefficient tends to \(729/16\), and the existing physical Gaussian test proves asymptotic sharpness. No conditioning, Gibbs assumption, finite radial moment, or excitation restriction enters this new inequality. The regularization avoids any unproved boundary condition on the rank-deficient set.

## Regularized differential identity

First keep general rectangular dimensions \(X\in\mathbb R^{d\times s}\), and set

\[
G=X^{\mathsf T}X,\qquad
R=(G+\epsilon I)^{-1},\qquad
L=\log\det(G+\epsilon I),\qquad \epsilon>0.
\]

Here \(G\) denotes the matrix Gram operator, whereas the old floor check used the same letter for the scalar ordered Gram sum. This notational difference causes no change to the formulas when the two are distinguished.

For a row index \(a\) and column index \(i\), let \(x_a\in\mathbb R^s\) be row \(a\), written as a column. Then

\[
\partial_{ai}G=e_i x_a^{\mathsf T}+x_a e_i^{\mathsf T},
\qquad
\partial_{ai}R=-R(\partial_{ai}G)R.
\]

The logarithmic determinant derivative gives

\[
\nabla L=2XR,
\qquad
|\nabla L|^2=4\operatorname{tr}(GR^2)
=4\operatorname{tr}R-4\epsilon\operatorname{tr}R^2.
\]

Differentiating the gradient and summing all \(ds\) real coordinates yields

\[
\Delta L
=2d\operatorname{tr}R
-2\operatorname{tr}(GR^2)
-2\operatorname{tr}(GR)\operatorname{tr}R.
\]

Since \(GR=I-\epsilon R\), this is exactly

\[
\Delta L
=2(d-s-1)\operatorname{tr}R
+2\epsilon\left[(\operatorname{tr}R)^2+\operatorname{tr}R^2\right].
\]

In particular, the effective coefficient is \(d-s-1\), with no missing factor from symmetric Gram entries. For \(d=N^2-1\) and \(s=9\), it is precisely \(c=N^2-11\).

## Positive regularized potential

With \(a=c/4\) and \(\phi_\epsilon=e^{-aL}\), direct substitution gives the stronger exact formula

\[
\begin{aligned}
-\frac{\Delta\phi_\epsilon}{\phi_\epsilon}
&=a\Delta L-a^2|\nabla L|^2\\
&=\frac{c^2}{4}\operatorname{tr}R
+\frac{c\epsilon}{2}(\operatorname{tr}R)^2
+\frac{c(c+2)\epsilon}{4}\operatorname{tr}R^2.
\end{aligned}
\]

Every remainder has the required nonnegative sign for \(c>0\). Thus the source's lower bound by \((c^2/4)\operatorname{tr}R\) is valid everywhere, including rank-deficient matrices. The choice \(a=c/4\) maximizes the leading quadratic coefficient \(2ac-4a^2\).

For every fixed \(\epsilon>0\), the function \(\phi_\epsilon\) is globally smooth and strictly positive. For a compactly supported smooth complex or fermion-valued function, the componentwise ground-state identity is

\[
\int|\nabla f|^2
-\int\left(-\frac{\Delta\phi_\epsilon}{\phi_\epsilon}\right)|f|^2
=\int\phi_\epsilon^2
\left|\nabla\left(\frac f{\phi_\epsilon}\right)\right|^2
\ge0.
\]

Only integration by parts on the compact support is used. No assertion that \(\phi_\epsilon\), or \(f/\phi_\epsilon\) for an arbitrary noncompact function, belongs to the kinetic form domain is needed. This proves

\[
\int|\nabla f|^2
\ge\frac{c^2}{4}\int\operatorname{tr}(G+\epsilon I)^{-1}|f|^2
\]

on the full compact smooth core.

## Singular limit and form domain

As \(\epsilon\downarrow0\), \(\operatorname{tr}(G+\epsilon I)^{-1}\) increases pointwise. On full-rank matrices its limit is \(\operatorname{tr}G^{-1}\); on the rank-deficient set it is infinite. The latter set is a Lebesgue-null algebraic set when \(d\ge s\), because \(\det(X^{\mathsf T}X)\) is a nonzero polynomial. These conditions hold here for every \(N\ge4\).

Monotone convergence therefore gives

\[
\int|\nabla f|^2
\ge\frac{c^2}{4}\int\operatorname{tr}G^{-1}|f|^2.
\]

No singular neighborhood was removed, and there is no surface term to control in this passage. The inequality itself proves integrability of the inverse trace against every compact-core probability density.

For arbitrary \(f\in H^1(\mathbb R^{ds};\mathcal F)\), choose compact smooth approximants converging in \(H^1\), where \(\mathcal F\) is the finite fermion space. A subsequence converges pointwise almost everywhere. Fatou's lemma for the nonnegative inverse-trace multiplication form, together with convergence of the kinetic norm, proves the same inequality for \(f\). Thus the full kinetic form domain lies in the inverse-trace multiplication form domain. Equivalently, this is lower semicontinuity of a positive multiplication form.

Restriction to the singlet subspace is immediate from the ambient form inequality. For a positive trace-one density matrix of finite kinetic expectation, spectral decomposition gives vectors in \(H^1\) at every positive eigenvalue; applying the vector inequality and summing nonnegative terms proves the mixed-state version by monotone summation. A finite spectator factor changes none of this reasoning.

## Physical normalization

The physical kinetic form is \(T=-\Delta/(2N)\), and \(Q=G/N\) implies \(Q^{-1}=NG^{-1}\). Consequently

\[
T\ge\frac{c^2}{8N}\operatorname{tr}G^{-1}
=\frac{(N^2-11)^2}{8N^2}\operatorname{tr}Q^{-1}.
\]

After division by \(N^2\), its coefficient is

\[
\frac18\left(1-\frac{11}{N^2}\right)^2.
\]

The powers of \(N\) in the source are therefore correct. In particular, the passage from the unnormalized matrix Gram inverse to \(Q^{-1}\) divides the Hardy coefficient by another factor of \(N\).

## Product expectation

Use the proved pointwise eigenvalue inequality

\[
w(Q)[\operatorname{tr}Q^{-1}]^2\ge2916=54^2.
\]

For the configuration probability measure of any normalized state with finite kinetic expectation, it gives

\[
\frac{\langle T\rangle}{N^2}
\ge\frac{27}{4}\left(1-\frac{11}{N^2}\right)^2
\left\langle w(Q)^{-1/2}\right\rangle.
\]

The finite kinetic expectation already makes the inverse-square-root expectation finite. If \(\langle w(Q)\rangle<\infty\), then it is strictly positive because \(Q\) is positive definite almost everywhere. Jensen's inequality for the convex function \(u\mapsto u^{-1/2}\) gives

\[
\frac{\langle T\rangle}{N^2}
\ge\frac{27}{4}\left(1-\frac{11}{N^2}\right)^2
\langle w(Q)\rangle^{-1/2}.
\]

This is a statement for the actual state probability measure, including a mixed state, not an assertion about the inverse of the mean Gram matrix. It requires no covariance or concentration hypothesis.

The established bracket comparison is

\[
W\ge\frac{N}{N+2}N^2w(Q).
\]

Thus finite \(\langle W\rangle\) supplies exactly the finite \(\langle w(Q)\rangle\) needed for Jensen; no radial moment is needed. Squaring the preceding kinetic inequality and multiplying this bracket inequality yields

\[
\left(\frac{\langle T\rangle}{N^2}\right)^2
\frac{\langle W\rangle}{N^2}
\ge\left(\frac{27}{4}\right)^2
\frac{N}{N+2}
\left(1-\frac{11}{N^2}\right)^4.
\]

This is the claimed \(\widehat c_N\). There is no reversed inequality in the conversion from \(w(Q)\) to \(W\), and its finite-rank factor \(N/(N+2)\) is retained.

## Sharpness and application boundary

The completed Gaussian calculation supplies physical singlet trial states with

\[
\frac{\langle T\rangle}{N^2}\longrightarrow\frac{9\omega}{4},
\qquad
\frac{\langle W\rangle}{N^2}\longrightarrow\frac9{\omega^2}.
\]

Their product tends to \(729/16\), matching \(\widehat c_N\to729/16\). Hence the optimal universal constants, if defined as the infimum of this product over the admissible normalized states at each rank, converge to \(729/16\). This proves asymptotic sharpness; it does not assert finite-rank sharpness of \(\widehat c_N\), nor that the Gaussian is an interacting Gibbs state.

Under a common scalar dilation, kinetic expectation scales as the inverse square and bracket-quartic expectation as the fourth power. Their product is unchanged. The theorem therefore applies separately after every finite branchwise dilation with finite moments. It strengthens the previously available universal input to the already proved conditional energy estimate without reusing the old conditioning proof.

The restriction \(N\ge4\) is appropriate. At \(N=3\), the matrix has only \(d=8\) rows and nine columns, so its Gram matrix is identically singular; this argument cannot be applied. The earlier weaker inequality remains available there. At any rank where the older constant is larger, taking the maximum of the two valid constants is legitimate.

For a family with a uniform normalized kinetic bound, this new unconditional result supplies the same leading \(729/16\) floor previously obtained using the stronger conditioning argument. It does not produce that kinetic bound, control its behavior as the mass is removed, assign a sign to the complete pressure defect, or establish any of the prescribed thermal limits. The source accurately retains those limitations.

## Canonical transcription check

The root subsequently assembled [matrix Gram Hardy bound](../work/matrix-gram-hardy.md) with fifteen numbered displays. Lacia checked the complete transcription, including the general \(d>s+1\) statement, full kinetic form domain, physical \(N\ge4\) normalization, finite-moment equivalence, Gaussian sharpness statement, and branch scope. All fifteen equations and the intervening claims pass without correction. The matching [canonical review](../work/matrix-gram-hardy-review.md) is written. The draft label in the source is left for the root to remove after accepting the review.
