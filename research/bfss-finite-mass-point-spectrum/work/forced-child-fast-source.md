# Forced child fast source

## Result

The compact-line argument in [Eigenstate fast source](eigenstate-fast-source.md) extends to an actual child coefficient with a forced canonical supercharge equation. The child need not be an eigenstate of its Hamiltonian. One total-radius weight on the existing charge source suffices to give three-halves weights on the complete child discard and five-halves weights on the new intrinsic intertwining error. The extracted existing source keeps its original weight and remains explicit in the coefficient equation.

Consider a canonical physical product consisting of a selected BFSS child of rank $n\ge2$, physical spectator blocks, and free spectator centers. Let $x$ be the child coordinate, $r=|x|$, and let $z$ contain every other canonical bosonic coordinate. Its physical product charges and common form are

$$
D_\alpha=Q_{n,\alpha}+\Pi_nD_{{\rm sp},\alpha},
\qquad D_\alpha^2=H_n+K_{\rm sp}=:H,
\qquad q[u]=\|D_\alpha u\|^2.
\tag{1}
$$

All tensor products are graded. The spectator Hamiltonian is the canonical tensor sum, so $K_{\rm sp}\ge0$. It is not a previously corrected comparison operator with a nonlocal connection. Corrections already retained at an earlier stage may instead be included in the forcing below.

Fix $0<\delta\le1$ and define

$$
R_c(z)=\sqrt{R_0^2+\delta^2|z|^2},
\qquad \Omega=\sqrt{R_0^2+r^2+|z|^2}.
\tag{2}
$$

Use precisely the complete child map $F=\mathcal A V$, $S=F^*$, and moving scalar partition of [Ancestor-adapted child frame](ancestor-adapted-frame.md), with exterior activity only where $r\ge R_c(z)$. Its core is retained. On exterior coefficient components put

$$
\omega_j(b,z)=\sqrt{R_0^2+B_j^2+|z|^2};
\tag{3}
$$

on the core put $\omega_0=\Omega$, and denote the diagonal coefficient weight by $\omega$. On every analyzed exterior support, and on the slightly enlarged auxiliary collar, $B_j\ge c\delta\omega_j$. Thus the child fast gap is at least $c_{n,\delta}\omega_j$. The constants may also depend on the total canonical product rank, denoted by $N$. Take $R_0$ above the established child exterior scale and large enough that these gaps dominate $2\varepsilon$ and the tail coercivity used below holds.

Let $\varepsilon\ge0$, and let $u$ belong to the ordinary product form domain and satisfy, componentwise in a finite physical multiplet,

$$
D_\alpha u=\sqrt\varepsilon\,u\Gamma_\alpha+g_\alpha,
\qquad \Gamma_\alpha^*=\Gamma_\alpha,
\quad \Gamma_\alpha^2=I,
\qquad G:=\|\Omega g_\alpha\|_{\rm rms}<\infty.
\tag{4}
$$

Here the right matrices are constant and $\|h_\alpha\|_{\rm rms}^2=16^{-1}\sum_\alpha\|h_\alpha\|^2$. No domain condition on $D_\alpha g_\alpha$ is assumed. There is a bounded self-adjoint multiplication extension $\widetilde W_\alpha$ of the exact child common-band diagonal, zero on the core, such that

$$
\widehat D_\alpha=T_\alpha^{\rm new}+\widetilde W_\alpha-K_\alpha,
\qquad K_\alpha=\mathcal A\mathcal C_\alpha\mathcal A^*,
\tag{5}
$$

is self-adjoint on the ordinary coefficient product domain. With

$$
\eta=Fu,
\qquad d=(I-\mathcal A^*\mathcal A)Vu,
\qquad E_\alpha u=(\widehat D_\alpha F-FD_\alpha)u,
\tag{6}
$$

the complete conclusion is

