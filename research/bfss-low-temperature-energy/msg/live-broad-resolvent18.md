# Broad curvature resolvent

## Result

Lacia derived rank-independent row/column estimates for the actual positive axial curl, its metric, and both ordered squared-frequency products on every fixed spectral box, provided the curvature is small at the dimensionless scale `ρ/r³`. No smallness assumption on the fixed transverse box constant `b` is needed. The scalar-inertia completely bounded estimate is used as completed evidence, without repeating its audit.

The parent branch subsequently supplied an exact parametrix for the actual positive precision resolvent. Lacia independently checked its ordering, semigroup input, residual, and constants; that check is recorded below. Together these results supply the value/fractional-calculus input for the original symmetric bosonic squeeze. The parent owns the complete physical derivative and all-state assembly.

The full entry and problem were read earlier. The completed bosonic and heat sources remain unchanged. Detailed independent algebra is in [Hodge parametrix](live-broad-parametrix18.md); the independently checked semigroup extension is in [broad semigroup](live-broad-semigroup18.md). The only completed input needed for scalar inertia is [ordered-gap inertia inverse](../work/ordered-gap-inertia-inverse.md).

## Setting and norm

Let `N=p+q`, and use the actual rectangular differences

\[
D_I Z=B_I^+Z-ZB_I^-,\qquad e=D_1,
\qquad rI\le e\le arI,\qquad \|D\|_{2\to2}\le br,
\]
\[
D=(D_2,\ldots,D_9)^{\mathsf T},\qquad
\Lambda=e^2+D^*D,\qquad
\Lambda_8=I_8\otimes\Lambda,
\]
\[
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]
\le\frac{\rho^2}{r^2}I,
\qquad r>0,\quad a\ge1,\quad b,\rho\ge0.
\tag{1}
\]

The tuple norm is

\[
\|Z\|_{\rm rc}
=\max\left\{
\left\|\sum_j Z_jZ_j^*\right\|^{1/2},
\left\|\sum_j Z_j^*Z_j\right\|^{1/2}\right\}.
\tag{2}
\]

Every operator bound below holds at arbitrary finite matrix amplification as well. In particular it controls both tuple orientations, with no block-rank factor.

For a Hermitian difference `T=L_U−R_V`, the common-scalar-shift argument gives `||T||cb≤||T||2→2`. The same applies after multiplication by `i` to a difference of anti-Hermitian matrices. Each commutator in (1) is exactly such a difference:

\[
[D_I,D_J]=L_{[B_I^+,B_J^+]}-R_{[B_I^-,B_J^-]}.
\]
\[
\|[D_I,D_J]\|_{\rm rc}\le\frac\rho r.
\tag{3}
\]

This uses the actual color-difference structure. A generic Hilbert operator norm would not imply the row/column estimate.

The elementary spatial coefficient maps have Hilbert norm one on both row and column tuple norms. Thus the conservative bounds are

\[
\|D\|_{\rm rc},\ \|D^*\|_{\rm rc}\le8br,
\qquad \|e\|_{\rm cb}\le ar,
\qquad \|e^{-2}\|_{\rm cb}\le r^{-2}.
\tag{4}
\]

The completed inertia theorem gives

\[
\|(\Lambda+z)^{-1}\|_{\rm cb}
\le(r^2+\operatorname{Re}z)^{-1},\qquad
\|e^{-t\Lambda}\|_{\rm cb}\le e^{-r^2t},
\tag{5}
\]

for `Re z≥0`, and the same statements hold for `e²`. Subordination gives `||e^{-t√Λ}||cb≤e^{-rt}`. Amplification lets all these maps act on a tuple without changing the bound.

## Exact curvature identity

Let `K=C^*C` be the actual positive axial curl matrix, and `G=I+De^{-2}D^*`. Define the transverse commutator matrix and curvature column by

\[
F_{ij}=[D_i,D_j],\qquad
T_i=[e^2,D_i]+\sum_{j\ne i}D_j[D_j,D_i],
\qquad i,j\in\{2,\ldots,9\}.
\tag{6}
\]

The exact identities are

\[
K=\Lambda_8-DD^*+F,\qquad
KD=De^2+T,
\]
\[
\boxed{\quad
KG=\Lambda_8+F+Te^{-2}D^*,
\qquad
GK=\Lambda_8+F+De^{-2}T^*.
\quad}
\tag{7}
\]

For example, the `i`th component of `KD` is

\[
\Lambda D_i-\sum_jD_jD_iD_j
=D_i e^2+[e^2,D_i]+\sum_jD_j[D_j,D_i].
\]

