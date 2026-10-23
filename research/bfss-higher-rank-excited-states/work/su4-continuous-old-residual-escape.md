# SU(4) continuous old residual escape

Date: 2026-10-23. Batch: 090. Status: an exact residual-first construction disproves continuous positive old-residual placement from the supplied negative completed graph. Genuine nonreal families satisfy the full old pencil, original massive/probe reconstruction, and global source matching identity. Their negative graphs, including the regular old response after subtraction of its massive correction, tend to zero while their positive old-residual norms diverge. For a nonempty original proper opening, a nonzero continuous \(H_3\) component of the physical residual follows from the unchanged cut Gram and dressed-column form bound. No SU(3) eigenstate is assumed to exist. This is a residual continuity obstruction, not a nonzero homogeneous continuous field or failure of a subsequent neck-current gain. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Exact residual-first identity

Keep the complete original source and products:
\[
H=H_3,\qquad C=C_3=(\sqrt\gamma I_3,B_3),\qquad
h=H+CC^*,\qquad L=H+T_y,\qquad K=h+T_y.
\tag{1}
\]
For a nonreal \(z\) and an actual source Hilbert vector \(r\), put
\[
U=(L-z)^{-1}Cr,\qquad \beta=r+C^*U.
\tag{2}
\]
Then \((K-z)U=(L-z)U+CC^*U=C\beta\), so
\[
\boxed{
U=(K-z)^{-1}C\beta,\qquad
M_{3,y}(z)\beta=\beta-C^*U=r.
}
\tag{3}
\]
This uses the complete original nonreal resolvent. It does not choose a boundary inverse for an individual row or invert a probe block.

Use the original massive normalization and columns:
\[
\begin{aligned}
A_3(z)&=\operatorname{diag}(\mathsf D(z)^{1/2},1),
&\mathsf D(z)&=E_{\mathscr E}+T_x+T_y+\gamma-z,\\
t=(f_{\mathrm o},c)&=A_3(z)^{-1}\beta,
&v_{\mathrm f}&=\sqrt\gamma P_{3,y}(z)f_{\mathrm o},\\
u_0&=U-v_{\mathrm f},
&r_0&=B_3c-\sqrt\gamma F_{3,y}(z)f_{\mathrm o}.
\end{aligned}
\tag{4}
\]
The exact source identities in [complete child Schur lift](su4-complete-child-schur-lift.md) give
\[
\boxed{
u_0=G_K(z)r_0,\qquad
A_3(z)^{-1}\mathcal L_{3,y}(z)t=r.
}
\tag{5}
\]
Every proper, probe, collar Gram and cross entry remains. The subtraction defining the regular old response \(u_0\) is made before taking a norm or limit.

## Actual continuous source visibility

Assume the original proper opening is nonempty. This is a condition on the existing source, not a new \(H_3\) point-spectrum assumption. There is a smooth compact proper source vector \(a_*\), with every other proper and probe coordinate zero, such that
\[
\Gamma_MCa_*\ne0,\qquad
\Gamma_M:=\mathbf1_{[0,M]}(H)Q_M
\tag{6}
\]
for some fixed finite \(M\). Here \(Q_M\) removes all actual \(H_3\) point projections in a slightly larger bounded band. Thus \(\Gamma_M\) is a continuous projection of the original \(H_3\), not the modified \(h_3\).

To prove (6), fix one admitted child parameter \(\lambda_*\). The exact cut Gram and physical form bound are
\[
I_3^*J_d(\lambda_*)=G_0,\qquad
J_d(\lambda_*):H^1_x\longrightarrow D((H+1)^{1/2}).
\tag{7}
\]
These are [smooth opening return elimination](smooth-opening-return-elimination.md), equations (4)–(5), with the original \(G_0=\chi_0^2\). The literal full-row Gram is retained when there are several openings.

Take normalized smooth slow packets \(a_R\) of fixed width translated down one original proper end, with one allowed original leaf and Clifford component. They are bounded and weakly null in \(H^1_x\), and their inner cut is eventually on its plateau. Hence
\[
\langle I_3a_R,J_d(\lambda_*)a_R\rangle
=\langle a_R,G_0a_R\rangle\longrightarrow1.
\tag{8}
\]
The original squared frame partition gives the same limit if a refinement is used; no extra frame coefficient or identity Gram is substituted.

