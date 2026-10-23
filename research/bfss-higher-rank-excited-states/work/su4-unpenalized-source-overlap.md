# SU(4) unpenalized source overlap

Date: 2026-10-23. Batch: 093. Status: the original finite-positive source has two powers of leakage into the unpenalized complete fine factor on a comparable refinement collar. Doubly vacuum columns use the first odd normal jet of the coordinate, frame, density and cut product. The complete two-pair column instead uses the surviving-child projection after only its outer vacuum is contracted. The endpoint is the fine form dual. This improves the arbitrary-vector section comparison for this particular source sandwich; it does not improve that unrestricted comparison or select an independently supplied critical fine field. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original source and complete fine factor

Keep the full original source row \(A\), including its separate proper columns, finite probes, physical cuts and source multiplicities. On a fixed comparable \(31\leftrightarrow211\) or \(22\leftrightarrow211\) collar write

\[
R\asymp |x|\asymp |y|,\qquad |B|\le\epsilon R,
\qquad K_{\mathrm f}=H_2+T_x+T_y.
\tag{1}
\]

Here \(B\) is the complete surviving SU(2) child coordinate. Let \(P\) be its original finite positive matching projection, containing every positive \(H_2\) point eigenvalue up to \(M\), and put \(q=1-P\). Fix the original energy interval \(I=[E_{\min},E_{\max}]\Subset(0,M)\). The ground space, continuum, and point spectrum above the matching band remain in \(q\). Let \(J_{\mathrm f}\) be the actual direct fine vacuum section. Let \(\eta\) be the original homogeneous slow collar and its admitted padding, with their uniform scaled first and second derivatives. Its fixed fast and potential-gate companions retain their original plateau and coercive-tail treatment. Retain it in the literal position

\[
\mathcal T=qJ_{\mathrm f}^*\eta A.
\tag{2}
\]

Every factor of the original source cut is included in (2). A cap on a source coordinate stays to its right; it is not moved through \(\eta\) or through the physical embedding. There is no dressing or normalization of the physical source in this definition.

This specified collar class matters. An additional fixed multiplier \(h(B)\) would give \(qhP\) at order zero and is not allowed by (3). No fixed cutoff in the absolute surviving-child radius is assigned an exterior tail. The original internal cone cuts scale with \(R\), while an original nonhomogeneous gate is used only with its stated plateau and its actual tail estimate.

Use the original source space \(X_b\), with each proper row's full total radius and each finite probe's spectator radius. On the complete fine product put
\[
\rho=\langle B,x,y\rangle,\qquad
\mathcal V_b=\{v:\rho^bv\in D((K_{\mathrm f}+1)^{1/2})\},
\qquad \mathcal Y_b=(\mathcal V_{-b})^*.
\]
The result is

\[
\boxed{
\mathcal T:X_b\longrightarrow\mathcal Y_{b+2}
\quad\text{for the fixed weights used in the original construction.}
}
\tag{3}
\]

In particular, the actual critical source has

\[
\boxed{qJ_{\mathrm f}^*\eta A\xi\in\mathcal Y_1,
\qquad
\|qJ_{\mathrm f}^*\eta A\xi\|_{\mathcal Y_1}
\le C\|\xi\|_{X_{-1}}.}
\tag{4}
\]

An original smooth angular cover and its exact physical frame changes are understood. No different surviving pair is identified with this \(q\) by a center rotation.

## Why a second vacuum changes the estimate

The [refinement neck comparison](su4-refinement-neck-current.md), equations (3)–(4), controls the extraction of an arbitrary physical vector by \(R^{-3/2}\) in its Hilbert part. In (2), the other physical vector is itself an original source vacuum with a finite positive child profile. One must use this second vacuum before estimating the normal error.

Consider first a matching proper column. Include the exact mass-scaled Jacobi transformation and retained Clifford identification, and write its nested section as \(J_{\mathrm n}\iota_P\). At the common fine block-diagonal base, the normal Gaussian and fermion line factor exactly. The actual positive-overlap phases leave the scalar ratio \(\sigma(B,x,y)\), with

\[
|\sigma-1|\le CR^{-2}\kappa_2(B),
\qquad
\kappa_2(B)^2=\sum_{i<j}\|[B_i,B_j]\|^2.
\tag{5}
\]

This is the original phase, not a rephasing. All fixed polynomial and Sobolev moments of the finite positive profiles are available. Consequently (5), paired with such a profile, costs \(R^{-2}\) without the \(R^{1/2}\) loss of the arbitrary-vector estimate.

After the exact linear normal and density identification, denote the common fast coordinate by \(Z\). The actual transition fixes the base and has no linear displacement of it. Its Taylor jet has

