# Buffer orientation gauge

Within fixed scalar center cells, the orientations of the small color buffers can be removed exactly by gauge conjugation. A gauge-saturated cover therefore needs only their discrete rank profiles, of which there are at most \(2^N\). No approximation of a large buffer-incident matrix is involved.

The statement uses scalar cell references and allows the actual nearest commuting tuple to be conjugated with the configuration. It does not hold as a stabilizer statement for an arbitrary fixed nonscalar diagonal reference. It also does not supply a smooth frame choice or the measure and kinetic terms for a quotient. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The following deduction has not undergone independent review.

## Exact alignment

Fix an orthogonal decomposition

\[
\mathbb C^N=H_0\oplus\bigoplus_{p=1}^m H_p,
\qquad
Q_0=P_{H_0},\quad P_p=P_{H_p},
\qquad
\dim H_0=n_0,\quad \dim H_p=n_p.
\tag{1}
\]

The exterior buffer \(Q_0\) is fixed. Inside each cell choose an arbitrary orthogonal buffer projection

\[
Q_p\le P_p,\qquad
q_p=\operatorname{rank}Q_p,\qquad
P'_p=P_p-Q_p.
\tag{2}
\]

For each possible rank \(q_p\), fix once and for all a coordinate projection
\(Q_p^\circ(q_p)\le P_p\) of that rank, and put
\(P_p^\circ=P_p-Q_p^\circ(q_p)\).

There exists a block-cell unitary

\[
W=1_{H_0}\oplus\bigoplus_p W_p,\qquad W_p\in U(H_p),
\tag{3}
\]

such that

\[
WQ_pW^\dagger=Q_p^\circ,\qquad
WP'_pW^\dagger=P_p^\circ
\quad\text{for all }p.
\tag{4}
\]

Choose orthonormal bases of the range and kernel of \(Q_p\), and send them to the corresponding fixed coordinate bases. This constructs \(W_p\). If a determinant-one representative is required, multiply one nonempty cell factor on the left by a phase in the stabilizer of \(Q_p^\circ\). This corrects the total determinant without changing (4) or the identity action on \(H_0\). If there are no cells, the alignment is already the identity.

For any scalar cell reference

\[
c_I=c_{0,I}\oplus\bigoplus_p c_{p,I}P_p,
\tag{5}
\]

where \(c_{0,I}\) is arbitrary on \(H_0\), the unitary (3) satisfies \(Wc_I=c_IW\). Thus the alignment fixes the scalar cell data exactly.

## Covariant field

Conjugate the complete data:

\[
X'=WXW^\dagger,\qquad
C'=WCW^\dagger,\qquad
Y'=WYW^\dagger.
\tag{6}
\]

Here \(C\) may be a nonscalar nearest commuting tuple, and \(X=C+Y\). For any two cells,

\[
P_pX'_IP_q=W_p(P_pX_IP_q)W_q^\dagger.
\tag{7}
\]

The analogous formula with core projections is

\[
P_p^\circ X'_IP_q^\circ
=W_p(P'_pX_IP'_q)W_q^\dagger.
\tag{8}
\]

Consequently every core near or far rectangle defined by the fixed scalar labels \(c_p\) is transported to the corresponding canonical rectangle. Its dimensions and operator and Hilbert–Schmidt norms are unchanged.

The same holds for a full spatial stacked row. If

\[
\mathcal R_p=(P_pY_IP_q)_{(q,I)}
\tag{9}
\]

uses any fixed cell mask, then

\[
\mathcal R'_p
=W_p\mathcal R_p
\operatorname{diag}_{(q,I)}(W_q^\dagger).
\tag{10}
\]

Both outer factors are unitary on the relevant range and domain. Thus the row operator norm and every singular value are unchanged. In particular, if \(Q_p\) is defined by a strict singular-value threshold for \(\mathcal R_p\), its transformed spectral projection is exactly \(Q_p^\circ\). No approximation or spectral-gap assumption at the threshold is needed for this covariance.

