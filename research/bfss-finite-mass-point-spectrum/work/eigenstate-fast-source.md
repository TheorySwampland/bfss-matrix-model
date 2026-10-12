# Eigenstate fast source

Seventeenth-batch continuation: [Forced child fast source](forced-child-fast-source.md) extends the local gain to a canonical product with one-power weighted forcing. [Recursive eigenstate source](recursive-eigenstate-source.md) uses that lemma to propagate the complete $5/2$ source and $3/2$ physical reconstruction through the adaptive forest, retaining each compressed diagonal, connection and contraction-defect feedback.

## Result

An actual physical eigenstate supplies one additional radial power for the complete first-root discarded vector. The local argument uses the positive Hamiltonian complement as a restricted form, with a compact fast line. It does not invert a compressed charge or assume that a vector in the compressed operator domain belongs to the ambient Hamiltonian domain.

Let $H_N\Psi=\varepsilon\Psi$, and use the complete binary root extraction $F=\mathcal A V$, synthesis $S=F^*$, and geometric connection $K_\alpha=\mathcal A\mathcal C_\alpha\mathcal A^*$ of [Common frame connection](common-frame-connection.md). The statement applies componentwise to the actual physical charge multiplet, so write

$$
Q_\alpha\Psi=\sqrt\varepsilon\,\Psi\Gamma_\alpha,
\qquad \eta=F\Psi,
\qquad d=(I-\mathcal A^*\mathcal A)V\Psi.
\tag{1}
$$

The core is retained. On the exterior coefficient components use the slow radii $B_j$; on the core use $R+r$. Denote this multiplication operator by $\mathsf B$. Take $R$ above the polynomial exterior scales already required in [Ordered block Schur form](block-schur.md) and [Smooth common fast band](common-fast-band.md), and large enough that the complement gaps dominate $2\varepsilon$. No division by an internal spectral threshold occurs below.

Let $\widetilde W_\alpha$ be a bounded self-adjoint diagonal extension of the exact common-band multiplication $W_{j,\alpha}$, equal to it on every analyzed exterior coefficient and zero on the core. Its construction is given below. Then

$$
\boxed{
\begin{aligned}
\widetilde D_\alpha
&=D^0_\alpha+\widetilde W_\alpha-K_\alpha,\\
\widetilde D_\alpha\eta
&=\sqrt\varepsilon\,\eta\Gamma_\alpha+s_\alpha,\\
\|\mathsf B^{5/2}s_\alpha\|_{\rm rms}&<\infty,\\
\|(R+r)^{3/2}d\|&<\infty,\\
\|(R+r)^{3/2}(\Psi-SF\Psi)\|&<\infty.
\end{aligned}}
\tag{2}
$$

Here $\|z_\alpha\|_{\rm rms}^2=16^{-1}\sum_\alpha\|z_\alpha\|^2$, including the Hilbert direct sum over the multiplet and root labels. Constants in the estimates below can be chosen polynomial in $N$, with fixed cutoff and tube choices. In particular, for $R\ge C_N(1+\varepsilon)$ in addition to the established exterior scale, the squared norms in (2) are bounded by $C_N(1+\varepsilon)\|\Psi\|^2$, with an enlarged polynomial $C_N$. No optimal rank exponent is asserted.

The source in (2) includes the root and radial partition, the fast gate, the common-band transition, normal fast feedback, section differentiation, the exact remainder, and the reconstruction discard. The exact $W_\alpha$ is retained on the left. Moving it into the source would require an additional estimate: its previously proved $7/4$ weight alone does not give $5/2$.

This is a complete root statement. It does not assert that every retained child coefficient is an eigenstate of its child Hamiltonian, and makes no recursive forest claim. It also does not remove the core, replace the frame Gram operator by the identity, or assert exact supersymmetry for the coefficient charges. Written 2026-10-12, sixteenth batch.

The same result applies to the smooth spectral-cut root frame used in the two-core comparison. For each discrete label $(e,k)$ it uses the same actual ordered chart and its Gaussian maps; the continuous cut parameter $\tau_{\rm cut}$ is a frame label and has no kinetic derivative. Replace every root-label sum below by the corresponding sum and Bochner label integral in $\tau_{\rm cut}$. The same integrated quadratic partition derivative budget, ordered gap bounds, and Gaussian row and column estimates give every displayed bound and identity, including (2), (40), and (42)--(43). All differentiations are in the physical configuration or slow chart variables, never in the cut label. This assertion concerns that root frame, not a recursive refinement.