$$
\boxed{
\begin{aligned}
&\|\Omega^{3/2}d\|+\|\Omega^{3/2}(u-SFu)\|<\infty,\\
&\|\omega^{5/2}E_\alpha u\|_{\rm rms}<\infty,\\
&\widehat D_\alpha\eta
=\sqrt\varepsilon\,\eta\Gamma_\alpha+Fg_\alpha+E_\alpha u,\\
&\|\omega Fg_\alpha\|_{\rm rms}\le G.
\end{aligned}}
\tag{7}
$$

In particular, (7) does **not** claim a five-halves weight on $Fg$ or on the sum $Fg+Eu$. Keeping the exact $\widetilde W$ on the left is also part of the statement.

For fixed cutoffs, a constant $C_{N,\delta}$ bounds the sum of the squared weighted norms in the first two lines of (7) by

$$
C_{N,\delta}\mathcal M,
\qquad
\mathcal M=q[u]+\|u\|^2+G^2.
\tag{8}
$$

The constants come from the accepted finite-order child estimates, the canonical product Yukawa bound, and powers of $\delta^{-1}$; no chart count or inverse internal spectral threshold enters. They can be chosen polynomial in the ranks and $\delta^{-1}$ and independent of $\varepsilon$ after imposing $R_0\ge C_{N,\delta}(1+\varepsilon)$ in addition to the established child exterior scale; no optimized exponent is asserted. Thus the unsquared bound has exactly the form $A_{N,\delta}(q[u]^{1/2}+\|u\|+G)$. Equation (4) also gives $q[u]\le2\varepsilon\|u\|^2+2R_0^{-2}G^2$. Written 2026-10-12, seventeenth batch.

## Weak forced identity

Use the inner product linear in its second argument. Testing each equation (4) with $D_\alpha\phi$, then moving the constant right matrix in the multiplet pairing, gives the exact form identity

$$
q(\phi,u)-\varepsilon\langle\phi,u\rangle
=\ell_g(\phi),
\qquad
\ell_g(\phi)=\frac1{16}\sum_\alpha
\left[\langle D_\alpha\phi,g_\alpha\rangle
+\sqrt\varepsilon\langle\phi,g_\alpha\Gamma_\alpha\rangle\right].
\tag{9}
$$

This is the form meaning of $(H-\varepsilon)u=16^{-1}\sum_\alpha(D_\alpha g_\alpha+\sqrt\varepsilon g_\alpha\Gamma_\alpha)$. The right side of (9) is defined on the ordinary form domain; no derivative of $g$ is taken.

For a bounded real Lipschitz scalar multiplier $m$, scalar IMS yields

$$
q[mu]-\varepsilon\|mu\|^2
=\frac12\|\nabla m\,u\|^2
+\operatorname{Re}\ell_g(m^2u).
\tag{10}
$$

The gradient here and below is the full physical product gradient. Under a child slice unitary it means its exact transported gradient, including metric and half-density terms. The identity is not an assumption that the charge form controls an arbitrary unweighted flat gradient.

The canonical product has $V_{\rm tot}\ge0$ and Yukawa multiplier $F_{\rm tot}\ge-C_N\Omega$. The same bounded-weight charge argument as at the first root therefore gives

$$
\int\Omega^{-1}
\left(|\nabla u|^2+V_{\rm tot}|u|^2\right)
\le C_N\left(q[u]+\|u\|^2\right).
\tag{11}
$$

All spectator coordinates enter $\Omega$. Gauge-invariant radial multiplication preserves each physical factor. Formula (11) is proved first with bounded radial cutoffs and then by form closure.

## Forced fast tail

Write the actual exterior multipliers as $a_j=\rho_1(r/R_c(z))\chi_j(x)$. Their complete physical derivative budget, including spectator derivatives, satisfies

$$
\sum_{j\ge0}|\nabla a_j|^2
\le \frac{C_n}{(R_c(z)+r)^2}
\le C_{n,\delta}\Omega^{-2}.
\tag{12}
$$

On an exterior root support the ordered child gap gives $V_n\ge c_nr^2t_j^2$. Since $r\ge R_c(z)$ there, $r\ge c\delta\Omega$. Choose the same fixed $\vartheta(t)$ as in the root proof: zero for $t\le1/4$, one for $t\ge1/2$, and in particular one on the original fast-gate derivative support. On this tail,

