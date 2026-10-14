# Source of the first-cut scalar connection

## Result and scope

The original first-cut scalar connection reduces, on its actual compatible coefficient, to a finite connection between distinct first cuts. Every connection among redundant dyadic decorations can be removed without division by a small grouped weight. The errors introduced by this reduction have a five-halves radius norm, so they satisfy both source requirements of [Propagation of the stopped positive band](stopped-band-propagation.md). The surviving finite connection has exactly zero same-cut diagonal blocks. Its different-cut maps remain the original maps.

A second result closes the discarded component of an admissible output-side stopped-child refinement. A bounded stopped band supplies three-halves weighted fast capture through a Hamiltonian graph argument. Adjointness then makes that reconstruction defect, applied to an original critical source block, a five-halves source without moving the spectral filter across different cuts.

The new cancellation is an exact first-order chain rule. Write the original scalar column as $a=Nr$, where $N$ is a blockwise isometry in the decoration labels and $r$ has one entry for each original first cut. If $C_a,C_N,C_r$ denote their scalar charge connections, then

$$
\boxed{
D_\alpha:=C_{a,\alpha}-C_{N,\alpha}-NC_{r,\alpha}N^*,
\qquad D_\alpha a=0,
\qquad \|\Omega D_\alpha\|\le P_N.
}
\tag{1}
$$

For the original copied analysis $\mathsf P_{\rm dec}$ and its actual coefficient $\eta=\mathsf P_{\rm dec}aw$, the original copied discard $d_a=(I-\mathsf P_{\rm dec}^*\mathsf P_{\rm dec})aw$ has its accepted three-halves norm. Hence

$$
\boxed{
\mathsf P_{\rm dec}D_\alpha\mathsf P_{\rm dec}^*\eta
=-\mathsf P_{\rm dec}D_\alpha d_a,
\qquad
\|\Omega'^{5/2}\mathsf P_{\rm dec}D\mathsf P_{\rm dec}^*\eta\|_{\rm rms}<\infty.
}
\tag{2}
$$

Equation (2) is an actual source estimate, rather than only a signed-current identity or a scalar-frame identity before extraction. The subsequent polar contraction removes $C_N$ modulo the accepted small coefficient correctors and further five-halves sources. All sixteen charges use the same contraction and correctors.

This is a forty-seventh-batch forward derivation. The entry was reread in full. The forty-sixth-batch [original collared bare-row and transport theorem](stopped-resonant-transport.md) is accepted unchanged. Its ordinary graph assertion, one-power bare forcing, and complete later-Clifford corrector are used below without review. No point projection, child spectral gap, replacement forest, or identification of different terminal products is made. The remaining finite different-cut connection is displayed explicitly; its contribution to the two stopped-band numerators is not yet proved to have the required weights.

## Original polar column without a small denominator

Fix one original first cut $c=(e,h)$ and retain its entire decoration index $\nu$. Put $t_i=g_{e,i}/s$, $s=r_{\rm anc}/(16n^{3/2})$, and use the original nonnegative dyadic functions from [Spectral tree localization](tree-localization.md). Define

$$
U(t)=(u_m(t))_{m\ge0},
\qquad W(t)=(u_m(t))_{m\ge1},
\qquad w_+(t)=\|W(t)\|=\sqrt{1-u_0(t)^2}.
\tag{3}
$$

On $1<t<2$, the only nonzero entry of $W$ is $u_1(t)$. The original angle profile therefore gives a globally smooth unit column

$$
\widehat W(t)=
\begin{cases}
\mathbf e_1,&0\le t\le2,\\
W(t),&t\ge2.
\end{cases}
\qquad
W=w_+\widehat W.
\tag{4}
$$

The two formulas agree to all orders at $t=2$. In particular, (4) extends through $w_+=0$ without taking a quotient there. The original derivative budget gives $\|\widehat W'(t)\|\le C\mathbf1_{\{t>2\}}/t$.

The unchanged scalar row now factors exactly as

