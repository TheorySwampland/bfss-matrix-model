# SU(4) coupled source Gram cancellation

Date: 2026-10-23. Batch: 088. Status: on the full original coupled source graph, the literal nonlocal source-inclusion and cut-Gram discrepancy cancels with the model penalty and the source part of the complete fast feedback. The reference contribution becomes the positive source \(-E_NAr_a\); the separate old unpenalized source \(C_3r_{\mathrm o}\) retains its supplied weight. The whole sum is positive only when that old residual has the required positive placement. The cancellation preserves every source cross entry and the full \(M_d\); it does not estimate the surviving kinetic coupling or identify old and global fields. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Complete original source block

Use the unchanged notation of [unpadded source constraint](su4-unpadded-source-constraint.md). In particular

$$
L_c=H_3+T_y,\qquad K_c=L_c+V_3,\qquad V_3=C_3C_3^*,
\qquad C_3=(C_{\mathrm p},B_3).
\tag{1}
$$

The original physical source is \(A\), its coherent row column is \(UA=a+d\), and
\[
a=PUA,\qquad d=QUA,\qquad B_A=B+ad^*.
\]
Every proper source, probe, original point branch, continuous child and gate remains. The coefficient \(B\) is the unpenalized global retained/fast kinetic block. It is not a finite probe.

Let the actual completed global field and its full fast coordinate be

$$
\begin{aligned}
V&=\mathcal D_Af+QR_Q^Ad\xi=f+h,\\
h&=QV=R_Q^A(d\xi-B_A^*f),\\
u&=U^*V,\qquad \eta=(1-C)V,\qquad C=UU^*.
\end{aligned}
\tag{2}
$$

This is the single original global inverse, with the complete source metric
\[
R_Q^Ad=R_{\mathrm f}dM_d^{-1},\qquad
M_d=1+d^*R_{\mathrm f}d.
\]
The physical fast field of [coupled fast source gain](su4-coupled-fast-source-gain.md) is \(g=QUu=h-Q\eta\). Neither summand in (2) is separately assigned the bound proved there for \(g\).

The full source constraint is exactly

$$
\boxed{
a^*f+d^*h=A^*u=\xi-r_a,\qquad
r_a=M_d^{-1}(\xi-j^\sharp f).
}
\tag{3}
$$

Indeed \((UA)^*V=A^*u\), including when \(\eta\ne0\), because the source column is coherent. This is the constraint used before estimating any of the nonlocal terms below.

## Literal inclusion discrepancy

Let \(\mathfrak J_c\) be the original complete-child coarse section into the retained row space. Put

$$
\widehat I_c=U^*\mathfrak J_c,\qquad
\alpha_c=\mathfrak J_c^*f,\qquad
\eta_c^{\mathrm r}=\mathfrak J_c^*\eta,\qquad
E_N=\pi_N\widehat I_c^*.
\tag{4}
$$

The complete physical cut, exact chart transports and zero extension are included in these maps. The outer neck \(\pi_N\) stays in its displayed slot.

Keep the actual old source inclusion and all its discrepancies:

$$
D_c=I_c-\widehat I_c,\qquad
\mathcal E_A=Aq-I_cC_3,\qquad
\mathcal D_N^{\mathrm{src}}
=\pi_N\widehat I_c^*A-C_3q^\sharp.
\tag{5}
$$

No equality \(I_c=\widehat I_c\), no vanishing of \(\mathcal E_A\), and no normalization of \(q^\sharp q\) is assumed. Reflected adjoints are used when a comparison column depends on the parameter.

The exact extraction and reflected inclusion identities are

$$
I_c^\sharp u=\alpha_c-\eta_c^{\mathrm r}+D_c^\sharp u,
\qquad
q^\sharp A^*u=C_3^*I_c^\sharp u+\mathcal E_A^\sharp u.
\tag{6}
$$

Write \(r_{\mathrm o}\) for the full old child-pencil residual. It is
\(A_3^{-1}\mathcal L_{3,y}t_{\mathrm o}\), with the old massive normalization and all proper–probe entries retained. The source graph needed to use it is the one completed in [old source graph completion](su4-old-source-graph-completion.md).

The literal inclusion/cut group in the right side of the original unpadded source equation is

