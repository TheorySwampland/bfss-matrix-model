# Common frame connection

## Result

The smooth common fast band can be assembled over the complete binary root partition with one bounded symmetric geometric correction for all sixteen physical charges. Both analysis and synthesis preserve the corresponding energy form domains, with constants independent of the number of charts. The analysis map retains the radial core.

The fourteenth batch extends this local operation through a [complete adaptive stopping forest](adaptive-forest-frame.md). Its cutoff follows every spectator radius, so the complete weighted source and first-moment reconstruction now survive all recursive child operations. The remaining free-center propagation question retains the physical stopped cores and full connection.

Let $Q_\alpha$, $\alpha=1,\ldots,16$, be the physical charges, and let $q_N$ be their common square form. The construction below gives a contraction $F:\mathcal H_N\to\mathcal K$, its adjoint $S=F^*$, and self-adjoint charges $D_\alpha$ on the coefficient space, with closed form

$$
q_L[\eta]=\frac1{16}\sum_\alpha\|D_\alpha\eta\|^2.
\tag{1}
$$

For $R\ge C_0N^{19/2}$, the following estimates hold on the full form domains:

$$
\boxed{
\begin{aligned}
\|(D_\alpha F-FQ_\alpha)u\|_{\rm rms}
&\le \kappa_{N,R}\,q_N[u]^{1/2}
 +\alpha_{N,R}\|u\|,\\
\|(Q_\alpha S-SD_\alpha)\eta\|_{\rm rms}
&\le \kappa_{N,R}\,q_L[\eta]^{1/2}
 +\alpha_{N,R}\|\eta\|,
\end{aligned}
\qquad
\begin{aligned}
\kappa_{N,R}&=CN^{77/4}R^{-3/2},\\
\alpha_{N,R}&=CN^{17}R^{-1}.
\end{aligned}
}
\tag{2}
$$

Here $\|z_\alpha\|_{\rm rms}^2=16^{-1}\sum_\alpha\|z_\alpha\|^2$. Constants may be increased between displays. The polynomial powers are conservative.

The same common-band analysis has the all-form capture estimate

$$
\boxed{
\|u\|^2-\|Fu\|^2
\le a_{N,R}q_N[u]+b_{N,R}\|u\|^2,
\qquad
\begin{aligned}
a_{N,R}&=CN^{9/2}/R,\\
b_{N,R}&=C\left(N^{9/2}/R+N^{10}/R^2+N^{57/2}/R^3\right).
\end{aligned}
}
\tag{3}
$$

There is also an exact cancellation of scalar chart sources: after inserting the symmetric correction, the remaining geometric source is a bounded row applied to the discarded frame vector. Its three-halves weighted norm is controlled by that vector's first moment, proved below without a moment of the retained coefficient.

The construction does not identify the coefficient space with independent free channels. It retains the core, the Gram operator $G=FF^*$, and the intrinsic common-band error. In particular the sixteen $D_\alpha$ are not asserted to obey the exact physical supersymmetry algebra. Written 2026-10-12, thirteenth batch.

## Physical map

Use the real radial pair $\rho_0^2+\rho_1^2=1$ and the complete homogeneous root partition $\sum_j\chi_j^2=1$ from [Global physical frame reduction](global-frame-reduction.md) and [Ordered root partition](root-partition.md). Put

$$
a_0=\rho_0,\qquad a_j=\rho_1\chi_j,
\qquad \sum_{j\ge0}a_j^2=1.
\tag{4}
$$

The derivative budget is

$$
\sum_{j\ge0}|\nabla a_j|^2\le\frac{CN^4}{(R+r)^2}.
\tag{5}
$$

The support of each exterior branch has ordered cross gap $g_j\ge B_j/(16N^{3/2})$ and $B_j\ge R/2$ after the fixed fast gate $\zeta_j$, supported in $|t_j|<2$. Each exact slice map $U_j$ includes the physical half-density and gauge equivariance.