$$
V_n\ge c_{n,\delta}\Omega^2.
\tag{13}
$$

For sufficiently large $R_0$, this dominates the entire product Yukawa lower bound and $\varepsilon$. Hence, for vectors supported in the indicated tail,

$$
q[h]-\varepsilon\|h\|^2
\ge c_{N,\delta}
\left(\|\nabla h\|^2+\|\Omega h\|^2\right),
\qquad
q[h]\le C_{N,\delta}\bigl(q[h]-\varepsilon\|h\|^2\bigr).
\tag{14}
$$

Take positive bounded radial truncations $\Omega_T\uparrow\Omega$, with $\Omega_T\le\Omega$ and $|d\Omega_T|\le C$, and set $m_{j,T}=\Omega_T^{1/2}a_j\vartheta(t_j)$. Equation (11), the derivative budget (12), and (13) give

$$
\sum_j\|\nabla m_{j,T}\,u\|^2
\le C_{N,\delta}\left(q[u]+\|u\|^2\right).
\tag{15}
$$

In particular, the fast-cutoff derivative costs $\int\Omega\sum_j a_j^2\mathbf1_{t_j\ge1/4}|u|^2$, which is bounded by $C\int\Omega^{-1}V_n|u|^2$. No chart count is inserted.

For the new term in (10), use the first-order product rule

$$
D_\alpha(m_{j,T}^2u)
=m_{j,T}D_\alpha(m_{j,T}u)
+[D_\alpha,m_{j,T}]m_{j,T}u.
\tag{16}
$$

Summed Cauchy--Schwarz, $\sum_jm_{j,T}^2\le\Omega$, and the corresponding derivative budget give

$$
\sum_j|\ell_g(m_{j,T}^2u)|
\le C_{N,\delta}(1+\sqrt\varepsilon/R_0)
G\left[\sum_j\bigl(q[m_{j,T}u]-\varepsilon\|m_{j,T}u\|^2\bigr)\right]^{1/2}.
\tag{17}
$$

For the commutator term one uses $\sum_j|\nabla m_{j,T}|^2\le C_{n,\delta}\Omega$ pointwise and $\|m_{j,T}u\|\le R_0^{-1}\|\Omega m_{j,T}u\|$. Thus the same $G$ controls it. Young's inequality in (10), followed by Fatou and subtraction of the multiplier derivatives in (15), proves the complete tail bound

$$
\boxed{
\sum_j\int a_j^2\left[
\Omega^3\mathbf1_{t_j\ge1/2}|u|^2
+\Omega\mathbf1_{\operatorname{supp}d\zeta_j}|\nabla u|^2
\right]\le C_{N,\delta}\mathcal M.}
\tag{18}
$$

The second term includes spectator derivatives. The first term covers the entire removed fast tail.

## Complete localized source

For each actual low-band or high-band scalar localization $a$, including its original root factor and fast gate, put $p=au$. Its equation is

$$
q(\phi,p)-\varepsilon\langle\phi,p\rangle
=\ell_g(a\phi)+\langle\phi,f_0\rangle
-\langle\nabla\phi,F_1\rangle,
\quad
f_0=-\tfrac12\nabla a\cdot\nabla u,
\quad F_1=-\tfrac12u\nabla a.
\tag{19}
$$

The formula is then transported through the exact child slice map. The expression $\ell_g(a\phi)$ already includes all commutators of $D_\alpha$ with $a$ acting in its test argument. It must not be replaced by an unqualified $L^2$ term $D_\alpha(ag_\alpha)$.

The radial, angular, and common-band derivatives are bounded by $C_{n,\delta}/\Omega$ in the actual physical symbol. The fast-gate derivative is bounded and has the shell controlled in (18). Consequently the complete localization budget is

$$
\sum_j\left(\|\omega_j^{1/2}f_{0,j}\|^2
+\|\omega_jF_{1,j}\|^2\right)
\le C_{N,\delta}\mathcal M.
\tag{20}
$$

