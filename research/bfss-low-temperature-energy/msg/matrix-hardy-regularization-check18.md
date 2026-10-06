# Matrix Hardy regularization check

Lacia independently checked the “Rectangular Hardy form” portion of [the matrix-Hardy derivation](matrix-hardy-derivation18.md), after reading that derivation in full. The inherited [entry](../ENTRY.md) and [problem](../input/problem.md) fix the normalization and scope. This review does not revisit the old Gram eigenvalue inequality, bracket inequality, Gaussian test, conditioning argument, or the later product calculation.

**Verdict:** the regularized derivative calculation, Hardy coefficient, monotone limit, full kinetic-form-domain extension, and mixed-state restriction all pass. The argument proves the asserted ambient form inequality without removing the rank-deficient locus or imposing a boundary condition there.

## Derivative

The calculation works for any real \(d\times s\) matrix with \(c=d-s-1>0\). Let \(x_a\in\mathbb R^s\) be row \(a\), viewed as a column when used in outer products, and set

\[
G=X^{\mathsf T}X,
\qquad R=(G+\epsilon I)^{-1},
\qquad L=\log\det(G+\epsilon I).
\]

For \(\epsilon>0\), all these expressions are smooth on the whole Euclidean space. Writing \(\partial_{ai}=\partial/\partial X_{ai}\),

\[
\partial_{ai}G=e_ix_a^{\mathsf T}+x_ae_i^{\mathsf T},
\qquad
\partial_{ai}R=-R(\partial_{ai}G)R.
\]

The log-determinant differential therefore yields

\[
\partial_{ai}L=2(XR)_{ai},
\qquad
|\nabla L|^2=4\operatorname{tr}(GR^2)
=4\operatorname{tr}R-4\epsilon\operatorname{tr}R^2.
\]

For the divergence, the component identity

\[
\partial_{ai}R_{ji}
=-R_{ji}(XR)_{ai}-(XR)_{aj}R_{ii}
\]

gives

\[
\begin{aligned}
\Delta L
&=2d\operatorname{tr}R
-2\operatorname{tr}(GR^2)
-2\operatorname{tr}(GR)\operatorname{tr}R\\
&=2(d-s-1)\operatorname{tr}R
+2\epsilon\left[(\operatorname{tr}R)^2+\operatorname{tr}R^2\right],
\end{aligned}
\]

where \(GR=I-\epsilon R\). This verifies every coefficient in both displayed derivative formulas. The gradient and Laplacian are with respect to all \(ds\) real entries, as required by the ambient kinetic operator.

## Ground-state transform

For \(a=c/4\) and \(\phi=\exp(-aL)>0\), the exact regularized potential is

\[
\begin{aligned}
-\frac{\Delta\phi}{\phi}
&=a\Delta L-a^2|\nabla L|^2\\
&=\frac{c^2}{4}\operatorname{tr}R
+\epsilon\left[
\frac c2(\operatorname{tr}R)^2
+\left(\frac c2+\frac{c^2}{4}\right)\operatorname{tr}R^2
\right]\\
&\ge\frac{c^2}{4}\operatorname{tr}R.
\end{aligned}
\]

The coefficient choice is correct: the unregularized coefficient is \(2ac-4a^2\), whose maximum occurs at \(a=c/4\) and equals \(c^2/4\). The remaining displayed terms are nonnegative because \(c>0\), \(\epsilon>0\), and \(R>0\).

For a complex scalar \(f\in C_c^\infty(\mathbb R^{ds})\), integration by parts gives the exact identity

\[
\int|\nabla f|^2
-\int\left(-\frac{\Delta\phi}{\phi}\right)|f|^2
=\int\phi^2\left|\nabla(f/\phi)\right|^2\ge0.
\]

The quotient \(f/\phi\) is smooth and compactly supported, since \(\phi\) is positive everywhere. Neither integrability of \(\phi\) at infinity nor any condition on a rank-deficient matrix is needed. Applying the identity componentwise and summing proves, for every compactly supported smooth wavefunction valued in the finite fermion space,