Let the actual core diagonal background be

\[
b_{p,I}=P'_pX_IP'_p
=c_{p,I}P'_p+B_{p,I}.
\tag{11}
\]

After alignment,

\[
b_{p,I}^\circ
=c_{p,I}P_p^\circ+W_pB_{p,I}W_p^\dagger,
\qquad
\|W_pB_{p,I}W_p^\dagger\|_{\rm op}
=\|B_{p,I}\|_{\rm op}.
\tag{12}
\]

The intrinsic rectangular gauge operator is also equivariant:

\[
\begin{aligned}
D_{pq,I}T&=b_{p,I}T-Tb_{q,I},\\
D_{pq,I}^\circ(W_pTW_q^\dagger)
&=W_p(D_{pq,I}T)W_q^\dagger.
\end{aligned}
\tag{13}
\]

Its inertia, inverse when defined, and horizontal projector have the same covariance. Hence the intrinsic far-horizontal condition, global operator width, and cell row norm used in [nearest buffer partial gauge](nearest-buffer-partial-gauge.md) are preserved exactly. That gauge-removal construction may be performed after the alignment, on the fixed canonical core projections.

## Nearest tuple and trace

If \(C\) is a global Hilbert–Schmidt-nearest commuting tuple to \(X\), then \(C'\) in (6) is nearest to \(X'\). For every competing commuting tuple \(A\),

\[
|X'-A|
=|X-W^\dagger AW|
\ge|X-C|
=|X'-C'|.
\tag{14}
\]

Conjugation also preserves the component traces, joint eigenvalues, multiplicities, and every local density count based on those eigenvalues. Since \(W\) preserves each full cell \(P_p\), the set of joint eigenvalues in that cell and its scalar mean are unchanged. An estimate

\[
\|P_pC_IP_p-c_{p,I}P_p\|_{\rm op}\le d_p
\tag{15}
\]

