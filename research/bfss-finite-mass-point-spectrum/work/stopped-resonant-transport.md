# Transport of the stopped resonant source

## Result and scope

The actual later-Clifford transport admits an equation-level cancellation stronger than its previous current estimate. Its small scalar derivative is a common charge coboundary of a coefficient with a finite three-halves radius norm, plus a genuine five-halves source. This correction can be removed simultaneously from all sixteen equations. No child point projection or gap from a threshold is needed for this step.

The scalar compression is the actual one from [Later Clifford transport](stopped-clifford-transport.md), equations (17)–(21). A new collared bare-extraction lemma below permits its use directly on the original intermediate row, without the auxiliary low-cut synthesis. At the output of one original child operation the needed coefficient obeys

$$
T_\alpha u=qu\Gamma_\alpha+g_\alpha,
\qquad \|\Omega g\|_{\rm rms}<\infty,
\qquad
\|\Omega^{3/2}\kappa\|\le C_N,
\qquad \|\Omega d\kappa\|\le C_N.
\tag{1}
$$

The scalar row $\kappa$ includes its original decoration indices and is common to all charges. Its actual compression remainder already has a five-halves norm. Let $H$ be the unchanged remaining suffix, $T'_\alpha$ its terminal canonical charges, and $B_{H,\alpha}$ its correction built from the original local insertions starting with zero inherited correction. Define

$$
K=H(\kappa u),
\qquad W_\alpha=Hc_\alpha(d\kappa)u.
\tag{2}
$$

The new conclusion is

