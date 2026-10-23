# SU(4) matched source current remainder

Date: 2026-10-23. Batch: 092. Status: imposing the literal old/global source-coordinate match removes the independent old residual from its comparison equation and restores the original modified child product on the left. The remaining forcing consists of both global residuals, the exact source-inclusion defect, and the physical extraction defect. The scalar-cut part of that last defect produces an explicit reflected double-current block in the physical source, with every original outer cap retained. Its nonreal imaginary part is positive before the original exterior padding and other assembly terms are combined, so the linear squared-partition identity alone does not annihilate this block. No full assembled-current estimate or noncancellation theorem for the whole \(\Phi\) is claimed. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Strong source-coordinate condition

For every independent old sibling \(j\), keep its original complete child product and source:
\[
L_j=H_{3,j}+T_{y_j},\qquad
K_j=L_j+C_jC_j^*,\qquad
G_j(z)=(K_j-z)^{-1},\qquad
C_j=(\sqrt{\gamma_j}I_{3,j},B_{3,j}).
\]
Let
\[
\beta_j=A_{3,j}t_j,\qquad
U_j=u_{0,j}+v_{\mathrm f,j}=G_jC_j\beta_j,\qquad
r_{\mathrm o,j}=\beta_j-C_j^*U_j.
\tag{1}
\]
All proper/probe cross entries, massive factors, physical cuts and original shifted-energy charts remain.

Use the actual old source inclusion \(q_j\) and physical source lift \(I_j\) from [unpadded source constraint](su4-unpadded-source-constraint.md), equation (11):
\[
E_j=I_j^\sharp,\qquad
\mathcal E_j=Aq_j-I_jC_j,\qquad
d_j=\beta_j-q_j^\sharp\xi.
\tag{2}
\]
The stronger matching condition considered here is
\[
\boxed{d_j=0\quad\text{for every participating old sibling}.}
\tag{3}
\]
Equation (3) is an additional source-coordinate constraint being tested; it is not inferred from the earlier identity expressing \(d_j\) in terms of fields and residuals. If the actual chosen matching prescribes a nonzero \(d_j\), the term \(C_jd_j\) remains in every formula below. No inverse of \(q_j^\sharp q_j\), no polar normalization and no replacement of \(\xi\) by \(M_d^{-1}\xi\) is made.

The global equations retain both original residuals:
\[
\begin{aligned}
r_a&=\xi-A^*u=M_d^{-1}(\xi-j^\sharp f),\\
r_s&=\mathcal S_Af-jM_d^{-1}\xi,\\
(H_4-z)u&=Ar_a+I_{\mathrm{phys}}r_s.
\end{aligned}
\tag{4}
\]
The exact \(M_d\), complete source Gram and full fast feedback are those of [global incidence residual](su4-global-incidence-residual.md). The last map is its original \(I_{\mathrm{phys}}=U^*\mathcal I\).

## Matched comparison equation

Set
\[
\Theta_j=U_j-E_ju,\qquad
\mathcal F_j=L_jE_j-E_jH_4,\qquad
\mathcal D_j=C_jq_j^\sharp-E_jA.
\tag{5}
\]
These are literal original maps on their padded form cores. In particular \(E_j\) is the source-lift extraction; it is not silently identified with a separately cut global coarse extraction.

Reflecting the source inclusion in (2) gives
\[
q_j^\sharp A^*=C_j^*E_j+\mathcal E_j^\sharp.
\]
Use this, \(\xi=A^*u+r_a\), and (1). The complete old residual is exactly
\[
\boxed{
r_{\mathrm o,j}
=d_j+q_j^\sharp r_a+\mathcal E_j^\sharp u-C_j^*\Theta_j.
}
\tag{6}
\]
Since \((L_j-z)U_j=C_jr_{\mathrm o,j}\), applying \(L_j-z\) to (5) and using (4) yields
\[
\boxed{
(K_j-z)\Theta_j
=C_jd_j+\mathcal D_jr_a-E_jI_{\mathrm{phys}}r_s
+C_j\mathcal E_j^\sharp u-\mathcal F_ju.
}
\tag{7}
\]
Thus the original modified \(K_j\) reappears after actual coordinate matching. This is not a new massive gap assigned to a child complement: it is the same \(K_j\) that already defines the old selected response.