Let $J_j$ and $\sigma_j$ be the shared ground-section isometry and smooth spectral cutoff in [Smooth common fast band](common-fast-band.md). For the auxiliary component extraction choose a gauge-invariant slow collar $\vartheta_j$, equal to one for $B_j\ge R/2$, $g_j\ge B_j/(16N^{3/2})$, and supported where $B_j>R/4$, $g_j>B_j/(32N^{3/2})$. One can take $|d\vartheta_j|\le CN^{3/2}/B_j$ by applying fixed Lipschitz cutoffs to $B_j/R$ and $N^{3/2}g_j/B_j$. Lipschitz regularity suffices for all charge-form products. Choose the harmless universal gap constant in the common-band construction for this larger cone. The collar equals one on every analyzed branch and does not change the analysis or synthesis below. Define

$$
\begin{aligned}
\mathcal K&=\mathcal H_N\oplus\bigoplus_j
\mathcal H_{{\rm slow},j}^{\rm phys},\\
(Fu)_0&=a_0u,\\
(Fu)_j&=\sigma_jJ_j^*U_j\zeta_j a_ju,\\
S\eta&=a_0\eta_0+
\sum_j a_j\zeta_jU_j^*J_j\sigma_j\eta_j.
\end{aligned}
\tag{6}
$$

Exterior coefficients are extended by zero into the full physical block slow space. Initially one uses a smooth compact physical core and finite coefficient sums. The root cutoffs have support inside the ordered chart, and the common-band cutoff vanishes through its spectral collar. Thus the displayed products have smooth zero extension before the chart and band boundaries. The form estimates below justify closure; no self-adjoint Dirac boundary condition on an ordered cone is introduced.

For operator identities it is convenient to factor (6). Let

$$
Vu=(a_ju)_{j\ge0},\qquad
\mathcal A=\operatorname{diag}
\bigl(I,\vartheta_j\sigma_jJ_j^*U_j\zeta_j\bigr),
\qquad F=\mathcal A V.
\tag{7}
$$

The component extraction is a bounded partial-chart map, extended by zero off the chart. The collar makes its adjoint act only where the root column estimates hold, even for arbitrary coefficient tests. Individual inverse chart maps without the collar and gates are not claimed to preserve a global form domain. The products in (6) do preserve it. We have

$$
V^*V=I,\qquad 0\le\mathcal A^*\mathcal A\le I,
\qquad S=V^*\mathcal A^*,\qquad \|F\|,\|S\|\le1.
\tag{8}
$$

## Symmetric geometric connection

On the direct sum of physical copies define

$$
\mathcal Q_\alpha=\operatorname{diag}(Q_\alpha),\qquad
L_\alpha=\mathcal Q_\alpha V-VQ_\alpha
 =([Q_\alpha,a_j])_j.
\tag{9}
$$

The physical Clifford symbol gives
$[Q_\alpha,a][Q_\alpha,a]^*=\tfrac12|\nabla a|^2I$. Consequently $L_\alpha$ is bounded, $\|L_\alpha\|\le CN^2/R$, and the exact quadratic partition implies

$$
V^*L_\alpha=\sum_j a_j[Q_\alpha,a_j]=0,
\qquad L_\alpha^*V=0.
\tag{10}
$$

Set

$$
\mathcal C_\alpha=L_\alpha V^*+VL_\alpha^*,\qquad
K_\alpha=\mathcal A\mathcal C_\alpha\mathcal A^*.
\tag{11}
$$

Both are bounded and self-adjoint. Explicitly,

$$
(\mathcal C_\alpha)_{jk}
=[Q_\alpha,a_j]a_k-a_j[Q_\alpha,a_k],
\qquad \|K_\alpha\|\le CN^2/R.
\tag{12}
$$

The uncompressed scalar frame is exact:

$$
(\mathcal Q_\alpha-\mathcal C_\alpha)V=VQ_\alpha.
\tag{13}
$$