## Weighted physical input

Write the physical Hamiltonian form as

$$
q_N[u]=\frac12\|\nabla_Xu\|^2+\langle u,V u\rangle+\langle u,F u\rangle,
\qquad V\ge0,\qquad F\ge-C_Nr.
\tag{3}
$$

The physical gradient is used in this section. After an exact slice unitary, its image includes the slice metric and half-density connection; it must not be replaced silently by an unrelated flat derivative. The weighted physical form estimate of [Moving block energy](moving-block.md) gives

$$
\mathcal G[\Psi]:=
\int\frac{|\nabla_X\Psi|^2+V|\Psi|^2}{1+r}
\le C_N\bigl(q_N[\Psi]+\|\Psi\|^2\bigr)<\infty.
\tag{4}
$$

For completeness, apply the charge product rule to a bounded smooth weight comparable to $(1+r)^{-1/2}$. Its gradient is $O((1+r)^{-3/2})$, while $r/(1+r)$ is bounded. The lower bound for $F$ then separates the weighted kinetic and potential terms. Approximation by bounded radial cutoffs proves (4) on the full form domain. For the eigenstate, $q_N[\Psi]=\varepsilon\|\Psi\|^2$.

Let $a_j=\rho_1\chi_j$ be the exterior scalar root multipliers, and retain $a_0=\rho_0$. [Ordered root partition](root-partition.md) gives

$$
\sum_{j\ge0}a_j^2=1,
\qquad
\sum_{j\ge0}|\nabla_Xa_j|^2\le\frac{C_N}{(R+r)^2},
\qquad
g_j\ge\frac{r}{16N^{3/2}},
\qquad |\nabla_Xt_j|\le C_N
\tag{5}
$$

on the corresponding root supports. The selected axis satisfies $\|X_e\|\ge r/4$, so the block-diagonal radius obeys $r/4\le B_j\le r$, including before the fast gate. The gap estimate also implies

$$
V\ge c_Nr^2t_j^2
\tag{6}
$$

on each root support. All statements involving the root multipliers are weak form statements; their established Lipschitz regularity suffices.

## Eigenstate tail estimate

Choose a fixed Lipschitz function $\vartheta(t)$ that is zero for $t\le1/4$ and one for $t\ge1/2$. It can in particular be one on the derivative support of the original fast gate $\zeta(t)$, which is one for $t\le1$ and zero for $t\ge2$. Let $r_T$ be smooth bounded radial truncations increasing to $r$, with $0\le r_T\le r$ and $|dr_T|\le C$. Initially use the bounded scalar multipliers

$$
m_{j,T}=r_T^{1/2}a_j\vartheta(t_j).
\tag{7}
$$

For a physical eigenstate, the exact scalar localization identity is

$$
q_N[m_{j,T}\Psi]-\varepsilon\|m_{j,T}\Psi\|^2
=\frac12\int|\nabla_Xm_{j,T}|^2|\Psi|^2.
\tag{8}
$$

On the support of $m_{j,T}$, (6) gives $V\ge c_Nr^2$. At the chosen exterior scale this absorbs both the Yukawa lower bound in (3) and $\varepsilon$. Summing (8) therefore controls

$$
\sum_j\left(\|\nabla_X(m_{j,T}\Psi)\|^2
+c_N\int r^2r_Ta_j^2\vartheta(t_j)^2|\Psi|^2\right).
\tag{9}
$$

The right side of (8), summed in $j$, is uniformly finite. The root-derivative and radial-derivative terms are bounded by $C_N\|\Psi\|^2$. The fast derivative term is supported where $t_j\ge1/4$ and is at most

$$
C_N\sum_j\int r a_j^2\mathbf1_{\{t_j\ge1/4\}}|\Psi|^2
\le C_N\int\frac{V}{1+r}|\Psi|^2.
\tag{10}
$$