Under (3), the independent old source has disappeared from (7). For an exact original inclusion \(Aq_j=I_jC_j\), which is the exact-column case in [deep child return source](su4-deep-child-return-source.md), equation (2), the remaining equation is
\[
\boxed{
(K_j-z)\Theta_j
=\mathcal D_jr_a-E_jI_{\mathrm{phys}}r_s-\mathcal F_ju.
}
\tag{8}
\]
Both residual legs remain. If an original recut or differently dressed inclusion has \(\mathcal E_j\ne0\), its displayed contribution in (7) must be retained.

The ordinary original column and padded extraction bounds give, for every admitted positive weight \(b\),
\[
\|\mathcal D_jr_a-E_jI_{\mathrm{phys}}r_s\|_{\mathcal Y_{j,b}^{\,y}}
\le C_b\bigl(\|r_a\|_{X_b}+\|r_s\|_{\mathscr Y_b}\bigr).
\tag{9}
\]
The source inclusion preserves the actual positive source norm. The source lift has its original outer cone, where the physical total radius controls the retained outer radius; its form-dual mapping follows from the actual padded form inclusion. At a critical product endpoint \(b=1\) is still required. A global residual supplied only at \(b=\sigma<1\) is not relabeled as weight one.

At nonreal \(z\), the right side of (7) has the unique original resolvent realization \(G_j(z)\) giving \(\Theta_j\). At a boundary this statement is only the inherited same-side realization of the entire original family. It does not authorize applying independent boundary inverses to \(\mathcal F_ju\) or the other individual negative terms.

## Actual regular mismatch in the current

Let the original global coarse extraction be
\[
E_{N,j}=\pi_{N,j}\widehat I_j^*,\qquad
h_{N,j}=\pi_{N,j}\eta_j^{\mathrm r},\qquad
\eta=(H_\perp-z)^{-1}(1-C)\mathcal I r_s.
\]
The regular old/global difference is exactly
\[
\boxed{
\Delta_{N,j}
=u_{0,j}-\pi_{N,j}\alpha_j
=\Theta_j+(E_j-E_{N,j})u-v_{\mathrm f,j}-h_{N,j}.
}
\tag{10}
\]
This retains the massive subtraction and the gapped incoherence correction. No conclusion about \(U_j\) is substituted for one about \(u_{0,j}\).

Consequently each actual old mismatch current retains its original order:
\[
J_{\mathrm o,j}[L_j,\chi_j]Q_jm_j(T_{y_j})
\left\{\Theta_j+(E_j-E_{N,j})u-v_{\mathrm f,j}-h_{N,j}\right\}.
\tag{11}
\]
Here \(Q_j\) is whichever original point-complement placement that entry already has; take \(Q_j=1\) for the complete-child entry. The original cap \(m_j\), its admitted chart factor if present, the original scalar cutoff and the physical embedding stay in their actual slots. In particular \(Q_j\) is not commuted through \(G_j\), and no cap is moved through \(E_j\), \(E_{N,j}\), or \(\chi_j\).

Equations (7) and (10) reorganize the source-moment/contact terms of [on-shell source moment current](su4-on-shell-source-moment-current.md) without differentiating \(\xi\), the matching condition, or a weakly convergent family. Under the stronger match, those source moments are no longer independent old forcing. The physical extraction defect \(\mathcal F_ju\), with its original current below, remains.

## Literal scalar-cut source

Factor one original physical scalar source cut in its actual order:
\[
I_j=\lambda_j\overline I_j,\qquad
E_j=\overline I_j^\sharp\lambda_j,
\]
where \(\overline I_j\) includes the unchanged section, density, frame transports and other gates on a larger admitted padding. The scalar \(\lambda_j\) is the original cut, not a newly recut source. Define
\[
\overline{\mathcal F}_j
=L_j\overline I_j^\sharp-\overline I_j^\sharp H_4.
\]
The exact form identity is
\[
\boxed{
\mathcal F_j
=\overline{\mathcal F}_j\lambda_j
+\overline I_j^\sharp[H_4,\lambda_j].
}
\tag{12}
\]
It keeps the complete section defect as well as the scalar-cut current.

Therefore the \(\Theta_j\) part of (11), under exact matching and exact source inclusion, contains the literal ordered contribution
\[
\boxed{
-J_{\mathrm o,j}[L_j,\chi_j]Q_jm_jG_j
\,\overline I_j^\sharp[H_4,\lambda_j]u.
}
\tag{13}
\]
The section-defect companion
\(-J_{\mathrm o,j}[L_j,\chi_j]Q_jm_jG_j
\overline{\mathcal F}_j\lambda_ju\)
and both residual responses from (8) remain alongside it. Equation (13) is first a nonreal identity inside that complete group. No separate positive placement of its intermediate source or selected inverse is asserted.