Indeed $\mathcal C_\alpha V=L_\alpha$. Boundedness of $L_\alpha$ shows that $V$ maps the charge domain into the direct-sum charge domain, and the adjoint identity proves that $\operatorname{ran}V$ reduces the self-adjoint operator $\mathcal Q_\alpha-\mathcal C_\alpha$. On that range it is unitarily equivalent to $Q_\alpha$. This exact statement concerns the scalar partition before the contractive fast extraction.

Let

$$
D^0_\alpha=\operatorname{diag}
\bigl(Q_\alpha,D_{s,j,\alpha}\bigr),
\qquad
D_\alpha=D^0_\alpha-K_\alpha.
\tag{14}
$$

The $D_{s,j,\alpha}$ are the canonical physical block charges on the full slow spaces. Each $D_\alpha$ is self-adjoint on $D(D^0_\alpha)$ by bounded perturbation. Their common form domain is

$$
V_\oplus=D(q_N)\oplus\bigoplus_jD(q_{s,j}),
\qquad
q_\oplus[\eta]=q_N[\eta_0]+\sum_jq_{s,j}[\eta_j].
\tag{15}
$$

The form (1) is closed on $V_\oplus$, and

$$
\left|q_L[\eta]^{1/2}-q_\oplus[\eta]^{1/2}\right|
\le CN^2R^{-1}\|\eta\|.
\tag{16}
$$

The common diagonal $W_{j,\alpha}$ is retained in the error estimates rather than extended outside its band. Its bound $\|W_{j,\alpha}\|\le CN^{14}/B_j$ suffices for (2).

## Exact geometric cancellation

For a physical form vector set

$$
v=Vu,\qquad \eta=Fu,\qquad
d=(I-\mathcal A^*\mathcal A)v.
\tag{17}
$$

On the localized core define the local intertwining row by
$\mathcal R_\alpha v=D^0_\alpha\mathcal A v-
\mathcal A\mathcal Q_\alpha v$. It contains the fast gate, common-band cutoff, normal fast feedback, normal section derivative, exact remainder, and $-W\eta$. Direct substitution of (9)--(11) gives

$$
\boxed{
(D_\alpha F-FQ_\alpha)u
=\mathcal R_\alpha Vu+\mathcal A\mathcal C_\alpha d.
}
\tag{18}
$$

Thus no scalar angular or radial chart source acts directly on the retained coefficient. The complete geometric remainder in (18) involves the discarded vector and is zeroth order. There is no derivative of $d$.

There is a useful equivalent check. Write $K_\alpha^{(1)}=(\mathcal A L_\alpha)F^*$. Then $K_\alpha=K_\alpha^{(1)}+(K_\alpha^{(1)})^*$, and for $\eta=Fu$,

$$
(K_\alpha^{(1)})^*\eta=-F L_\alpha^*d.
\tag{19}
$$

The additional adjoint needed for symmetry therefore contributes another controlled discarded-vector row. It does not introduce an uncontrolled long-range term on analyzed vectors.

To state the weighted bound, use $R+r$ on the physical and core components and $B_j$ on exterior coefficient components. The gated slice has $r^2=B_j^2+|t_j|^2$, so these weights are comparable by universal constants. Equations (5), (11) and weighted fiber contraction yield

$$
\|B^{3/2}\mathcal A\mathcal C_\alpha d\|
\le CN^2\|(R+r)^{1/2}d\|.
\tag{20}
$$

The first moment on the right is finite for every physical form vector. Here is the required estimate. Write $\phi_j=a_ju$, $v_j=U_j\zeta_j\phi_j$. In slice coordinates,

$$
d_j=(1-\zeta_j^2)\phi_j+
\zeta_jU_j^*(I-\sigma_j^2P_j)v_j.
\tag{21}
$$

The first term is bounded by the established weighted removed-fast-tail estimate. For the second, $|1-\sigma^2|\le2|1-\sigma|$ and the band capture estimate control it by the first moment of $(I-\sigma P)v$. Therefore, with

