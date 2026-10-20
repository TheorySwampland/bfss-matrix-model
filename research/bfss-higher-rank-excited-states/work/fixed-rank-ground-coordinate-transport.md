# Fixed-rank ground coordinate transport

Date: 2026-10-20. Batch: 066. Status: the actual coordinate and frame comparison of a finite-rank ground correction has the required ordered known-image bound. The proof keeps moving spectator coordinates and uses their derivatives only on the explicitly filtered known image. It does not assume the unrestricted ground-kernel condition (34) of [ground-path transport](fixed-rank-ground-path-transport.md). The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The actual overlap kernels, including both endpoints and the positive half-density, are those of [coordinate connection](fixed-rank-coordinate-connection.md). Their scalar base phase is kept separately and is controlled by [refinement phase current](fixed-rank-refinement-phase-current.md) and the scalar finite-ground estimate in ground-path transport. This separation is an algebraic factorization of the actual overlap; none of the prescribed vacuum sections is rephased.

## Finite ground factor

At one fixed active rank let

$$
\Pi=\Pi_0(H),\qquad
\psi_\alpha=A_{\rm raw}\phi_\alpha,\qquad
D=-\Pi A_{\rm raw}-A_{\rm raw}\Pi+\Pi A_{\rm raw}\Pi,
\tag{1}
$$

where \((\phi_\alpha)\) is a finite orthonormal ground basis. Thus \(D=D^*\) is finite rank, with its two kernel factors in the span of the \(\phi_\alpha,\psi_\alpha\). The [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md), equations (12)–(15), already proves

$$
\|\rho^s\phi_\alpha\|+\|\rho^s\psi_\alpha\|<\infty,
\qquad s<5/2.
\tag{2}
$$

The additional fact needed for a coordinate pullback is

$$
\boxed{\phi_\alpha,\ \psi_\alpha\in H^1.}
\tag{3}
$$

Here \(H^1\) is ordinary first-derivative regularity in physical matrix coordinates, interpreted in the ambient invariant representation. A derivative itself need not remain gauge invariant.

Write the actual Schrödinger expression as

$$
H=P+Y,\qquad
P=-a\Delta+V,\qquad
V\asymp\kappa(B)^2\ge0,\qquad
\|Y(B)\|\le C\rho,\qquad |\Delta V|\le C\rho^2,
\tag{4}
$$

where \(a>0\). For a ground vector \(\phi\), a truncated weighted energy identity for \(H\phi=0\) gives

$$
\|\rho^s\nabla\phi\|+\|\rho^s\kappa\phi\|
\le C_s\left(\|\rho^{s+1/2}\phi\|+\|\rho^{s-1}\phi\|\right),
\qquad 0\le s<2.
\tag{5}
$$

The truncation is a smooth radial weight with a bounded logarithmic derivative. The commutator terms are bounded by its first derivative; monotone approximation gives (5). The positive quartic term is retained, while the Yukawa term is paid by \(C\rho\).

Ordinary second derivatives follow from the scalar-potential identity

$$
a^2\|\Delta g\|^2+\|Vg\|^2
+2a\|\sqrt V\,\nabla g\|^2
=\|Pg\|^2+a\langle g,\Delta V\,g\rangle.
\tag{6}
$$

Apply (6) to \(g=\chi_T\rho^s\phi\). Since \(P\phi=-Y\phi\), its right side is bounded using (5), \(\|Y\|\le C\rho\), and the moment \(\rho^{s+1}\phi\). Letting the radial truncation tend to one proves, for \(s<3/2\),

$$
\rho^s\nabla^2\phi,\quad \rho^sV\phi,\quad
\rho^s\kappa\nabla\phi\in L^2.
\tag{7}
$$

In particular \(\rho\nabla^2\phi\in L^2\) uses only the available second moment. Equations (5)–(7) are statements about an ordinary elliptic differential expression. They never apply a physical supercharge-square identity to the generally noninvariant vector \(\partial\phi\).

For \(\psi=A_{\rm raw}\phi\), retain the actual finite expansion

$$
A_{\rm raw}=\sum_jT_jd_jT_j^*+\mathcal B,
\tag{8}
$$

