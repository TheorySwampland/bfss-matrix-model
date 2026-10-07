# Heavy star resolvent row review

## Verdict

The complete [nine-coordinate proof](heavy-star-resolvent-row40.md), all nine numbered displays, the direct row table, and the full scope and provenance paragraphs pass this independent review. No correction is required. The exact fixed-rank family forces any uniform upper constant to satisfy \(c\ge27/5\), and its finite \(M=8\) member violates \(5N\). It neither supplies an actual upper constant below six nor disproves every such constant.

The assembled source was freshly read in full. Its physical row calculation and conditional spectral calculation were independently rederived. The earlier physical-star normalization and the existing spectral-power differential formulas were also checked. Only this requested sole review is written; no additional proof, canonical file, or commit is changed.

## Complete display audit

| Source display | Status | Check |
| --- | --- | --- |
| (1)--(2) | PASS | Fundamental-trace cyclicity gives the coefficient \([[X_I,a],b]-[a,[X_I,b]]\). Jacobi identifies it with \((D_IA-2AD_I)b\). This matrix is Hermitian and traceless, so Parseval in the physical Hermitian orthonormal basis gives the original row exactly. |
| (3) | PASS | The radial matrix is traceless and has squared norm one. Its center-to-leaf eigenvalue difference has square \(9/8\). Adding \(X_9=Ma\) leaves \(\mathcal Ia=18a\), since \(A a=0\). Every displayed coordinate belongs to the original physical nine-tuple. |
| (4) and table | PASS | The first-eight-coordinate inertia has eigenvalues \(18,2,7,11\) on the four stated sectors. The added term \(M^2A^2\) shifts only the last two by \(t\). The row entries are \(81,9,(9/8)(11+t),(9/8)(7+t)\), with dimensions \(1,63,8,8\). |
| (5) | PASS | The block diagonal row sum is \(153/5\), or \(17/5\) after dividing by \(N=9\). The two center-sector contributions give the stated exact rational function. Both deficit terms decrease to zero as \(M\to+\infty\). Thus every proposed uniform constant must be at least \(27/5\). |
| (6) | PASS | At \(M=8\), \(t=72\). The exact ratio is \(27/5-14/97-22/101=246779/48985=5+1854/48985\). Multiplication by nine gives the stated strict row excess. |
| (7) | PASS | For every positive regularizer the trace power and its logarithm are smooth functions of the original Cartesian coordinates, including at repeated eigenvalues. The gradient spectral weight has power \(q+1\). |
| (8) | PASS | The Cartesian second derivative of the inertia is \(36N\) times the traceless identity. The divided-difference inequality has the correct factor \(q+1\). Symmetry of the derivative rows supplies the factor two. The logarithmic chain rule gives the positive term \(q|\nabla F|^2\). |
| (9) | PASS | Positivity of the displayed scalar coefficient requires \(q+1<18/c\). Combined with the proved necessary lower bound on \(c\), this gives \(q<7/3\) and the old gradient-power bound \(p_{\rm old}<10/3\). These restrictions remain conditional, as stated. |

## Direct physical row

The proof's direct table is sufficient without any auxiliary \(J,Z,E\) identity. For a block diagonal eigenvector \(b\), each star derivative \(D_l b\) lies in the center-to-leaf sector, whereas \(Ab=0\). Thus its total squared row is \(4\delta^2\langle b,\mathcal I_0b\rangle\). For a center-to-leaf vector, \(AD_l b=0\), so the first eight derivatives contribute \(\langle Ab,\mathcal I_0Ab\rangle\), exchanging the unshifted eigenvalues seven and eleven.

For the ninth coordinate, \(D_9=MA\) and its row operator is exactly \(-MA^2\). Its square contributes zero on the block diagonal sector and \(M^2\delta^4=\delta^2t\) on either center sector. This verifies both shifted row entries independently of the shifted inertia calculation. The dimensions total eighty, and all inertia eigenvalues remain positive for every real finite \(M\).

At \(M=8\), eighteen is a simple eigenvalue, separated from two, seventy-nine, and eighty-three. Its normalized Hermitian eigenvector continues locally under physical perturbations. The expression

\[
\operatorname{Tr}_{\rm ad}(\mathcal I+\lambda_a)^{-1}
\sum_I(D_IA-2AD_I)^*(D_IA-2AD_I)
\]

is continuous along that branch and equals the original row. This avoids choosing continuous bases in the degenerate complementary sectors and proves the asserted open-neighborhood violation. All nine coordinates are already nonzero at the displayed finite point.

## Conditional differential calculation

In trace-orthonormal coordinates,
\(\partial_{I,c}\mathcal I=\{\operatorname{ad}_{t_c},D_I\}\).
The completeness identity \(\sum_c\operatorname{ad}_{t_c}^2=2N I_{\rm ad}\) therefore gives \(\Delta\mathcal I=2\cdot9\cdot2N I_{\rm ad}=36N I_{\rm ad}\). The derivative-square coefficients are precisely the rows in source (1), with \(b_{ab}=b_{ba}\).

Put \(\mu_a=\lambda_a+\varepsilon\) and \(r=q+1\). Direct differentiation of the trace power gives

\[
\Delta S_q=-36NqS_{q+1}
+q\sum_{a,b}
\frac{\mu_a^{-r}-\mu_b^{-r}}{\mu_b-\mu_a}\,b_{ab},
\]

with the continuous diagonal values. For \(r>1\), the asserted scalar bound follows from \(\tanh(rz)\le r\tanh z\). Symmetry turns its two numerator terms into twice the same row sum. The regularized denominator is larger than the original one, so the hypothesized upper row bound gives exactly source (8). Repeated inertia eigenvalues cause no singularity in this trace-functional calculation. The argument applies on the positive-inertia locus; under the hypothesized uniform row theorem, the regularized inequality also extends to zero inertia by continuity from that dense locus.

The exponent shift is essential: differentiating the trace power \(q\) produces the gradient power \(p_{\rm old}=q+1\). The interval \(3<p_{\rm old}<10/3\) is only a necessary available interval for the earlier intended branch. No value in it has been made sufficient, since no actual uniform upper constant \(c<6\) is proved here.

## Scope and provenance

The fixed-rank, finite-coordinate argument is sufficient for the necessary constant: for any \(c<27/5\), some finite \(M\) violates that constant. The limiting family is not itself used as an infinite physical configuration. The source distinguishes its exact row obstruction from the conditional differential estimate, from a Hardy inequality, from the separate charge-frame cost, and from the original BFSS thermal question.

The provenance paragraph accurately separates the analytical family and mechanism checks from this fresh assembled-source review, and records the root's finite-configuration calculation without claiming that a root full-source audit has already occurred. The complete source has no outstanding mathematical or domain correction.

The independently recomputed and accepted final source SHA-256 is `02a60dc2f7f42be41e6cf2fa2f875ae3a8c755826084a67174469ec414e1632b`. The source is unchanged, and the full-source PASS above applies to this frozen version.
