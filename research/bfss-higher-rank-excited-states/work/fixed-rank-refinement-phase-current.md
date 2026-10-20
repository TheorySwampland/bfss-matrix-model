# Fixed-rank refinement phase current

Date: 2026-10-20. Batch: 066. Status: the actual positive-overlap phase has a curvature-improved first derivative at every fixed rank, including several noncommuting terminal children and degenerate commuting strata. Its scalar leaf connection satisfies the same summable known-image bound as the coordinate connection. This closes the scalar phase obligation in [coordinate connection](fixed-rank-coordinate-connection.md). The other blocks of the physical current assembly remain separate. The unit [ENTRY](../ENTRY.md) was read in full. The new deductions await independent review.

The phase is the actual one from the [fixed-partition vacuum](fixed-partition-fast-vacuum.md), with its prescribed positive-overlap reference. No rephasing is made. The rank-four argument in [refinement neck current](su4-refinement-neck-current.md) supplies the local model; the [commuting-curvature induction](commuting-curvature-induction.md) supplies the estimate on an arbitrary fixed direct sum of terminal matrix algebras.

## Actual scalar phase

Fix a padded normalized common-refinement cone. Let \(C\) denote its scalar center parameters and let

$$
B=(B_i)_{i=1}^9,\qquad
B_i\in\bigoplus_{\nu=1}^k\operatorname{Herm}_0(n_\nu),
\qquad
\kappa(B)^2=\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2.
\tag{1}
$$

Every terminal child is retained in (1). The number and sizes of the blocks are fixed. At the common block-diagonal base, the normalized direct and nested fast vacuum lines agree after the exact normal and Clifford identification. Their prescribed sections therefore differ by a scalar

$$
\sigma(C,B)\in U(1).
\tag{2}
$$

The common inner fast factor is canceled before defining this residual scalar. Exact orthogonal color factorization applies to the Gaussian frequency and fermion complex structure of the chosen fixed-partition section. Its inner factor, including its own positive-overlap phase, is the same on both sides. The remaining phase compares only the outer fast line at the two reference bases. Every frequency in this remaining line is comparable to \(R\), even when an internal center has radius \(\ell\ll R\). Thus no derivative of an isolated scale-\(\ell\) projector is being bounded by \(R^{-1}\).

The finite-rank outer gapped projector calculus and the positive lower bound on the reference overlap give all fixed finite derivatives of this residual scalar uniformly on the padded normalized cone. The scalar is invariant under simultaneous block conjugation. On the full commuting locus its root factors are the real occupied eight-planes, and their reference overlaps stay positive in the chosen cones. Consequently

$$
\sigma(C,B)=1
\quad\hbox{if all }[B_i,B_j]=0.
\tag{3}
$$

Equation (3) requires all terminal children to commute. There is no assertion that \(\sigma\) becomes one when only one child commutes and another is held at a noncommuting value.

## First derivative on a singular stratum

At a commuting tuple \(B\), decompose each terminal block into its joint eigenspaces. On every such eigenspace all nine matrices are scalar. A terminal variation has two parts.

* An off-diagonal variation between two distinct joint eigenspaces has a nonzero character under their stabilizing central torus. Invariance of the scalar \(\sigma\) makes its differential annihilate this part.
* A variation inside one joint eigenspace, in only one spatial component, still commutes with all unchanged components. Along that curve (3) holds. Its derivative is therefore zero. These variations span the entire within-eigenspace part, with the relevant trace constraints.

This argument includes joint eigenspaces of dimension greater than one. It does not approximate a degenerate tuple by a regular one, or differentiate a spectral splitting. Center variations also keep the tuple commuting and hence give zero derivative in (3). Thus the full first derivative vanishes:

$$
D_{C,B}\sigma(C,B)=0
\quad\hbox{on the full commuting locus.}
\tag{4}
$$

Apply the commuting-curvature theorem first to \(\sigma-1\), and then to the finite-dimensional covector-valued function \(D_{C,B}\sigma\). The latter is \(C^2\) with uniformly bounded Hessian because \(\sigma\) has three uniformly bounded derivatives in normalized variables. Its vanishing hypothesis is exactly (4). Rescaling from the normalized cone to outer radius \(R\) proves

$$
\boxed{
|\sigma-1|\le C R^{-2}\kappa(B),
\qquad
|D_{C,B}\sigma|\le C R^{-3}\kappa(B).
}
\tag{5}
$$

The constants are uniform over the fixed finite list of block partitions and padded cones. An additional external parameter can be retained whenever the stated normalized derivative bounds are uniform. The proof treats the direct sum in (1) as a whole; it never freezes a noncommuting child while applying a one-child vanishing statement.

For a smooth outer-scale cutoff \(\chi\), the extended coefficient \(c=1+\chi(\sigma-1)\) has the same first-derivative estimate on its support:

$$
|Dc|\le C R^{-3}\kappa(B).
\tag{6}
$$