$$
\boxed{
W_\alpha=i\bigl((T'_\alpha-q\Gamma_\alpha^R)K-d_\alpha\bigr),
\qquad
\|\Omega'^{3/2}K\|+\|\Omega'^{5/2}d\|_{\rm rms}<\infty.
}
\tag{3}
$$

All maps, output labels, charge signs and right Clifford actions in (3) are the original ones. The constants are polynomial in the accepted fixed-rank source and profile budgets. The final bare-row application has no auxiliary synthesis parameter. The argument does not compare distinct terminal products.

The new bare-extraction lemma supplies the previously unasserted canonical graph and one-power source of the original bare row. Therefore the whole later-Clifford transport defect, rather than only its synthesized approximation, has the structure (3). The leading first-cut scalar geometry and the complete diagonal/interterminal comparison remain separate obligations.

This is a forty-sixth-batch forward derivation, pending independent review. The entry was reread in full. The completed forty-fourth and forty-fifth weighted-energy, source-division and spectator results are accepted unchanged. The new steps are a forced-input suffix theorem, a targeted graph/source theorem for the original collared bare extraction, and their use on the actual scalar compression. The local tube estimates are used as inputs; no old proof is audited.

## Forced-input suffix theorem

A useful refinement of the [recursive source theorem](recursive-eigenstate-source.md) keeps the initial source separate from the newly produced extraction error. Suppose a canonical input $v$ satisfies

$$
T^{(0)}_\alpha v=qv\Gamma_\alpha+f_{0,\alpha},
\qquad
v\in D(q_{T^{(0)}}),
\qquad F_0=\|\Omega_0 f_0\|_{\rm rms}<\infty.
\tag{4}
$$

Let $H_j=G_{j-1}\cdots G_0$ be any original consecutive suffix, now indexed from its input. Set $v_j=H_jv$, and define its correction by the original recurrence

$$
B_{0,\alpha}=0,
\qquad B_{j+1,\alpha}=U_{j,\alpha}+G_jB_{j,\alpha}G_j^*.
\tag{5}
$$

There are errors $e_{j,\alpha}$ with

$$
\boxed{
(T^{(j)}_\alpha+B_{j,\alpha})v_j
=qv_j\Gamma_\alpha+H_jf_{0,\alpha}+e_{j,\alpha},
\qquad
\|\Omega_j^{5/2}e_j\|_{\rm rms}
\le C_N\bigl(q_{T^{(0)}}[v]^{1/2}+\|v\|+F_0\bigr).
}
\tag{6}
$$

Only $e_j$ has acquired the stronger weight. No five-halves bound is assigned to the transported initial source $H_jf_0$.

Here is the full recurrence. The all-form graph bound for the same suffix gives, uniformly in $j$,

$$
q_{T^{(j)}}[v_j]^{1/2}+\|v_j\|
\le U:=C_N\bigl(q_{T^{(0)}}[v]^{1/2}+\|v\|\bigr).
\tag{7}
$$

Write $S_j=\|\Omega_j^{5/2}e_j\|_{\rm rms}$. The canonical source at stage $j$ is

$$
f_j=H_jf_0+e_j-B_jv_j.
\tag{8}
$$

Weighted analysis contractivity and the actual critical correction bound imply

$$
\|\Omega_j f_j\|_{\rm rms}
\le F_0+R^{-3/2}S_j+L_NU.
\tag{9}
$$

Apply the accepted forced-child theorem to this actual input, including the original interacting spectators. With $\Delta_j=(1-G_j^*G_j)v_j$ and the local corrected error $r_j$, it gives

$$
\|\Omega_j^{3/2}\Delta_j\|
+\|\Omega_{j+1}^{5/2}r_j\|_{\rm rms}
\le A_N\bigl((1+L_N)U+F_0+R^{-3/2}S_j\bigr).
\tag{10}
$$

Substitution in (5) is exact and yields

$$
e_{j+1}=G_je_j+r_j-G_jB_j\Delta_j.
\tag{11}
$$

The inherited forcing satisfies $G_jH_jf_0=H_{j+1}f_0$ and therefore does not enter $e_{j+1}$. The last term in (11) is the original contraction-defect feedback; it is not discarded. The accepted bound $\|\Omega_j^{5/2}B_j\Omega_j^{-3/2}\|\le L_N$ and weighted analysis contraction imply

$$
S_{j+1}\le(1+a_NR^{-3/2})S_j
+a_N\bigl((1+L_N)U+F_0\bigr),
\qquad S_0=0.
\tag{12}
$$

At the existing floor enlarged, if necessary, to $Na_NR^{-3/2}\le1$, there are at most $N-1$ operations and iteration gives (6). The all-form graph estimate and the local forced theorem apply to canonical products with spectators and to any consecutive original suffix, so this proof introduces neither a physical eigenstate premise for $v$ nor a new forest construction.

Equivalently, the corrected intertwining error on this input satisfies

$$
\boxed{
\|\Omega_m^{5/2}
\bigl((T^{(m)}_\alpha+B_{m,\alpha})H_m-H_mT^{(0)}_\alpha\bigr)v\|_{\rm rms}
\le C_N\bigl(q_{T^{(0)}}[v]^{1/2}+\|v\|+F_0\bigr).
}
\tag{13}
$$

This is a forced-input statement, not a five-halves bound on an unrestricted all-form intertwiner.

## Application to the small scalar

Take $v=\kappa u$ from (1). The scalar multiplier is bounded and Lipschitz on its original collared output. The charge product rule gives

$$
T_\alpha v=qv\Gamma_\alpha+f_{0,\alpha},
\qquad
f_{0,\alpha}=\kappa g_\alpha-ic_\alpha(d\kappa)u.
\tag{14}
$$

Consequently

$$
\begin{aligned}
\|\Omega f_0\|_{\rm rms}
&\le C_N\bigl(R^{-3/2}\|\Omega g\|_{\rm rms}+\|u\|\bigr),\\
\|v\|+q_T[v]^{1/2}
&\le C_{N,q,R}\bigl(\|u\|+\|\Omega g\|_{\rm rms}\bigr),\\
\|\Omega^{3/2}v\|&\le C_N\|u\|.
\end{aligned}
\tag{15}
$$

The derivative of $\kappa$ is used only with its proved weight one. No improved pointwise weight on $d\kappa$ is asserted.

Let $e_H$ denote the error in (13) for this input. Then

$$
(T'_\alpha+B_{H,\alpha})K
=qK\Gamma_\alpha+H(\kappa g_\alpha)-iW_\alpha+e_{H,\alpha}.
\tag{16}
$$

Thus (3) holds with

$$
\boxed{
d_\alpha=H(\kappa g_\alpha)+e_{H,\alpha}-B_{H,\alpha}K.
}
\tag{17}
$$

Each term has the claimed stronger weight. For the first, weighted contraction and the scalar amplitude in (1) give

$$
\|\Omega'^{5/2}H(\kappa g)\|_{\rm rms}
\le C_N\|\Omega g\|_{\rm rms}.
\tag{18}
$$

For the second, use (13) and (15). For the last, the original weighted correction bound gives

$$
\|\Omega'^{5/2}B_HK\|_{\rm rms}
\le L_N\|\Omega'^{3/2}K\|
\le C_NL_N\|u\|.
\tag{19}
$$

The last inequality is again weighted contraction. These estimates prove (3). All sixteen equations share the same $K$ because the scalar discrepancy, common fast section and suffix are charge-independent.

## Removal from the actual equation

Suppose an actual terminal equation contains the term $\lambda W_\alpha$ in its source, with a fixed scalar coefficient $\lambda$ determined by the original insertion convention:

$$
(T'_\alpha-q\Gamma_\alpha^R)\eta=f_\alpha+\lambda W_\alpha.
\tag{20}
$$

Define the corrected coefficient $\widetilde\eta=\eta-i\lambda K$. Equations (3) and (20) imply exactly

$$
(T'_\alpha-q\Gamma_\alpha^R)\widetilde\eta
=f_\alpha-i\lambda d_\alpha.
\tag{21}
$$

The added source has its five-halves weight. Also $K$ has a finite first moment, so $\eta$ has a first moment if and only if $\widetilde\eta$ does. For any actual stopped spectral band $P=\mathbf1_I(H_s)$, center weights commute with $P$ and $\zeta\le\Omega'$ gives

$$
\|\zeta^{1/2}PK\|\le R^{-1}\|\Omega'^{3/2}K\|<\infty.
\tag{22}
$$

Thus the same equivalence holds for each projected band, including a continuous interval and a true threshold. This is an equation-level statement on the original canonical products, not only a bound on a selected dilation current. It introduces no range assumption for the corrected coefficient: source division is applied on its ordinary canonical product domain.

## Complete correction and compatibility

The same removal also keeps the complete retained forest correction on the left. Embed the chosen suffix output into its original terminal direct sum and extend $B_H$ by zero on its orthogonal complement. Let $B_\alpha$ be the complete actual correction on that direct sum. The critical weighted bounds for both corrections give

$$
\|\Omega'^{5/2}(B-B_H)\Omega'^{-3/2}\|_{\rm rms}\le C_N.
\tag{23}
$$

If $H$ is a complete stage suffix, the recurrence also gives $B-B_H=HB_{\rm pre}H^*$, where the preceding correction includes the selected local operation. For a selected component only the bound (23) is needed; no equality between its restricted correction and the complete forest correction is presumed. All terms below act on the same actual output bundle. Define

$$
\begin{aligned}
\mathcal T_\alpha&=T'_\alpha+B_\alpha-q\Gamma_\alpha^R,\\
\widehat d_\alpha
&=H(\kappa g_\alpha)+e_{H,\alpha}
+(B_\alpha-B_{H,\alpha})K.
\end{aligned}
\tag{24}
$$

Equations (16), (19) and (23) give the exact identity

$$
\boxed{
W_\alpha=i(\mathcal T_\alpha K-\widehat d_\alpha),
\qquad \|\Omega'^{5/2}\widehat d\|_{\rm rms}<\infty.
}
\tag{25}
$$

Consequently, in the convention $\mathcal T_\alpha\eta=f_\alpha+\lambda W_\alpha$, the single correction $\widetilde\eta=\eta-i\lambda K$ satisfies $\mathcal T_\alpha\widetilde\eta=f_\alpha-i\lambda\widehat d_\alpha$. Thus no part of $B$ is silently dropped. If the original insertion appears with the opposite sign, that sign is included in $\lambda$.

This correction also preserves the controlled compatibility of the actual forest output. Write $\mathfrak F$ for the original analysis and $\mathcal G=\mathfrak F\mathfrak F^*$ for its actual Gram operator. For the original coefficient $\eta=\mathfrak F\Psi$, the accepted reconstruction estimate and weighted analysis bound give

$$
(I-\mathcal G)\eta
=\mathfrak F(I-\mathfrak F^*\mathfrak F)\Psi,
\qquad
\|\Omega'^{3/2}(I-\mathcal G)\eta\|<\infty.
\tag{26}
$$

The actual weighted analysis and synthesis estimates bound $\mathcal G$ on the three-halves weighted space. Since $K$ lies in that space, it follows that

$$
\|\Omega'^{3/2}(I-\mathcal G)\widetilde\eta\|
\le
\|\Omega'^{3/2}(I-\mathcal G)\eta\|
+C_N|\lambda|\|\Omega'^{3/2}K\|<\infty.
\tag{27}
$$

This uses the actual Gram defect; it requires neither inversion of $\mathcal G$ nor a claim that the corrected coefficient has an exact physical preimage. Finitely many original depth and suffix contributions can be summed because each scalar compression is common to all sixteen charges. The result remains one common coefficient correction in the actual terminal direct sum.

## Bare extraction on its original collar

The original transport used $v_j=H_j^{\rm pre}\Gamma_cw$ only as a Hilbert-space vector, where $w=\rho u$ is the actual radially localized prefix coefficient. Its scalar synthesis was introduced to obtain a canonical equation. The present step proves that equation directly for this particular bare map. It is not an inference from boundedness of an arbitrary partial-chart contraction.

Fix the original cut $c=(e,h)$ and retain its exact kernel

$$
\Gamma_c=\vartheta_c\sigma_cJ_c^*U_c\zeta_c.
\tag{28}
$$

The original collar has support $B>R_c(z)/4$ and $g_h>B/(32n^{3/2})$, and the original fast gate has $|t|\le2$. At the existing large floor $B\ge2$, the exact identity $r^2=B^2+|t|^2$ gives $r\le\sqrt2B$. Define a proof-only physical, gauge-invariant Lipschitz multiplier

$$
\chi_c(x,z)
=\chi_{\rm rad}(r/R_c(z))
\chi_{\rm gap}(n^{3/2}g_h(X_e)/r),
\tag{29}
$$

where $\chi_{\rm rad}=1$ on $[1/4,\infty)$ and vanishes on $[0,1/8]$, while $\chi_{\rm gap}=1$ on $[(32\sqrt2)^{-1},\infty)$ and vanishes on $[0,(64\sqrt2)^{-1}]$. Their transition profiles are fixed. Ordered eigenvalues are Lipschitz, and on this support $r\ge R_c(z)/8$ controls the total radius. Thus

$$
\Gamma_c\chi_c=\Gamma_c,
\qquad
\Gamma_c[T_\alpha,\chi_c]=0,
\qquad
\|\Omega\,d\chi_c\|_\infty\le P_N.
\tag{30}
$$

The first two identities hold on the actual gated kernel, where the multipliers are on their plateaus. This inserts no new factor in the actual map or partition. There are at most $9(n-1)$ such cuts at one insertion; the proof does not count their dyadic decorations.

Suppose $w$ belongs to its complete canonical product domain, and write $Q_w=q_T[w]^{1/2}$ and $M_w=\|w\|$. Work first on a compact physical core and retain the original collar in the tube vector

$$
\phi_c=\vartheta_c U_c\zeta_c\chi_cw.
\tag{31}
$$

On the separated cone selected by (29), the spectral projector across the selected gap has first derivative bounded by $C/g_h$. Consequently the derivatives of the block coordinate and the fixed fast gate are bounded by $P_N$. The physical pullback of $\vartheta_c$ has derivative bounded by $P_N/\Omega$ on its gated support: its slow derivative is $P_N/B$, its spectator derivative is $P_N\delta/B$, and the coordinate derivative costs only $P_N$ since $r/g_h\le P_N$. These are first derivatives across the selected gap; no internal eigenvalue Hessian is used. The scalar charge product rule therefore gives

$$
q_{\rm slice}[\phi_c]^{1/2}+\|\phi_c\|
\le P_N(Q_w+M_w).
\tag{32}
$$

Here the exact sliced charge includes the full fast charge and the unchanged canonical spectator. All zero extensions are inside the original collar or the fixed fast tube. The proof-only multiplier justifies the physical localization; the tube estimates see the original $\vartheta_c$, so they are not applied in a new common-band region.

Apply the accepted local all-form tube estimates, [Smooth common fast band](common-fast-band.md), equations (33)–(38a) and (49)–(51), to (31). They give the ordinary slow graph of $\Gamma_cw$ and a three-halves weighted intrinsic row bounded by $P_N(Q_w+M_w)$. In the exact product rule there are also the following retained terms. The original fast-gate derivative is contracted against the same Gaussian section; its third or higher moment bounds that row with weight three-halves by $P_NM_w$. The original collar derivative, which did not vanish after removal of the angular branch factor, is a genuine source with the bound

$$
\|\omega_0\sigma_cJ_c^*[T_{{\rm slice},\alpha},\vartheta_c]
U_c\zeta_c\chi_cw\|_{\rm rms}\le P_NM_w.
\tag{33}
$$

The complete physical Clifford symbol is used in (33), including its missing-momentum part. The common diagonal likewise has weight one. The proof-only cutoff derivative disappears by (30). Since $\omega_0\le C_\delta B$ on the original collar, these facts establish the new bare-row estimate

$$
\boxed{
\begin{aligned}
\Gamma_cw&\in D(q_{T^{(0)}}),\\
q_{T^{(0)}}[\Gamma_cw]^{1/2}
&\le P_N(Q_w+M_w),\\
\|\omega_0(T^{(0)}_\alpha\Gamma_c-\Gamma_cT_\alpha)w\|_{\rm rms}
&\le P_N(R^{-1/2}Q_w+M_w).
\end{aligned}
}
\tag{34}
$$

For closure, approximate $w$ in its original canonical graph. The intrinsic and collar estimates make $\Gamma_cw$ Cauchy in the output graph and its displayed weighted source Cauchy in $L^2$. Bounded extraction identifies the graph limit with the original $\Gamma_cw$. Thus (34) is a theorem about the unchanged collared bare map, including its collar source; it does not assert that source has weight five-halves.

The actual $w=\rho u$ has $T_\alpha w=qw\Gamma_\alpha+f_{w,\alpha}$ and $G_w=\|\Omega f_w\|_{\rm rms}<\infty$ by the accepted prefix equation and the original radial product rule. Equations (30) and (34) consequently give a canonical equation with a one-power source for $\Gamma_cw$. Apply (6) through the same actual partial suffix $H_j^{\rm pre}$. With the correction moved into the canonical source, this proves

$$
\boxed{
T^{(j)}_\alpha v_j=qv_j\Gamma_\alpha+g_{j,\alpha},
\qquad
\|\Omega_jg_j\|_{\rm rms}
\le P_N(G_w+Q_w+M_w),
\quad v_j=H_j^{\rm pre}\Gamma_cw.
}
\tag{35}
$$

Every $v_j$ is now in its ordinary canonical graph. Multiplication by $\kappa$ alone would not have justified that statement: from only $v_j\in L^2$, one would still need at least $\Omega^{-1/2}(T^{(j)}-q\Gamma^R)v_j\in L^2$ to use $|\Omega\kappa|\le P_N\Omega^{-1/2}$. The collar argument proves the stronger source bound (35), so that regularization workaround is unnecessary.

## Original transport without a low-cut remainder

Apply the original next child operation directly to $v_j$ in (35). Write $G_j=\mathcal A_jV_j$, $u_j=G_jv_j$, and keep its actual copied discard

$$
d_j=(I-\mathcal A_j^*\mathcal A_j)V_jv_j.
\tag{36}
$$

The forced-child theorem gives $\|\Omega_j^{3/2}d_j\|<\infty$ and a canonical one-power source for $u_j$. Therefore the exact compression identity from the original transport note applies with $v_j$ itself:

$$
D_{j,\alpha}v_j
=c_\alpha(d\kappa_j)u_j+b_{j,\alpha},
\qquad
\|\Omega_{j+1}^{5/2}b_j\|_{\rm rms}<\infty.
\tag{37}
$$

The error is exactly the original scalar-compression remainder plus the original Clifford row applied to (36). No angular scalar is divided, and no low-cut row is discarded. The constants in (35)–(37) are polynomial in the existing fixed-rank profile budgets and have no auxiliary $\tau$ dependence.

Transport (37) through the unchanged remaining suffix, and apply (25) to every $K_j=H_j^{\rm post}(\kappa_ju_j)$. All such vectors are embedded in their original terminal direct sum, with the full retained $B$ kept in $\mathcal T$. Finite summation gives

$$
\boxed{
\mathcal W_\alpha
:=\sum_jH_j^{\rm post}D_{j,\alpha}v_j
=i\mathcal T_\alpha\mathcal K+\mathcal R_\alpha,
\quad
\|\Omega'^{3/2}\mathcal K\|
+\|\Omega'^{5/2}\mathcal R\|_{\rm rms}<\infty,
\quad \mathcal K=\sum_jK_j.
}
\tag{38}
$$

Explicitly, $\mathcal R=\sum_j(H_j^{\rm post}b_j-i\widehat d_j)$, which fixes the sign convention. All sixteen charges share the same $\mathcal K$. Thus, whenever this original later-Clifford row occurs as $\lambda\mathcal W$ in the actual charge source, replacing $\eta$ by $\eta-i\lambda\mathcal K$ leaves only $\lambda\mathcal R$ from this row. The coefficient change preserves the center first-moment question and the actual Gram-defect control by (22) and (27).

The earlier low-cut expression $\sum_jH_j^{\rm post}D_j(1-\beta(p_j/\tau))v_j$ arose from recovering a forced vector by bounded scalar synthesis. It is unnecessary in this transport chain after (34)–(35). This does not remove other uses of $\tau$ in the first-cut current. The leading first-cut scalar geometry and the complete diagonal/interterminal comparison still require further work before the full positive stopped band has a first moment. No full forest propagation or spectral-existence conclusion is asserted.

The [forty-seventh-batch first-cut source reduction](stopped-first-cut-source.md) removes the redundant decoration connection on the actual compatible coefficient and proves that the discard from an admissible output-side stopped-child refinement satisfies the five-halves zeroth-order and three-halves divergence-source weights. These results retain continuous stopped spectrum and all internal thresholds. The remaining actual comparison concerns the kernels, phases and diagonal terms between distinct first cuts; no identification of those cut products or complete stopped-band propagation is asserted.