$$
\begin{aligned}
r_c&=\omega_e\prod_{i<h}u_0(t_i)\,w_+(t_h),\\
n_c&=\widehat W(t_h)\otimes\bigotimes_{i>h}U(t_i),\\
a_{c\nu}&=r_c n_{c\nu}.
\end{aligned}
\tag{5}
$$

Thus $r_c^2=p_c$ is the original grouped weight, and

$$
\|n_c\|_{\ell^2(\nu)}=1,
\qquad n_c^*dn_c=0,
\qquad
\|\Omega\,dn_c\|_{\ell^2(\nu)}
+\|\Omega\,dr\|_{\ell^2(c)}\le P_N
\tag{6}
$$

on the inherited marked exterior. The tensor-product derivative budget proves (6) without counting decorations. The original ordered-root identity gives $\sum_cr_c^2=1$ on the physical ancestor supporting $w$. There are at most $9(n-1)$ first cuts.

For canonical-domain and spectral-calculus use, take the same scalar functions on the actual embedded ancestor of each output product. Extend $n_c$ as a unit column off its inherited exterior as follows. Blend it with a fixed nonnegative unit basis column using a radial cutoff in the marked-radius/total-radius ratio, then normalize that convex combination. Its norm is at least $1/\sqrt2$, so this normalization is uniformly bounded. The transition lies where the marked radius is comparable to $\delta\Omega$. The extension agrees with the original column on every actual coefficient and satisfies (6) globally. This is a multiplier extension, not a changed analysis map.

## Exact connection chain rule

On physical cut copies, let $R$ denote multiplication by the column $(r_c)_c$. Let $N=\operatorname{diag}_c(n_c)$ map cut copies to decorated copies. Then

$$
R^*R=I,
\qquad N^*N=I,
\qquad a=NR.
\tag{7}
$$

Every copy carries the same complete physical charge before extraction. With its copied versions understood, define

$$
L_{R,\alpha}=[T_\alpha,R],
\qquad L_{N,\alpha}=[T_\alpha,N],
\qquad L_{a,\alpha}=[T_\alpha,a].
\tag{8}
$$

These are bounded Clifford multiplication rows. The entries are real scalar multipliers, so

$$
R^*L_R=0,
\qquad N^*L_N=0,
\qquad
L_a=L_NR+NL_R.
\tag{9}
$$

For any of these isometric scalar columns $V$, use the original self-adjoint connection convention

$$
C_{V,\alpha}=L_{V,\alpha}V^*+VL_{V,\alpha}^*.
\tag{10}
$$

Writing $G_R=RR^*$, substitution of (9) gives the full algebraic identity

$$
\begin{aligned}
C_{a,\alpha}
&=NC_{R,\alpha}N^*
+L_{N,\alpha}G_RN^*+NG_RL_{N,\alpha}^*,\\
D_\alpha
&=L_{N,\alpha}(G_R-I)N^*
+N(G_R-I)L_{N,\alpha}^*.
\end{aligned}
\tag{11}
$$

Since $(G_R-I)R=0$ and $L_N^*N=0$, the last line annihilates $NR$. Equations (6) and (11) prove (1). No derivative of $G_R$, no Hessian of a gap, and no source derivative is taken.

Now restore the actual extraction. The original label identification supplies

$$
\mathsf P=\operatorname{diag}_c(P_c),
\qquad P_c=H_c\Gamma_c,
\qquad
\mathsf P_{\rm dec}=\operatorname{diag}_{c,\nu}(P_c).
\tag{12}
$$

Each $P_c$ retains its entire actual suffix label. Its copies are identical only when $c$ and the suffix coincide. On $\eta=\mathsf P_{\rm dec}NRw$, the exact formula $\mathsf P_{\rm dec}^*\eta=NRw-d_a$ gives (2). The five-halves bound follows from the original weighted synthesis/analysis estimates and $\Omega D$ bounded. Thus replacing the full original scalar connection by the two connections on the first line of (11) costs a genuine strong source on the actual coefficient.

## Actual finite-cut comparison and copied discard

Let $N_f=\operatorname{diag}_c(n_c^f)$ be the same normalized columns evaluated on the actual final embedded ancestors. The scalar transport proof for the original kernels applies to (6). In its two kernel directions it gives

