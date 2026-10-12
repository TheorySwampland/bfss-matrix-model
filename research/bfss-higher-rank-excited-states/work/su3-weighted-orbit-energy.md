# SU(3) weighted orbit energy

Date: 2026-10-12. Status: a uniform weighted orbit energy identity, weighted point/high-band graph bounds, positive proper-child bulk under the actual bounded time-average correction, and a full Hamiltonian high-filter partition estimate. These inputs are assembled into the all-label SU(3) first moment on compact positive intervals in [coupled escape current](su3-coupled-escape.md). No initial full moment, projection locality, or internal kinetic coercivity is assumed. These deductions have not been independently reviewed.

The input is the [actual continuous source map](su3-continuous-source-map.md), the point- and high-band moments in [continuous reconstruction](su3-continuous-reconstruction.md), and the internal extraction and adapted generator in [SU(2) adapted Mourre](su2-adapted-mourre.md). The weak-current context is [the total-radius current](su3-total-radius-current.md) and [the aggregate weak virial](su3-aggregate-weak-virial.md).

## Full orbit identity

Let $H_3\psi=E\psi$, $E>0$. On this eigenspace the normalized physical charges $\Gamma_\alpha=Q_\alpha/\sqrt E$ generate a finite Clifford orbit. Choose the orbit indexed by all ordered-subset monomials, allowing repeated vectors if they occur. For every fixed $\alpha$ there is a permutation $\pi_\alpha$ and unit-modulus signs $\sigma_{\alpha I}$ such that

$$
Q_\alpha\zeta_I=\sqrt E\,\sigma_{\alpha I}\zeta_{\pi_\alpha(I)}.
\tag{1}
$$

Use exactly the same actual extraction $L$, including the same cutoffs, on every orbit vector. Put

$$
f_I=L\zeta_I,\qquad h_I=LQ_\alpha\zeta_I,\qquad
S_\alpha f_I=h_I+F_I,\qquad S_\alpha^2=K=H_2+T_y.
\tag{2}
$$

No internal spectral projection is inserted into the definition of $f_I$. In particular these are the actual coefficients supported in the physical child tube. The source map at input weight zero gives

$$
M^2:=\sum_I\|f_I\|^2\le C\|\psi\|^2,
\qquad
D^2:=\sum_I\|rF_I\|^2\le C_{E_{\max}}\|\psi\|^2,
\qquad r=\langle y\rangle.
\tag{3}
$$

The second estimate follows from the bulk weight $5/2$ and the actual cutoff source of size $r^{-1}$. The leading cutoff need not be cancelled for this energy calculation.

For $N\ge1$ define

$$
w_N(r)=\frac{Nr}{N+r},\qquad m_N=w_N^{1/2}.
\tag{4}
$$

These functions satisfy

$$
w_N\le r,\qquad |dw_N|\le Cw_N/r\le C,
\qquad |dm_N|^2\le C/r.
\tag{5}
$$

For finite $N$, $m_N$ is bounded and Lipschitz and hence preserves the slow charge domain. The orbit permutation gives the exact weighted equality

$$
\sum_I\|m_Nh_I\|^2=E\sum_I\|m_Nf_I\|^2.
\tag{6}
$$

Write $c_N=[S_\alpha,m_N]$. Expanding $S_\alpha(m_Nf_I)=m_Nh_I+m_NF_I+c_Nf_I$ gives

$$
\begin{aligned}
\sum_Iq_K[m_Nf_I]-E\sum_I\|m_Nf_I\|^2
={}&2\operatorname{Re}\sum_I\left\langle h_I,
 w_NF_I+\tfrac12[S_\alpha,w_N]f_I\right\rangle\\
&+\sum_I\|m_NF_I+c_Nf_I\|^2.
\end{aligned}
\tag{7}
$$

Here $m_Nc_N=\tfrac12[S_\alpha,w_N]$ because the charge has scalar differential order one and its zeroth-order part commutes with scalar weights. The inner product is antilinear in its first entry.

The absolute value of the right side is at most

$$
2\sqrt E\,MD+C\sqrt E\,M^2+2D^2+CM^2.
$$

Consequently