This uses no second derivative of a root cutoff. The common-band transition is differentiated only inside its smooth low-band collar. The adaptive scalar partition is differentiated in both child and spectator variables.

## Forced compact complement test

In a single low-band ordered tube, use the compact normalized common line $J_h$ and $P_h=J_hJ_h^*$ from the root argument, with hard fast tube $|t|<h$ and $h>4$. Let $Q_h=I-P_h$. The section and its compact cutoff depend only on child slow coordinates $b$ and have even fast parity. Thus

$$
Q_h(\Pi_nD_{{\rm sp},\alpha})J_h=0,
\qquad
J_h^*(\Pi_nD_{{\rm sp},\alpha})Q_h=0
\tag{21}
$$

on the ordinary product core, and then by form closure. There is no hidden spectator normal row or column. Spectator derivatives of the moving scalar cutoff have already entered (19).

The local Friedrichs form is taken on the actual slow collar, which may depend on $z$, intersected with the fixed hard fast tube. Both $P_h$ and $Q_h$ preserve it: projection does not change $(b,z)$ support, its fast line vanishes at the tube boundary, and the established child line estimates preserve the child form. The spectator product rule gives the remaining form preservation. No self-adjoint Dirac condition at the moving boundary is imposed.

The child restricted complement gap and nonnegative spectator form imply

$$
q_H[v]\ge c_{n,\delta}\|\omega^{1/2}v\|^2,
\qquad Q_hv=v.
\tag{22}
$$

The full product kinetic form is controlled there: $K_{\rm tot}+V_{\rm tot}\le q_H+C_N\langle\omega\rangle\le C_{N,\delta}q_H$. In addition the accepted tube estimate controls $\nabla_bv$ and the child slow curvature multiplier $\delta_bv$. These assertions hold also with bounded scalar slow weights multiplying $v$.

Decompose the actual localized vector as $p=J_h\eta+v$. Define the complete product compressed charge and normal column

$$
A_{h,\alpha}=J_h^*D_\alpha J_h,
\qquad \mathfrak B_{h,\alpha}=Q_hD_\alpha J_h,
\qquad
a_*:=\|A_{h,\alpha}\eta\|_{\rm rms},
\quad b_*:=\|\omega\mathfrak B_{h,\alpha}\eta\|_{\rm rms}.
\tag{23}
$$

Both $a_*$ and $b_*$ are finite for the actual coefficient. For $a_*$ use the established ordinary all-form extraction into the full slow-spectator product. For $b_*$, (21) removes spectator columns and $\omega/B\le C\delta^{-1}$ reduces the estimate to the weighted normal column of the root proof. Its child curvature budget and weighted child slow gradient are bounded by (11) and the all-form extraction estimate. Equivalently, the weighted canonical product estimate

$$
\|\omega^{-1/2}\nabla_{b,z}\eta\|^2
\le C_{N,\delta}\left(R_0^{-1}q_{s+{\rm sp}}[\eta]+\|\eta\|^2\right)
\tag{24}
$$

follows by applying its canonical charge to $\omega^{-1/2}\eta$ and using the total Yukawa lower bound. No unweighted gradient of $\eta$ is assumed.

Choose bounded $w_T(\omega)\uparrow\omega$, $w_T\le\omega$, $|dw_T|\le C$. Scalar multiplication commutes with $P_h$. Thus $\phi=w_T^2v$ is a valid restricted-form test in (19). Put $X_T=q_H[w_Tv]^{1/2}$. The old terms in that test satisfy exactly the root multiplier estimates, with $B$ replaced by the comparable $\omega$:

$$
X_T^2\le C_{N,\delta}
\left(\mathcal F+R_0^{-1/2}a_*+b_*\right)X_T
+C_{N,\delta}\|v\|^2
+C\,|\ell_g(a w_T^2v)|,
\quad
\mathcal F=\|\omega^{1/2}f_0\|+\|\omega F_1\|.
\tag{25}
$$