Put \(v_R=J_d(\lambda_*)a_R\). These fields are weakly null in the physical Hilbert space and have uniformly bounded \(H\)-form norms by (7). The original point space below every fixed \(M\) is finite dimensional by [complete-band continuum localization](su3-complete-band-continuum-localization.md), equation (1). Its contribution to (8) tends to zero. The high-energy contribution satisfies
\[
\left|\langle I_3a_R,\mathbf1_{(M,\infty)}(H)v_R\rangle\right|
\le \|I_3\|M^{-1/2}\|H^{1/2}v_R\|.
\tag{9}
\]
First take \(M\) large enough that (9) is less than \(1/4\), then \(R\) large enough that the point contribution and error in (8) are each less than \(1/8\). The remaining pairing
\(\langle\Gamma_MI_3a_R,\Gamma_Mv_R\rangle\)
is nonzero. Freeze that actual compact packet as \(a_*\). Since the proper component of \(C\) is \(\sqrt\gamma I_3\), (6) follows.

In particular
\[
g:=\Gamma_MCa_*\ne0
\tag{10}
\]
belongs to the child form domain by its bounded spectral support. No scattering basis or modified-child atom moment enters the proof. If the original proper opening is empty, the residual construction below still applies to any nonzero source vector; continuous visibility for a particular probe-only column requires its own verification and is not inferred here.

## Original cap and shifted chart

Fix \(E\), one reference side, and a nonzero Schwartz function \(\psi\) with smooth compact Fourier support in an actual admitted outer-momentum set. Require
\[
E-\frac{|p_y|^2}{2}\in J_{\mathrm{old}}
\quad
(p_y\in\operatorname{supp}\widehat\psi),
\tag{11}
\]
with support inside a compact subset of the original shifted-energy chart for the massive and genuine-fast columns. The construction is on a nonempty admitted outer branch; it does not extend a local column estimate to another energy region.

Retain the original outer caps \(\kappa_0(T_y),\kappa_1(T_y)\), their squared partition, and weights \(b_0=1\), \(b_1=\sigma\), \(1/2<\sigma<1\). Each cap acts on the same complete proper/probe fiber. They need not be on a plateau over the support in (11). No cap is commuted through a physical neck or replaced by a newly chosen cap.

The actual negative source norm is given by these cap pieces with weights \(-b_j\). For the positive source space, its original quotient realization is
\[
r=\kappa_0r_0+\kappa_1r_1,\qquad
r_j\in X_{b_j},
\]
with the infimum of the corresponding square-sum norm over representations. The exact partition gives this same space when positive cap graphs are used. Since the original smooth caps preserve \(X_\sigma\) and \(X_1\subset X_\sigma\),
\[
\|r\|_{X_\sigma}\le C\|r\|_{X_+^{\mathrm{mix}}}.
\tag{12}
\]
This estimate follows for every quotient representation before taking the infimum. It does not replace the mixed norm by an unsplit positive norm.

## Actual nonreal family

Put
\[
\widetilde r(X_{\mathrm{src}},y)=a_*(X_{\mathrm{src}})\psi(y),
\qquad z_\eta=E\pm i\eta.
\tag{13}
\]
Apply (2)–(5) to this fixed residual for every \(0<\eta\le\eta_0\), obtaining
\(\widetilde U_\eta,\widetilde\beta_\eta,
\widetilde t_\eta,\widetilde v_{\mathrm f,\eta},
\widetilde u_{0,\eta}\).
For each nonzero \(\eta\), these have their unweighted source and physical graphs. The complete nonreal product resolvent maps the Hilbert forcing into its operator domain; actual extraction, the massive inverse and \(P_{3,y}\) give the graphs in (4). The source first graph follows from the actual \(C^*\) extraction in [old source graph completion](su4-old-source-graph-completion.md), equations (4)–(9). Constants may depend on \(\eta\).

Every operation above commutes with outer translations and preserves the outer Fourier support in (11). Consequently translation never changes the original shifted chart, and both caps remain in their original places.

For \(\tau_RF(y)=F(y-R\omega)\), one fixed unit vector \(\omega\), every unweighted complete product form vector satisfies
\[
\|\tau_RF\|_{\mathcal V^y_{-s}}\longrightarrow0
\quad(R\to\infty),\qquad s>0.
\tag{14}
\]
After writing \(x=y-R\omega\), the bounded weight \(\langle x+R\omega\rangle^{-s}\) tends pointwise to zero. Dominated convergence applies to \(F,H^{1/2}F,\nabla_yF\); the derivative of the weight is bounded and also tends to zero. This proves the actual graph statement, including the spectator derivative. It also applies to the source and source first graph. Negative total source weights are weaker than their outer counterparts. Applying (14) after each fixed cap controls the original mixed negative norms.