$$
\boxed{
\sum_Iq_K[m_Nf_I]
=E\sum_I\|m_Nf_I\|^2+O_{E_{\max}}(\|\psi\|^2),
}
\tag{8}
$$

uniformly in $N$. The norm on either side of (8) may grow with $N$; the difference does not. No passage to an unbounded weight has yet been made, and no first moment was assumed.

## Point and high graph

Let $P$ be an internal spectral projection that strongly commutes with $S_\alpha$. It commutes with $m_N(r)$ as well. Apply $P$ to the complete equation (2), without moving it through a physical cutoff:

$$
S_\alpha(m_NPf_I)
=m_NPh_I+m_NPF_I+[S_\alpha,m_N]Pf_I.
\tag{9}
$$

If the already established center moment is

$$
M_P:=\sum_I\|r^{1/2}Pf_I\|^2<\infty,
$$

then (1), (3), and (5) give

$$
\boxed{
\sup_N\sum_Iq_K[m_NPf_I]
\le 3E M_P+3D^2+CM^2.
}
\tag{10}
$$

This applies to both $P_{\mathrm b}=\mathbf1_{[0,\Lambda]}(H_2)P_{\mathrm{pp}}$ and $P_{\mathrm h}=\mathbf1_{(\Lambda,\infty)}(H_2)$. The reconstruction note gives the quantitative bounds $M_P\le C\|\psi\|^2$ for these two choices; its high-band moment is stronger than the one used here. Bounded spectral support is unnecessary: strong commutation preserves the charge domain even for the unbounded high-energy band. Closedness after $N\to\infty$ also proves $r^{1/2}Pf_I\in D(K^{1/2})$ and the corresponding weighted form bound.

The result controls the weighted $H_2$ and outer kinetic forms of these pieces. It does not assert that $Pf_I$ retains the conic support of $f_I$.

## Localized adapted generator

Write the internal adapted generator as

$$
A_2=I_2a_xI_2^*,\qquad L_2=I_2^*,\qquad
F_2=sL_2-L_2Q_2,
\qquad s^2=-\Delta_x/2,\qquad Q_2^2=H_2.
\tag{11}
$$

The internal slow radius is $b_s=\langle x\rangle$. A useful consequence of the raw SU(2) annular charge blocks is

$$
\|b_sF_2u\|\le C\|u\|_{D(Q_2)}.
\tag{12}
$$

For clarity, this conclusion uses the local estimates, not only the unweighted tail norm of $F_2$. On an internal annulus $b_s\asymp B$, the diagonal defect is $O(B^{-3})\nabla_x+O(B^{-5/2})$, and the complementary row is bounded by $C(B^{-3/2}q[g]^{1/2}+B^{-1}\|g\|)$. The graph-bounded extraction and projection therefore give $\|F_2u_B\|\le CB^{-1}\|u_B\|_{D(Q_2)}$. Localizing with slightly enlarged annuli and summing their squares proves (12); the localization derivatives cost $O(B^{-1})$ and have bounded overlap. The inner cutoff contributes a fixed compactly supported bounded form map.

Free weighted ellipticity gives

$$
\|a_xh\|\le C\bigl(\|b_ssh\|+\|h\|\bigr).
\tag{13}
$$

For example, apply the free charge identity to $b_sh$ and use $[s,b_s]$ bounded; the usual first-order elliptic estimate then bounds $b_s\nabla h$. Now fix $y$ and let $u(B)=f(B,y)$ be supported in $|B|\le\delta r$. The differential charge $Q_2u$ has the same support. The scalar extraction of either vector has $b_s\le C\delta r+C$ on its support. Equations (11)–(13) imply

$$
\boxed{
\|A_2u\|
\le C\delta r\,\|Q_2u\|+C\|u\|_{D(Q_2)}.
}
\tag{14}
$$

The constant is independent of $r$ and the outer-weight truncation. This estimate applies to the full actual coefficient $f$, before any internal spectral projection. It avoids the invalid replacement of $H_2$ by the full internal kinetic energy.

It also survives spectral filtering of the generator. Let $\beta(B)\asymp\langle B\rangle$ be the smooth bounded-gradient internal radius, chosen constant along scalar fast fibers on the embedding support. Equations (12)–(13) first give the global weighted graph estimate