Here $\varepsilon\|w_Tv\|^2$ has been absorbed using (22). In the mixed charge-form term, the normal row has coefficients $O(B^{-1})$, $O(B^{-3/2})\nabla_b$, and $O(B^{-3/2})\delta_b$, just as at the root; its spectator part is zero by (21). This yields the factor $R_0^{-1/2}a_*$. The other mixed term uses $b_*$ and the charge product rule. All physical divergence terms use the full kinetic control following (22).

The new forcing term is controlled without differentiation of $g$. On the physical pullback of the test,

$$
D_\alpha(a w_T^2v)
=a w_TD_\alpha(w_Tv)+[D_\alpha,a w_T]w_Tv.
\tag{26}
$$

The first term pairs with $g$ at cost $\|\Omega ag\|_{\rm rms}X_T$. The commutator contains a bounded derivative of $w_T$, derivatives $O(\omega^{-1})$ of the slow cutoffs, and the bounded original fast-gate derivative. Its pairing is bounded by $C_{N,\delta}GX_T$, since $\|w_Tv\|\le C_{n,\delta}R_0^{-1/2}X_T$. The energy part of (9) costs at most $C_{n,\delta}\sqrt{\varepsilon/R_0}\,GX_T$. Summing the branches uses $\sum_j a_j^2\le1$ and the quadratic derivative budget; in particular no copy of $G$ is paid separately for every chart. Therefore

$$
\sum_j|\ell_g(a_j^{\rm loc}w_{j,T}^2v_j)|
\le C_{N,\delta}(1+\sqrt{\varepsilon/R_0})
G\left(\sum_jX_{j,T}^2\right)^{1/2}.
\tag{27}
$$

Young's inequality in (25), followed by the complement gap, Fatou, weak form compactness, and closedness, proves

$$
\boxed{
\sum_j\left[
q_{H,j}[\omega_jv_j]
+\|\omega_j^{3/2}v_j\|^2
+\|\omega_j\nabla_{b,z}v_j\|^2
+\|\omega_j\delta_{b,j}v_j\|^2
\right]\le C_{N,\delta}\mathcal M.}
\tag{28}
$$

The convergence in $L^2$ of $w_Tv$ follows first from the gap and the resulting three-halves moment. No ambient Hamiltonian domain for $v$, no differentiated projection of $g$, and no commutation through a complement resolvent is used.

## Transition and complete discard

Transfer (28) from the compact line to the actual common Gaussian line. The difference has arbitrarily high fixed inverse powers of $B$, together with the needed child parameter derivatives. Equation (24) controls derivative terms on the retained coefficient. The common section has no spectator dependence, so spectator transfer derivatives act only on that coefficient and obey the same estimate. If

$$
u_j=U_j\zeta_ja_ju,
\qquad w_j=\sigma_j(1-P_j)u_j,
\tag{29}
$$

then the three weighted norms in (28) needed for $w_j$, namely $\omega_j^{3/2}w_j$, $\omega_j\nabla_bw_j$, and $\omega_j\delta_{b,j}w_j$, satisfy the same summed bound.

For the bad common band use the same smooth scalar $\tau_j$ as at the root, covering $1-\sigma_j$ and with $|d\tau_j|\le C_n/B_j$. On its support the whole frozen space has gap $c_nB_j$. Adding the nonnegative spectator form and repeating (25)--(27) with no retained line gives

$$
\sum_j\|\omega_j^{3/2}\tau_ju_j\|^2
+\sum_j\int_{\rm tr}\omega_j^3\|u_j(b,z)\|_f^2\,db\,dz
\le C_{N,\delta}\mathcal M.
\tag{30}
$$

Only the smooth low-band collar is differentiated; no discontinuous high-band eigensection is introduced.

The exact complete discard has zero core component and exterior components

$$
\begin{aligned}
d_j&=(1-\zeta_j^2)a_ju
+\zeta_jU_j^*(I-\sigma_j^2P_j)u_j,\\
(I-\sigma_j^2P_j)u_j
&=\sigma_jw_j+(1-\sigma_j^2)u_j.
\end{aligned}
\tag{31}
$$