$$
\begin{aligned}
\mathcal T&=\mathsf P_{\rm dec}N-N_f\mathsf P,\\
\mathcal A&=\mathsf P_{\rm dec}^*N_f-N\mathsf P^*,\\
\|\Omega'^{3/2}\mathcal T v\|
&\le P_N\|v\|,\qquad
\|\Omega^{3/2}\mathcal A\rho\|
\le P_N\|\rho\|.
\end{aligned}
\tag{13}
$$

The bounds are used on the inherited marked components. At each actual extraction the scalar difference is at most $P_N|t|/\Omega$, and the Gaussian first moment is $P_N\Omega^{-1/2}$. The first cut has the stronger quadratic difference because its selected axis is unchanged; the weaker three-halves bound suffices. Telescoping over the unchanged suffix proves (13). The second estimate uses the same kernel and Gaussian moment in the synthesis direction. Componentwise $\mathcal A_\nu=-\mathcal T_\nu^*$, but $\mathcal A$ is not the Hilbert adjoint of the entire column $\mathcal T$; that direction is established by the kernel estimate, not an unlicensed row/column norm identification. Inserting comparable input/output radius powers in this proof also gives the corresponding fixed weighted versions used below.

Set

$$
v=Rw,
\qquad \rho=\mathsf Pv,
\qquad \chi=N_f^*\eta,
\qquad
d_r=(I-\mathsf P^*\mathsf P)v.
\tag{14}
$$

The symbols $\rho$ and $\chi$ here are coefficient rows; $w$ already includes the original radial localization. Equation (13) gives

$$
\chi-\rho=N_f^*\mathcal Tv,
\qquad
\|\Omega'^{3/2}(\chi-\rho)\|\le P_N\|w\|.
\tag{15}
$$

More strongly, the finite-cut copied discard has the same weight as the original decorated discard. Its exact identity is

$$
\boxed{
Nd_r=d_a+\mathsf P_{\rm dec}^*\mathcal Tv
+\mathcal A\mathsf Pv.
}
\tag{16}
$$

Use (13), weighted synthesis, and the pointwise isometry of $N$. This proves

$$
\|\Omega^{3/2}d_r\|
\le\|\Omega^{3/2}d_a\|+P_N\|w\|<\infty.
\tag{17}
$$

It is a copied-row estimate, not only a bound for the synthesized reconstruction. In particular $w-R^*\mathsf P^*\mathsf PRw=R^*d_r$ has that weight as well. Equations (15)–(17) compare the existing decoration frame to a finite row of the same maps. They do not substitute a new physical partition or forest for the original one.

## Removal of the orientation source

The accepted forty-sixth-batch theorem transports the entire original angular row to its output scalar derivative, modulo one common coefficient correction of weight three-halves and a charge source of weight five-halves. Use that correction first and call the resulting coefficient $\widehat\eta$. Its actual scalar compatibility remains

$$
\widehat\eta_c=a_c^f\xi_c+e_c,
\qquad
\|\Omega'^{3/2}e\|<\infty,
\qquad
\xi_c=P_cw.
\tag{18}
$$

The original $\xi_c$ is now known to have an ordinary canonical graph and a one-power source. Every other source term, including the radial, diagonal and different-cut terms, is retained in $\varepsilon_\alpha$ in the equation