$$
\mathcal F_R=C\left[q_N[u]+A_R\|u\|^2\right],
\qquad A_R=N^{24}/R^2+N^{15/2}/R,
\tag{22}
$$

one obtains

$$
\|(R+r)^{1/2}d\|^2
\le CN^{9/2}\left[q_N[u]+(1+A_R)\|u\|^2\right].
\tag{23}
$$

For the tail term, specifically,
$\sum_j\int r t_j^2|\phi_j|^2
\le CN^3[Q_0/R+(C_N+R^{-3})\|u\|^2]$,
where $Q_0\le q_N[u]+CN^4R^{-2}\|u\|^2$ and $C_N\le CN^{3/2}$; see [Block reconstruction](block-reconstruction.md) and [Block complement moment](block-complement-moment.md). For the band term, use equation (34) of [Smooth common fast band](common-fast-band.md) and sum the tube budget (22). The $R\|d\|^2$ part follows from the same capture and tail bounds. This proves (23) without assuming $u$ or $\eta$ has a first radius moment.

## All-form analysis estimate

All local common-band identities are linear charge identities and do not require an eigenstate equation. Apply equations (33)--(38) and (49)--(51) of [Smooth common fast band](common-fast-band.md) to $v_j=U_j\zeta_j a_ju$. Scalar IMS and the measured fast-gate estimate give

$$
\begin{aligned}
\sum_jq_N[\zeta_j a_ju]
&\le C\left[q_N[u]+N^{15/2}R^{-1}\|u\|^2\right],\\
\sum_j\mathcal F_j&\le\mathcal F_R.
\end{aligned}
\tag{24}
$$

No chart count occurs: scalar IMS uses $\sum_j a_j^2\le1$ and (5), and the fast-gate loss is bounded using the matching branch's $t_j^2$ moment.

Let $w_j=\sigma_j(1-P_j)v_j$ and let $W_w,U_1,K_w,V_w$ denote the summed budgets of the common-band note. At the stated exterior scale,

$$
\begin{aligned}
W_w+U_1&\le CN^{9/2}\mathcal F_R,\\
\sum_jq_{s,j}[w_j]&\le C(\mathcal F_R+\|u\|^2),\\
K_w+V_w&\le C(N^6\mathcal F_R+\|u\|^2).
\end{aligned}
\tag{25}
$$

The middle inequality uses the line commutator $CN^{29/4}/R$; its square is bounded at $R\ge C_0N^{19/2}$. The last inequality is the averaged slow kinetic/potential estimate with Yukawa lower bound $C_NB$, applied to the fast-valued complement. It does not apply an unweighted kinetic estimate to the retained coefficient.

Equation (51) of the common-band note now bounds the intrinsic row, including the spectral transition, by

$$
\|B^{3/2}\mathcal R^{\rm int}_\alpha Vu\|_{\rm rms}
\le C\left(N^{77/4}\mathcal F_R^{1/2}
+N^{65/4}\|u\|\right).
\tag{26}
$$

The fast gate can be estimated directly as an adjoint Gaussian row. On its derivative support, $|t_j|\ge1$ and $|\nabla\zeta_j|\le CN^{3/2}$. The common Gaussian moment gives

$$
\|\mathbf1_{|t|\ge1}\chi_j\|
\le C_k(n\rho/g)^{k/2}
\le C_kN^{5k/2}B_j^{-k/2}.
\tag{27}
$$

With $k=2$, the row norm is at most $CN^{13/2}/B_j$. Thus this gate source costs at most $CN^{13/2}R^{-1}\|u\|$ in the unweighted estimate, without a tail hypothesis on the input. The common diagonal costs $CN^{14}R^{-1}\|u\|$. For the geometric term one can use either (20)--(23) or the simpler unweighted bound $CN^2R^{-1}\|u\|$.

Dividing (26) by $(R/2)^{3/2}$ gives a charge-graph coefficient $CN^{77/4}R^{-3/2}$ and mass terms

$$
C\left(N^{125/4}R^{-5/2}+N^{23}R^{-2}
+N^{65/4}R^{-3/2}+N^{14}R^{-1}\right)\|u\|.
\tag{28}
$$

