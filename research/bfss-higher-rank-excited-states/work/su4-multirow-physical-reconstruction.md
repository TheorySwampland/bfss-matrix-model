# SU(4) multirow physical reconstruction

Date: 2026-10-23. Batch: 093. Status: the original complete old fields and exterior dressings admit one exact multirow physical reconstruction identity, without imposing \(\beta_j=q_j^\sharp\xi\). The natural source transformation uses the full old pencil residual and the entire dressed physical field. Its remaining discrepancy, every cross Gram, independent old sibling, and both global residuals are explicit. The source penalty and source-metric feedback combine into a single physical reference equation. This cancellation does not give positive weight to the summed current or its remaining source discrepancy. The unit [entry](../ENTRY.md) was reread in full, together with the updated current result in [status](../STATUS.md). These deductions await independent review.

## Complete old field and original dressing

For each participating original old sibling \(j\), keep
\[
L_j=H_{3,j}+T_{y_j},\qquad
K_j=L_j+C_jC_j^*,\qquad
C_j=(\sqrt{\gamma_j}I_{3,j},B_{3,j}).
\]
Its actual massive/probe coefficient and full reconstruction satisfy
\[
\begin{aligned}
\beta_j&=A_{3,j}t_j,\qquad
U_j=G_{K_j}(z)C_j\beta_j=u_{0,j}+v_{\mathrm f,j},\\
r_j&:=r_{\mathrm o,j}
=\beta_j-C_j^*U_j
=A_{3,j}^{-1}\mathcal L_{3,j}t_j,\\
(L_j-z)U_j&=C_jr_j.
\end{aligned}
\tag{1}
\]
The regular old field \(u_{0,j}\) and its massive correction \(v_{\mathrm f,j}\) are both retained. In particular a cancellation between them is already included in \(U_j\).

Use the literal complete-child exterior dressing from [deep child return source](su4-deep-child-return-source.md):
\[
(H_4-z)D_j(z)=I_j(L_j-z)+F_j(z),\qquad
Aq_j=I_jC_j+\mathcal E_j.
\tag{2}
\]
The source \(F_j\) includes its genuine-fast term and its original scalar current:
\[
F_j=F_{\mathrm{fast},j}+J_{0,j}[L_j,\chi_j].
\tag{3}
\]
All other original collar and gate companions belong to the indicated original source. The exact-column case has \(\mathcal E_j=0\); a surviving original source-inclusion discrepancy remains \(\mathcal E_j\). No cut Gram is replaced by the identity.

Every factor in (1)–(3) keeps its admitted shifted-energy chart. The index set is the actual finite collection of source columns being assembled, with its existing incidence weights. A source family outside this collection remains in the original global coordinate and in the discrepancy defined below; it is not silently removed.

## Natural full source transformation

Define the complete assembled old physical field, its source input, and its full source by
\[
v=\sum_jD_jU_j,\qquad
a=\sum_jq_jr_j,\qquad
\Phi_{\mathrm o}=\sum_jF_jU_j,\qquad
\mathcal B_{\mathrm o}=\sum_j\mathcal E_jr_j.
\tag{4}
\]
They contain all cross-channel interactions through the same physical Hilbert space. In particular \(v\) is not a list of independently normalized physical rows.

The actual source-transformation discrepancy is
\[
\boxed{\epsilon=\xi-a-A^*v.}
\tag{5}
\]
It is defined from the supplied old and global coordinates. It is not set to zero by global coherence.

At a nonreal parameter, (1) permits the equivalent original source transformation
\[
\begin{aligned}
\mathcal T_j(z)r_j
&=q_jr_j+A^*D_j(z)(L_j-z)^{-1}C_jr_j\\
&=q_jr_j+A^*D_jU_j,
\qquad
\xi=\sum_j\mathcal T_j(z)r_j+\epsilon.
\end{aligned}
\tag{6}
\]
This is the actual one-row transformation in [deep child return source](su4-deep-child-return-source.md), equations (14)–(15), assembled with every sibling and cross entry. Its input is the full old residual \(r_j\), not the massive coordinate \(\beta_j\).

For negatively weighted boundary data, the second expression in (6) is the one used: \(U_j\) is the supplied original same-side field in (1). Equation (6) does not assign an unrestricted boundary inverse \((L_j-E\mp i0)^{-1}C_j\) to every negative \(r_j\).

