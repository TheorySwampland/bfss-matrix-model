# Fixed-rank primitive image transport

Date: 2026-10-20. Batch: 065. Status: auxiliary estimates and an exact reduction of the outstanding physical transport problem. The upper-band ordinary derivative bound, spectator ground-leakage estimate, and normalized compression identity below are proved. The actual connection estimate on unrestricted spectator current images remains open. The unit [ENTRY](../ENTRY.md) was read in full. The new deductions await independent review.

The current to transport is the internally localized charge primitive from [primitive current tree](fixed-rank-primitive-current-tree.md). Its active endpoints are compact before the explicitly inserted model spectral filters; all spectator factors remain complete. The [exact product orbit](fixed-rank-primitive-product-orbit.md) and [charge regularity reduction](fixed-rank-charge-regularity-reduction.md) are separate inputs. This note does not infer the physical transport estimate from either one.

## Actual ordinary derivative bound

Fix a finite rank, a smooth compact energy function \(f\), and \(R\ge1\). Let \(\eta_R\) be a Cartesian cutoff supported in \(|X|\le CR\), with a fixed finite family of nested enlargements. Ordinary scale-\(R\) cutoffs suffice. Then

$$
\boxed{
\|\nabla^k(\eta_R f(H)u)\|
\le C_{k,f}R^{k/2}\|u\|,
\qquad k=1,2,3 .
}
\tag{1}
$$

The same assertion holds for a fixed finite exact product of complete child Hamiltonians and free centers, on the corresponding product ball. No child spectral component is deleted. Equation (1) concerns every vector in the indicated upper energy band, rather than only eigenvectors.

Write the actual differential expression as

$$
H=P+Y,\qquad P=-a\Delta+U,\qquad a>0 .
\tag{2}
$$

Here \(U\) is the nonnegative quartic bosonic potential, and \(Y\) is the linear matrix-valued Yukawa potential. On the enlarged ball,

$$
U\ge0,\qquad
\|Y\|\le CR,\qquad
\|\nabla Y\|\le C,\qquad
|\Delta U|\le CR^2,\qquad
|\nabla U|\le CR\sqrt U .
\tag{3}
$$

The last inequality follows by differentiating the sum of squares of the quadratic commutator components: their first derivatives have size at most \(C|X|\). Constants incorporate the fixed rank and physical normalization.

Set \(v=f(H)u\). The localized energy identity and \(U\ge0\) give

$$
\|\nabla(\chi_Rv)\|
+\|\sqrt U\,\chi_Rv\|
\le CR^{1/2}\|u\| .
\tag{4}
$$

The same estimate applies to \(Hv\), because \(Hv=(e f(e))(H)u\) has the same fixed upper energy support. Cutoff commutators are controlled on a larger member of the finite nested family.

For a compact smooth vector \(w\), integration by parts gives the exact scalar-potential identity

$$
a^2\|\Delta w\|^2+\|Uw\|^2
+2a\|\sqrt U\,\nabla w\|^2
=\|Pw\|^2+a\langle w,\Delta U\,w\rangle .
\tag{5}
$$

Take \(w=\eta_Rv\). In
\(Pw=\eta_RHv-Yw+[P,\eta_R]v\),
the right side has norm \(O(R)\|u\|\), by (3)–(4). Equation (5) therefore proves
\(\|\nabla^2w\|+\|Uw\|\le CR\|u\|\).

For the third derivative, differentiate this same identity for \(Pw\):

$$
P\partial_jw
=\partial_j\!\left(\eta_RHv-Yw+[P,\eta_R]v\right)
-(\partial_jU)w .
\tag{6}
$$

The differentiated \(Hv\) term is \(O(R^{1/2})\|u\|\) by (4) applied to \(Hv\). The term \(Y\nabla w\) is \(O(R^{3/2})\|u\|\), and
\(\|(\nabla U)w\|\le CR\|\sqrt Uw\|=O(R^{3/2})\|u\|\).
The differentiated cutoff commutator uses only the second derivative bound on an enlarged cutoff. Thus \(\|P\partial_jw\|\le CR^{3/2}\|u\|\). Apply (5) to \(\partial_jw\); its last term is at most
\(CR^2\|\partial_jw\|^2=O(R^3)\|u\|^2\).
This proves (1).

Local elliptic regularity and smooth approximation justify the calculation. A Cartesian derivative can leave the physical invariant subspace, but (5) is an identity for the ambient elliptic differential expression and does not require the differentiated vector to satisfy a physical supercharge identity. Equivalently, the proof gives the same bounds with right side
\(C_kR^{k/2}(\|v\|+\|Hv\|+\|H^2v\|)\).