Multiplication by `e^{-2}D^*` then cancels the `−DD^*` part of `K`. Taking the Hilbert adjoint proves the other algebraic identity, but its row/column norm is estimated separately below; no isometry of Hilbert adjunction in that operator norm is assumed.

The matrix `F` is the sum of 28 commutators tensored with skew spatial matrices of norm one. The two axial factors and the seven nonzero transverse factors in each `T_i` give

\[
\|F\|_{\rm rc}\le\frac{28\rho}r,
\qquad
\|T_i\|_{\rm rc},\ \|T_i^*\|_{\rm rc}
\le(2a+7b)\rho.
\]
\[
\|T\|_{\rm rc},\ \|T^*\|_{\rm rc}
\le8(2a+7b)\rho.
\tag{8}
\]

The adjoint component has the explicit order `T_i^*=[D_i,e²]+Σ_{j≠i}[D_i,D_j]D_j`, so it has the same product majorant. Set

\[
C_0=28+128ab+448b^2.
\]
\[
\boxed{\quad
\|KG-\Lambda_8\|_{\rm rc},\
\|GK-\Lambda_8\|_{\rm rc}
\le C_0\frac\rho r.
\quad}
\tag{9}
\]

## Squared-product semigroup

Assume

\[
\vartheta=\frac{C_0\rho}{r^3}<1,\qquad
\alpha=r^2(1-\vartheta)>0.
\tag{10}
\]

The bounded-perturbation expansion of (7), using (5), immediately gives

\[
\boxed{\quad
\|e^{-tKG}\|_{\rm rc},\ \|e^{-tGK}\|_{\rm rc}
\le e^{-\alpha t}.
\quad}
\tag{11}
\]

Both products have positive spectrum and are similar to `Ω²`, where `Ω=G^{1/2}AG^{1/2}` and `AGA=K`. Their principal square roots are respectively `AG` and `GA`. Applying the positive scalar subordination kernel at each finite amplification yields

\[
\boxed{\quad
\|e^{-tAG}\|_{\rm rc},\ \|e^{-tGA}\|_{\rm rc}
\le e^{-r\sqrt{1-\vartheta}\,t}.
\quad}
\tag{12}
\]

This is the exact ordered product needed in the precision Sylvester equation. No simultaneous diagonalization or commutation of `e` with the transverse differences occurs.

Laplace integration also yields product resolvents with constant one and lower scale `α`, as well as negative fractional powers. In particular, using `||Λ||cb≤(a²+8b²)r²`,

\[
\|AG\|_{\rm rc}
\le\frac{a^2+8b^2+\vartheta}{\sqrt{1-\vartheta}}\,r.
\tag{13}
\]

This follows from `AG=KG(KG)^{-1/2}` and (11).

## Metric resolvent

The metric needs no curvature hypothesis. For `t≥0`, the exact Woodbury identity is

\[
(G+tI)^{-1}
=\frac1{1+t}\left[I-D((1+t)e^2+D^*D)^{-1}D^*\right].
\tag{14}
\]

The middle scalar inertia has ordered gap `√(1+t)r`. Therefore, with `M=1+64b²`,

\[
\|(G+tI)^{-1}\|_{\rm rc}
\le\frac1{1+t}\left(1+\frac{64b^2}{1+t}\right),
\qquad \|G^{-1}\|_{\rm rc}\le M.
\tag{15}
\]

Integrating the positive resolvent formula proves, for `0<s<1`,

\[
\|G^{-s}\|_{\rm rc}\le1+64s b^2.
\]
\[
\|G^{-1/2}\|_{\rm rc}\le1+32b^2,
\qquad
\|G^{1/2}\|_{\rm rc}\le(1+64b^2)(1+32b^2).
\tag{16}
\]

In particular, (13) gives the useful value bound

\[
\|A\|_{\rm rc}
\le M\frac{a^2+8b^2+\vartheta}{\sqrt{1-\vartheta}}\,r.
\tag{17}
\]

## Actual curl resolvent

For `Re z≥0`, put

\[
R_z=(\Lambda+z)^{-1},\qquad Q_z=(e^2+z)^{-1},
\qquad
P_z=R_{z,8}+D Q_zD^*R_{z,8}.
\tag{18}
\]

The exact right-parametrix identity, checked independently by the algebra branch, is

\[
\boxed{\quad
(K+z)P_z=I+F R_{z,8}+TQ_zD^*R_{z,8}.
\quad}
\tag{19}
\]