Every term in (28) is at most $CN^{17}R^{-1}\|u\|$ for $R\ge C_0N^{19/2}$. This proves the first estimate in (2).

On a physical smooth core, extraction has compact slow support and equation (38a) of the common-band note places it in $V_\oplus$. The first bound in (2), the contraction $F$, and closedness of each $D_\alpha$ then extend $F:D(q_N)\to V_\oplus$ and the strong charge identity to the full form domain. In particular,

$$
q_L[Fu]^{1/2}\le(1+\kappa_{N,R})q_N[u]^{1/2}
+\alpha_{N,R}\|u\|.
\tag{29}
$$

## All-form synthesis estimate

For a compact physical slow test, the common normal-column estimate, the diagonal bound, and the derivative of $\sigma_j$ give

$$
\|(Q_\alpha U_j^*J_j\sigma_j\vartheta_j
-U_j^*J_j\sigma_j\vartheta_jD_{s,j,\alpha})\xi_j\|_{\rm rms}
\le C\left[N^{65/4}R^{-3/2}q_{s,j}[\xi_j]^{1/2}
+N^{17}R^{-1}\|\xi_j\|\right]
\tag{30}
$$

on the collar region, with the expressions extended by zero. The collar derivative costs $CN^{3/2}R^{-1}$ in the canonical slow charge and is absorbed in the displayed mass term, including its fast missing-momentum contribution. The full fast charge is included; simultaneous annihilation of $\chi_j$ is not assumed. Multiplication by the fast gate adds at most $CN^{13/2}R^{-1}\|\xi_j\|$, by (27).

To aggregate the columns, first work pointwise in the common physical spinor fiber, before changing to slice coordinates. If $f_j=U_j^*J_j\sigma_j\vartheta_j\xi_j$, then

$$
\left|a_0Q_\alpha\xi_0+
\sum_j a_j\zeta_jQ_\alpha f_j\right|^2
\le |Q_\alpha\xi_0|^2+
\sum_{j:a_j\ne0}|Q_\alpha f_j|^2,
\tag{31}
$$

because $a_0^2+\sum_j a_j^2\zeta_j^2\le1$. The same inequality applies to the column differences in (30). Each term is then integrated using its exact unitary $U_j$; no pointwise half-density bound is needed.

For derivatives of the scalar weights, the operator row formed by $[Q_\alpha,a_j]$ has squared norm $\tfrac12\sum_j|\nabla a_j|^2$. Applied to $(\xi_0,\zeta_jf_j)_j$, it contributes $CN^2R^{-1}\|\xi\|$. For derivatives of the fast gates preserve the matching chart index:

$$
\left|\sum_j a_j[Q_\alpha,\zeta_j]f_j\right|^2
\le\sum_{j:a_j\ne0}|[Q_\alpha,\zeta_j]f_j|^2.
\tag{32}
$$

Equation (27) then supplies the preceding Gaussian tail bound. Combining all gate derivatives into one unrestricted row would lose this matching and is unnecessary.

These arguments prove

$$
\begin{aligned}
q_N[S\xi]^{1/2}
&\le(1+CN^{65/4}R^{-3/2})q_\oplus[\xi]^{1/2}
+CN^{17}R^{-1}\|\xi\|,\\
\|(Q_\alpha S-SD^0_\alpha)\xi\|_{\rm rms}
&\le CN^{65/4}R^{-3/2}q_\oplus[\xi]^{1/2}
+CN^{17}R^{-1}\|\xi\|.
\end{aligned}
\tag{33}
$$

The bounded term $SK_\alpha$ and (16) turn the second inequality into the second estimate in (2). This is valid even when $\kappa_{N,R}$ is not small: the extra mass term is absorbed using $R\ge C_0N^{19/2}$. The finite-sum estimates are uniform. Approximation in $V_\oplus$ and closedness of the physical charges extend $S:V_\oplus\to D(q_N)$ and (33) to the entire direct-sum form domain.