For a filtered primitive image

$$
W_L=f(K)(c_L\otimes1)f(K)\Sigma^{-1},
\qquad \Sigma=K^{1/2},
\tag{7}
$$

the local graph estimates in the primitive-current note imply polynomial bounds for \(\|K^jW_L\|\), for every fixed \(j\) needed here. Consequently (1) applies to \(W_L\) with an additional factor \(C(1+L)^M\). This is a statement about the known image (7). It does not place \(a_{\rm sp}W_L\) in a Hamiltonian graph domain.

## Spectator ground leakage

Let \(h=q^2\) be one complete interacting spectator child, let
\(\Pi=\Pi_0(h)\), \(p=1-\Pi\), and let
\(a=pA_{\rm raw}p=A_{\rm raw}+D\)
be the unfiltered projected generator of [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md). Its ground vectors have moments \(\rho^s\Pi\in\mathcal B\) for \(s<5/2\), and its unfiltered mixed bound is
\(h^{-1/2}pa\rho^{-1}\in\mathcal B\).

Let \(c_R(B,Z)\) be a real scalar coefficient. The variable \(B\) belongs to this child; \(Z\) denotes all nondifferentiated parameters and complete other factors. Assume uniformly in \(Z\)

$$
|\nabla_Bc_R|\le C/R,\qquad
|c_R(B,Z)-c_R(0,Z)|\le C\rho(B)/R .
\tag{8}
$$

Then

$$
\boxed{
\|a c_R\Pi\|+\|\Pi c_Ra\|\le C/R,
\qquad
\|h^{-1/2}pa c_R\Pi\|
+\|\Pi c_Ra p h^{-1/2}\|\le C/R .
}
\tag{9}
$$

The first estimate uses the first ground moment; the homogeneous estimate uses the second ground moment, which is available.

Indeed, for a ground vector \(\phi\), put
\(w=(c_R-c_R(0,Z))\phi\).
Since \(q\phi=0\),

$$
qw=[q,c_R]\phi,\qquad
\|\rho qw\|+\|w\|\le C R^{-1}\|\rho\phi\|,
\qquad
\|\rho w\|\le C R^{-1}\|\rho^2\phi\| .
\tag{10}
$$

The raw weighted generator estimate and boundedness of \(D\) put \(w\) in \(D(a)\) and prove the first bound in (9). The constant part cancels because \(a\Pi=0\) and \(c_R(0,Z)\) is scalar in this child. The mixed bound applied to \(\rho w\) proves the second bound. Finite ground multiplicity and adjunction give the displayed operator estimates. The same reasoning gives
\(\|h^{-1/2}p c_R\Pi\|\le C/R\).

A ground-off-diagonal block does not, merely by (9), have both product homogeneous endpoints bounded. The inverse energy on its ground endpoint can be singular. The following compensated statement does hold. Let \(Q_s^2=H_s\) be a complete charge on all other spectator factors, put
\(\Sigma_{\rm tot}^2=h+H_s\), and let \(B_R=pa c_R\Pi\) or \(B_R=pc_R\Pi\). Then

$$
\boxed{
\|\Sigma_{\rm tot}^{-1} B_RQ_s\Sigma_{\rm tot}^{-1}\|
+\|\Sigma_{\rm tot}^{-1}Q_sB_R^*\Sigma_{\rm tot}^{-1}\|
\le C/R .
}
\tag{11}
$$

For the first term factor, in the stated order,
\[
(\Sigma_{\rm tot}^{-1}h^{1/2}p)
(h^{-1/2}B_R)
(\Pi Q_s\Sigma_{\rm tot}^{-1}).
\]
The outer factors have norm at most one. No commutation of \(B_R\) with \(Q_s\) is needed. Moving the compensating charge to the other side of a spectator-dependent coefficient would require a separate commutator estimate.

## Normalized compression identity

