# SU(3) numerical inner core budget

Date: 2026-10-23. Batch: 079. This note evaluates the physical inner-cutoff contribution, its actual inverse feedback, and the finite row and dyadic extension terms in the degree-four current construction. A sufficient first physical observation ball is \(\bar\rho\le16R\). The inverse outputs are not assigned the support of their inputs. The research [entry](../ENTRY.md) was read fully.

The numerical inputs are the [physical cover](su3-numerical-physical-cover.md), [actual eigenstate bulk equation](su3-numerical-eigenstate-bulk.md), [regular charge graph](su3-numerical-regular-charge-graph.md), [rank-two dyadic extension](su2-numerical-dyadic-extension.md), and [projection and row current](su3-numerical-projection-transition-current.md). The current dual norm is the established \(D<2^{31}\). These inputs are used as stated; no earlier validation is rerun.

## Fixed scale and physical input

Write \(\bar\rho=(1+|X|^2)^{1/2}\), let \(0<E\le M\), and use the exact charge-sign components and normalized charge orbit. The zero-energy version uses a single common-kernel vector in place of that normalized orbit. Put
\[
R\ge R_{\mathrm{ad}}(M):=2^{800}(1+M),\qquad
\delta_*=2^{-54},\qquad
\ell\ge2^{-60}R.
\tag{1}
\]
Here \(R\) is the physical radial onset and \(\ell\) is any active local scale used in a core packet. The last inequality permits all outer dyadic padding and the protected refinement ratio. At \(\delta_*\), the regular coefficient is \(C_{\delta_*}=2^{688}\). Thus (1) places every local scale above the \(2^{708}\) geometric and charge onset, above \(2C_{\delta_*}\), and above the regular energy-shift onset \(64M/\delta_*\). The stronger current onsets in the projection note are included as well.

Replace the physical cover's selected radial onset \(R_0\) by \(R\), retaining its explicit switch \(H\). Its radial factors are
\[
s_R=\sin\!\left(\frac\pi2H(\bar\rho/R-1)\right),\qquad
c_R=\cos\!\left(\frac\pi2H(\bar\rho/R-1)\right).
\tag{2}
\]
Their collective radial gradient square is at most \(64/R^2\). For an exterior physical cover factor \(\chi_j\), the literal radial source is
\[
k_{j,\mathrm{rad}}=\chi_j[S_o,s_R]\psi_q,
\qquad S_o\psi_q=q\psi_q,\quad q^2=E.
\tag{3}
\]
The source for the core factor uses \([S_o,c_R]\). The physical Clifford symbol and the squared partition give
\[
\sum_j\|k_{j,\mathrm{rad}}\|^2
+\|[S_o,c_R]\psi_q\|^2
\le32R^{-2}\|\mathbf1_{R\le\bar\rho\le2R}\psi_q\|^2.
\tag{4}
\]
The scalar multiplier occurs before every extraction. No equality moving \(s_R\) through a fast projection is used.

There is a compatible choice for the fine row's fixed active inner cutoff. With the already selected \(\eta=10^{-11}e^{-8}\), take
\[
L_{\mathrm{in}}=\frac{\eta R}{10}.
\tag{5}
\]
For the ideal fine switch, \(|y|\le4|x|/\eta\). For the literal physical split using \(|B|\), retain the weaker \(|y|\le8|x|/\eta\) on its good inner tube: \(|B|^2=|x|^2+d_2^2\), \(d_2<1\), and the active radius is larger than one. Hence the inner-cutoff derivative, for which \(|x|\le2L_{\mathrm{in}}\), has
\[
\bar\rho^2\le3+|x|^2+|y|^2
\le3+\frac{4\eta^2+256}{100}R^2<4R^2.
\tag{6}
\]
Doubling this input padding stays inside \(\bar\rho<4R\). Thus this inner cutoff either vanishes from the hybrid equation by the prescribed placement or contributes inside the same physical core. It does not create a core radius proportional to \(\eta^{-1}R\).