$$
\begin{aligned}
\mathcal M_N={}&
C_3(r_{\mathrm o}-q^\sharp r_a)
+V_3\bigl[(\pi_N-1)\alpha_c
+\eta_c^{\mathrm r}-D_c^\sharp u\bigr]\\
&-C_3\mathcal E_A^\sharp u
-\mathcal D_N^{\mathrm{src}}\xi.
\end{aligned}
\tag{7}
$$

Substitute (5)–(6) and \(\xi-A^*u=r_a\) in this whole expression. The resulting equality is

$$
\boxed{
\mathcal M_N=C_3r_{\mathrm o}
+V_3\pi_N\alpha_c-\pi_N\widehat I_c^*A\xi.
}
\tag{8}
$$

For example the three terms involving \(I_c^\sharp u\), \(\mathcal E_A^\sharp u\), and \(q^\sharp A^*u\) combine by the second identity of (6). The \(\eta_c^{\mathrm r}\) and \(D_c^\sharp u\) terms use the first identity. Thus their disappearance in (8) is an exact cancellation; their individual operators have not been declared small.

## Complete feedback in the same slot

The original retained form difference contains the whole source penalty and fast return
\[
\mathfrak J_c^*aa^*f-V_3\alpha_c
-\mathfrak J_c^*B_AR_Q^AB_A^*f.
\]
The source comparison also contains \(T_c\xi=\mathfrak J_c^*B_AR_Q^Ad\xi\). Their two fast terms combine, in their actual order, to

$$
\mathfrak J_c^*B_Ah
=\mathfrak J_c^*Bh+\mathfrak J_c^*ad^*h.
\tag{9}
$$

The first term is the original kinetic coupling to the full fast field. The second is part of the nonlocal source block and cannot be discarded as a source cross entry.

Consequently the complete source-dependent contribution, including the literal penalty part of the neck current, is

$$
\begin{aligned}
\mathcal P_N:={}&\mathcal M_N
+\pi_N\mathfrak J_c^*a(a^*f+d^*h)\\
&-\pi_NV_3\alpha_c-[V_3,\pi_N]\alpha_c.
\end{aligned}
\tag{10}
$$

This is exactly the source part of the original unpadded equation after expanding \(B_A=B+ad^*\). The remaining term \(\pi_N\mathfrak J_c^*Bh\), the unpenalized retained kinetic form, and the explicit retained residual are unchanged.

Use (3) in (10). Since
\(\mathfrak J_c^*a=\widehat I_c^*A\), and
\(V_3\pi_N-\pi_NV_3=[V_3,\pi_N]\), one obtains

$$
\boxed{
\mathcal P_N=C_3r_{\mathrm o}-E_NAr_a.
}
\tag{11}
$$

In particular the cancellation has the literal order
\[
V_3\pi_N\alpha_c-\pi_NV_3\alpha_c
-[V_3,\pi_N]\alpha_c=0.
\]
The commutator has the minus sign inherited from the original \(-[K_c,\pi_N]\alpha_c\) current.

The nonlocal commutator is included exactly in this cancellation. Its separately proved two-weight estimate remains valid, but no such estimate is needed for the complete coupled sum (10). The proof uses neither a diagonal source Gram nor a polar replacement of the original section.

In particular \(M_d^{-1}\) has not been replaced by one. Its whole contribution appears through \(h\), \(r_a\), and (3). Omitting \(ad^*h\) would leave an actual source term. On the critical coupled graph, the known \(h=g+Q\eta\in\mathcal H_{1/2}\) places this omitted term only in the corresponding half-weight source Hilbert space by the ordinary source maps. The full cancellation (11) avoids requiring a stronger independent estimate of that term.

The identities are first on the original nonreal form cores. On the completed critical coupled graph, the entire group (7) is extended through (8), whose ordinary source columns act on the supplied negative Hilbert coordinates. The other terms in (10) have the same negative weighted Hilbert placement, with \(h\) in its actual fast graph. This specifies a common domain before (11) gives its improved combined placement. It does not assign an independent domain to every separated adjoint of a differently dressed comparison column.

## Positive source estimate