This uses (6), $r\ge R$, and $\sum_j a_j^2\le1$. There is no factor counting root charts. Fatou's lemma, followed by subtraction of the already controlled multiplier derivatives, proves

$$
\boxed{
\begin{aligned}
&\sum_j\int r^3a_j^2\mathbf1_{\{t_j\ge1/2\}}|\Psi|^2<\infty,\\
&\sum_j\int r a_j^2\mathbf1_{\operatorname{supp}d\zeta(t_j)}
|\nabla_X\Psi|^2<\infty.
\end{aligned}}
\tag{11}
$$

The same argument permits slightly wider fixed shells whenever needed. The first estimate includes the entire removed fast tail, not just the gate transition. Its use of the eigenstate equation is essential; the all-form weighted potential estimate alone supplied only the first tail moment.

## Complete weak localization source

For a real bounded Lipschitz scalar multiplier $a$, the physical commutator has the distributional representation

$$
[H_N,a]\Psi=f_0+\operatorname{div}_X F_1,
\qquad
f_0=-\frac12\nabla_Xa\cdot\nabla_X\Psi,
\qquad
F_1=-\frac12\Psi\nabla_Xa.
\tag{12}
$$

Thus its action on a form test is $\langle\phi,f_0\rangle-\langle\nabla_X\phi,F_1\rangle$. Formula (12), rather than an $L^2$ assertion about $\Delta a$, is used throughout.

Apply (12) to the actual products $a_j\zeta_j\sigma_j$ and to the high-band products used below. On the fast tube, the physical derivative of $\sigma_j(b)$ is bounded by $C_N/B_j$: the slow derivative bound from the common-band note and the bounded chart differential both enter this statement. The radial and root factors have the derivative budget (5). Their source terms satisfy

$$
\|B_j^{1/2}f_{0,j}\|^2+\|B_jF_{1,j}\|^2
\le C_N\left(\|B_j^{-1/2}\nabla_X\Psi\|_{\rm localized}^2
+\|\Psi\|_{\rm localized}^2\right).
\tag{13}
$$

For derivatives of the fast gate, the necessary terms are instead bounded by

$$
C_N\int_{\operatorname{supp}d\zeta_j}
a_j^2\left(r|\nabla_X\Psi|^2+r^2|\Psi|^2\right),
\tag{14}
$$

which is finite by (11). Equations (4), (5), and (11) prove the complete summed source estimate

$$
\boxed{
\sum_j\left(\|B_j^{1/2}f_{0,j}\|^2+
\|B_jF_{1,j}\|^2\right)<\infty.
}
\tag{15}
$$

The exact slice unitaries transport (12)--(15) to their physical sliced forms. The divergence pairing then uses the transported physical gradient. No omitted Vandermonde drift, slow Hessian of the state, or second derivative of a root cutoff is required.

## Compact common line

Work first in one ordered root chart, inside the simple region $U_{20}$ of the common-band construction. Fix a hard fast tube $|t|<h$ with $h>4$, and choose its compact line cutoff to equal one on the original gate support $|t|\le2$. Define

$$
\chi_h=\frac{\zeta_h\chi}{\|\zeta_h\chi\|_f},
\qquad J_h\eta=\chi_h\eta,
\qquad P_h=J_hJ_h^*,\qquad Q_h=1-P_h.
\tag{16}
$$

It has the same parity, neutrality, and equivariance as $\chi$. The common Gaussian moment and derivative bounds show that $P_h-P$ and its first two parameter derivatives have arbitrarily prescribed inverse powers of $B$, in every fixed fast polynomial graph norm, with polynomial rank cost depending on that fixed power.

Let $H_{U,h}$ be the Friedrichs Hamiltonian of the physical sliced form on the ordered slow domain intersected with $U_{20}$ and the hard fast tube. The actual vector $\sigma U_j\zeta_ja_j\Psi$ has zero extension through the band and chart boundaries. Both $P_h$ and $Q_h$ preserve this form domain. The proof is the compact-line domain argument in [Ordered block Schur form](block-schur.md): tube coercivity first controls the slow form, the bounded line commutator controls extraction, and the full column bound controls lifting. It does not require a self-adjoint first-order charge with Dirichlet boundary.

For the common line the frozen estimate is