\[
\begin{aligned}
b'&=b+R^{-1}Q_b(Z,Z)+O(R^{-2}|Z|^3),\\
Z'&=Z+R^{-1}Q_Z(Z,Z)+O(R^{-2}|Z|^3),\\
d_{\mathrm{hd}}&=1+R^{-1}\ell(Z)+O(R^{-2}|Z|^2),\\
U_F&=1+R^{-1}\mathsf L(Z)+O(R^{-2}|Z|^2).
\end{aligned}
\tag{6}
\]

The displayed coefficient tensors and their needed derivatives are uniformly bounded on the fixed normalized collar. The notation permits zero quadratic or linear coefficients. Here \(d_{\mathrm{hd}}\) is the positive half-density and \(U_F\) is the actual Clifford gauge rotation. These are Taylor expansions of the real chart map on its fixed tube, justified by the homogeneous differentiated estimates of the same comparison; no spatial cut is evaluated at a complex point.

Write \(g_b(Z)\) for the centered normalized bosonic Gaussian and \(\omega_b\) for the fast fermion vacuum. Its oscillator moments obey
\[
\||Z|^j g_b\|\le C_jR^{-j/2},\qquad
\|\partial_Z g_b\|\le CR^{1/2},
\]
and a base derivative of a normalized vacuum has oscillator norm \(O(R^{-1})\). The section's fixed fast cutoff is one on a smaller fixed tube. Its difference from the uncut Gaussian has every prescribed inverse power of \(R\), also after the finitely many derivatives in this argument.

The possible terms of order \(R^{-3/2}\) in the overlap are exactly the following normal first jets:

\[
\begin{array}{ll}
R^{-1}Q_Z(Z,Z)\cdot\partial_Zg_b,&
R^{-1}\ell(Z)g_b,\\
R^{-1}\mathsf L(Z)g_b\omega_b,&
\displaystyle\sum_j Z_{{\rm in},j}\,
\partial_{b_j}(g_{{\rm out},b}\omega_{{\rm out},b}).
\end{array}
\tag{7}
\]

Every term in (7) is odd under simultaneous \(Z\mapsto-Z\). The Gaussian derivative is odd, while its quadratic coefficient is even. A base derivative of the centered Gaussian is even in the fast variable, including its normalization derivative. The fermion matrices in (7) are independent of that fast variable after their displayed linear coefficient is extracted. Thus the full Clifford-valued contraction, before choosing any retained Clifford state, satisfies

\[
\boxed{\int g_b(Z)^*\,\mathcal O_{\rm odd}(b,Z)\,g_b(Z)\,dZ=0.}
\tag{8}
\]

This cancellation concerns the actual nested-to-direct vacuum overlap. It is not a claim that the norm of the section difference vanishes at this order. Taylor remainders and products of two of these first jets have oscillator size \(O(R^{-3})\). In particular, the quadratic fast displacement is not estimated by its absolute value before the contraction.

## Literal cut and slow displacement

The cut product in (2) need not be even in \(Z\). On the central part of the tube its actual smooth slow factors have the expansion

\[
m(b,Z)=m(b,0)+R^{-1}\ell_m(b,Z)
+O(R^{-2}|Z|^2),
\tag{9}
\]

where \(\ell_m\) is linear in \(Z\). Equation (8) kills this first cut jet as well. Its product with a first section jet is \(O(R^{-3})\). The fixed normal cutoff transitions have Gaussian tails; the original potential-gate and padding factors are retained on their admitted coercive collars. For a factor constant on the smaller tube its whole discrepancy is treated as such a tail. Thus no exact evenness of an original cutoff is assumed.

The surviving zerofast scalar cut is still the literal \(m(b,0)\), rather than a chosen surrogate for its Gaussian expectation. At the surviving-child zero configuration put
\[
m_0(x,y)=m(0,x,y,0).
\]
The invariant-radius comparison used in [unpenalized fine product](su4-unpenalized-fine-product.md), equations (15)–(16), gives

\[
|m(B,x,y,0)-m_0(x,y)|\le CR^{-2}|B|^2.
\tag{10}
\]

The same statement for an original smooth invariant cone factor follows by Taylor expansion: its first child derivative at \(B=0\) is zero because the adjoint SU(2) child representation has no invariant linear functional. The original scaled internal cutoff is one near \(B=0\); its complementary action on the finite positive profile has every prescribed inverse power. Combine all original scalar factors before applying (10). A retained physical frame transition is kept as its actual unitary action; it preserves the complete positive spectral space. Its nonconstant vacuum phase is precisely (5).

The first line of (6) has a different parity. Its quadratic mean is generally nonzero and has size