It follows directly from `K=Λ_8−DD^*+F` and `KD=De²+T`. All noncommuting orders are retained. The corresponding left identity is

\[
\left(R_{z,8}+R_{z,8}D Q_zD^*\right)(K+z)
=I+R_{z,8}F+R_{z,8}D Q_zT^*.
\tag{20}
\]

Write `v=r²+Re z`. The right-parametrix norm and defect obey

\[
\|P_z\|_{\rm rc}\le\frac1v\left(1+\frac{64b^2r^2}{v}\right),
\]
\[
\|(K+z)P_z-I\|_{\rm rc}
\le\frac{28\rho}{rv}
+\frac{64b(2a+7b)r\rho}{v^2}
\le\frac{C_0\rho}{rv}.
\tag{21}
\]

Under (10), a Neumann inverse gives the actual curl resolvent

\[
\boxed{\quad
\|(K+z)^{-1}\|_{\rm rc}
\le\frac{1+64b^2r^2/(r^2+\operatorname{Re}z)}
{\alpha+\operatorname{Re}z}
\le\frac{M}{\alpha+\operatorname{Re}z}.
\quad}
\tag{22}
\]

For `0<s<1`, this also proves `||K^{-s}||rc≤M α^{-s}`. The estimate is on the actual axial curl, not merely its commuting Hodge model.

## Actual curl semigroup

A separate exact Volterra argument supplies actual `K` heat decay, with a stronger sufficient curvature threshold. This is not inferred solely from the constant-prefactor resolvent bound (22).

Define

\[
H(t)=\int_0^t e^{-(t-s)e^2}e^{-s\Lambda}\,ds,
\qquad
\mathcal S(t)=e^{-t\Lambda_8}+D H(t)D^*.
\tag{23}
\]

Then `S(0)=I`, `H'+e²H=e^{-tΛ}`, and the exact residual is

\[
(\partial_t+K)\mathcal S(t)
=F e^{-t\Lambda_8}
+D\left(e^{-t\Lambda}D^*-D^*e^{-t\Lambda_8}\right)
+T H(t)D^*.
\tag{24}
\]

The scalar-inertia semigroups give `||H(t)||rc≤t e^{-r²t}`. Expanding `[D_i,Λ]` gives a row bound `8(2a+14b)ρ`; Duhamel then bounds the middle commutator in (24). Consequently

\[
\|\mathcal S(t)\|_{\rm rc}
\le(1+64b^2r^2t)e^{-r^2t},
\]
\[
\|(\partial_t+K)\mathcal S(t)\|_{\rm rc}
\le\left[\frac{28\rho}r+
(256ab+1344b^2)r\rho\,t\right]e^{-r^2t}.
\tag{25}
\]

For any `0<σ<1`, set

\[
\delta_\sigma=
\left[\frac{28}{1-\sigma}
+\frac{256ab+1344b^2}{(1-\sigma)^2}\right]\frac\rho{r^3}.
\tag{26}
\]

If `δ_σ<1`, the exact Duhamel equation `S=e^{-tK}+e^{-tK}*residual` is invertible in the weighted Volterra norm. It proves

\[
\boxed{\quad
\|e^{-tK}\|_{\rm rc}
\le\frac{1+64b^2/(1-\sigma)}{1-\delta_\sigma}
e^{-\sigma r^2t}.
\quad}
\tag{27}
\]

The argument may first be applied on finite time intervals and then extended, so it does not assume a rank-uniform heat estimate in order to prove one. Both the exact residual and its weighted convolution estimate passed a separate independent check in the semigroup branch.

## Actual precision parametrix check

The following complete value argument was supplied by the parent in [broad curvature response](live-broad-curvature-response18.md), and independently rederived here.

Let `L_Λ=√Λ`, `L_{Λ,8}=I_8⊗L_Λ`, and define

\[
J=8(a+7b),\qquad
A_0=L_{\Lambda,8}-D L_\Lambda^{-1}D^*.
\tag{28}
\]

The scalar-inertia square-root semigroup and the exact commutator Sylvester equation give

\[
L_\Lambda[L_\Lambda,D_i]+[L_\Lambda,D_i]L_\Lambda
=[\Lambda,D_i],
\]
\[
\|[\Lambda,D_i]\|_{\rm rc}\le2(a+7b)\rho,
\qquad
\|[L_\Lambda,D]\|_{\rm rc},\
\|[L_\Lambda,D]^*\|_{\rm rc}
\le\frac{J\rho}{r}.
\tag{29}
\]