$$
H_f\ge\lambda_2(H_f)(1-P),
\qquad \lambda_2(H_f)\ge c_NB.
\tag{17}
$$

If $Q_hw=w$, then $\|Pw\|\le\|P-P_h\|\|w\|$. Hence (17), the small compact-line tail, and the unchanged all-charge tube coercivity prove the same complement estimate as for the selected compact line. In particular, for its restricted form $c=q_H|_{Q_hD(q_H)}$,

$$
\boxed{
\begin{aligned}
C=Q_hH_{U,h}Q_h&\ge c_NB,\\
\|B^{1/2}w\|^2+\|\nabla_bw\|^2+\|\delta_bw\|^2
&\le C_Nq_H[w],\qquad w\in Q_hD(q_H).
\end{aligned}}
\tag{18}
$$

The full physical kinetic form on the complement is controlled as well. Indeed, on the fixed tube $r\asymp B$, so (3) and the first estimate in (18) give $K[w]+V[w]\le C_Nq_H[w]$. For the $\delta_b$ term, use the shifted quartic in the tube form and $|[t,t]|\le C_h$; its negative slow Yukawa term is again absorbed by the $B$ moment. Internal block curvature is retained in this argument.

## Weighted normal column

For each physical charge set

$$
A_{h,\alpha}=J_h^*D_\alpha J_h,
\qquad \mathfrak B_{h,\alpha}=Q_hD_\alpha J_h.
\tag{19}
$$

The complete column consists of the nonzero common fast column, the normal section derivative, and the exact remainder. The common fast energy curvature estimate gives

$$
\|B(E_\alpha\chi)\eta\|_{\rm rms}^2
\le C_N V_1[\eta],
\qquad V_1[\eta]=\int\frac{\delta_b^2}{B}|\eta|^2.
\tag{20}
$$

The other columns have coefficients bounded, with fixed fast moments, by $C_NB^{-1}$ on $\eta$ and $C_NB^{-3/2}$ on $\nabla_b\eta$. Compact-line errors have arbitrarily higher decay. Consequently

$$
\|B\mathfrak B_{h,\alpha}\eta\|_{\rm rms}
\le C_N\left(V_1[\eta]^{1/2}+\|\eta\|
+\|B^{-1/2}\nabla_b\eta\|\right).
\tag{21}
$$

The weighted canonical slow estimate applied to $B^{-1/2}\eta$ gives

$$
\|B^{-1/2}\nabla_b\eta\|^2
\le C_N\left(R^{-1}q_s[\eta]+\|\eta\|^2\right).
\tag{22}
$$

Here $F_s\ge-C_NB$ becomes a bounded mass term after multiplication by $B^{-1/2}$. The charge product rule controls $q_s[B^{-1/2}\eta]$ by $R^{-1}q_s[\eta]+O(R^{-3})\|\eta\|^2$. Thus

$$
\boxed{
\|B\mathfrak B_{h,\alpha}\eta\|_{\rm rms}^2
\le C_N\left(V_1[\eta]+\|\eta\|^2+R^{-1}q_s[\eta]\right).
}
\tag{23}
$$

For the actual extracted coefficient, $q_s[\eta]$ is finite by the established all-form extraction result, and $V_1[\eta]$ is bounded by the actual weighted physical curvature budget in [Block complement moment](block-complement-moment.md). Since the original input has compact fast support where $\zeta_h=1$, its compact-line coefficient differs from the original coefficient only by the harmless tail normalization. This proves (23) for the actual compact coefficient as well. No positive radius moment of $\eta$ is assumed.

The corresponding row estimate, including common fast feedback, is

$$
\|J_h^*D_\alpha w\|_{\rm rms}
\le C_N\left(\|B^{-1}w\|+
\|B^{-3/2}\nabla_bw\|+
\|\delta_b B^{-3/2}w\|\right),
\quad Q_hw=w.
\tag{24}
$$

The last term is essential: it uses $e_0\le C_N\delta_b^2/B^3$ instead of falsely assuming that every $E_\alpha$ annihilates the common section. Fixed compact-line tail errors are absorbed in the other terms.

## Complement multiplier lemma

Let an actual localized vector in this tube obey

