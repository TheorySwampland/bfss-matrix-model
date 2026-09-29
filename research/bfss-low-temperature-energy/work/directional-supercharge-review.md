# Directional supercharge review

The complete [directional comparison](directional-supercharge-comparison.md), [operator normalization](operator-audit.md#positivity), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. All twenty-two source equations pass this independent audit. The positive identity concerns the original operator core; the rigidity conclusion concerns only the specified constant-coefficient positive mixtures.

## Core identity

For an unordered spatial pair, the source uses \(W_{ij,\alpha}=\sqrt N B_{ij}^a\Gamma^{ij}_{\alpha\beta}\psi_\beta^a\). This is exactly the contribution of that pair to the original ordered-pair superpotential. Fermion CAR and the Clifford trace give \(16w_i^2T_i\) and \(16v_{ij}^2V_{ij}\) from the diagonal squares. Coefficients from distinct kinetic directions or distinct two-form pairs have zero spin trace.

The mixed term must keep \([p_i^a,B_{jk}^b]\). After transposing the spin contraction of the reversed product, the terms with an undifferentiated momentum combine into the fermion anticommutator. Their coefficient is \(\operatorname{tr}(\Gamma^i\Gamma^{jk})=0\), independently of every weight. Thus no assumption that momentum commutes with the polynomial superpotential is used.

The derivative term has only the two pair endpoints. The color sign \(f^{bac}=-f^{abc}\), together with \(\Gamma^j\Gamma^{jk}=\Gamma^k\) and \(\Gamma^k\Gamma^{jk}=-\Gamma^j\), gives \(2v_{jk}(w_jF_k+w_kF_j)\). Division by sixteen verifies the coefficient \(\tfrac18\sum_{i\ne j}w_iv_{ij}\) in equation (5). Summing eight unit contributions gives the original Yukawa coefficient one.

The weighted supercharges are symmetric on the compact core. Their squared norms give closable nonnegative forms, without a singlet hypothesis. They also preserve gauge invariance. At fixed positive mass, the usual infinitesimal linear-Yukawa bound against the quadratic regulator makes the physical form domain equivalent to the domain controlling kinetic, quartic, and regulator forms. Every finite weighted supercharge is bounded by that form norm. The stated domain extension is consequently valid; no unique realization of a degenerate weighted expression is claimed.

Setting one kinetic weight to zero leaves coefficient one on the distinguished Yukawa term and coefficient seven eighths on each other term. Hence \(T_\perp+V+F_1+7F_\perp/8\ge0\) is an exact all-state inequality. The residual \(F_\perp/8\) in the original Hamiltonian remains signed.

## Coefficient rigidity

For mixtures in one frame, every directed inner product \(\langle\boldsymbol w_i,\boldsymbol v_{ij}\rangle\) is at most one under the displayed budgets. A Yukawa column of coefficient one is the average of eight such terms, so every directed edge saturates Cauchy–Schwarz. Symmetry of the pair weights and connectivity of the complete graph force all coefficient vectors to be the same unit vector. The mixture therefore exhausts all positive-term budgets and reproduces the original supercharge square.

The quantitative defect identity also checks directly. Expanding its edge squares contributes \(\tfrac12\sum_i a_i+\tfrac18\sum_{i<j}c_{ij}-\sum_jb_j\); adding the two reserve terms leaves \(9-\sum_jb_j\). Every term has the asserted nonnegative sign under the budgets.

For different spatial frames, the source correctly treats \(A\), \(C\), and \(B\) as coefficient matrices on the vector and two-form spaces. These matrix budgets are sufficient assumptions; they are not asserted to characterize all physical operator comparisons. Their traces obey

\[
|\operatorname{Tr}B|
\le\frac18\left(\sum_{r,i<j}v_{r,ij}^2\right)^{1/2}
\left(\sum_{r,i<j}(w_{r,i}+w_{r,j})^2\right)^{1/2}
\le\frac12\sqrt{\operatorname{Tr}A\operatorname{Tr}C}.
\]

The identity \(\sum_{i<j}(w_i+w_j)^2=7\sum_iw_i^2+(\sum_iw_i)^2\) verifies the constant. Under \(B=1_9\), \(A\le1_9\), and \(C\le1_{\Lambda^2}\), equality is forced throughout. All nine kinetic weights are equal in each summand; the combined Cauchy equality then forces every pair weight to equal that same scalar. The trace constraints give squared scalar sum one. Rotating the frame does not change a completely unweighted supercharge, so the claimed equality classification follows.

Countable and integral mixtures with finite coefficient sums obey the same Hilbert-space Cauchy argument, including its equality condition almost everywhere. The source correctly excludes position-dependent weights, nonlinear constructions, and direct trace arguments from this rigidity result.

A missing backslash in equation (11) was reported to the author for correction. No mathematical correction was needed, and no canonical file was modified by this audit.