$$
\|A_2u\|\le C\bigl(\|\beta Q_2u\|+\|u\|_{D(Q_2)}\bigr).
\tag{14a}
$$

For real $\eta\in C_c^\infty(\mathbb R)$, the charge functional calculus in the SU(2) position-weight proof makes $[\beta,\eta(H_2)]$ and $[\beta,\eta(H_2)]Q_2$ bounded. Since $\eta(H_2)$ commutes with $Q_2$,

$$
\beta Q_2\eta(H_2)u
=\eta(H_2)\beta Q_2u+[\beta,\eta(H_2)]Q_2u.
$$

Apply (14a) to $\eta(H_2)u$ and use the original support of $u$, rather than a nonexistent support property of $\eta(H_2)u$. This proves

$$
\boxed{
\|\eta(H_2)A_2\eta(H_2)u\|
\le C_\eta\delta r\,\|Q_2u\|
+C_\eta\|u\|_{D(Q_2)}.
}
\tag{14b}
$$

An additional bounded internal correction only changes the final constant.

## Mixed center current

Let $A_{\mathrm{eff}}=\eta(H_2)A_2\eta(H_2)+C_T$, where $C_T$ is a fixed bounded symmetric internal correction. The same estimates apply to $A_2$ plus a bounded correction. Define on the common smooth core

$$
a_N^{(21)}=w_N(r)A_{\mathrm{eff}}
+\tfrac12\{w_N(r),a_y\},
\qquad a_y=\tfrac12(y\cdot p_y+p_y\cdot y).
\tag{15}
$$

The weight commutes with every internal operator. The exact symmetrized commutator is

$$
i[K,a_N^{(21)}]
=w_Ni[H_2,A_{\mathrm{eff}}]
+i[T_y,w_N]A_{\mathrm{eff}}
+i[T_y,\tfrac12\{w_N,a_y\}].
\tag{16}
$$

There is one mixed term, with

$$
i[T_y,w_N]=\tfrac12\{p_y,\nabla_yw_N\},
\qquad
\langle f,i[T_y,w_N]A_{\mathrm{eff}}f\rangle
=\operatorname{Re}\sum_j\langle p_{y_j}f,
(\partial_jw_N)A_{\mathrm{eff}}f\rangle.
\tag{17}
$$

Using (14b) separately at each $y$, the inequality $|dw_N|\le Cw_N/r$ bounds its first term by $C_\eta\delta$ times the weighted child and outer kinetic energies. For the second term, use $|dw_N|\le C$ and the unweighted product form norm. The elementary weighted kinetic identity gives $\|m_N\nabla_yf\|^2=2q_{T_y}[m_Nf]+O(\|f\|^2)$, since $|\Delta w_N|+|dm_N|^2\le C/r$. Hence

$$
\boxed{
\left|\langle f,i[T_y,w_N]A_{\mathrm{eff}}f\rangle\right|
\le C\delta\,q_K[m_Nf]
+C\|f\|_{D(K^{1/2})}^2.
}
\tag{18}
$$

The finite-orbit sum of the last term is bounded by the actual extraction graph estimate. The free outer current in (16) satisfies

$$
\langle f,i[T_y,\tfrac12\{w_N,a_y\}]f\rangle
\ge 2q_{T_y}[m_Nf]-C\|f\|^2,
\tag{19}
$$

because the vector field is $v_N=w_Ny$, its symmetric derivative is at least $w_NI$, and its zeroth-order virial coefficient is uniformly $O(r^{-1})$.

For the initial weak-current identity insert an additional compact outer cutoff. For each fixed $N$ the errors in removing this cutoff are bounded by a constant depending on $N$ times unweighted form tails. Equations (17)–(19) then extend by the displayed bounds. Neither membership in the domain of the unbounded multiplier (15) nor a first moment is presupposed.

## Bounded child-current input

Suppose the filtered child construction supplies a globally bounded symmetric commutator

$$
B_{\mathrm{eff}}=i[H_2,A_{\mathrm{eff}}],\qquad
P_{\mathrm c}B_{\mathrm{eff}}P_{\mathrm c}
\ge 2H_2\eta(H_2)^2P_{\mathrm c}-\varepsilon P_{\mathrm c},
\tag{20}
$$

