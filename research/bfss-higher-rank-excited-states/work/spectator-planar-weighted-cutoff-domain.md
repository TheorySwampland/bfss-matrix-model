# Spectator planar weighted cutoff domain

Date: 2026-10-22. Batch: 074. Status: a new compact-core approximation theorem for an actual localized full planar tail, after the weighted radial norm is finite; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the complete operator, cone, and proper dyadic observations of the [planar weighted current](spectator-planar-tail-weighted-current.md), and the new extension of that estimate in the [regularized tail current](spectator-planar-regularized-tail-current.md). No old coefficient or trajectory certificate is rerun.

## Result

Let \(u\in D(P_{\min})\) have the finite padded side observation \(\mathcal Y_h(u)\) defined below. The regularized current supplies \(\mathcal X_h(u)<\infty\). Let \(B_h\) be a proper inner planar phase cutoff whose angular transitions are covered by that side observation. Then

$$
\boxed{
v=B_hu\in D(P_{\min}),\qquad
v\in\overline{\mathcal D_0}^{\,\|v\|+\|P_hv\|+h\mathcal Y_h(v)+hR_0\mathcal Z_h(v)}.
}
\tag{1}
$$

Here \(\mathcal D_0\) is the actual compact smooth physical core, and every component of the full forty-five-variable and Clifford operator is retained. A concrete approximating sequence is

$$
v_M=\kappa(|c|/M)B_hu,
\tag{2}
$$

where \(\kappa=1\) near zero and \(\kappa=0\) for arguments at least two. Each \(v_M\) is in \(\mathcal D_0\). The proof uses the exact seven-dimensional \(c\)-Laplacian commutator and a full phase-space momentum estimate.

Equation (1) is sufficient to apply any normal-form construction already continuous on the weighted core closure to this localized component. It does not assert global density of \(\mathcal D_0\) in \(D(P_{\min})\cap\{\mathcal Y_h<\infty\}\).

## Actual operator and cutoff

Use

$$
P_h=\operatorname{Op}_h^w\!\left(
\frac12p_q^{\mathsf T}Gp_q+V_4(q)
\right)+hF(q)-\lambda,
$$

$$
q=(s,c,a,b),\qquad
G=\operatorname{diag}(I_5,-\mu I_7,-3\mu I_3/2,I_{30}/2),
\qquad F=F_1(s)+F_r(b).
\tag{3}
$$

The fixed spectral shift does not affect any commutator below. Put \(r=|c|\), and fix \(R_0\ge1\). The planar phase cone has the complete normalized configuration and momentum bounds

$$
|q|\le Cr,\qquad |p_q|\le Cr^2,
\tag{4}
$$

together with the accepted angular localization near the outgoing planar profile. All coordinates and all momenta vary; no fixed subsystem is quantized in this argument.

The scalar symbol of \(B_h\) is a smooth inner radial cutoff times the accepted degree-zero angular cutoff. Its angular derivatives are supported where the padded side symbol is one. On \(r\asymp R_j=2^jR_0\), normalized symbols use

$$
q=R_jQ,\qquad p_q=R_j^2P,\qquad h_j=h/R_j^3.
\tag{5}
$$

The proper realization can be chosen so that its kernel connects only