$$
q_H(\phi,u)-\varepsilon\langle\phi,u\rangle
=\langle\phi,f_0\rangle-\langle\nabla_X\phi,F_1\rangle,
\qquad u=J_h\eta+v,\quad Q_hv=v,
\tag{25}
$$

where the physical gradient on the right denotes its exact slice image. Put

$$
\mathcal F_w=\|B^{1/2}f_0\|+\|BF_1\|,
\quad a=\|A_{h,\alpha}\eta\|_{\rm rms},
\quad b=\|B\mathfrak B_{h,\alpha}\eta\|_{\rm rms}.
\tag{26}
$$

Assume $\mathcal F_w,a,b<\infty$ and $\varepsilon\le c_NR/2$, decreasing the gap constant in (18) if necessary. Then

$$
\boxed{
q_H[Bv]\le C_N\left(\mathcal F_w^2+R^{-1}a^2+b^2+\|v\|^2\right).
}
\tag{27}
$$

To prove it, choose bounded nonnegative $w_T(B)\uparrow B$ with $w_T\le B$ and $|dw_T|\le C$. Scalar multiplication by $w_T$ commutes with the moving fiber projection. Thus $w_T^2v$ is a valid restricted-form test. Write $X_T=q_H[w_Tv]^{1/2}$. Scalar IMS gives

$$
\operatorname{Re}q_H(v,w_T^2v)
=X_T^2-\frac12\|\nabla_Xw_T\,v\|^2
\ge X_T^2-C_N\|v\|^2.
\tag{28}
$$

The energy term is absorbed by (18). The source terms obey

$$
\begin{aligned}
|\langle w_T^2v,f_0\rangle|
&\le\|B^{1/2}f_0\|\,\|B^{-1/2}w_T^2v\|
\le C_N\|B^{1/2}f_0\|X_T,\\
|\langle\nabla_X(w_T^2v),F_1\rangle|
&\le C_N\|BF_1\|X_T.
\end{aligned}
\tag{29}
$$

For the second line, write $\nabla_X(w_T^2v)=w_T\nabla_X(w_Tv)+(\nabla_Xw_T)w_Tv$, and use $w_T\le B$, the physical kinetic control following (18), and the complement gap. This is why the divergence source needs $BF_1$, not an unproved second derivative of the cutoff.

The mixed term in (25) has the exact charge-form splitting

$$
q_H(w_T^2v,J_h\eta)
=\frac1{16}\sum_\alpha\left[
\langle J_h^*D_\alpha(w_T^2v),A_{h,\alpha}\eta\rangle
+\langle Q_hD_\alpha(w_T^2v),\mathfrak B_{h,\alpha}\eta\rangle
\right].
\tag{30}
$$

By (24), $w_T\le B$, and (18),

$$
\|J_h^*D_\alpha(w_T^2v)\|_{\rm rms}
\le C_NR^{-1/2}X_T.
\tag{31}
$$

For example, the fast feedback is bounded by
$\|B^{-3/2}\delta_bw_T^2v\|\le R^{-1/2}\|\delta_bw_Tv\|$; the derivative row follows by expanding $\nabla_b(w_T^2v)$. No derivative of the projection has been dropped: it is already present in (24).

For the second term use the product rule

$$
Q_hD_\alpha(w_T^2v)
=w_TQ_hD_\alpha(w_Tv)+Q_h[D_\alpha,w_T]w_Tv.
\tag{32}
$$

The scalar symbol is bounded on the fixed tube, so (18), $w_T\le B$, and (26) bound its pairing by $C_NbX_T$. Equations (28)--(32) give

$$
\tfrac12X_T^2
\le C_N\left(\mathcal F_w+R^{-1/2}a+b\right)X_T+C_N\|v\|^2.
\tag{33}
$$

Young's inequality is uniform in $T$. The gap and Fatou first give $B^{3/2}v\in L^2$, hence $w_Tv\to Bv$ in $L^2$. Weak form compactness and closedness then give $Bv\in D(q_H)$ and (27). Applying (18) to $Bv$ yields

$$
\boxed{
\|B^{3/2}v\|^2+\|B\nabla_bv\|^2+\|B\delta_bv\|^2
\le C_N\left(\mathcal F_w^2+R^{-1}a^2+b^2+\|v\|^2\right).
}
\tag{34}
$$