The original exterior dressing has the literal input support \(D_j=D_j\chi_{\mathrm p,j}\), with its admitted larger padding supported where \(\rho_{3,j}\le C\langle y_j\rangle\); see [deep child return source](su4-deep-child-return-source.md), after equation (21). The old regular field has its supplied outer graph, but the massive correction initially has only its actual total-radius graph:
\[
\|v_{\mathrm f,j}\|_{\mathcal D_{j,-1}^{\mathrm{total}}}
\le C\|f_{\mathrm o,j}\|_{L^2_{-1}(x_j,y_j)}.
\]
On the support of \(\chi_{\mathrm p,j}\), the total product radius and outer radius are comparable. The original smooth padding and its bounded charge commutators therefore give
\[
\|\chi_{\mathrm p,j}v_{\mathrm f,j}\|_{\mathcal V_{j,-1}^{\,y}}
\le C\|v_{\mathrm f,j}\|_{\mathcal D_{j,-1}^{\mathrm{total}}}.
\]
Applying \(D_j\) only after that literal padding controls \(D_jv_{\mathrm f,j}\) in \(\mathcal D_{4,-1}\). No outer norm is assigned to the uncut \(v_{\mathrm f,j}\) or to \(U_j\).

The original exterior dressing bound, weighted source inclusions and source observation now give the completed-graph estimate
\[
\boxed{
\|v\|_{\mathcal D_{4,-1}}+\|\epsilon\|_{X_{-1}}
\le C\left(
\|\xi\|_{X_{-1}}
+\sum_j\bigl[
\|u_{0,j}\|_{\mathcal V_{j,-}^{\mathrm{mix},y}}
+\|f_{\mathrm o,j}\|_{L^2_{-1}(x_j,y_j)}
+\|r_j\|_{X_{j,-}^{\mathrm{mix}}}
\bigr]\right).
}
\tag{7}
\]
Here \(X_{-1}\) is only a weaker common bookkeeping norm for the original source. The original mixed cap norms are not replaced by it. The inclusion maps carry the same actual source transports and radius comparisons as before. Thus \(\epsilon\) is a genuine source coordinate on the supplied completed graph, with no unproved positive weight.

## Both global residuals

Keep the original inhomogeneous global fast completion and source metric:
\[
\begin{aligned}
V&=\mathcal D_Af+Q R_Q^A d\xi,\qquad
u=U_\chi^*V,\\
r_s&=\mathcal S_Af-jM_d^{-1}\xi,\\
r_a&=\xi-A^*u=M_d^{-1}(\xi-j^\sharp f).
\end{aligned}
\tag{8}
\]
The exact global equations are
\[
(H_4-z)u=Ar_a+I_{\mathrm{phys}}r_s,\qquad
(K_A-z)u=A\xi+I_{\mathrm{phys}}r_s,\qquad
K_A=H_4+AA^*.
\tag{9}
\]
The complete \(M_d\), all probe and source cross entries, and the physical retained forcing \(I_{\mathrm{phys}}=U_\chi^*\mathcal I\) remain.

The gapped auxiliary coherence correction is still
\[
(1-U_\chi U_\chi^*)V
=(H_\perp-z)^{-1}(1-U_\chi U_\chi^*)\mathcal I r_s.
\]
This controls the original global row incidence. It does not identify the independently assembled old field \(v\) with \(u\), nor force \(\epsilon=0\).

## Whole physical cancellation

Apply (2) to the actual fields in (1) before summing:
\[
(H_4-z)D_jU_j
=I_jC_jr_j+F_jU_j
=Aq_jr_j-\mathcal E_jr_j+F_jU_j.
\]
Consequently
\[
(H_4-z)v=Aa+\Phi_{\mathrm o}-\mathcal B_{\mathrm o}.
\tag{10}
\]
Adding the full original penalty gives
\[
(K_A-z)v
=A(a+A^*v)+\Phi_{\mathrm o}-\mathcal B_{\mathrm o}
=A(\xi-\epsilon)+\Phi_{\mathrm o}-\mathcal B_{\mathrm o}.
\]
Subtract the second equation in (9). With \(w=v-u\),
\[
\boxed{
(K_A-z)w
=\Phi_{\mathrm o}-\mathcal B_{\mathrm o}
-A\epsilon-I_{\mathrm{phys}}r_s.
}
\tag{11}
\]
The first global source constraint also becomes
\[
\boxed{r_a=a+\epsilon+A^*w.}
\tag{12}
\]
Equations (11)–(12) retain both residual legs. The absence of \(r_a\) as an additional summand in (11) is precisely the source-constraint cancellation (12), not deletion of that residual.

At a nonreal parameter, the single physical reference therefore gives the exact full reconstruction
\[
\boxed{
u=v-R_A(z)
\left(\Phi_{\mathrm o}-\mathcal B_{\mathrm o}
-A\epsilon-I_{\mathrm{phys}}r_s\right).
}
\tag{13}
\]
There is no independently chosen physical inverse for each old sibling.