\[
\int |g_b(Z)|^2\,\frac{|Z|^2}{R}\,dZ=O(R^{-2}).
\tag{11}
\]

This term changes the slow coordinate and must not be discarded. To estimate it, work in the dual direction with a complete fine form test \(v\). Change the surviving-child integration variable so that the child displacement differentiates the finite positive bra and its actual density and frame factors. Their weighted first Sobolev norms are finite. After that change, factor the remaining \((x,y)\) translation at fixed \(B\) and apply the fundamental theorem of calculus only in these center variables. The complete fine form graph controls those derivatives, and the small real center changes preserve the required Hilbert and center-derivative estimates. This gives

\[
\left|\langle v,\mathcal E_{\rm slow}c\rangle\right|
\le CR^{-2}\|v\|_{\mathcal V}\|c\|_{X}.
\tag{12}
\]

No child derivative of an arbitrary fine test is estimated by a global ordinary kinetic norm, and no derivative is imposed on the source coefficient \(c\). Nor is preservation of the full \(H_2\) form under an arbitrary child translation used. This is why (3) has a form-dual endpoint. A small slow translation is not being claimed small from \(L^2\) to \(L^2\), or from one full form graph to itself.

## Annular source bound

The leading overlap after (8) is the original zerofast scalar amplitude, its fixed source multiplicity, and the exact retained unitary identification applied to the finite positive profile. Its child-independent part is killed by \(qP=0\). For every finite positive basis vector \(\psi_\alpha\), the remaining scalar and phase terms satisfy

\[
\|(m(b,0)-m_0)\psi_\alpha\|
+\|m(b,0)(\sigma-1)\psi_\alpha\|
\le CR^{-2}.
\tag{13}
\]

The needed additional fixed child moments satisfy the same bound. Equations (8), (12), and (13) prove for a matching original proper column

\[
\boxed{
\|A_{\rm match}^*\eta J_{\mathrm f}qv\|_{X}
\le CR^{-2}\|v\|_{\mathcal V}
}
\tag{14}
\]

on each padded annulus. The original physical frame and all cuts are inside the left side. The adjoint of (14) is the corresponding Hilbert-source-to-form-dual estimate.

## Complete two-pair column

For a \(22\) source, retain its exact positive source operator
\[
C_0=\sqrt\gamma\,(P_1+P_2)^{1/2}
\quad\text{on}\quad
\mathscr R=(P_1+P_2-P_1P_2)\mathscr H_{22}.
\]
The surviving-positive sector contains \(P\otimes1\) on the complete breaking-child Hilbert space. In particular the actual complementary column \(A_{22}(1-P_W)\) of [complete two-pair source transition](su4-complete-two-pair-source-transition.md), equations (10)–(14), has not been restricted to an inner vacuum. An odd inner-fast input is allowed. Equation (8) alone therefore does not prove (14) for this column.

Here is the required separate calculation. Label the surviving pair \(12\) and breaking pair \(34\), and contract only the outer normal vacuum between the \(22\) and direct fine sections. Keep the inner normal variable \(Z_{34}\), its actual breaking section, and its full Clifford factor as output variables. In the oscillator-scaled expansion, write the part of the order \(R^{-3/2}\) jet that remains after that outer contraction as \(\mathcal L_1(B/R)\). It includes the first inner-fast variation of the outer section, all linear normal density and cut terms, and the quadratic normal displacement acting on a fast Gaussian. In particular, an \(O(R^{-2})\) displacement of the breaking normal coordinate multiplied by its \(O(R^{1/2})\) Gaussian derivative belongs to this jet.

At \(B=0\) the actual coefficients satisfy

\[
\boxed{\mathcal L_1(0)=1_{\mathscr H_{2,\rm surv}}\otimes\mathcal L_{1,\rm break}.}
\tag{15}
\]

For the bosonic coordinate, Gaussian and density terms, this follows directly from the common-base splitting: before the slow-base displacement in (11), they differentiate or multiply only the normal and breaking coordinates. All their coefficients at \(B=0\) are independent of the surviving child. The actual mass-scaled Jacobi identification leaves that child coordinate and its retained Clifford factor unchanged. Thus it introduces no independent spatial or retained spin rotation linear in \(Z_{34}\).

For the Clifford term, use its actual first color-gauge generator, rather than inferring (15) from SU(2) invariance. A generator inside the breaking \(34\) block acts trivially on the surviving child. A generator off the fine blocks maps a surviving-neutral color into an outer-fast color. Its bilinear Clifford term containing a surviving Majorana therefore contains one outer-fast Majorana; its outer-vacuum expectation is zero. The remaining contracted terms are scalar on the surviving Clifford factor or act only on the breaking factor. The first recut gauge displacement is off the fine blocks, as in the base-fixing chart comparison (6). A pure child gauge identification, if used on an angular overlap, is its exact physical gauge action and preserves \(P\). These facts prove (15) on the complete surviving physical carrier.