This proves a statement about the actual Hamiltonian compression $C$. It neither assumes $v\in D(H_{U,h})$ nor commutes an unbounded radius through $(C-\varepsilon)^{-1}$.

## Actual common complement and transition

Apply the lemma to $u=\sigma_jU_j\zeta_ja_j\Psi$. Its full weak source satisfies (15). Equations (23) and the all-form slow and curvature budgets control the other terms of (27), summed over $j$. Thus (34) holds in the Hilbert direct sum.

Transfer from the compact line back to the common Gaussian line. Put

$$
u_j=U_j\zeta_ja_j\Psi,
\qquad \eta_j=\sigma_jJ_j^*u_j,
\qquad w_j=\sigma_j(1-P_j)u_j.
\tag{35}
$$

The difference from the compact complement is a Gaussian tail column. Its fixed fast moments and parameter derivatives decay faster than any chosen inverse power of $B$. For the derivative transfer, use (22) on the retained coefficient; one does not assume its unweighted gradient. The bound $\delta_b\le CB^2$ handles the curvature multiplier on the tail difference. Choosing a fixed sufficiently high moment in the established Gaussian estimates therefore gives

$$
\boxed{
\sum_j\left(
\|B_j^{3/2}w_j\|^2+
\|B_j\nabla_bw_j\|^2+
\|B_j\delta_{b,j}w_j\|^2\right)<\infty.
}
\tag{36}
$$

The bad-band component is controlled separately. Choose a scalar $\tau(b)$ equal to zero for $e_0/\delta_0\le1/40$ and equal to one for $e_0/\delta_0\ge1/32$. Its nonconstant part lies strictly inside $U_{20}$; extend it as the constant one outside that region. Thus it is smooth wherever differentiation is needed, satisfies $|d\tau|\le C_N/B$, and covers the support of $1-\sigma$. On its support, the entire frozen space has energy at least $c_NB$. The tube coercivity consequently gives a full-space gap for $\tau u_j$.

Repeat the multiplier proof without a retained block, using its complete source (15). It gives

$$
\boxed{
\sum_j\|B_j^{3/2}\tau_ju_j\|^2<\infty,
\qquad
\sum_j\int_{\mathrm{tr}}B_j^3\|u_j(b)\|_f^2\,db<\infty.
}
\tag{37}
$$

Only the smooth low-band collar is differentiated. No derivative of a discontinuous spectral projection or of a degenerate high-band ground line is used.

## Complete discarded vector

Retain the exact factorization of the frame. If $\phi_j=a_j\Psi$, its discarded component is

$$
d_j=(1-\zeta_j^2)\phi_j
+\zeta_jU_j^*(I-\sigma_j^2P_j)u_j.
\tag{38}
$$

The first term has weight $3/2$ by (11). For the second use the exact decomposition

$$
(I-\sigma^2P)u
=\sigma w+(1-\sigma^2)u,
\qquad w=\sigma(1-P)u.
\tag{39}
$$

The first summand is controlled by (36), and $|1-\sigma^2|\le\tau$ controls the second by (37). The output fast gate in (38) makes physical and slow radial weights comparable. The core component has no discard. Therefore

$$
\boxed{\quad\|(R+r)^{3/2}d\|<\infty.\quad}
\tag{40}
$$

This uses the complete contraction $\mathcal A^*\mathcal A$, not an idealized projection. Since $\Psi-SF\Psi=V^*d$ and $V^*$ commutes with physical radial multiplication,

$$
\|(R+r)^{3/2}(\Psi-SF\Psi)\|
\le\|(R+r)^{3/2}d\|.
\tag{41}
$$

## Complete coefficient source

Choose a bounded gauge-invariant slow collar inside $U_{20}$ equal to one on the support of $\sigma_j$, and combine it with the existing ordered-chart collar. Multiplying $W_{j,\alpha}$ by these collars and extending by zero gives the claimed $\widetilde W_\alpha$. It is self-adjoint, has $\|\widetilde W_\alpha\|\le C_N/R$, and acts as the exact $W_{j,\alpha}$ on $\eta_j$. The auxiliary chart collar and this extension collar are constant on the analyzed coefficients, so their derivatives create no additional actual source. They make the coefficient operator well defined on arbitrary tests.