For an outer dyadic cell touched by (3), its scale lies in \([R/8,R]\). The actual chart padding \(r<5\ell\), \(|B|<2^{-12}r\), \(|Y|<1\) lies inside \(\bar\rho<6R\). The direct regular chart has the same upper bound. The short normal-coordinate comparisons and the doubled fine-input padding above fit inside \(8R\). Consequently use the actual physical multiplier
\[
\sigma_R(X)=1-H(\bar\rho/(8R)-1),\qquad
\sigma_R=1\ \text{on }\bar\rho\le8R,\qquad
\operatorname{supp}\sigma_R\subset\{\bar\rho\le16R\},
\qquad |\nabla\sigma_R|\le\frac3{8R}.
\tag{7}
\]
If a compact input is needed in an equation, insert \(\sigma_R\) before extraction and retain the additional literal source \([S_o,\sigma_R]\psi_q\). The final observation in this note is
\[
\mathsf C_R=\sum_I\|\mathbf1_{\bar\rho\le16R}\zeta_I\|^2.
\tag{8}
\]
It is a physical input observation. Neither the whole-macro inverse nor a completed extension is asserted to have output in this ball.

## Core graph packet

For every compact physical input \(u=a\psi_q\) used here, the exact localization identity is
\[
\|u\|_{\mathcal V_o}^2
=(1+E)\|a\psi_q\|^2
+\frac12\||\nabla a|\psi_q\|^2.
\tag{9}
\]
All its support lies in (8). For the protected refinement use the actual squared three-branch split
\[
\bigl(c_{\mathrm{ref}},\ s_{\mathrm{ref}}\beta_2,\ s_{\mathrm{ref}}\xi_2\bigr),
\qquad c_{\mathrm{ref}}^2+s_{\mathrm{ref}}^2=1,
\qquad \beta_2^2+\xi_2^2=1,
\]
Use precisely the physical split in the projection-current note, equation (6), with the same literal smooth switch \(H\) as (2): \(w=H(4|B|/(\eta\langle C\rangle)-1)\), \(c_{\mathrm{ref}}=\cos(\pi w/2)\), \(s_{\mathrm{ref}}=\sin(\pi w/2)\), and \(\beta_2=\cos(\pi H(4d_2-3)/2)\). Its complementary branch is supported in the enlarged physical exceptional set. This uses the full child norm before an inner foot is available. The deep branch keeps the complete child operator. The inner fast derivative is at most \(2^{15}\) in physical coordinates; the refinement-ratio derivative is at most \(2^{64}/\bar\rho\). Combined with the original cover this permits collective gradient \(2^{64}\). Multiplying by (7) and the specified radial padding permits the common bound \(2^{66}\). A core radial derivative alone is bounded by \(2^{64}/R\): this includes (3), (5), (7), and the padded versions, using \(\ell\ge2^{-60}R\).

Here is a finite multiplicity count for the graph packet. There are at most four common labels, three binary incidences, sixteen enlarged outer annuli at a point, and two active inner dyadic functions. Their product is \(384\). Allowing the four original or padded radial columns, the two sides of an interface, and the three refinement branches keeps the count below \(2^{14}\). These are physical and incidence labels; there is no count of arbitrarily chosen angular frames.

Binary and regular extraction each have graph norm at most two. A nested extraction therefore costs at most sixteen in squared graph norm. The refinement switch costs at most three, and the inner dyadic IMS sum costs at most two. The dyadic lift has graph norm at most two at (1), by its stated \(4008/L_{\mathrm{in}}\) correction bound. The common-row isometry has norm one; its connection adds a bounded coefficient of size at most \(2^{80}/\ell<1\), so at most another factor four in squared graph norm is sufficient. The physical-to-ideal refinement placement error has graph norm at most \(2^{12}\ell^{-2}\) times its input, by equation (10) of the projection note; allowing it and its two representatives costs at most a further factor four.