Choose \(\eta_n\downarrow0\) on the fixed side. For each \(n\), choose \(R_n\ge n\) large enough that the translated finitely many original fields and their negative graph norms are at most \(1/n\). Define each field at \(z_{\eta_n}\) by translating its corresponding tilded field, in particular
\[
r_n=\tau_{R_n}\widetilde r,\qquad
U_n=\tau_{R_n}\widetilde U_{\eta_n},\qquad
\beta_n=\tau_{R_n}\widetilde\beta_{\eta_n}.
\]
Then the full old residual and graphs obey
\[
\boxed{\begin{aligned}
r_{\mathrm o,n}=r_n&\longrightarrow0
&&\text{in }X_-^{\mathrm{mix}},\\
\beta_n,\ t_n&\longrightarrow0
&&\text{in their supplied negative source and first graphs},\\
U_n,\ v_{\mathrm f,n},\ u_{0,n}&\longrightarrow0
&&\text{in }\mathcal V_-^{y,\mathrm{mix}}.
\end{aligned}}
\tag{15}
\]
Every relation (3)–(5) remains exact. In particular, the regular response after its massive subtraction tends to zero in its actual outer graph.

## Positive residual divergence

For every fixed \(t>0\), the literal residual translates satisfy
\[
\boxed{
R_n^{-t}\|r_{\mathrm o,n}\|_{X_t}
\longrightarrow\|a_*\|\,\|\psi\|>0.
}
\tag{16}
\]
The proper component uses its original total source radius \(\langle x,y\rangle^t\). Compact support of \(a_*\), the Schwartz outer tail, and Peetre's inequality prove (16) by dominated convergence. Each residual has every fixed positive source weight, but the norms diverge. In particular, (12) with \(t=\sigma\) gives
\[
\|r_{\mathrm o,n}\|_{X_+^{\mathrm{mix}}}\longrightarrow\infty.
\]

Its original continuous-child part is
\[
\Gamma_MCr_{\mathrm o,n}=g\,\psi(y-R_n\omega).
\]
For every fixed \(t>0\),
\[
\boxed{
c_tR_n^t
\le\|\Gamma_MCr_{\mathrm o,n}\|_{\mathcal Y_t^y}
\le C_tR_n^t.
}
\tag{17}
\]
The upper bound is its positive weighted Hilbert estimate. For the lower bound, test against the same vector in the dual graph \(\mathcal V^y_{-t}\). The test norm is \(O(R_n^{-t})\), using the child form norm of \(g\) and Schwartz outer decay, while its pairing is the fixed positive number \(\|g\|^2\|\psi\|^2\). Thus the physical residual divergence has a nonzero continuous \(H_3\) component after removal of every original point branch in that band.

## Full matching and limitation

Set the actual global retained coordinate and source to \(f=\xi=0\). The unchanged global equations give
\[
u=\alpha=\eta_{\mathrm{inc}}=r_a=r_s=0
\]
with the full \(M_d\), source Gram and fast blocks. The literal source matching identity reduces to
\[
\beta_n=r_{\mathrm o,n}
+C^*(\Delta_{N,n}+v_{\mathrm f,n}),
\qquad \Delta_{N,n}=u_{0,n}.
\tag{18}
\]
It is exact at every nonreal parameter. All terms in the full matching identity multiplying the zero global variables vanish exactly. The complete source group of [coupled source Gram cancellation](su4-coupled-source-gram-cancellation.md), equation (11), is therefore \(Cr_{\mathrm o,n}\).

Equations (15)–(18) disprove a continuous positive-old-residual placement from the negative completed graph with these original equations, even when both global residuals vanish. This does not claim failure under an additional requirement that an old/global source discrepancy itself vanish. Such a requirement, for example a separately imposed equality of original old and global source coordinates, is outside this witness. The actual matching identity (18) alone imposes no such equality.

Positive-residual uniqueness remains valid: if \(r_{\mathrm o,n}\to0\) in \(X_+^{\mathrm{mix}}\), the complete product estimate forces \(U_n\to0\), as in [old homogeneous selection defect](su4-old-homogeneous-selection-defect.md), equation (17). The present family instead has (16). It does not construct a nonzero homogeneous continuous old field or establish failure of a comparable-neck current acting on \(\Delta_N\). The complementary [elliptic old continuous current](su4-elliptic-old-continuous-current.md) proves such a current gain on its actual elliptic outer cap. Any extension of that gain must use the relevant geometric or coupled equation estimate, rather than positive residual weight inferred from the negative completed graph.