$$
(T'_\alpha-q\Gamma_\alpha^R)\widehat\eta
=\varepsilon_\alpha+[T'_\alpha,a^f]\xi+h_\alpha,
\qquad
\|\Omega'^{5/2}h\|_{\rm rms}<\infty.
\tag{19}
$$

The occurrence of the angular row in (19) fixes its sign; if an insertion convention has a scalar prefactor, that prefactor is retained throughout. Write $a^f=N_fr^f$ and contract by $N_f^*$. Define $\widehat\chi=N_f^*\widehat\eta$. The ordinary charge product rule and $N_f^*[T',N_f]=0$ give exactly

$$
\boxed{
(T'_\alpha-q\Gamma_\alpha^R)\widehat\chi
=N_f^*\varepsilon_\alpha+[T'_\alpha,r^f]\xi
+\widetilde h_\alpha,
\qquad
\widetilde h_\alpha=N_f^*h_\alpha+[T'_\alpha,N_f^*]e.
}
\tag{20}
$$

In deriving (20), the derivative of $N_f^*$ on $N_fr^f\xi$ vanishes identically. Since that derivative has weight one and $e$ has weight three-halves,

$$
\|\Omega'^{5/2}\widetilde h\|_{\rm rms}<\infty.
\tag{21}
$$

Thus the orientation source has been removed at charge level on the actual compatible row. Only first derivatives of the scalar column and the already controlled undifferentiated compatibility error are used. Also

$$
\widehat\eta-N_f\widehat\chi
=(I-N_fN_f^*)e,
\qquad
\|\Omega'^{3/2}(\widehat\eta-N_f\widehat\chi)\|<\infty.
\tag{22}
$$

The whole coefficient first-moment question is therefore unchanged by this contraction. Its relation to stopped spectral bands is justified below; commutation of $N_f$ with a child projection is not presumed.

## Surviving finite connection

The original physical amplitude connection has entries

$$
\boxed{
(C_{r,\alpha})_{cd}
=-i\,c_\alpha(\beta_{cd}),
\qquad
\beta_{cd}=r_d\,dr_c-r_c\,dr_d,
\qquad
(C_{r,\alpha})_{cc}=0.
}
\tag{23}
$$

It is a finite off-diagonal cut matrix before extraction, with $\|\Omega C_r\|\le P_N$. Its actual remaining compressed operator is

$$
\boxed{
K_{r,\alpha}=\mathsf P C_{r,\alpha}\mathsf P^*,
\qquad
(K_{r,\alpha})_{cd}=P_c(C_{r,\alpha})_{cd}P_d^*.
}
\tag{24}
$$

No $P_cP_d^*$ in (24) is replaced by an identity. The weighted kernel bounds give the original critical mapping property $\|\Omega'^{p+1}K_r\Omega'^{-p}\|\le P_{N,p}$ for fixed nonnegative $p$.

The actual finite coefficient has the exact source formula

$$
\boxed{
K_{r,\alpha}\rho
=\mathsf P[T_\alpha,R]w-\mathsf P C_{r,\alpha}d_r,
\qquad
\|\Omega'^{5/2}\mathsf P C_rd_r\|_{\rm rms}<\infty.
}
\tag{25}
$$

It follows from $C_rR=[T,R]$ and (17). Replacing $\rho$ by the actual contraction $\chi$ changes (25) by $K_r(\chi-\rho)$, also a five-halves source by (15) and the critical mapping property. The accepted small coefficient correction from $\chi$ to $\widehat\chi$ has the same property.

For completeness, contracting the second connection in (11) produces precisely (24), modulo strong sources. From (13),

$$
N_f^*\mathsf P_{\rm dec}N=\mathsf P+N_f^*\mathcal T,
\qquad
N^*\mathsf P_{\rm dec}^*
=\mathsf P^*N_f^*+\mathcal T^*.
\tag{26}
$$

Insert these two identities around $C_r$. Every difference from $K_r\chi$ contains a scalar-transport defect of weight three-halves and a connection of weight one. The fixed weighted kernel estimates in (13) put each product in the five-halves source class. This accounts for the actual two-point kernels after polar contraction; the scalar diagonal identity alone would not prove it.

The same-axis blocks have additional exact localization. For $c=(e,h)$ and $d=(e,k)$ with $h<k$, put

$$
A=\omega_e\prod_{i<h}u_0(t_i),
\quad u=u_0(t_h),\quad v=w_+(t_h),
\quad b=\prod_{h<i<k}u_0(t_i)\,w_+(t_k).
\tag{27}
$$

Then $r_c=Av$, $r_d=Aub$, and direct differentiation gives

$$
\boxed{
\beta_{cd}=A^2\left[b(u\,dv-v\,du)-vu\,db\right].
}
\tag{28}
$$

The original flat profiles imply that (28) vanishes unless $1\le t_h\le2$. On this transition $u=\cos\theta_h$, $v=\sin\theta_h$, so $u\,dv-v\,du=d\theta_h$ with the original smooth logarithmic angle. There is no singular $p_c^{-1}$ coefficient. Different-axis blocks remain on the original axis-overlap support. Equation (28) identifies the concrete same-axis transition operator but does not align its two actual suffixes.

## Stopped-band scope

Every strong source above meets the two target norms directly. On any original terminal product, let $P_I=\mathbf1_I(H_s)$ with $I\subset(a,b)$, $0<a<b<\infty$, and let $\zeta=(R^2+|z|^2)^{1/2}$. If $\Omega'^{5/2}h\in L^2$, then

$$
\begin{aligned}
\left\|\zeta^{5/2}\frac1{16}\sum_\alpha
(S_\alpha+q\Gamma_\alpha^R)P_Ih_\alpha\right\|
&\le(\sqrt b+q)\|\Omega'^{5/2}h\|_{\rm rms},\\
\left(\sum_j\left\|\zeta^{3/2}\frac1{16}\sum_\alpha
c_{\alpha j}P_Ih_\alpha\right\|^2\right)^{1/2}
&\le C_N R^{-1}\|\Omega'^{5/2}h\|_{\rm rms}.
\end{aligned}
\tag{29}
$$

Only boundedness of the stopped charges on their spectral band is used. These estimates retain continuous spectrum and all values of $H_s=q^2$.

The polar contraction also preserves localized first-moment questions, with a harmless enlargement of a bounded positive spectral interval. To see this without commuting $N_f$ through a sharp projection, choose $f\in C_c^\infty((0,\infty))$. On a fixed cut product, (6) gives

$$
\|\zeta[S_\alpha,n_c^f]\|\le P_N,
\qquad [\zeta,S_\alpha]=0.
\tag{30}
$$

Apply the Fourier functional calculus to the smooth even function $g(s)=f(s^2)$. Duhamel's identity for $[e^{itS_\alpha},n_c^f]$ yields

$$
\boxed{
\|\zeta[f(H_s),n_c^f]\|
\le \frac{P_N}{2\pi}\int_{\mathbb R}|t|\,|\widehat g(t)|\,dt<\infty.
}
\tag{31}
$$

The same bound holds for the row adjoint. All stopped variables remain present; no spatial support is assigned after applying $f(H_s)$.

If $f=1$ on a closed bounded positive interval containing $I$, then (22) gives

$$
P_I\widehat\eta
=P_IN_ff(H_s)\widehat\chi
+P_I[f(H_s),N_f]\widehat\chi
+P_I(\widehat\eta-N_f\widehat\chi).
\tag{32}
$$

The last two terms have finite center first moment by (22) and (31). Thus a first moment for $f(H_s)\widehat\chi$ implies the requested one for $P_I\widehat\eta$. The converse follows by the same computation with $N_f^*$ and a slightly larger cutoff. This comparison uses no gap at $q^2$ and makes no assertion that $N_f$ commutes with the stopped Hamiltonian.

The remaining first-cut source is now concretely the finite operator (24), or equivalently its amplitude row (25), with same-axis blocks localized by (28). Its critical one-power bound alone does not imply the weights in (29). Proving the required two numerators for those genuine different-cut blocks, or comparing their actual suffixes through a controlled common refinement, remains necessary. The local diagonal and other retained forest terms also remain outside the cancellation proved here. No full positive-band propagation or spectral-existence conclusion is asserted.

## Macroscopic-gap capture on a stopped band

There is a further source improvement on an admissible stopped-child gap region. It does not require a forced eigencharge equation. Fix an actual local gap chart, with its original common section, fast gate, band cutoff and collared extraction. Require the same chart and localization derivative budgets as the accepted child theorem, and additionally

$$
B\ge c_N\Omega,
\qquad \operatorname{gap}_{\rm fast}\ge c_N\Omega
\tag{33}
$$

on the localized chart and its buffered collar. The constants $c_N^{-1}$ are polynomial. A neck multiplier may be inserted after a spectral filter, provided its support lies in this admissible region and its first derivative has the original inverse-radius budget. The extra multiplier is used only for this comparison; it does not alter the forest. The statement below does not infer (33) on an arbitrary terminal product from the scalar neck identity (28).

Let $H_{\rm child}$ be the unchanged canonical Hamiltonian of this stopped child. Spectator coordinates can be held fixed as parameters. Let $\mathcal D_{\rm neck}$ be its complete localized copied discard, including the removed fast tail, compact-line complement, bad band and the original common-Gaussian transfer. Then

$$
\boxed{
\|\Omega^{3/2}\mathcal D_{\rm neck}u\|
\le C_N\|(1+H_{\rm child})^{3/2}u\|,
\qquad u\in D(H_{\rm child}^{3/2}).
}
\tag{34}
$$

Here the localization is part of $\mathcal D_{\rm neck}$. No support is assigned to $u$ before that localization. The proof is a new Hamiltonian-graph use of the accepted all-form half-moment capture and local complement test in [Forced child fast source](forced-child-fast-source.md).

Set $h=H_{\rm child}u$. Then $h$ is in the ordinary child form domain and

$$
q_{\rm child}(\phi,u)=\langle\phi,h\rangle,
\qquad
\|(1+H_{\rm child})^{1/2}h\|
\le\|(1+H_{\rm child})^{3/2}u\|.
\tag{35}
$$

For the fast tail use the original scalar IMS multiplier $m_T=\Omega_T^{1/2}a\vartheta_{\rm tail}$, with bounded radial truncation $\Omega_T\le\Omega$. Tail coercivity controls $\|\Omega m_Tu\|$. The new Hamiltonian term has the estimate

$$
|\langle m_T^2u,h\rangle|
\le\|\Omega m_Tu\|\,
\|\Omega^{-1}m_Th\|
\le R^{-1/2}\|\Omega m_Tu\|\,\|h\|.
\tag{36}
$$

For a row of localizations, the same estimate is summed with its original quadratic budget. The multiplier derivative cost is the accepted negatively weighted kinetic/potential estimate for $u$; the derivative of the fast gate is on the coercive tail. Young's inequality therefore gives the complete three-halves tail norm and the gate-shell derivative norm, with a bound by $C_N\|(1+H_{\rm child})^{3/2}u\|$. No derivative of $h$ is used in this step.

For the low band retain the compact normalized line $P_h=J_hJ_h^*$, its complement $Q_h$, and the localized decomposition $p=J_h\eta+v$. Use the slow weight

$$
\omega=(R^2+B^2+|z|^2)^{1/2},
\qquad w_T(\omega)\uparrow\omega.
\tag{37}
$$

In particular $w_T$ commutes with $Q_h$; the physical radius including the fast variable must not replace it inside this test. The original compact projections preserve the local Friedrichs form and its hard fast boundary. For $X_T=q_H[w_Tv]^{1/2}$, the complement gap gives $\|\omega^{1/2}w_Tv\|\le C_NX_T$. The new term in the test $w_T^2v$ is exactly

$$
\begin{aligned}
\langle w_T^2v,a_{\rm loc}h\rangle
&=\langle w_T^2v,Q_ha_{\rm loc}h\rangle,\\
|\langle w_T^2v,Q_ha_{\rm loc}h\rangle|
&\le C_NX_T\|\omega^{1/2}Q_ha_{\rm loc}h\|\\
&\le C_NX_T\|(1+H_{\rm child})^{1/2}h\|.
\end{aligned}
\tag{38}
$$

The last inequality is the accepted all-form half-moment complement capture applied to $h$, which is legitimate by (35). The remaining localization, normal-column and normal-row terms in this test are exactly the accepted all-form budgets for $u$, together with the gate-shell estimate from (36). They give

$$
X_T^2
\le C_N\|(1+H_{\rm child})^{3/2}u\|X_T
+C_N\|(1+H_{\rm child})^{1/2}u\|^2,
\tag{39}
$$

uniformly in $T$. Young's inequality, the gap, and closedness yield $\omega^{3/2}v\in L^2$, along with the weighted complement derivative and curvature norms needed for the unchanged Gaussian transfer. On the bad common band the entire fast space has the gap in (33); use the same test and its all-form half-moment estimate on $h$. The compact-to-Gaussian comparison has the accepted fixed inverse powers of $B$. The original complete-discard decomposition then proves (34). Physical and slow radii are compared only on the original output gate. No spectral filter is commuted through a scalar neck multiplier or a fast projection.

If this child is a factor of the original stopped product, its Hamiltonian strongly commutes with the other factors and $H_{\rm child}\le H_s$. Consequently (34) gives, for every bounded Borel $f$ with finite displayed supremum,

$$
\boxed{
\|\Omega^{3/2}\mathcal D_{\rm neck}f(H_s)\|
\le C_N\sup_{\lambda\ge0}(1+\lambda)^{3/2}|f(\lambda)|.
}
\tag{40}
$$

In particular a sharp bounded stopped band is allowed, including continuous spectrum and a band meeting $q^2$. The operator order in (40) is essential: the original neck localization is applied after the filter.

## Output refinement discard in the actual source

The preceding input-side theorem has an output-side consequence by adjointness. On an unchanged terminal output product, let $\kappa_0$ be a real buffered neck multiplier satisfying the hypotheses of (33), and let $\Gamma_{\rm aux}$ be that child's collared extraction, with the original local section, gate and band convention. Define the self-adjoint local reconstruction defect

$$
\mathcal D_0
=\kappa_0(I-\Gamma_{\rm aux}^*\Gamma_{\rm aux})\kappa_0,
\qquad
\kappa_0^2
=\kappa_0\Gamma_{\rm aux}^*\Gamma_{\rm aux}\kappa_0+\mathcal D_0.
\tag{41}
$$

The local copied-discard estimate (34), followed by bounded synthesis if needed, gives $\|\zeta^{3/2}\mathcal D_0P_I(H_s)\|\le C_{N,b}$ for any $I\subset[0,b]$. Here $\zeta$ measures the original free centers of this output product. The auxiliary operation acts only in the stopped child; its spectator dependence is multiplication. Hence $\mathcal D_0$ commutes with $\zeta$, as does $P_I(H_s)$. Taking adjoints gives

$$
\boxed{
\|\zeta^{3/2}P_I(H_s)\mathcal D_0\|\le C_{N,b}.
}
\tag{42}
$$

Let $K_{r,cd}$ be any original finite-cut block in (24), with its genuine different-cut input. The accepted critical bound supplies $\|\zeta_cK_{r,cd}\|\le P_N$. Therefore

$$
\boxed{
\|\zeta_c^{5/2}P_I(H_{s,c})\mathcal D_0K_{r,cd}\chi_d\|
\le C_{N,b}\|\zeta_cK_{r,cd}\chi_d\|
\le C_{N,b}P_N\|\chi_d\|.
}
\tag{43}
$$

Both source numerators for this term now have the required weights by (29). The same conclusion applies to any other original correction block with its one-power operator bound. Thus (41) may be inserted on the output side of the actual source: its discard is settled by (43), while the refined kernel $\kappa_0\Gamma_{\rm aux}^*\Gamma_{\rm aux}\kappa_0K_{r,cd}$ is retained exactly. There is no input spectral premise on $\chi_d$ and no commutation of $P_I(H_{s,c})$ through $P_cP_d^*$.

This closes the stopped-child fast-capture loss for an admissible output refinement. Establishing the common refined kernel, phase and diagonal comparison between distinct cuts remains a separate task; the scalar same-axis neck identity by itself does not provide that comparison or verify its terminal collar. The original forest is unchanged, and full stopped-band propagation remains open.

The [forty-eighth-batch cross-cut comparison](stopped-cross-cut-kernel.md) establishes the actual common-kernel and original-phase comparison on admissible same-axis three-block overlaps, and closes the common-plateau diagonal mismatch with the required weighted source bounds. It also closes the finite-fermion color-alignment error between different axes. The remaining internal orbital variables, scalar transition terms and coverage by the original admissible refinements remain open, so the full stopped-band criterion is not yet established.