\[
\int|\nabla f|^2
\ge\frac{c^2}{4}\int\operatorname{tr}(G+\epsilon I)^{-1}|f|^2.
\]

## Limit and form domain

For each fixed matrix, \(\operatorname{tr}(G+\epsilon I)^{-1}\) increases as \(\epsilon\downarrow0\). Its limit is \(\operatorname{tr}G^{-1}\) at full rank and \(+\infty\) at deficient rank. A sequence \(\epsilon_j\downarrow0\) and the monotone convergence theorem therefore give

\[
\int|\nabla f|^2
\ge\frac{c^2}{4}\int V|f|^2,
\qquad V=\operatorname{tr}G^{-1}\quad\text{almost everywhere}.
\]

Because \(d\ge s\), the polynomial \(\det(X^{\mathsf T}X)\) is nonzero for some \(X\), for example one with its first \(s\) rows equal to the identity. Its zero set has Lebesgue measure zero. The value assigned to \(V\) on that set consequently does not change its multiplication form; it may be assigned zero there after taking the monotone limit. In particular, no singular-set trace or boundary value of \(f\) enters the proof.

For arbitrary fermion-valued \(f\in H^1(\mathbb R^{ds})\), choose \(f_j\in C_c^\infty\) converging to \(f\) in \(H^1\). Passing to a subsequence gives pointwise convergence almost everywhere. Fatou's lemma and the proved inequality imply

\[
\int V|f|^2
\le\liminf_j\int V|f_j|^2
\le\frac4{c^2}\lim_j\int|\nabla f_j|^2
=\frac4{c^2}\int|\nabla f|^2.
\]

Thus every element of the entire kinetic form domain lies in the inverse-trace multiplication form domain, with the stated bound. This also directly justifies the positive-form lower-semicontinuity formulation in the draft. The domain being extended is the ambient \(H^1\) domain, not a closure of functions required to vanish near the deficient-rank set.

For the requested values \(d=N^2-1\), \(s=9\), and \(N\ge4\), one has \(c=N^2-11>0\). Since \(Q=G/N\),

\[
\operatorname{tr}G^{-1}=\frac1N\operatorname{tr}Q^{-1}.
\]

Multiplying the Hardy inequality by \(1/(2N)\) therefore yields precisely

\[
\boxed{
T=-\frac{\Delta}{2N}
\ge\frac{(N^2-11)^2}{8N^2}\operatorname{tr}(Q^{-1})
}
\]

as a positive quadratic-form inequality. The factor \(N^{-2}\) on the right is correct.

## Singlet and mixed state

Restriction of an ambient form inequality to the gauge-singlet Hilbert space is valid immediately. Both the kinetic form and \(V\) are invariant: color conjugation acts orthogonally on the rows of \(X\), and \(X^{\mathsf T}X\) is unchanged. An invariant approximation argument is unnecessary because the ambient inequality already holds on every \(H^1\) vector.

For a positive trace-class density operator \(\varrho\), use its spectral decomposition \(\varrho=\sum_jp_j|f_j\rangle\langle f_j|\). Expectations of positive unbounded operators are understood through their closed forms. If \(\langle T\rangle_\varrho<\infty\), every eigenvector with \(p_j>0\) belongs to the kinetic form domain, and applying the pure-state inequality to each such vector and summing gives

\[
\langle T\rangle_\varrho
\ge\frac{(N^2-11)^2}{8N^2}
\left\langle\operatorname{tr}(Q^{-1})\right\rangle_\varrho.
\]

In particular, finite kinetic expectation forces finite inverse-trace expectation. The sum is justified by monotone convergence of nonnegative partial sums. With infinite kinetic expectation the positive-form inequality still has its usual extended-expectation meaning. The argument applies equally to singlet densities and to arbitrary finite spectator factors, without a Gibbs-state or conditioning assumption.