Indeed \(D\chi=O(R^{-1})\) multiplies the first estimate in (5). Individual finer scalar partitions are kept outside the normalized overlap, as in the exact compression identity; their inner-scale derivatives are not assigned the bound \(O(R^{-1})\).

## True internal dilation

Consider a leaf whose last resolved center has actual radius \(\ell\), where

$$
\ell_0\le\ell\le CR,\qquad \ell_0>0
\tag{7}
$$

is its fixed onset. After the exact retained coordinate identification, its scalar dilation is

$$
d_\ell=-i\left(v_\ell\cdot\nabla+
\tfrac12\operatorname{div}v_\ell\right),
\qquad |v_\ell|\le C\ell.
\tag{8}
$$

The commutator with a scalar has no divergence term. Equations (5) and (8) give the pointwise estimate

$$
|[d_\ell,\sigma]|
=|v_\ell\cdot D\sigma|
\le C\ell R^{-3}\kappa(B).
\tag{9}
$$

This is a scalar center field in the finite geometric leaf expansion of [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md). The complete child generator is not replaced by a scalar dilation. Its further finite expansion supplies its own leaf fields, each with its own true scale. Any remaining terminal extraction is factored before comparing the two normalized exterior embeddings.

Let \(W_L\) be the explicitly upper-filtered primitive image of the coordinate-connection note. On a jointly localized \((R,\ell)\) region, the localized nonnegative quartic-potential estimate gives

$$
\|\kappa(B)\Theta_{R,\ell}W_Lv\|
+\|\kappa(B)\Theta_{R,\ell}V^*W_Lv\|
\le C\sqrt R\, b_{R,\ell}(W_Lv),
\tag{10}
$$

where \(V^*\) is any finite leading geometric extraction chain needed at that leaf, and the local control is taken on a fixed enlarged support. It can be chosen so that

$$
\sum_{R,\ell}b_{R,\ell}(W_Lv)^2
\le C(1+L)^{2M}\|v\|^2.
\tag{11}
$$

For the second term of (10), the estimate is still for the actual known extraction. In one inner fiber the base curvature is bounded by the physical curvature plus
\(C\ell|Z_\ell|+C|Z_\ell|^2\).
The normalized fiber moments of these two additional terms are at most \(C\sqrt\ell\) and \(C/\ell\). Fiberwise Cauchy--Schwarz therefore gives (10), using \(\ell\le CR\) and the fixed onset. A fixed finite chain adds only finitely many such terms. An undifferentiated complete spectator remains in the product norm throughout.

Combining (9)--(11) proves

$$
\boxed{
\sum_{R,\ell}R^3
\|[d_\ell,\sigma]\Theta_{R,\ell}V^*W_Lv\|^2
\le C(1+L)^{2M}\|v\|^2.
}
\tag{12}
$$

In fact the individual bound is
\(C\ell R^{-5/2}b_{R,\ell}\le CR^{-3/2}b_{R,\ell}\).
The joint localization in (11), rather than a separate uniform bound for every \(\ell\), controls all deep internal scales.

## Complete normalized connection

The actual overlap has a factorization into the scalar phase, the displaced amplitude, and the exact coordinate pullback in the compatible local chart. Apply the exact commutator product rule. The coordinate-connection note bounds both normalized endpoints of the pullback and the displaced amplitude; (12) bounds the remaining phase derivative. The other overlap factors have uniformly bounded local kernel norms and the same fixed padded controls.

Consequently the complete normalized overlap \(U_j\), including its original scalar phase, satisfies

$$
\boxed{
\sum_{R,\ell}R^3
\|U_j^*[d_j,U_j]\Theta_{R,\ell}V_j^*W_Lv\|^2
\le C(1+L)^{2M}\|v\|^2.
}
\tag{13}
$$

For an original homogeneous test vector with
\(\|f_{R,\ell}(u)\|\le CR\,a_{R,\ell}(u)\) and
\(\sum a_{R,\ell}(u)^2\le C\|Qu\|^2\), this gives the exterior form bound

$$
\left|
\sum_{\substack{R\ge R_*\\\ell}}
\langle f_{R,\ell}(u),
U_j^*[d_j,U_j]\Theta_{R,\ell}V_j^*W_Lv\rangle
\right|
\le C(1+L)^M R_*^{-1/2}\|Qu\|\,\|v\|.
\tag{14}
$$

No derivative of the arbitrary test vector or of an unrestricted spectator-current image is used in (12)--(14). In particular the finite geometric expansion makes a separate estimate of a recursive commutator \([\sigma,A_{\rm child}]\) unnecessary for this normalized leaf block.

The result closes the phase and normalized connection obligations identified in [primitive image transport](fixed-rank-primitive-image-transport.md). The quadratic mismatch is supplied by [known-image extraction](fixed-rank-known-image-extraction.md). An untouched terminal complement and an intermediate physical ground projection are not part of the same-domain normalized identity. They must remain in the actual ordered current assembly, with their own complementary or ground-endpoint estimates, before a parent relative regularity theorem is concluded.