No symmetry or moment of an arbitrary breaking-child input was used. Now the positive projection supplies the cancellation which inner parity cannot supply:

\[
(P\otimes1)\mathcal L_1(0)(q\otimes1)=0.
\tag{16}
\]

The uniform first derivatives of the normalized normal coefficients in the surviving parameter cost \(R^{-1}\). Pairing with the positive bra gives
\[
\left\|(P\otimes1)R^{-3/2}
\bigl(\mathcal L_1(B/R)-\mathcal L_1(0)\bigr)
(q\otimes1)v\right\|
\le CR^{-5/2}\|v\|.
\tag{17}
\]
Here all polynomial moments of \(Z_{34}\) fall on the actual breaking Gaussian, while the extra \(|B|\) falls on the finite positive surviving profile. The bound is into the complete breaking-child Hilbert space. The remaining slow-base displacement has (12), and the scalar and phase leakage has (13). Higher normal jets have at least \(R^{-3}\). Thus this one-outer-vacuum argument proves the same bound (14) for the complete surviving-positive two-pair column, including its full fast complementary source.

The breaking-positive term has every required gain on the actual comparable breaking neck by the positive profile's moments. The double-positive amplitude remains \(\sqrt{2\gamma}\). This bounds the complete original operator on \(\mathscr R\); it does not change that source to one artificially normalized positive row.

## Full original source row

Every other original proper column has an incompatible positive profile on this strict fine collar, hence the established profile-tail estimate. A lifted finite probe \(B_3c(y)\) has all fixed physical child moments; on (1) its child radius is comparable to \(R\), so those moments give every required output power after the literal physical neck is inserted. The probe is not assigned any extra spectator moment. Original lower-rank point columns are treated by their already established spatial moments in the same way. All these terms stay in the finite original source sum.

The estimate is first proved on the original unreduced source direct sum. Compose it with the exact weighted bounded coisometries and source rotations already used in the active row. Their full complementary columns, and the retained defect columns in those exact transformations, are included through the original operator before composition; they are not discarded as redundant. This avoids assuming that every transformed source coordinate by itself has a finite positive profile.

The bounded-overlap dyadic sum of (14) proves (3). The slow coordinate shifts have size \(O(R^{-2})\), and the finite positive child projections preserve the fixed weighted form graphs, so applying \(q\) does not require moving it through a physical radius weight or through \(\eta\). Its nonlocal positive-profile tail is estimated with those same fixed moments. The source radius and physical total radius are compared only on the actual source kernels.

The full source Gram, the proper–probe cross entries, and the genuine-fast Schur metric are unchanged. Equation (3) is an estimate of the complete physical source map \(A\), not a replacement of any of those source operators by an identity.

## Selected response of this source term

For every \(1/2<\sigma<1\), the map in (4) is compact into \(\mathcal Y_\sigma\). Its exterior tail has the factor \(R^{\sigma-1}\). On a fixed bounded region the original column and extraction are bounded Hilbert-space maps; local compactness follows by the dual local Rellich inclusion into the form dual, with the fixed positive-profile tails retained. This compactness does not assert a compact endpoint at \(\mathcal Y_1\).

Use the complete product estimate of [unpenalized fine product](su4-unpenalized-fine-product.md), equations (1)–(11), in its original spectral slot. The selected response of the source (2) is therefore well defined on either side:

\[
\boxed{
\mathcal R_{\rm src}^{\pm}(E)
=(K_{\mathrm f}-E\mp i0)^{-1}qJ_{\mathrm f}^*\eta A
:X_{-1}\longrightarrow\mathcal V_{-\sigma},
\qquad E\in I,\quad \tfrac12<\sigma<1.
}
\tag{18}
\]

It is compact and has the norm-continuous boundary realization in this pair of spaces. There is no positive mass on \(q\), and no child zero-energy LAP is used.

Equation (18) selects the response of this particular positively weighted source. It does not prove that a separately supplied critical coefficient \(qJ_{\mathrm f}^*\eta u\) equals that response. Its exact extracted equation also contains the physical residual, the original cutoff current, the fast and positive-image terms, and the literal direct/nested reconstruction discrepancy. A homogeneous selected-range condition or an estimate for that complete equation remains necessary. In particular, no old residual is identified with a compression of the global residual, and no optical zero is assigned to (2) as an isolated summand.