On the padded region where the scalar cut varies, its physical current is
\[
[H_4,\lambda_j]
=-d\lambda_j\cdot\nabla-\tfrac12\Delta\lambda_j.
\]
It acts on the actual physical \(u\). The current's charge-form realization is used; this coordinate expression does not bound an unrestricted retained ordinary derivative by a Hilbert norm.

## Reflected physical current block

The same cut source has a particularly transparent exact reflected entry. For a fixed original physical section, put
\[
T_j=[H_4,\lambda_j]\overline I_j.
\]
Then
\[
\overline I_j^*[H_4,\lambda_j]=-T_j^*.
\]
The cut-forced part of \(\Theta_j\) is consequently \(G_jT_j^*u\). Applying the corresponding literal physical output current \(T_j\) produces
\[
\boxed{\mathcal B_j(z)=T_jG_j(z)T_j^*.}
\tag{14}
\]
This is an actual reflected source/current block. The original exterior scalar padding or ordered row multiplier, if present in the assembled \(\Phi\), remains on the outside of (14); it is not removed to infer a sign for that entire source. A parameter-dependent comparison section requires its reflected adjoint and carries its own original companions; the positivity statement below concerns the fixed original section.

Retain the full original outer cap resolution
\(\kappa_{j,0}^2+\kappa_{j,1}^2=1\).
These caps commute with \(G_j\), since they act on its genuine spectator kinetic variable. Without commuting any cap through \(T_j\),
\[
\boxed{
\mathcal B_j
=\sum_{\ell=0}^1
T_j\kappa_{j,\ell}G_j\kappa_{j,\ell}T_j^*.
}
\tag{15}
\]
Each factor remains on the same complete child fiber, including proper coordinates, finite probes, original point branches and continuous child. A chart localization restricts the corresponding term only on its own admitted support; its complementary term must remain in the full decomposition.

For \(z=E+i\eta\), \(\eta>0\), and an actual physical form-core test \(v\), the nonreal resolvent identity gives
\[
\boxed{
\operatorname{Im}
\langle v,T_j\kappa_{j,\ell}G_j
\kappa_{j,\ell}T_j^*v\rangle
=\eta\|G_j\kappa_{j,\ell}T_j^*v\|^2.
}
\tag{16}
\]
The formula is valid for its form-source input by the nonreal form-resolvent realization. On the lower side the sign reverses. No boundary radiation or optical-zero assertion follows by dropping the factor \(\eta\).

In particular, a nonzero cut-current source gives a nonzero reflected block at a nonreal parameter. The scalar partition identity \(\sum_j\lambda_j\,d\lambda_j=0\) cancels a common coherent linear current. It does not by itself cancel the quadratic expression (14) or its full cap resolution (15). This distinction remains true before any boundary estimate is attempted. It is not a proof that the whole assembled \(\Phi\), including its other kinetic connection, massive, source-inclusion and padding terms, has a nonzero remainder.

For an already projected entry such as (13), the original \(Q_j\) remains after propagation. It need not commute with \(G_j\), and (16) is not asserted for that nonsymmetric projected entry. The complete-child block (14) is precisely why no original branch was discarded in obtaining (15)–(16).

## Sibling and domain conclusion

All old siblings share the same global \(\xi,u,r_a,r_s\), but retain their separate \(q_j,I_j,C_j,G_j,\lambda_j\), caps and massive corrections. Matching each \(\beta_j=q_j^\sharp\xi\) does not identify these operators or their response fields. The coherent physical current cancellation may be applied only after restoring the original row synthesis and its squared partition. The terms (12)–(13) are not erased by using that cancellation separately on each sibling.

The strengthened matching does remove the independent old residual and its arbitrary source moment from the comparison equation: its precise replacement is (7), or (8) for an exact original source inclusion. The surviving physical source is the full extraction defect, whose scalar-cut part is (13). Its reflected source/current entry is the explicit block (14) with the original cap decomposition (15). The complementary [on-shell positive leaf current](su4-on-shell-positive-leaf-current.md) bounds the actual intrinsic positive-leaf image of the regular old field while keeping its retained complement explicit. Controlling the remaining reflected block, section defect, exterior padding and retained massive term in (10) still requires their full original assembly.

These identities preserve \(M_d\), both global residuals, the full old pencil and every branch. They neither repeat the negative-to-positive residual counterexample nor assign a boundary inverse to its old residual. They identify a concrete physical term remaining under the stronger source-coordinate condition, while leaving the final on-shell assembled-current estimate open.