The cancellation uses \(A^*v\) before any source or row projection. It includes every off-diagonal source Gram and the physical overlaps of different \(D_jU_j\). Keeping only the same-row part of \(A^*D_j\), or replacing \(M_d\) by one in (8), would not give (11).

## Independent coordinate discrepancy

The source differences studied in the preceding batch remain
\[
d_j=\beta_j-q_j^\sharp\xi.
\]
Substitute (1), (4), and (5), and reflect the actual source inclusion:
\[
q_j^\sharp A^*=C_j^*I_j^\sharp+\mathcal E_j^\sharp.
\]
One obtains the exact multirow relation
\[
\boxed{\begin{aligned}
d_j
={}&r_j-\sum_iq_j^\sharp q_i\,r_i\\
&+C_j^*\left(U_j-\sum_iI_j^\sharp D_iU_i\right)
-\mathcal E_j^\sharp v-q_j^\sharp\epsilon.
\end{aligned}}
\tag{14}
\]
Every source cross Gram \(q_j^\sharp q_i\) and every physical mixed Gram \(I_j^\sharp D_i\) remains in its original order. Even in the exact-inclusion case \(\mathcal E_j=0\), equation (14) is generally nonzero. In particular the natural transformed matching \(\epsilon=0\), if it is actually supplied, still does not imply \(d_j=0\).

Combining (12) with (14) recovers
\[
d_j=r_j-q_j^\sharp r_a
+C_j^*(U_j-I_j^\sharp u)-\mathcal E_j^\sharp u,
\tag{15}
\]
but (14) gives the additional full-reconstruction content: it resolves that discrepancy into the complete source Gram, actual old sibling incidence against the assembled field \(v\), and the one remaining global source discrepancy \(\epsilon\).

Thus the conditional \(d_j=0\) calculation of [matched source current remainder](su4-matched-source-current-remainder.md) does not describe arbitrary actual transformed old coordinates. Its reflected double-current blocks may occur in a chosen elimination, but they cannot be treated as independent signed contributions to the full physical source while omitting the feedback terms in (14). Equations (11)–(13) give their exact unsplit physical reconstruction. They make no claim that every quadratic term in a separate Schur congruence vanishes.

## Original cap placement and current

For each old product, retain its own exact cap resolution
\[
\kappa_{j,0}^2+\kappa_{j,1}^2=1.
\]
Since these caps commute with that product, its original \(C_j\) and the full old pencil, the identities may be decomposed exactly as
\[
\begin{aligned}
v&=\sum_{j,\ell}D_j\kappa_{j,\ell}^2U_j,\\
a&=\sum_{j,\ell}q_j\kappa_{j,\ell}^2r_j,\\
\Phi_{\mathrm o}&=\sum_{j,\ell}F_j\kappa_{j,\ell}^2U_j.
\end{aligned}
\tag{16}
\]
No cap is moved through \(D_j\), \(F_j\), \(q_j\), a physical cutoff, or a different sibling's Jacobi map. Their critical and regular weights stay assigned to the entire original fiber. Every point branch, ground state and finite probe is included.

The full source in (4) contains both pieces of the old reconstruction:
\[
F_jU_j=F_ju_{0,j}+F_jv_{\mathrm f,j}.
\tag{17}
\]
Accordingly a large current of one regular old component is not, by itself, a counterexample to the complete reconstruction (13). Its massive companion and all other original rows must be retained.

The already established exterior fast source contributes its known gained term to \(\Phi_{\mathrm o}\). The scalar-current contribution remains literally
\[
\sum_{j,\ell}
J_{0,j}[L_j,\chi_j]\kappa_{j,\ell}^2U_j.
\]
The source identity (11) does not estimate this sum. In particular it does not give positive placement of \(A\epsilon\) from (7), or assign the old fields the cone support of their sources. The unpenalized retained ground/continuum current remains part of the original physical problem.

## Boundary and remaining obligation

All equations first hold on the original nonreal graph cores. The maps \(D_j\), actual source inclusions and observations pass (4)–(7), (12), and (14) to the admitted completed old/global graphs. The differential equations pass in the corresponding form-distribution sense.

If the whole combined forcing in (11) has the admitted positive physical source placement and the original same-side convergence, the established strict physical reference gives the boundary of (13). Without that placement, the equation records the already supplied selected pair \((w,(K_A-z)w)\); it is not a new boundary domain for its separately written summands. In particular no positive residual or source-moment claim follows from the algebra.

The new result is the complete multirow cancellation (11)–(13), with the actual independent-source relation (14). It uses the natural original transformed source, rather than imposing the extra \(d_j=0\) equality. It separates a legitimate negative-graph source discrepancy from the current estimate that is still needed, while preserving the full \(M_d\), both residuals, every original cap, source cross entry, probe and collar.