where $0\le\eta\le1$ and $\eta=1$ on $[0,\Lambda]$. Here $P_{\mathrm c}$ is the entire continuous projection. Equation (20) is an explicit input for the following deduction; a general resolvent $C^1$ assertion alone would not replace its global boundedness. The time-average construction of this child current is proved in [aggregate weak virial](su3-aggregate-weak-virial.md).

Write $P_{\mathrm p}=1-P_{\mathrm c}$. Its weighted norm and form are bounded by (10), since $P_{\mathrm p}$ is contained in the sum of the known bounded point band and high band. Because $w_N$ commutes with these internal projections, the two point–continuous cross terms in $w_NB_{\mathrm{eff}}$ obey Young's inequality: for every fixed $\nu>0$ their absolute value is bounded by

$$
\nu\|m_NP_{\mathrm c}f\|^2
+C_{\nu,B_{\mathrm{eff}}}\|m_NP_{\mathrm p}f\|^2.
$$

The second term is already controlled. Moreover $H_2(1-\eta(H_2)^2)\le H_2P_{\mathrm h}$, and (10) bounds its weighted form. It follows, after summing the actual orbit, that

$$
\sum_I\langle m_Nf_I,B_{\mathrm{eff}}m_Nf_I\rangle
\ge 2\sum_Iq_{H_2}[m_Nf_I]
-(\varepsilon+\nu)\sum_I\|m_Nf_I\|^2-C\|\psi\|^2.
\tag{21}
$$

Thus the off-band terms in this bounded construction are paid by the existing moments and (10). No conic support of a projected coefficient is used.

Let $\mathfrak v_N^{(21)}$ denote the proper-child weak virial form represented by (16). Combining (18), (19), (21), and the full-orbit energy identity (8) gives

$$
\boxed{
\sum_I\mathfrak v_N^{(21)}[f_I]
\ge\bigl((2-C_\eta\delta)E-\varepsilon-\nu\bigr)
\sum_I\|m_Nf_I\|^2-C\|\psi\|^2.
}
\tag{22}
$$

Choose $\delta$ sufficiently small and $\varepsilon+\nu<E_{\min}$ on a fixed positive energy window. The coefficient of the weighted mass is then strictly positive, uniformly in $N$.

Equation (22) is the proper-child bulk lower bound under the proved bounded input (20). The actual weak-current upper bound and matching of the filtered generator are supplied below and in [coupled escape current](su3-coupled-escape.md), which proves the all-label first moment on compact positive intervals. No assembled self-adjointness assertion is needed for that weak eigenstate proof.

## High-filter partition

The already known high-band moment also gives the stronger graph bound

$$
\boxed{\ \|rP_{\mathrm h}f_I\|_{D(K^{1/2})}
\le C\|\psi\|.\ }
\tag{23}
$$

Use bounded Lipschitz truncations of $r$ in (9). Its three terms are bounded by the existing $\|rP_{\mathrm h}f_I\|$, the full-orbit relation, $\|rF_I\|$, and the uniformly bounded gradient of the truncation. Closedness proves (23). The half-weight statement (10) was enough for the proper bulk, but (23) pays the following partition comparison.

Write $\eta=\eta(H_2)$ and $q_{\mathrm{hi}}=1-\eta^2$. The difference caused by filtering the uncorrected generator is

$$
D=\eta A_2\eta-A_2
=-A_2q_{\mathrm{hi}}+[\eta,A_2]\eta.
\tag{24}
$$

The last term is bounded by the established conjugate-operator functional calculus. Fix an outer annulus $r\asymp R$ and an original supported input $v=\theta u_R$, with internal support $\beta\le aR$. Here $\theta$ is the conic partition factor and $u_R$ is the actual enlarged extraction. There is a stronger localized high-filter bound than an estimate by the graph norm of all of $u_R$:

$$
\boxed{\
\|A_2q_{\mathrm{hi}}\theta u_R\|
\le CR\|Q_2q_{\mathrm{hi}}\theta u_R\|+C\|u_R\|.
\ }
\tag{25}
$$