Bounded perturbation gives self-adjointness of $\widetilde D_\alpha=D^0_\alpha+\widetilde W_\alpha-K_\alpha$ on the same domain as $D^0_\alpha$. Its common form domain is unchanged. The exact frame identity becomes

$$
(\widetilde D_\alpha F-FQ_\alpha)\Psi
=\widetilde{\mathcal R}_\alpha V\Psi
+\mathcal A\mathcal C_\alpha d,
\tag{42}
$$

where $\widetilde{\mathcal R}$ is the full local row with the exact diagonal retained. It contains no $-W_\alpha\eta$ term.

The complete local row consists of the following terms, with their weight $5/2$ bounds:

* The common fast feedback is bounded by $C_N\|B\delta_bw\|$, using $\|E_\alpha\chi\|_{f,\rm rms}\le C_N\delta_b/B^{3/2}$.
* The normal section row and the static remainder row are bounded by $C_N\|B^{3/2}w\|$.
* The derivative remainder row is bounded by $C_N\|B\nabla_bw\|$.
* The spectral-cutoff row is bounded by $C_N\|\mathbf1_{\rm tr}B^{3/2}u\|$, including the exact missing-momentum symbol on the fixed tube.
* The original fast-gate row is an adjoint Gaussian row. On its derivative support $|t|\ge1$, a fixed fifth or higher Gaussian moment gives $\|\mathbf1_{|t|\ge1}\chi\|_f\le C_NB^{-5/2}$. Its physical Clifford symbol is bounded by $C_N$ there. The summed weighted gate source is therefore bounded by $C_N\|\Psi\|$, retaining the matching chart label and $\sum_j a_j^2\le1$.

Equations (36)--(37) prove finiteness of all these terms. In particular, no common-kernel assumption is made for the sixteen fast charges.

The original radial and angular partition terms are not estimated against a positive moment of $\eta$. They are canceled by the exact symmetric connection in (42). The remaining geometric term has

$$
\|\mathsf B^{5/2}\mathcal A\mathcal C_\alpha d\|
\le C_N\|(R+r)^{3/2}d\|.
\tag{43}
$$

Indeed, $\mathcal C_\alpha$ commutes with physical radius and $\|(R+r)\mathcal C_\alpha\|\le C_N$ by the scalar partition derivative budget. The gated extraction is a weighted fiber contraction. The core part of (43) is supported where the radial partition changes, and is covered by the same bound. Thus all original chart sources, including their symmetric adjoint correction, remain accounted for.

Combining (36)--(43) with the actual charge multiplet equation (1) proves the complete coefficient equation and source weight in (2). Summation uses quadratic partition budgets and Hilbert direct sums throughout, so the number of root labels never enters the constants. The all-form extraction theorem already places $\eta$ in the coefficient charge domain; the weighted calculation identifies its actual source there.

## Limit of the estimate

The complement gap and eigenstate equation alone would not imply this gain. For example, on $L^2([1,\infty);\mathbb C^2)$ let

$$
n(x)=(\cos(1/x),\sin(1/x)),\quad
H(x)=\varepsilon I+x(I-|n(x)\rangle\langle n(x)|),
\quad P=\operatorname{diag}(1,0).
\tag{44}
$$

Then $QHQ\ge cx$ outside a fixed compact interval, and $\psi(x)=x^{-1}n(x)$ is an $\varepsilon$ eigenvector. It has $x^{1/2}Q\psi\in L^2$ but $x^{3/2}Q\psi\notin L^2$. The additional weighted normal-column estimate (23) is what closes the BFSS argument.

The result also does not upgrade the separate diagonal estimate $B^{7/4}W\eta\in L^2$ to $B^{5/2}W\eta\in L^2$. Keeping $\widetilde W$ on the left of (2) is part of the statement. Any later projection that moves this term to a source needs its own projected estimate.

The original retained core, exact geometric connection, Gram operator, and all internal block energies remain present. Formula (2) is the complete common-fast root eigenstate source needed for subsequent charge analysis; it is not by itself a free-channel representation or a point-spectrum existence argument.