where \(\mathcal B\) contains the lifted lower-rank ground corrections. It cannot be discarded. On a physical annulus of radius \(R\), a derivative of the output kernel \(T_j\) costs at most \(C\sqrt R\); a derivative in retained variables can instead pass to its coefficient. The first two retained derivatives of \(T_j^*\phi\) are bounded by the corresponding ambient derivatives of \(\phi\) through order two. Every inner scale has its fixed positive onset, so the slow section and coordinate jets introduce no additional growing power. The center coefficient of \(d_j\) is at most \(CR\).

The actual component estimate, recursive homogeneous generator (17), has the improved ground form
\(\|\beta_Rd_jT_j^*\phi\|\le C\|\widetilde\beta_R\phi\|\):
apply it to a padded radial cutoff of \(\phi\), use \(Q\phi=0\), and use the \(R^{-1}\) cutoff derivative. The actual left cut embeddings supply the annular localization; discarded Gaussian tails satisfy the same weighted estimates. Differentiating the finite known kernels and summing the annuli therefore gives

$$
\left\|\nabla\sum_jT_jd_jT_j^*\phi\right\|
\le C\left(
\|\rho\nabla^2\phi\|+\|\rho\nabla\phi\|
+\|\rho\phi\|+\|\rho^{1/2}\phi\|
\right)<\infty.
\tag{9}
$$

For \(\mathcal B\), proceed by rank induction. If the lower-rank ground vectors and their raw-generator images are in \(H^1\), the corresponding finite-rank correction \(D_m\) has bounded \(\nabla D_m\). A derivative in an untouched spectator factor commutes with \(D_m\). The surrounding Gaussian kernels contribute at most \(C\sqrt R\), and the original left physical cutoffs restore their output cone. Thus its contribution is bounded by the already finite first derivative and \(\rho^{1/2}\) mass of \(\phi\), with fixed constants from the lower-rank finite factors. The recursion terminates at a trivial child. This proves (3) for the full expression (8).

## Actual kernel estimate

Let \(y\) be a retained ancestor free center and let \(r=r(y)\asymp\langle y\rangle\ge1\). Write \(Z\) for all accumulated spectator coordinates. On an ancestor annulus \(r\asymp R\), the actual coordinate change may move both the active matrix variable \(B\) and some coordinates in \(Z\). Coordinates outside the corresponding relative cone are fixed exactly.

After the exact leading coordinate and Clifford identification and the separate scalar-phase factorization, write the normalized overlap as \(U=1+E\). Ordinary slow partition weights remain outside it. A bounded padded extension equal to the identity outside the coordinate patch can be used in the following algebra; it agrees with the actual overlap wherever those weights occur. No isometry property of this extension is used.

For one finite kernel factor \(\chi\in\operatorname{span}\{\phi_\alpha,\psi_\alpha\}\), the actual two-end kernel calculus gives

$$
\boxed{
\|\eta_R E(\chi\otimes g)\|
\le C_\chi\left(
R^{-1}\|\eta_R^+g\|
+R^{-2}\|\eta_R^+\nabla_Zg\|
\right).
}
\tag{10}
$$

The same estimate holds after exchanging the two normalized endpoints, hence for \(E^*\). The constants can be summed over the fixed finite kernel expansion of \(D\).

Here is the direct estimate behind (10). The exterior pullback shifts the active and moving spectator coordinates by \(O(|Y_R|^2/R)\). Its outer Gaussian moment is \(O(R^{-2})\). The active shift is estimated by the fundamental theorem of calculus and \(\|\nabla\chi\|<\infty\); the spectator shift differentiates \(g\) in its actual displaced argument. The frame, half-density, and differentiated endpoint sections have outer fast norm \(O(R^{-3/2})\). If an additional normalized inner extraction is present, its displaced amplitude contributes \(O(R^{-1}\ell^{-1/2})\), which is at most \(CR^{-1}\) because its onset is fixed. The inverse coordinate change has the same bounds. The finite chart derivatives and their Jacobians are bounded on the interpolation used in this calculation, and the outer Gaussian tail pays the complement of the smaller interpolation patch. No derivative of an unknown test vector is used.

Estimate (10) is not an unrestricted operator-norm estimate on \(\Pi\otimes1\). In particular a small spectator translation need not be small on all of its \(L^2\) inputs. The displayed spectator derivative is retained.

The row estimate on an explicitly upper-filtered known image \(W_j\) is also available directly:

$$
\|\eta_R E^*W_jv\|
\le CR^{-1}b_R(W_jv),
\qquad
\sum_Rb_R(W_jv)^2\le C(1+L)^{2M}\|v\|^2.
\tag{11}
$$

It follows from the same kernel calculation, now placing all displacement derivatives on the known image. The local kinetic estimate gives the \(O(\sqrt R)\) ordinary derivative cost; multiplied by \(R^{-2}\) it is smaller than \(R^{-1}\). The controls \(b_R\) include a fixed padded support and the normalized first derivative \(R^{-1/2}\nabla W_jv\). The per-node total-energy filters in ground-path transport supply their square sum.

The same first-derivative kernel calculation gives

$$
\sum_R\left(
\|\eta_R U^*W_jv\|^2
+R^{-1}\|\eta_R\nabla_Z(U^*W_jv)\|^2
\right)
\le C(1+L)^{2M}\|v\|^2.
\tag{12}
$$

This does not assert that \(U^*W_jv\) remains in an upper spectral band. It is a direct first-derivative bound on its known kernel. The untouched spectator factors stay complete. The annuli in (10)–(12) use the ancestor center \(y\), so \(D\) commutes with their cutoffs; its active output is never assigned a compact cone support.

## Ordered correction

The relevant exact comparison is

$$
\boxed{
UDU^*-D=E D U^*+D E^*.
}
\tag{13}
$$

It requires neither a second generator derivative of a ground vector nor a commutator of \(U\) with the whole unbounded child generator.

Expand the finite kernel of \(D\) only inside the first term. The coefficient functions in \(D U^*W_jv\) are obtained by contracting its active variable against one of the fixed \(\phi_\alpha,\psi_\alpha\). Their spectator derivatives therefore act on \(U^*W_jv\), in that order. Equations (10) and (12) prove

$$
\|r\,E D U^*W_j\|\le C(1+L)^M.
\tag{14}
$$

For the second term use (11), followed by the ordinary bounded finite-rank operator \(D\). Since \(D\) acts only on \(B\), it commutes with \(r(y)\), giving

$$
\|r\,D E^*W_j\|\le C(1+L)^M.
\tag{15}
$$

The factor \(r\) in these formulas is the actual ancestor coordinate multiplier. It has not been frozen as a numerical parameter or commuted through the pullback. Comparable input and output annuli follow from the actual coordinate estimate.

Let \(K=H_m+H_{\rm sp}\), \(\Sigma=K^{1/2}\), with \(H_{\rm sp}\ge T_y\). The ancestor free-center Hardy inequality gives \(\|\Sigma^{-1}r^{-1}\|\le C\). Combining it with (13)–(15) gives the required ordered known-image bound

$$
\boxed{
\|\Sigma^{-1}(UDU^*-D)W_j\|
\le C(1+L)^M.
}
\tag{16}
$$

Adjunction gives
\(\|W_j^*(UDU^*-D)\Sigma^{-1}\|\le C(1+L)^M\)
in exactly that order. When the actual scalar phase \(\sigma\) is restored, the coordinate part is
\(\sigma(UDU^*-D)\sigma^*\).
Its multipliers commute with \(r\), and their finite local derivatives preserve the known-image controls. The remaining scalar difference \(\sigma D\sigma^*-D\) is the scalar finite-ground block already controlled in ground-path transport. A coordinate-independent leading symmetry can likewise be restored when it commutes with \(D\); mere preservation of the ground subspace would not suffice.

Physical upper filters remain in their original positions, as in ground-path transport (22), and the ancestor homogeneous identifications multiply the resulting bounded representative in their original order. No artificial homogeneous estimate is assigned to an isolated \(\Pi_m\) summand of an extraction path.

## Scope

Equations (3), (10), and (13)–(16) close the non-scalar coordinate and frame comparison of the actual finite ground correction on the filtered primitive images. They retain the spectator displacement that prevents a general unrestricted version of ground-path transport (34). The proof needs only the existing ground moments through order two, ordinary weighted ellipticity, the actual finite geometric expansion with its lower-rank ground terms, and the already established kernel jets.

The per-node model-energy insertion family and the full ordered current assembly are separate from this finite-ground calculation. No additional limiting absorption theorem is asserted here.