Let \(\mathcal N_R^2\) denote the sum of these physical and extracted graph squares, the squared norms of their matched compact row inputs, and \(R^2\) times the squared primitive core-source norms. Equations (4), (7), (9), the preceding count, and the displayed graph factors give
\[
\boxed{\quad
\mathcal N_R^2\le2^{160}(1+M)\mathsf C_R,
\qquad
\sum_a\|k_{a,\mathrm{core}}\|^2\le R^{-2}\mathcal N_R^2.
\quad}
\tag{10}
\]
For comparison, the physical graph exponent before extraction is at most \(2^{146}(1+M)\); the listed extraction, switch, dyadic, lift, row and placement factors cost less than \(2^{13}\). The unused margin in (10) includes the primitive radial-source squares. The charge-sign and complete-orbit sums preserve (9) with no factor equal to the orbit size.

Fast-gate and potential-gate derivatives remain in the separately estimated exceptional source. They are not replaced here by an artificial homogeneous \(R^{-1}\) bound. The same convention applies to an added actual inner-fast collar on the protected refinement overlap.

## Actual inverse feedback

For one physical chart put \(f=J^*u\), \(g=Qu\), \(Q=1-JJ^*\), and use the actual blocks
\[
B=QS_oJ,\quad U=J^*S_oQ,\quad C=QS_oQ,
\quad\Delta=J^*S_oJ-S_f.
\]
The two exact equations and the minimal left inverse are
\[
(S_f-q)f=J^*k-\Delta f-Ug,
\qquad (C-q)g=-Bf+Qk,
\qquad g=G(-Bf+Qk).
\tag{11}
\]
The total right side lies in the range of \(C-q\); its individual summands need not. The bounded extension of \(G\) to the cokernel complement is used on each summand. Its numerical graph norm is at most three. For the regular chart its Hilbert norm is \(4(\delta_*\ell)^{-1/2}\), which is at most \(2^{29}\ell^{-1/2}\); the binary and rank-two bounds are smaller.

For the actual nested complement keep the whole-macro inverse. Let \(\vartheta\) be a slow macro multiplier equal to one on the support of the actual localized \(g\) and \(Ug\), with padded output support. It may be chosen with \(|d\vartheta|\le64/R_{\mathrm{out}}\). Then, exactly,
\[
g=\vartheta G(-Bf+Qk),\qquad
Ug=\vartheta U G(-Bf+Qk).
\tag{12}
\]
Here \(U\) acts in the active factor and commutes with the macro multiplier. The support assertion in (12) is about the original \(g=Qu\), not about \(GQk\). On core packets an output multiplier supported in macro radius \(32R\) suffices; the combined retained center radius on the local output is below \(64R\). In charts without an independent macro coordinate the active annular domain itself supplies the corresponding output bound.

Thus the actual retained core-source map and the companion state map are the specified operators
\[
\boxed{\quad
F_{\mathrm{core}}=(J^*-\vartheta U GQ)k_{\mathrm{core}},
\qquad e_{\mathrm{core}}=\vartheta GQk_{\mathrm{core}}.
\quad}
\tag{13}
\]
No derivative of the physical source occurs. Write \(\Pi\) for the cokernel projection. If the state map is differentiated, its full compressed charge equation is
\[
(C-q)e_{\mathrm{core}}
=\vartheta(1-\Pi)Qk_{\mathrm{core}}
+[C,\vartheta]GQk_{\mathrm{core}}.
\tag{14}
\]
The full physical charge has in addition the retained row \(JUe_{\mathrm{core}}\). These are all terms: the direct source, retained feedback, cokernel projection, output-cutoff commutator and retained leakage. A macro derivative also contributes the literal \((p_y\vartheta)GQk_{\mathrm{core}}\). The projection-current estimate keeps that term with coefficient at most \(64/R_{\mathrm{out}}\).

At (1), multiplying the inverse output by \(\vartheta\) costs at most one additional unit in graph norm. Also
\[
3C_{\delta_*}\ell^{-3/2}<1.
\]
Consequently the retained map in (13) has norm at most two, and \(\|e_{\mathrm{core}}\|_{\mathcal V_o}\le4\|k_{\mathrm{core}}\|\). A rank-three nested row has at most two extractions. Allowing all its source and state terms in (13)--(14) gives the convenient joint bound \(2^8\sum_a\|k_{a,\mathrm{core}}\|^2\) for their squared unweighted norms.