This does not assume support preservation by $q_{\mathrm{hi}}$. To prove it, put $g(t)=\eta(t^2)^2$ and $h(t)=tg(t)$, so $Q_2q_{\mathrm{hi}}v=Q_2v-h(Q_2)v$. Choose nested smooth internal cutoffs $\chi_{\mathrm{in}},\chi_{\mathrm{out}}$ with derivatives $O(R^{-1})$, the first equal to one on the support of $v$ and the second equal to one on the support of the first. Both have support in $\beta\le CR$. The exact tail identity is

$$
\begin{aligned}
(1-\chi_{\mathrm{out}})\beta h(Q_2)v
={}&(1-\chi_{\mathrm{out}})[\beta,h(Q_2)]v\\
&+(1-\chi_{\mathrm{out}})[h(Q_2),\chi_{\mathrm{in}}]\beta v.
\end{aligned}
\tag{26}
$$

The charge functional calculus bounds the first commutator by a constant and the second by $C/R$. Since $\|\beta v\|\le CR\|v\|$, the tail is $O(\|v\|)$. Also $Q_2v$ has the original support. Thus $\|\beta Q_2q_{\mathrm{hi}}v\|\le CR\|Q_2q_{\mathrm{hi}}v\|+C\|v\|$. Inserting this estimate in (14a) proves (25). Bounded truncations justify the unbounded radius in (26); no finite-propagation theorem is needed.

For the complete Hamiltonian partition current, use

$$
\mathcal N(a,\theta;u_R)
=2\operatorname{Re}i\langle a\theta u_R,[K,\theta]u_R\rangle.
\tag{27}
$$

The first-order commutator contains no differentiated potential. The physical local kinetic estimate, with its permissible $R^{1/2}$ graph loss, gives

$$
\|[K,\theta]u_R\|\le CR^{-1/2}n_R,
\qquad
n_R^2=q_K[u_R]+\|u_R\|^2,
\tag{28}
$$

with enlarged supports when a localization derivative is needed. For this calculation $n_R$ denotes only the localized retained graph norm; it need not include bulk-source sequences. Let $w_R=w_N(R)$, comparable to the weight on the annulus, and $H_R=\|Q_2q_{\mathrm{hi}}\theta u_R\|$. Equations (24)–(28) and Young's inequality give, for every fixed $\nu>0$,

$$
\begin{aligned}
|\mathcal N(w_ND,\theta;u_R)|
&\le Cw_RR^{-1/2}n_R(RH_R+\|u_R\|)\\
&\le\nu w_Rn_R^2
+C_\nu w_RR H_R^2
+C_\nu\frac{w_R}{R}\|u_R\|^2\\
&\le\nu w_Rn_R^2+C_\nu R^2H_R^2+C_\nu\|u_R\|^2.
\end{aligned}
\tag{29}
$$

The weight may be placed on the localized $[K,\theta]u_R$ factor in the pairing, so no additional weighted tail norm of $D\theta u_R$ is assumed. A bounded internal correction $C_T$ has the same last two-line estimate with $H_R=0$, after changing its constant. There is no hidden second derivative: (28) uses one ordinary derivative and (25) uses one charge derivative of the high part.

When $\theta u_R$ is the actual retained coefficient on the annulus and $\eta=1$ below the chosen high threshold, (23) pays the sum of the $R^2H_R^2$ terms. If a conic cutoff must be moved through the spectral multiplier, the charge functional calculus gives both $[q_{\mathrm{hi}},\theta]=O(R^{-1})$ and $Q_2[q_{\mathrm{hi}},\theta]=O(R^{-1})$. Indeed, the latter is $-[h(Q_2),\theta]+[Q_2,\theta]g(Q_2)$. These errors contribute only an unweighted square sum after multiplication by $R^2$.

The first term in (29) is an arbitrarily small multiple of the local weighted retained graph. Its absorption belongs to the assembled positive-current argument. This high-filter comparison concerns the full Hamiltonian partition expression (27); it is not a claim that the first-charge partition transport alone exhausts that expression. The separate unfiltered comparison includes its inner complementary component through the inhomogeneous reconstruction and full Hamiltonian conversion in [aggregate weak virial](su3-aggregate-weak-virial.md). The absorption and full first-moment theorem are given in [coupled escape current](su3-coupled-escape.md).