There is also an exact column identity. With $\mathcal B_\alpha=\mathcal Q_\alpha\mathcal A^*-\mathcal A^*D^0_\alpha$ on the localized core, equations (10)--(11) give

$$
Q_\alpha S-SD_\alpha
=V^*\mathcal B_\alpha-
V^*(I-\mathcal A^*\mathcal A)\mathcal C_\alpha\mathcal A^*.
\tag{33a}
$$

The second term is bounded by $CN^2R^{-1}$ and retains the complete contraction $\mathcal A^*\mathcal A$.

## Radial weight commutator

The compressed geometric connection need not commute with the slow radius, but its failure is smaller by two radial powers. Let $\mathsf r$ be physical radius on each physical copy and let $\mathsf B=\operatorname{diag}(r_{\rm core},B_j)$ on $\mathcal K$. For $0\le p\le3$ put

$$
E_p=\mathsf B^p\mathcal A-\mathcal A\mathsf r^p.
\tag{33b}
$$

The core component is zero. On every other component, $|t_j|\le2$ and $r^2=B_j^2+|t_j|^2$ imply $|B_j^p-r^p|\le C_pr^{p-2}$. Fiber contraction therefore gives $\|E_p\mathsf r^{2-p}\|\le C_p$. Since $\mathcal C_\alpha$ commutes with physical radius and $\|\mathsf r\mathcal C_\alpha\|\le CN^2$, one obtains, first on compact radial tests and then as a bounded commutator extension,

$$
\begin{aligned}
[\mathsf B^p,K_\alpha]
&=E_p\mathcal C_\alpha\mathcal A^*
-\mathcal A\mathcal C_\alpha E_p^*,\\
\|[\mathsf B^p,K_\alpha]\|
&\le C_pN^2R^{p-3},\qquad 0\le p\le3.
\end{aligned}
\tag{33c}
$$

The factors involving the exterior/core-transition connection have $r\gtrsim R$. The same argument, using $G=\mathcal A VV^*\mathcal A^*$ and the fact that $VV^*$ commutes with physical radius, gives $\|[\mathsf B^p,G]\|\le C_pR^{p-2}$ for $0\le p\le2$. These commutator estimates control radial weights; they do not supply a free-channel identification or a lower frame bound.

## Capture and form comparison

The capture proof is the same scalar IMS argument as in [Global physical frame reduction](global-frame-reduction.md), with the local positive defect replaced by the common-band one. Precisely,

$$
\|u\|^2-\|Fu\|^2
=\sum_j\|(1-\zeta_j^2)^{1/2}a_ju\|^2
+\sum_j\left(\|v_j\|^2-\|\sigma_jJ_j^*v_j\|^2\right).
\tag{34}
$$

Equation (34) of [Smooth common fast band](common-fast-band.md) bounds the second summand by $CN^{9/2}R^{-1}q_{E,j}[v_j]$. Tube coercivity and the same measured fast-gate IMS estimate give exactly (3). The transition band is included in this loss. Thus $\ker F$ has form gap at least $(1-b_{N,R})/a_{N,R}$ when $b_{N,R}<1$.

For $\xi\in V_\oplus$ and $u\in D(q_N)$, (2) implies the symmetric bilinear comparison

$$
\boxed{
\begin{aligned}
|q_N[S\xi,u]-q_L[\xi,Fu]|
\le{}&2\kappa_{N,R}q_L[\xi]^{1/2}q_N[u]^{1/2}\\
&+\alpha_{N,R}\left(
\|\xi\|q_N[u]^{1/2}+q_L[\xi]^{1/2}\|u\|
\right).
\end{aligned}
}
\tag{35}
$$

Indeed insert $Q_\alpha S\xi=SD_\alpha\xi+\text{column error}$, move $S^*=F$ in the leading pairing, and then use $FQ_\alpha u=D_\alpha Fu-\text{row error}$. No differentiated error or second slow derivative occurs. For $\lambda>0$, the right side is at most