$$
|q-q'|\le\epsilon\,|c_{\mathrm{mid}}|,
\qquad c_{\mathrm{mid}}=(c+c')/2,
\tag{6}
$$

with fixed sufficiently small \(\epsilon\), on its symbol support. Thus input and output \(c\)-radii are comparable, and its output configuration support satisfies a slightly enlarged version of \(|q|\le Cr\). The modification of a Weyl kernel away from this diagonal is a rapidly decreasing remainder in the shell calculus. It is retained in the operator identities below.

Since all momenta have compact support on every compact configuration subset, \(B_h\) maps \(L^2\) into \(C^\infty_{\mathrm{loc}}\). Properness and (4)–(6) imply that multiplying its output by a compact radial cutoff gives compact support in **all** configuration variables. The cutoffs and proper kernel can be chosen equivariantly under the physical compact group.

Write the accepted observations as

$$
\mathcal X_h(u)^2=\sum_jR_j^2\|X_ju\|^2,\qquad
\mathcal Y_h(u)^2=\sum_jR_j^2\|Y_ju\|^2,
\qquad \mathcal Z_h(u)=\|Z_0u\|.
\tag{7}
$$

The \(X_j\) localize the inner cone, the \(Y_j\) are padded side localizations, and \(Z_0\) covers the fixed inner radial transition. Compatible nesting is understood. The regularized-current result gives the finite inner observation for the original vector \(u\), directly on \(D(P_{\min})\cap\{\mathcal Y_h<\infty\}\).

## Two operator bounds

The first bound is a direct source estimate for the actual phase cutoff:

$$
\boxed{
\|[P_h,B_h]u\|
\le Ch\mathcal Y_h(u)+ChR_0\mathcal Z_h(u)
+C_Nh^N\|u\|.
}
\tag{8}
$$

Indeed, on an angular transition the quartic Hamiltonian gives \(H_pB_h=O(r)\). The corresponding shell commutator has scale \(hR_j\). A padded side cutoff equal to one near this support factors it through \(R_jY_j\), with bounded coefficient operators. Their synthesis is bounded on the direct sum because the proper kernels have bounded radial overlap. The inner transition is compact. The higher scalar terms and full Clifford commutator obey the same side localization or give summable lower-order remainders in \(h_j\). This is an operator bound, rather than only a quadratic-form bound.

Since \(B_h\) is bounded and \(u\in D(P_{\min})\), the distributional identity

$$
P_h(B_hu)=B_hP_{\min}u+[P_h,B_h]u
\tag{9}
$$

has an \(L^2\) right side. Therefore \(v=B_hu\) belongs to the maximal distributional domain. Membership in the minimal domain will follow from the explicit approximation, not from an assumed invariance of \(D(P_{\min})\) under \(B_h\).

The second bound is the weighted localization estimate

$$
\boxed{
\|\langle r\rangle B_hu\|
\le C\bigl(
\mathcal X_h(u)+\mathcal Y_h(u)+R_0\mathcal Z_h(u)+\|u\|
\bigr)<\infty,
}
\tag{10}
$$

where \(\langle r\rangle=(1+r^2)^{1/2}\). It follows by composing the compatible inner frame with \(B_h\). On each shell the weight is comparable to \(R_j\); padded transition errors are in \(Y_j\) or \(Z_0\), and the remaining shell remainders are summable. Equivalently, an admissible compatible inner frame may be formed from a radial partition applied to \(B_h\).

There is also a useful bound valid for any weighted \(L^2\) vector \(f\):

$$
\boxed{
\mathcal Y_h(f)\le C\|\langle r\rangle f\|.
}
\tag{11}
$$

To verify it, properness gives \(Y_j=Y_j\widetilde\psi_j(r)\), where the input radial cutoffs have bounded overlap and \(r\asymp R_j\) on their support. The normalized order-zero operator norms are uniform. Hence

$$
\sum_jR_j^2\|Y_jf\|^2
\le C\sum_jR_j^2\|\widetilde\psi_jf\|^2
\le C\|\langle r\rangle f\|^2.
$$

No commutation of the side localization with a radial cutoff is needed in (11).

## Weighted momentum estimate

The configuration cutoff in (2) differentiates \(v\), so its proof needs more than (10). The full momentum window in (4) gives

$$
\boxed{
\|\langle r\rangle^{-1}hD_cv\|
\le C\bigl(\|\langle r\rangle v\|+\|u\|\bigr)<\infty.
}
\tag{12}
$$

Here is a direct properly localized proof. Choose a wider phase cutoff \(B_{1,h}\) equal to one on a neighborhood of the full symbol support of \(B_h\). Then

$$
B_{1,h}B_h=B_h+\mathcal R_h.
\tag{13}
$$

On the \(j\)-th shell, \(\mathcal R_h\) has arbitrary order \(h_j^N\), including the required differentiated kernel estimates. Applying \(\langle r\rangle^{-1}hD_c\) costs \(O(R_j)\); the resulting coefficient \(R_jh_j^N\) is summable for sufficiently large \(N\). Thus its global remainder is bounded from \(L^2\) to \(L^2\).

The operator

$$
\langle r\rangle^{-1}hD_cB_{1,h}\langle r\rangle^{-1}
\tag{14}
$$

is uniformly bounded. Its principal normalized symbol is \(p_c/r^2\), bounded by the actual full cone window, and the two endpoint radii are comparable by properness. Apply (14) to \(\langle r\rangle v\) and use (13). This proves (12), including all transverse input and the full finite fiber.

This estimate is a consequence of phase localization. It makes no elliptic estimate for the indefinite full Hamiltonian.

## Compact-core approximation

Let \(\kappa_M(r)=\kappa(r/M)\). By local smoothing, the support property following (6), and equivariance,

$$
v_M=\kappa_Mv\in\mathcal D_0.
\tag{15}
$$

The potential, the spectral shift, and the full matrix multiplication \(F\) commute with \(\kappa_M\). Since the complete \(c\)-kinetic term is \(+\mu h^2\Delta_c/2\), its commutator is exactly

$$
\boxed{
[P_h,\kappa_M]
=\mu h^2\nabla_c\kappa_M\cdot\nabla_c
+\frac{\mu h^2}{2}\Delta_c\kappa_M.
}
\tag{16}
$$

In seven \(c\)-dimensions,

$$
\Delta_c\kappa_M
=M^{-2}\kappa''(r/M)
+\frac6{Mr}\kappa'(r/M).
$$

Both derivatives are supported on a fixed enlargement of \(M\le r\le2M\). Therefore

$$
\begin{aligned}
\|[P_h,\kappa_M]v\|
&\le Ch\,
\|1_{\{M\lesssim r\lesssim2M\}}
\langle r\rangle^{-1}hD_cv\|\\
&\quad+
\frac{Ch^2}{M^2}
\|1_{\{M\lesssim r\lesssim2M\}}v\|
\longrightarrow0.
\end{aligned}
\tag{17}
$$

The limit follows from (12). Since \(P_hv\in L^2\) by (9),

$$
P_hv_M=\kappa_MP_hv+[P_h,\kappa_M]v
\longrightarrow P_hv
\quad\text{in }L^2.
\tag{18}
$$

Also \(v_M\to v\) in \(L^2\). Closedness of the minimal realization now proves \(v\in D(P_{\min})\) and convergence in its graph norm.

The weighted convergence is equally direct. Equation (10) and dominated convergence give

$$
\|\langle r\rangle(v_M-v)\|\longrightarrow0.
$$

Applying (11) gives \(\mathcal Y_h(v_M-v)\to0\). The bounded inner observation converges as well. This proves (1). The same reasoning applies to any compatible proper order-zero observation with one radial weight.

## Source and endpoint use

The localized minimal-domain source is exactly

$$
\boxed{
P_{\min}v=B_hP_{\min}u+[P_h,B_h]u.
}
\tag{19}
$$

Thus its side source retains the scale \(h\mathcal Y_h(u)\) from (8). The density theorem does not make this term small.

Suppose an actual full transverse normal-form map and its source map are continuous on the weighted core closure used in the [radial endpoint criterion](spectator-planar-radial-endpoint-domain.md#conditional-full-endpoint-criterion). Applying them to the concrete sequence (15) then passes their endpoint condition to \(v=B_hu\). Every approximant has compact configuration support, hence vanishes near the finite-time endpoint associated with \(r=\infty\). The interaction-picture endpoint trace is continuous once the actual transformed source has the stated \(L^2\) bound.

This conclusion requires the actual normal-form maps; the present note proves the domain approximation they need. It neither substitutes a radial quantum model for the full operator nor asserts a strong limit of the transverse evolution at the endpoint.

The new result is localized weighted-core density for \(B_hu\), on the natural original assumption \(u\in D(P_{\min})\) and \(\mathcal Y_h(u)<\infty\), using the regularized-current weight. The stronger global identity of graph-domain intersections remains unnecessary and is not claimed.