Each component is estimated before forming the column or adjoint row, so this does not assume row/column invariance under Hilbert adjunction.

If `C_0ρ/r³≤1/2`, the exact difference `X=AG−L_{Λ,8}` solves

\[
(AG)X+X L_{\Lambda,8}=KG-\Lambda_8.
\]

Equations (9), (12), and the scalar square-root semigroup yield `||X||rc≤C_0ρ/r²`. The exact Woodbury cancellation is

\[
L_{\Lambda,8}G^{-1}-A_0
=-[L_\Lambda,D]\Lambda^{-1}D^*.
\]
\[
\boxed{\quad
\|A-A_0\|_{\rm rc}
\le C_A\frac\rho{r^2},
\qquad C_A=C_0M+8bJ.
\quad}
\tag{30}
\]

For `u≥0`, set

\[
R_u=(L_\Lambda+u)^{-1},\qquad
T_u=e^2+uL_\Lambda,
\qquad
P_u=(I+D T_u^{-1}D^*)R_{u,8}.
\tag{31}
\]

The finite-dimensional Trotter formula applies to `e²` and `uL_Λ`, each with completely bounded semigroup decay. Their sum need not commute. It gives

\[
\|T_u^{-1}\|_{\rm cb}\le(r^2+ur)^{-1},
\qquad
\|R_u\|_{\rm cb}\le(r+u)^{-1},
\qquad
\|P_u\|_{\rm rc}\le\frac M{r+u}.
\tag{32}
\]

The crucial exact ordered defect is

\[
\boxed{\quad
(A_0+u)P_u
=I+[L_\Lambda,D]T_u^{-1}D^*R_{u,8}.
\quad}
\tag{33}
\]

Indeed, move `L_{Λ,8}+u` through `D` once, and use

\[
(L_\Lambda+u)-L_\Lambda^{-1}(\Lambda-e^2)
=L_\Lambda^{-1}(e^2+uL_\Lambda)
=L_\Lambda^{-1}T_u.
\]

The factor `T_u` cancels its inverse on the correct side. No commutator of `e` with `L_Λ` has been discarded.

The defect in (33) is bounded by `8bJρ/[r(r+u)²]`. Adding `(A−A_0)P_u` and using (30), define

\[
C_1=C_0M^2+8bJ(1+M)\ge C_0.
\tag{34}
\]

Under the single sufficient condition `r³≥2C_1ρ`, the full right-parametrix error is at most `1/2`, uniformly in `u`. Thus

\[
\boxed{\quad
\|(A+u)^{-1}\|_{\rm rc}\le\frac{2M}{r+u}
\qquad(u\ge0).
\quad}
\tag{35}
\]

This is the actual positive precision. The auxiliary `A_0` need not be assigned positivity or its own canonical realization. The proof uses it only in a finite-dimensional exact parametrix.

## Scope and check

All constants depend only on the fixed spectral-box parameters and the dimensionless curvature scale. The estimates keep arbitrary fixed transverse amplitude `b`; they impose no derivative condition on the curvature. The actual derivative may point out of the curvature-restricted set, because the value estimates are pointwise inputs at the base point.

The tuple orientation, physical difference structure, noncommuting orders, and actual positive branches were checked explicitly. The exact Hodge identity and both semigroup arguments also received distinct independent checks. The [consolidated independent review](live-broad-resolvent-check18.md) now passes all 35 numbered claims, including the parent precision parametrix, metric fractional constants, complex-parameter curl resolvents, and the separate actual-curl Volterra bound. No canonical source has been changed. The completed value theorem supports the proposed filename `work/ordered-curvature-resolvent.md` if the parent chooses a separate ingredient source.

## Final source transcription

Lacia read the promoted [ordered curvature squeeze](../work/ordered-curvature-squeeze.md) and checked its value/parametrix transcription against this reviewed record. Canonical equations (1)–(22) preserve the exact rectangular norm, curvature restriction, both product orientations, constants `C_0,M,J,C_1`, subordination rates, Hodge candidate, Trotter argument, ordered right parametrix, and the final actual-precision resolvent `2M/(r+u)`. The fixed choice `C_0ρ/r³≤1/2` is valid under the stated stronger `C_1` scale condition. No correction is needed.

The absolute-curvature substitution in canonical (37) is also exact at the value level: `ρ=r c_curv` converts `r³≥2C_1ρ` into `r²≥2C_1c_curv` without changing any value constant. The complete derivative and downstream thermal substitution have their separately completed whole-result reviews. The source remains unchanged by this branch.