The output radius just specified and (10) therefore give
\[
\sum_a\|r_+^2F_{a,\mathrm{core}}\|^2
\le2^{34}R^2\mathcal N_R^2.
\tag{15}
\]
The current pair is \((2qF,F)\). With \(D<2^{31}\), its entire direct and retained-feedback contribution satisfies, for \(\nu>0\),
\[
|\mathfrak R_{\mathrm{core,source}}|
\le\nu\mathcal E_{\mathrm{sum}}
+\frac{2^{260}}\nu(1+M)^2R^2\mathsf C_R.
\tag{16}
\]
The cokernel and output-commutator terms used in a projection-current subtraction are retained in the transfer budget below. They have not been omitted from (13) by an assumed support property of the inverse.

## Exact extension and row map

Only the already fixed compact rank-two corrections are used in the completed extension. For their inner dyadic functions \(\beta_j\), local corrections \(Z_j\), and local defects \(\mathcal D_j\), the exact maps are
\[
\begin{aligned}
\mathcal L_qv&=Jv+\sum_j\beta_jZ_j(\beta_jv),\\
\mathcal D_qv&=\sum_j\left[
\beta_j\mathcal D_j(\beta_jv)
+[S_o,\beta_j]Z_j(\beta_jv)\right].
\end{aligned}
\tag{17}
\]
The two principal partition sums vanish by \(\sum_j\beta_jd\beta_j=0\). Each \(Z_j\) is the specified whole-macro inverse construction followed by its final active, fast and macro cutoffs. The numerical local defect already includes its finite cokernel term and every one of those cutoff commutators. None is added a second time or discarded.

For \(u_o=(1-\kappa_o)f_o+\mathcal L_q(\kappa_ff_f)\), the literal hybrid source is
\[
\begin{aligned}
(S_o-q)u_o={}&(1-\kappa_o)F_o+J\kappa_fF_f\\
&-[S_o,\kappa_o]f_o+J[S_f,\kappa_f]f_f
+\mathcal D_q(\kappa_ff_f).
\end{aligned}
\tag{18}
\]
Thus incoming core sources use the direct maps \((1-\kappa_o)F_o\) and \(J\kappa_fF_f\); they are not incorrectly transported by \(\mathcal L_q\). The last three terms are respectively the two matched interface columns and the complete extension defect. On core graph inputs the uncombined interface columns may be estimated directly: their scalar gradients are at most \(2^{80}/\ell\), after excluding the already exceptional fast collars, and their output radius is bounded by the stated padding. Their degree-four source-current cost fits \(2^{650}(1+M)^2R^2\mathsf C_R/\nu\).

For completeness, the frozen extension estimate itself gives a much smaller core bound. Its active onset is \(L_{\mathrm{in}}\ge2^{-60}R\), so
\[
\begin{aligned}
|\mathfrak R_{\mathrm{ext,core}}|
&\le\nu\mathcal E_{\mathrm{sum}}
+\frac{4\cdot10^{98}(4M+1)}{\nu L_{\mathrm{in}}}\mathcal N_R^2,\\
|\mathfrak C_N[\mathcal Z_qv_{\mathrm{core}}]|
&\le\frac{3\cdot10^{39}}{L_{\mathrm{in}}}\mathcal N_R^2.
\end{aligned}
\tag{19}
\]
Both rightmost terms fit the preceding \(2^{650}\) allowance, using \(R\ge1\). The compact extension can have \(|y|<(c+1/2)L_j\), with \(c+1<2^{53}\); its output is generally larger than the physical ball (8). Equation (19) already contains the corresponding \((c+1)^4\) and \((c+1)^2\) costs. Only its actual physical input graph is localized by (7).