therefore remains true with \(C'\). The analogous actual internal-width estimate for \(X\) is unchanged as well.

In general \(C'\) is no longer diagonal in the fixed coordinate frame, and \(Q_p^\circ\) need not commute with \(C'\). Its core compressions can consequently be noncommuting. This is allowed by the scalar-cell formulation; it must not be silently replaced by simultaneous diagonalization inside the canonical core.

There is a concrete obstruction if the original nonscalar reference is required to stay fixed. For
\(C=\operatorname{diag}(-d,d)\), \(d>0\), its unitary centralizer consists of diagonal phases. Those phases cannot send the line spanned by \((1,1)/\sqrt2\) to the first coordinate line. The exact reduction uses (6), rather than requiring \(WC=CW\). Finer individual-root masks must likewise be transported with \(C\); only the scalar cell mask is kept fixed here.

All global traceless conditions are preserved. The argument does not impose separate traceless conditions on every \(B_p\) or on the aggregate buffer.

## Saturated cover

Let \(\mathcal A_{\mathbf q}\) be an admissible set of decorated configurations with fixed cell decomposition, scalar cell data, and rank profile
\(\mathbf q=(q_1,\ldots,q_m)\). Assume its conditions are invariant under the block-cell conjugation (3). These may include the nearest-point property, singular-projection rule, row-width bound, intrinsic normal constraint, and arbitrary values in all buffer-incident rectangles.

Let \(\mathcal A_{\mathbf q}^\circ\) be the subset with
\(Q_p=Q_p^\circ(q_p)\), and let \(\pi_X\) discard the decoration. Then

\[
\boxed{
\operatorname{Sat}_{SU(N)}\bigl(\pi_X\mathcal A_{\mathbf q}\bigr)
=
\operatorname{Sat}_{SU(N)}\bigl(\pi_X\mathcal A_{\mathbf q}^\circ\bigr).
}
\tag{16}
\]

One inclusion is immediate. For the other, apply (3)–(4), or its determinant-one version, to each configuration. All data remain admissible by covariance.

The number of possible profiles is bounded by

\[
\boxed{
\#\{\mathbf q\}
\le\prod_p(n_p+1)
\le2^{\sum_p n_p}
=2^{N-n_0}
\le2^N.
}
\tag{17}
\]

A bound on the total buffer rank only decreases this number. Thus, if a family of canonical-profile sets admits saturated covers of sizes \(M_{\mathbf q}\), their union requires at most
\(\sum_{\mathbf q}M_{\mathbf q}\le2^N\max_{\mathbf q}M_{\mathbf q}\)
sets. There is no additional continuous buffer-frame entropy in this saturated covering statement.

The [buffer frame entropy bound](buffer-frame-entropy.md) remains useful when orientations must be approximated in a fixed ambient frame, or when a chosen construction is not closed under (3). Equation (16) makes that approximation unnecessary for the invariant saturated family described here.

## Residual compact group

The residual group depends on which labels are retained. Inside the block-cell group in (3), the stabilizer of the canonical buffers is

\[
H_{\mathbf q}
=\prod_p\bigl[U(n_p-q_p)\times U(q_p)\bigr].
\tag{18}
\]

If the exterior basis is allowed to rotate, include a factor \(U(n_0)\); if it is fixed pointwise as in (3), use the identity on \(H_0\). For a gauge group \(SU(N)\), intersect the displayed product with the single total determinant-one constraint. Equal-size unlabeled cells can add permutations to the normalizer, but do not change the labeled stabilizer (18).

After the parent-cell labels of the buffer components are discarded, set

\[
Q^\circ=Q_0+\sum_pQ_p^\circ,
\qquad
q=\operatorname{rank}Q^\circ,
\qquad
k_p=n_p-q_p.
\tag{19}
\]

The decomposition into the final core cells and the aggregate buffer has the larger compact group

\[
\boxed{
K_{\mathbf q}
=S\!\left[U(q)\times\prod_{p:k_p>0}U(k_p)\right].
}
\tag{20}
\]

It preserves every final core cell, the core near/far mask, and the complete buffer-incident coordinate space. On the core it preserves the scalar references, internal-width bounds, row norms, and intrinsic normal constraint. Arbitrary mixing within \(Q^\circ\), including its exterior component, does not affect any core compression.

This larger group generally does not preserve the original full-cell projections \(P_p\), the original whole-cell row norm, or a scalar reference that assigns distinct values to different pieces of the buffer. If a reference commuting with (20) is desired, use

\[
c_I^{\rm final}
=\bigoplus_p c_{p,I}P_p^\circ+d_IQ^\circ
\tag{21}
\]

with one common buffer scalar vector \(d\). The difference between (21) and an earlier reference on \(Q^\circ\) is absorbed into the unrestricted retained buffer field. When \(q>0\), the choice
\(d=-q^{-1}\sum_p k_pc_p\)
makes (21) traceless. Its possible large size has no kinematic consequence here because no smallness constraint is imposed on the buffer field. For \(q=0\), omit the buffer term.

The group (20) is an allowed residual gauge symmetry of the final mask. It does not imply a tensor product of independently neutral \(SU(k_p)\) and \(SU(q)\) Hilbert spaces; the determinant constraint, central factors, shared fermion module, and physical gauge condition must still be retained.

## Quotient boundary

The alignment is exact and pointwise. It introduces no error proportional to the size of a buffer-incident field, because that field is conjugated and retained in full.

The argument does not construct a globally smooth choice of \(W\), assign a Jacobian to eliminating its orientation variables, or show that a physical quadratic form is unchanged after discarding them as coordinates. Those questions belong to the actual gauge chart and quotient measure. Its precise conclusion is the saturated-set equality (16) and the profile count (17), with the residual groups distinguished in (18) and (20).