The first term is controlled by (18); the others by (28)--(30). On the output gate, $\Omega^2=\omega_j^2+|t_j|^2$ with $|t_j|\le2$. Thus the weights are comparable. Finally $(I-SF)u=V^*d$ and $V^*$ commutes with the physical $\Omega$. This proves both discard assertions of (7) for the actual contraction, rather than an idealized orthogonal fast projection.

## Retained diagonal and intrinsic error

Extend the exact self-adjoint child diagonal $W_{j,\alpha}$ by multiplication with real gauge-invariant collars in its smooth band and ordered cone, and with an adaptive radial collar in $B_j/R_c(z)$. All collars equal one on the analyzed coefficient and vanish before their respective boundaries. The common bound $\|W_{j,\alpha}\|\le C_n/B_j$ then gives the ambient bound

$$
\|\omega\widetilde W_\alpha\|\le C_{N,\delta}.
\tag{32}
$$

The extension is a bounded self-adjoint multiplier; its $z$ dependence creates no charge source, because the extension is retained as multiplication in (5). Auxiliary extraction-collar derivatives vanish on the actual branch support, as in the ancestor theorem.

The exact frame cancellation, now using the full product symbol in $\mathcal C_\alpha$, is

$$
E_\alpha u
=\widetilde{\mathcal R}_\alpha Vu
+\mathcal A\mathcal C_\alpha d.
\tag{33}
$$

The local row $\widetilde{\mathcal R}$ contains no $-W\eta$ term. The complete scalar partition satisfies $\|\Omega\mathcal C_\alpha\|\le C_{N,\delta}$, including the derivative of $R_c(z)$. Hence gated fiber contraction gives

$$
\|\omega^{5/2}\mathcal A\mathcal C_\alpha d\|
\le C_{N,\delta}\|\Omega^{3/2}d\|.
\tag{34}
$$

The local row is controlled by the same actual components as at the first root:

* Common fast feedback costs $C_{N,\delta}\|\omega\delta_bw\|$, using the common fast column bound $C_n\delta_b/B^{3/2}$.
* The normal section row and static exact remainder cost $C_{N,\delta}\|\omega^{3/2}w\|$.
* The derivative remainder costs $C_{N,\delta}\|\omega\nabla_bw\|$.
* The common-band transition costs $C_{N,\delta}\|\mathbf1_{\rm tr}\omega^{3/2}u_j\|$, retaining its exact physical Clifford symbol.
* The original fast-gate row uses a fixed fifth or higher common Gaussian moment on $|t|\ge1$, giving a bound $C_{N,\delta}\|u\|$ after the five-halves weight. The matching root label and quadratic partition are retained.

There is no additional spectator local row: (21) and the extraction-collar plateau remove it. All spectator derivatives of the scalar partition are instead included in (34). Equations (28)--(34) prove the five-halves intrinsic estimate in (7).

For later compression it is useful that the same factorization works at every fixed nonnegative exponent $p$:

$$
\begin{aligned}
\|\omega^{p+1}K_\alpha\omega^{-p}\|
&\le C_{N,\delta}(1+4/R_0^2)^{p/2},\\
\|\omega^{p+1}\widetilde W_\alpha\omega^{-p}\|
&\le C_{N,\delta}.
\end{aligned}
\tag{35}
$$

For the first line insert the common pre-extraction weight between the three factors of $\mathcal A\mathcal C\mathcal A^*$: analysis at exponent $p+1$ is a contraction, the middle factor is $\Omega\mathcal C$, and synthesis at exponent $p$ costs the displayed fixed-fast-gate factor. The second line follows because $\widetilde W$ is multiplication. No new radial commutator estimate is assumed.

Finally, all-form extraction already places $\eta$ in the ordinary coefficient charge domain. Substituting (4) into (6) gives the exact last two lines of (7). The weighted fiber contraction proves $\|\omega Fg\|\le\|\Omega g\|$. This last step transports the existing forcing; it supplies no extra decay for that forcing. The new lemma is a single adaptive child operation and does not itself assert recursive propagation or exclusion of positive point spectrum.