The final common-row source has exactly the following three terms. With \(U_a=\theta_af_a\), \(\bar f=\sum_a\theta_a^2f_a\), and the established row connection,
\[
F_{\Gamma,a}
=\theta_aF_a-i\sum_jc_j\left[
(\partial_j\theta_a)(f_a-\bar f)
+\theta_a\sum_b\theta_b(\partial_j\theta_b)(f_b-\bar f)
\right],\qquad G_\Gamma=qF_\Gamma.
\tag{20}
\]
This retains the squared-partition cancellation before any norm estimate. Equations (13)--(14), (17)--(18), and (20) are a finite term map for every inner-source occurrence. They contain no differentiated unknown source and no unnamed additional inverse.

## Whole current and reconstruction

The projection-current note, equations (3) and (5), gives the ordinary complete-row bound with coefficient at most \(2^{4220}(4M+1)/\nu\), multiplied by the local graph square divided by the outer scale. For an additional actual column \(k_{\mathrm{extra}}\), its equation (39) gives the entire extra-source and projection-current allowance
\[
\frac{2^{4300}(4M+1)}\nu
R_{\mathrm{out}}^2\|k_{\mathrm{extra}}\|^2.
\tag{21}
\]
This includes both source columns, (14), the output macro derivative, the complementary current, and the common fine-row mismatch. It uses \(R_{\mathrm{out}}\), rather than silently substituting the smaller active inner scale.

Apply those bounds to the compact graph packets in (10). For every such packet, \(R_{\mathrm{out}}\ge2^{-60}R\); its original outer cell has \(R_{\mathrm{out}}\le8R\). Any subsequent output radius is controlled either by the explicit multiplier or by (19). Allowing an additional factor \(2^{120}\) for the squared outer-to-active radius conversion still leaves the total of (21), the ordinary compact-packet current, (16), (18)--(20), and the state-current terms below
\[
\frac{2^{4700}}\nu(1+M)^4R^2\mathsf C_R.
\tag{22}
\]
For the largest exponent, the allowance is \(4300\), plus \(160\) from (10), \(120\) from radius conversion, at most \(12\) from outer padding, and the factor \(4M+1\le4(1+M)\). Their sum is below \(4600\); the remaining margin in (22) exceeds the finite component count. The three factors of \((1+M)\) that can occur from localization, the matched source pair, and the charge graph comparison are dominated by the stated fourth power. No exponential-in-\(M\) transverse-tail constant has been moved into the core coefficient.

The mass reconstruction terms require no larger power. The original core partition mass is at most \(\mathsf C_R\). The complementary response has graph norm at most four times its incoming core source; its Hilbert norm has the already stated \(\ell^{-1/2}\) gain. The compact extension has its exact orthogonality \(J^*\mathcal Z_q=0\) and its frozen state bound. Common-row isometries preserve mass. Applying the same finite packet count and \(\|v+w\|^2\ge\frac12\|v\|^2-\|w\|^2\) bounds all core reconstruction losses by the right side of (22), even after multiplication by the current mass factor \(11/2\).

For the final scalar sum, retain the projection note's larger allowance of \(2^{20}\) source, state and reconstruction families. This dominates the physical packet count and the finite coordinate-component sums. Dyadic indices are already summed with overlap two and do not increase this family count. Allocate \(\nu=2^{-24}\) to each source absorption; their total is at most one sixteenth of the positive current. Increasing (22) to the following single coefficient pays every family and leaves the existing half-current allocation intact:
\[
\boxed{\qquad
B_M(R)=2^{5000}(1+M)^4R^2,
\qquad
\mathsf C_R=\sum_I\|\mathbf1_{\bar\rho\le16R}\zeta_I\|^2.
\qquad}
\tag{23}
\]

Thus no core term in the specified numerical rank-three assembly forces a power larger than \(R^2\). The physical radius \(16R\) is the first observation radius, before the separate seventeen-cutoff charge-orbit conversion. The bulk exterior and exceptional tail budgets remain separate. In particular (23) does not infer a final capture radius or any parent eigenstate from the core estimate alone.