$$
C\left(\kappa_{N,R}+\alpha_{N,R}/\sqrt\lambda\right)
\|\xi\|_{q_L+\lambda}\|u\|_{q_N+\lambda}.
\tag{36}
$$

At $\lambda\asymp N^{-1}$ and $R/N^{35/2}\to\infty$, both this comparison error and $a_{N,R}\lambda+b_{N,R}$ tend to zero. These are all-form estimates, suitable for a self-adjoint form comparison that retains the Gram compatibility and the core. They do not by themselves exclude an embedded eigenvalue, provide a free-channel unitary identification, or remove the internal block Hamiltonians.

## Common multiplet

Suppose a physical multiplet satisfies $Q_\alpha u=\sqrt\varepsilon\,u\Gamma_\alpha$, with the usual right Clifford matrices. The analysis acts identically on every multiplet component. Thus the same self-adjoint coefficient charges satisfy

$$
D_\alpha\eta=\sqrt\varepsilon\,\eta\Gamma_\alpha+e_\alpha,
\qquad \eta=Fu,\qquad
e_\alpha=\mathcal R_\alpha Vu+\mathcal A\mathcal C_\alpha d.
\tag{37}
$$

The **complete** source has a finite three-halves radial weight. To see this, use (26) for the intrinsic and transition row, and (20)--(23) for the geometric row. The fast-gate estimate (27) with $k=3$ costs at most $CN^9\|u\|$ after the weight. Finally put

$$
\mathcal V_1=\sum_j\int\frac{\delta_{b,j}^2}{B_j}|\eta_j|^2.
\tag{38}
$$

The pointwise identity $\delta_b\le\delta_X+C|t|^2$, the original fast gate, and the weighted physical form estimate give

$$
\mathcal V_1\le C\left[
q_N[u]/R+(C_N+R^{-1}+N^4R^{-3})\|u\|^2\right]<\infty.
\tag{39}
$$

This is the argument of equation (12) of [Block complement moment](block-complement-moment.md), applied before projection; the common contraction $\sigma J^*$ preserves it. Equation (44) of [Smooth common fast band](common-fast-band.md) then gives

$$
\boxed{
\|B^{3/2}e\|_{\rm rms}
\le C\left[
N^{77/4}\mathcal F_R^{1/2}+N^{65/4}\|u\|
+N^{51/2}R^{-1/4}\mathcal V_1^{1/4}\|u\|^{1/2}
\right]<\infty.
}
\tag{40}
$$

On the core component the weight means $R+r$, as in (20). Neither (39) nor (40) assumes a radius moment of $\eta$.

Let $H_L$ be the self-adjoint operator associated with (1). Applying each $D_\alpha$ distributionally to its own equation in (37), using its actual right Clifford partner, and averaging gives the exact form-dual equation

$$
(H_L-\varepsilon)\eta
=\frac1{16}\sum_\alpha
\left(D_\alpha e_\alpha+\sqrt\varepsilon\,e_\alpha\Gamma_\alpha\right).
\tag{41}
$$

No equality $D_\alpha^2=H_L$ is used. For the positive radial weight $\omega=\operatorname{diag}(R+r,R+B_j)$, the canonical first-order symbol and (33c) imply
$\|\omega^{-3/2}[D_\alpha,\omega^{3/2}]\|
\le C(R^{-1}+N^2R^{-3})$. Testing (41) against $\omega^{3/2}\phi$, initially with compact radial support, consequently bounds its weighted residual in the ordinary $(q_L+1)$ form dual by

$$
C\left(1+\sqrt\varepsilon+R^{-1}+N^2R^{-3}\right)
\|\omega^{3/2}e\|_{\rm rms}.
\tag{42}
$$

The weights in (40) and (42) are comparable on every source component. This closes the scalar geometric source issue for the assembled self-adjoint form. A moment or exclusion theorem still requires propagation information for this coefficient form with its internal blocks, core, and Gram compatibility.
