# Ordered axial curvature parametrix

This algebra note isolates the error in the commuting-background resolvent formula for the actual axial curl. It supplies exact ordered identities and a rank-independent Hilbert-space estimate. Row/column resolvent bounds require separate analytic estimates; they are not inferred here from a Hilbert-space bound.

## Definition

Let the eight transverse operators be denoted by `D_i`, with `i=2,...,9`, and let `D` be their column. All `D_i` and `e` are Hermitian on the rectangular Hilbert space. Put

\[
\Lambda=e^2+\sum_iD_i^2,\qquad
K_{ij}=\delta_{ij}\Lambda-D_jD_i,
\]
\[
F_{ij}=[D_i,D_j],\qquad
T_i=[e^2,D_i]+\sum_kD_k[D_k,D_i].
\]

The block matrix `F` is selfadjoint: its entries are anti-Hermitian and `F_ji=-F_ij`. Two exact rewritings are

\[
K=\Lambda I-DD^*+F,
\qquad
T_i=[\Lambda,D_i]+\sum_kF_{ik}D_k.
\tag{1}
\]

For any scalar `z` for which the following inverses exist, write

\[
M=\Lambda+z,\qquad E=e^2+z,\qquad R=M^{-1},\qquad S=E^{-1}.
\]

The same symbol `R` denotes its diagonal extension to transverse columns.

## Exact identity

The key relation is

\[
(K+z)D=DE+T.
\tag{2}
\]

Indeed, its `i`th component is

\[
MD_i-\sum_jD_jD_iD_j
=ED_i+\sum_jD_j[D_j,D_i]
=D_iE+T_i.
\]

Consequently the right parametrix

\[
P_{\rm R}=R I+DSD^*R
\]

has exactly the error

\[
\boxed{\quad
(K+z)P_{\rm R}=I+\mathcal E_{\rm R},\qquad
\mathcal E_{\rm R}=FR+TSD^*R.
\quad}
\tag{3}
\]

Every product in (3) has its actual order. In particular, the second error can equivalently be written `([Λ,D]+FD)SD*R`; replacing `T` by `[e²,D]` alone would omit the transverse curvature.

The left counterpart, valid for the same complex `z`, is

\[
P_{\rm L}=R I+RDSD^*,
\qquad
\boxed{\quad
P_{\rm L}(K+z)=I+\mathcal E_{\rm L},\qquad
\mathcal E_{\rm L}=RF+RDST^*.
\quad}
\tag{4}
\]

Here `T*` is the adjoint of the fixed operator column `T`, independent of `z`. Directly, `D*(K+z)=ED*+T*`. For real `z`, (4) is the adjoint of (3).

If the error has norm below one in an operator algebra under consideration, the exact resolvent is therefore

\[
(K+z)^{-1}=P_{\rm R}(I+\mathcal E_{\rm R})^{-1}
=(I+\mathcal E_{\rm L})^{-1}P_{\rm L}.
\tag{5}
\]

## Zero-parameter identity

At `z=0`, set `G=I+De^{-2}D*`. Multiplication of (3) and (4) by `Λ` on the appropriate side gives the useful exact identities

\[
\boxed{\qquad
KG=\Lambda I+F+Te^{-2}D^*,\qquad
GK=\Lambda I+F+De^{-2}T^*.
\qquad}
\tag{6}
\]

Thus both oblique squared-frequency products differ from the scalar transverse extension of `Λ` by explicit curvature operators. No small-transverse hypothesis is used in (1)--(6).

## Hilbert-space estimate

Suppose

\[
rI\le e\le arI,\qquad \|D\|\le br,
\qquad
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]\le\gamma^2I,
\qquad D_1=e.
\]

The transverse block has zero diagonal, and Cauchy--Schwarz over its seven nonzero entries per row gives

\[
\|F\|\le\sqrt7\,\gamma.
\tag{7}
\]

For the first part of `T`, use `[e²,D_i]=e[e,D_i]+[e,D_i]e`; its column norm is at most `2arγ`. For the second part, apply the `D` row to the `k` index, and count each unordered transverse pair twice. Hence

\[
\|T\|\le(2a+\sqrt2b)r\gamma.
\tag{8}
\]

For real `z≥0`, both inverses have Hilbert norm at most `(r²+z)^{-1}`. It follows that

\[
\|\mathcal E_{\rm R}\|,\ \|\mathcal E_{\rm L}\|
\le
\frac{\sqrt7\gamma}{r^2+z}
+\frac{(2a+\sqrt2b)b r^2\gamma}{(r^2+z)^2}.
\tag{9}
\]

In particular, the existing curvature allowance `γ=ρ/r` gives the uniform bound

\[
\|\mathcal E_{\rm R}\|,\ \|\mathcal E_{\rm L}\|
\le(\sqrt7+2ab+\sqrt2b^2)\frac{\rho}{r^3}.
\tag{10}
\]

All constants are independent of the two block ranks. Their transfer to the rectangular row/column norm is an additional task. The algebra in (3)--(6) already presents each error as a product of operators suitable for that transfer.

## Verification

An independent algebra check verified (1)--(4), including the order in both residuals and the selfadjointness of the block curvature matrix. A positive symmetric alternative `M^{-1/2}(I+DSD*)M^{-1/2}` introduces additional fractional commutators, so no simplification or analytic advantage from that alternative is claimed.