Let \(b>0\) be a fixed admitted source weight. The original column maps give
\[
C_3:X_b\to\mathcal H_b^{\mathrm{total}},
\qquad
A:X_b\to L_b^2(\mathscr H_4).
\]
The actual extraction \(E_N\) maps the latter positive Hilbert space into the complete coarse positive total Hilbert space and hence its outer-weighted space. The normalized section and actual cut compare physical and retained total radii; on this original outer cone they are also comparable with the spectator radius. No child spectral projection or modified-atom moment enters that statement.

Define the reference contribution by retaining the old source separately:

$$
\boxed{
\mathcal P_N^{\mathrm{ref}}
:=\mathcal P_N-C_3r_{\mathrm o}=-E_NAr_a,\qquad
\|\mathcal P_N^{\mathrm{ref}}\|_{\mathcal Y_b^y}
\le C_b\|r_a\|_{X_b}.
}
\tag{12}
$$

This is a positive norm estimate for the combined nonlocal reference mismatch on the full critical field domain; the right side has no negative field or source-coordinate norm. When \(r_{\mathrm o}\in X_b\) as well, its original column gives the additional bound
\[
\|\mathcal P_N\|_{\mathcal Y_b^y}
\le C_b\bigl(\|r_{\mathrm o}\|_{X_b}+\|r_a\|_{X_b}\bigr).
\]

For the critical coupled domain of the preceding batch, \(r_a\in X_\sigma\), \(\sigma\in(1/2,1)\), so (12) always gives this positive reference contribution. The old graph-completion theorem alone allows \(r_{\mathrm o}\in X_-^{\mathrm{mix}}\); that placement does not make \(C_3r_{\mathrm o}\) positive. If the full old residual is additionally in \(X_\sigma\), or in its positive original mixed source space, the complete group has the displayed positive bound. Throughout, \(f,\xi\) can remain at weight \(-1\).

The original global physical row synthesis \(\widehat I_c\) preserves the stated positive total source maps on the actual cut output. Its reference leg therefore satisfies

$$
\|\widehat I_c\mathcal P_N^{\mathrm{ref}}\|_{\mathcal Y_{4,b}}
\le C_b\|r_a\|_{X_b}.
\tag{13}
$$

If \(r_{\mathrm o}\in X_b\), the complete physical source has the bound obtained by adding \(C_b\|r_{\mathrm o}\|_{X_b}\). The same statements hold for the finite sum of original rows with their actual source incidence and Gram. Independent old siblings retain their own \(r_{\mathrm o,j}\); (11) does not identify their homogeneous fields.

The reference source converges strongly in (12)–(13) when \(r_a\) converges strongly in its stated norm, even if only weak convergence of the critical fields is known. The whole source has that conclusion when the old residual also converges in its required positive norm. This follows from the fixed bounded source maps after cancellation. No compactness of the unrestricted residual-to-source map is asserted.

For \(b=\sigma>1/2\), the established same-side strict physical reference can propagate (13). For a complete-product critical propagation, (12) supplies the weight-one source when the actual residuals have \(b=1\); weight \(\sigma<1\) is not relabeled as that critical endpoint. No boundary inverse is applied to an individual negatively weighted term of (7) or (10).

## Remaining principal term

The old/global field difference is still
\(\Delta_N=u_0-\pi_N\alpha_c\), and the complete physical extraction equation still retains its original unpenalized child operator. Equation (11) cancels the reference source mismatch only after all its original companions in (10) are included. It does not set \(\Delta_N\) to zero.

The remaining kinetic coupling is precisely
\[
\pi_N\mathfrak J_c^*Bh
=\pi_N\mathfrak J_c^*Bg
+\pi_N\mathfrak J_c^*BQ\eta,
\qquad
\eta=R_\perp(1-C)\mathcal I r_s.
\]
Both the physical fast field and the auxiliary retained residual stay in their known placements. The explicit \(-\pi_N\mathbf r_c\) and the remaining coherent kinetic terms are also retained. Their treatment is separate from the nonlocal source cancellation proved here.

The completed result is therefore the exact elimination of every inclusion/cut-Gram term from the combined reference source block, with the positive norm bound (12) and physical placement (13). The full \(M_d\), both global residuals, separate old unpenalized source, all gates and original spectral branches remain. No separate optical zero or independently selected row inverse is used.