Scalar slow weights must be separated before using an isometry identity. Let \(J,J'\) be normalized embeddings from a common retained Hilbert space into the same physical space. On their compatible core define

$$
U=J'^*J,\qquad
D=(1-J'J'^*)J .
\tag{12}
$$

Exactly,

$$
U^*U=1-D^*D,\qquad
J^*(J'J'^*-1)J=-D^*D .
\tag{13}
$$

For a symmetric retained scalar center dilation \(d\), the useful generator identity is

$$
\boxed{
U^*dU-d
=U^*[d,U]-D^*D\,d .
}
\tag{14}
$$

It follows simply by inserting \(dU=Ud+[d,U]\) and (13). Thus the retained principal coefficient error is quadratic. The connection term is linear.

For a common squared scalar partition \(\sum_j\theta_j^2=1\), with the same \(d\) obtained after legitimate stopped-tree regrouping, the identity becomes

$$
\sum_j\theta_jU_j^*dU_j\theta_j-d
=\sum_j\theta_jU_j^*[d,U_j]\theta_j
-\sum_j\theta_jD_j^*D_jd\theta_j .
\tag{15}
$$

Here \(\sum_j\theta_jd\theta_j=d\), including the derivatives of the weights. Individual weights need not commute with every partial dilation. Equation (15) cannot be applied to a cut embedding as if it were an isometry.

A pure scalar phase illustrates the limitation exactly. If \(U=e^{i\varphi}\), then \(D=0\), but \(U^*dU-d\) is multiplication by the derivative of \(\varphi\) along the center-dilation vector field. Normalization provides no estimate for that derivative.

The actual arbitrary-terminal comparison in [hybrid current source](fixed-rank-hybrid-current-source.md), equation (22), permits a relative phase with
\[
|\sigma-1|\le CR^{-2}\kappa_{\rm terminal}.
\]
Its derivative along the recursively projected spectator generator is an additional obligation. A parameter derivative can inherit the commuting-curvature estimate only after verifying that it still vanishes on the full commuting locus and has the required uniform terminal derivatives. This cannot be replaced by the magnitude estimate for \(\sigma-1\).

## Image estimate still required

The actual target is a relative commutator for the finite-path lift of (7), or a sufficiently strong image intertwiner. A direct commutator form is enough; an unrestricted global generator intertwiner is not required.

There is one exterior error that already closes. On a common annulus \(r\asymp R\), a known filtered primitive image has ordinary mass and the graph bounds above polynomial in \(L\). Its actual exterior row mismatch is therefore \(O(R^{-3/2})(1+L)^M\). Pair this with the established original-support bound
\(\|a_bL_bu\|\le CR\mathfrak a_R(u)\).
The result is
\[
C R^{-1/2}(1+L)^M\mathfrak a_R(u),
\]
which is summable over dyadic annuli by Cauchy–Schwarz. No derivative of the row error is needed for this pairing.

The remaining retained cross must be combined before estimating it. On an arbitrary homogeneous physical input the known row comparison gives only
\(\|D_j\theta_jf_u\|\le CR^{-1/2}\mathfrak a_R(u)\).
Hence the quadratic term in (15) satisfies

$$
\left|
\langle f_u,\theta_jD_j^*D_jd\theta_jW_Lv\rangle
\right|
\le CR^{-1/2}\mathfrak a_R(u)
\|D_jd\theta_jW_Lv\| .
\tag{16}
$$

To close this term, one still needs an actual uniform polynomial bound on the last known-image factor. The connection term separately requires a corresponding bound for
\(U_j^*[d,U_j]\theta_jW_L\).
The existing signed ordinary-source pairing does not prove either estimate.

When a leaf refines an unrestricted terminal spectator, its leading overlap is the exact remaining terminal extraction, rather than the identity. That extraction must be factored before the exterior comparison. Expanding the spectator generator into its finite geometric sum retains its true internal scale \(\ell\le CR\). The candidate powers
\[
R^{-1}\ell^{-1/2}\cdot\ell
\le CR^{-1/2},
\qquad
R^{-2}\ell^{1/2}\cdot\ell
\le CR^{-1/2}
\]
are compatible with a normal coefficient variation and a slow-coordinate displacement, respectively. They are power counts for a proposed kernel calculation, not a proved estimate for the complete connection. In particular they do not yet cover the relative phase, both coordinate-pullback endpoints, and every finite-rank ground correction.

Finally, the exact extraction paths in the primitive-current tree include intermediate projections \(P_m=1-\Pi_m\). Expanding them creates lifted finite-rank internal terms with complete outer spectators. Their ground moments permit separate approximations, but their outputs cannot be assigned the original compact cone support. They must be included in any completed image calculation.

The presently justified boundary is therefore precise: the fixed energy, active compactness, and spectator ground-leakage inputs are available, and (14)–(16) isolate the operator that remains. An actual polynomial bound on those physical connection and image factors, with the intermediate ground terms retained, is still needed before the exact product Hölder theorem can be transferred to the parent current. No relative Dini theorem for the physical lift or zero-uniform limiting absorption principle follows from this note.
