# Adjoint transport toward a common leaf space

## Result and boundary

The particular common charge corrections from the fifty-first and fifty-second batches can be transported through the actual auxiliary adjoint, with a strong five-halves error. They can therefore be removed on the original terminal coefficient space before applying its original sharp stopped projection. This closes the adjoint-transport qualification previously attached to those corrections.

The proof has two steps. The accepted charge identities already put the particular corrections in the weighted canonical graph needed by an adjoint estimate. A weighted form of the original Gaussian synthesis estimate then propagates that graph through the actual auxiliary suffix, with its full scalar columns, collars, gates and phases.

A separate construction places the unfiltered compatible coefficients from different $G_c$ families in one fixed finer output family. Its actual transition retains the partial relative integral. The resulting coefficient reconstruction is proved below; the full charge comparison on these coefficients and their passage to a common leaf window remain separate. No complete all-sixteen-charge gluing theorem follows just from this reconstruction.

This is a fifty-third-batch forward derivation. The entry was reread in full. The accepted [partial connection](stopped-partial-connection.md), [filtered connection](stopped-filtered-connection.md), [refined transport](stopped-refined-transport.md), and [canonical column estimate](common-frame-connection.md) are used as inputs, without independent review of their proofs.

## The corrections have the required weighted graph

Retain the fifty-first-batch notation

$$
G_c=F_cP_c,\qquad
u^c=G_cw,\qquad
m_c=r_c(b_A),\qquad
\mathcal Q^c_{A,\alpha}
=T_{A,\alpha}+B^c_{A,\alpha}-q\Gamma_\alpha^R.
\tag{1}
$$

The actual scalar transport correction is

$$
k_c=(G_cr_c-m_cG_c)w,\qquad
\Omega_A^{3/2}k_c\in L^2.
\tag{2}
$$

The accepted selected-row identity already says

$$
\mathcal Q^c_{A,\alpha}k_c
=G_c[T_\alpha,r_c]w
-[T_{A,\alpha},m_c]u^c-h_\alpha^c,
\qquad
\Omega_A^{5/2}h^c\in L^2.
\tag{3}
$$

Each displayed derivative term has weight one:

$$
\|\Omega_A G_c[T,r_c]w\|_{\rm rms}
\le P_N\|w\|,
\qquad
\|\Omega_A[T_A,m_c]u^c\|_{\rm rms}
\le P_N\|u^c\|.
\tag{4}
$$

These are respectively the original scalar derivative budget followed by weighted analysis, and the same budget on the embedded output ancestor. Therefore $\Omega_A\mathcal Q_A^ck_c\in L^2$.

Let $\mathfrak q_A$ be the canonical all-charge form on the unchanged fine product. The critical bound on $B_A^c$, (2), and boundedness of $[T_{A,\alpha},\Omega_A]$ give

$$
\boxed{
\Omega_Ak_c\in D(\mathfrak q_A),\qquad
\mathcal X_A(k_c):=
\mathfrak q_A[\Omega_Ak_c]^{1/2}
+\|\Omega_A^{3/2}k_c\|<\infty.
}
\tag{5}
$$

For the domain statement, use bounded Lipschitz truncations of $\Omega_A$. Their charge commutators are uniformly bounded, and (3)--(4) bound the resulting graph norms uniformly. Closedness then identifies the limit with $\Omega_Ak_c$. No new differentiation of a Gaussian, phase or spectral-gap cutoff is required.

The same argument applies to the fifty-second-batch correction

$$
k_f^c=K_fu^c,\qquad
K_f=R_A^*f(H^\star)R_A-f(H^\star).
\tag{6}
$$

Its accepted two-power estimate and exact commutator identity give

$$
\begin{aligned}
\Omega_AT_{A,\alpha}K_fu^c
&=\Omega_AK_fT_{A,\alpha}u^c
+\Omega_A[T_{A,\alpha},K_f]u^c,\\
[T_{A,\alpha},K_f]
&=R_A^*f(H^\star)L_\alpha
-L_\alpha^*f(H^\star)R_A.
\end{aligned}
\tag{7}
$$

In the first term, use the established one-power forcing of $u^c$ and the complete $B_A^c$. The second commutator has the bounded one-power norm supplied by the critical scalar row $L_\alpha$ and weighted boundedness of the smooth filter. Thus

$$
\boxed{\mathcal X_A(k_f^c)<\infty.}
\tag{8}
$$

The graph facts (5), (8) are statements about these actual corrections. A three-halves Hilbert norm alone would not imply them for an arbitrary coefficient.

## A weighted canonical adjoint estimate

For one actual local analysis $G_j$, including its scalar stop and split column, write

$$
\mathfrak D_{j,\alpha}
=T_{j,\alpha}G_j^*-G_j^*T_{j+1,\alpha}.
\tag{9}
$$

The original canonical synthesis estimate in [Common frame connection](common-frame-connection.md), equations (30), (33), is

$$
\|\mathfrak D_jv\|_{\rm rms}
\le Cn^{65/4}R^{-3/2}\mathfrak q_{j+1}[v]^{1/2}
+Cn^{17}R^{-1}\|v\|.
\tag{10}
$$

This estimate includes the full fast charge. It does not assume that the common Gaussian is annihilated by all frozen charges. The original collar derivative, common-band derivative and fast-gate derivative are already included. Its aggregation uses the scalar-column inequality before changing coordinates, so it is a collective synthesis estimate rather than a sum of norms over terminal labels.

On an actual active auxiliary kernel its gap scale has a polynomial lower bound in the total radius. Apply the local estimate on total-radius annuli $\Omega_{j+1}\asymp L$. The two coefficients in (10) become $P_NL^{-3/2}$ and $P_NL^{-1}$. Scalar stop components and activity derivatives obey the latter bound directly.

The actual fast gate gives

$$
\Omega_j^2=\Omega_{j+1}^2+|t_j|^2,
\qquad |t_j|\le2.
\tag{11}
$$

Thus input and output annuli have uniformly finite overlap. Radial partition derivatives enter only the static term. Multiplying by $L^{5/2}$, squaring and summing the annular estimates proves

$$
\boxed{
\|\Omega_j^{5/2}\mathfrak D_jv\|_{\rm rms}
\le P_N\left(
\mathfrak q_{j+1}[\Omega_{j+1}v]^{1/2}
+\|\Omega_{j+1}^{3/2}v\|
\right).
}
\tag{12}
$$

The powers are fixed by (10): $L^{5/2}L^{-3/2}=L$ for the form term and $L^{5/2}L^{-1}=L^{3/2}$ for the static term. The statement extends from the original localized core to $\mathcal X_{j+1}(v)<\infty$ by graph approximation.

## The actual auxiliary suffix

Write the unchanged auxiliary composition as
$F_c=G_{m-1}\cdots G_0$ and synthesize backwards:

$$
v_m=v,\qquad v_j=G_j^*v_{j+1},\qquad
p_j=\mathfrak q_j[\Omega_jv_j]^{1/2},\qquad
a_j=\|\Omega_j^{3/2}v_j\|.
\tag{13}
$$

The accepted weighted synthesis estimate gives

$$
a_j\le
\left(1+\frac{4(m-j)}{R_0^2}\right)^{3/4}a_m.
\tag{14}
$$

For the graph recurrence use the power-one version of the annular argument:

$$
\|\Omega_j\mathfrak D_jv\|_{\rm rms}
\le P_NL_0^{-3/2}
\left(
\mathfrak q_{j+1}[\Omega_{j+1}v]^{1/2}
+\|\Omega_{j+1}^{3/2}v\|
\right),
\tag{15}
$$

where $L_0$ is the sufficiently large polynomial floor on the active proof neck. The identity stop part has zero error; activity derivatives lie on the same active scale. The proof-neck convention and any bounded-radius remainder are the original ones.

Equation (11) also bounds the relative radius-transport error by $O(L_0^{-2})$ on a split. Combine these estimates with the exact charge product rule and the bounded radius commutators. The latter multiply $\|v_{j+1}\|\le L_0^{-3/2}a_{j+1}$ on their active terms. Hence

$$
p_j\le
(1+P_NL_0^{-3/2})p_{j+1}
+P_NL_0^{-3/2}a_{j+1}.
\tag{16}
$$

The unchanged comparison permits the sufficiently large polynomial proof neck. Choose it so that $NP_NL_0^{-3/2}\le1$, as in the accepted forward recurrence. At most $N-1$ nontrivial extraction levels occur. Equations (14)--(16) therefore bound all intermediate graph norms by a polynomial multiple of $\mathcal X_A(v)$, without a factor $C_N^N$.

Now telescope

$$
\mathfrak D_{F,\alpha}
:=T_{c,\alpha}F_c^*-F_c^*T_{A,\alpha}
\tag{17}
$$

through the actual adjoint composition. Apply (12) to each insertion, (14) to its outer synthesis maps, and (16) to its input graph. The result is

$$
\boxed{
\|\Omega_c^{5/2}\mathfrak D_Fv\|_{\rm rms}
\le P_N\mathcal X_A(v).
}
\tag{18}
$$

All sums are the original scalar-column and tree-level sums. The proof uses no count of terminal labels, and changes no original phase, gate, chart or local map.

## Return to the original coefficient space

Let $\iota_c$ insert the original $c$ output into the full original coefficient space and retain the actual outer proof neck:

$$
S_c=\iota_c\kappa_cF_c^*,\qquad
\mathcal Q_{{\rm orig},\alpha}
=T_{{\rm orig},\alpha}+B_{{\rm orig},\alpha}
-q\Gamma_\alpha^R.
\tag{19}
$$

Here $B_{\rm orig}$ is the complete original connection, including its interterminal terms. It is not replaced by a purported independent $c$ diagonal block.

For either $k=k_c$ or $k=k_f^c$, set $\ell_c=S_ck$. The exact product rule is

$$
\boxed{
S_c\mathcal Q^c_{A,\alpha}k
=\mathcal Q_{{\rm orig},\alpha}\ell_c+H_{c,\alpha},
}
\tag{20}
$$

with

$$
\begin{aligned}
H_{c,\alpha}={}&
-\iota_c\kappa_c\mathfrak D_{F,\alpha}k
-\iota_c[T_{c,\alpha},\kappa_c]F_c^*k\\
&+S_cB^c_{A,\alpha}k
-B_{{\rm orig},\alpha}S_ck.
\end{aligned}
\tag{21}
$$

The first term is strong by (5), (8), (18). The other three are critical operators applied to three-halves coefficients, with the original weighted analysis and synthesis bounds. Consequently

$$
\boxed{
\Omega_{\rm orig}^{3/2}\ell_c\in L^2,\qquad
\Omega_{\rm orig}^{5/2}H_c\in L^2.
}
\tag{22}
$$

The coefficient $\ell_c$ is common to all sixteen charges. Both corrections may be summed over the finite physical first-cut index with its polynomial budget.

For the actual leading partial row $\mathscr L^c_{c,\alpha}$ from the fifty-first batch, its accepted normal form and (20) give the original-space comparison

$$
\boxed{
S_c\mathscr L^c_{c,\alpha}\widehat\chi
=S_c[T_{A,\alpha},m_c]u^c
+\mathcal Q_{{\rm orig},\alpha}\ell_c
+h_{{\rm orig},c,\alpha},
\qquad
\Omega_{\rm orig}^{5/2}h_{{\rm orig},c}\in L^2.
}
\tag{23}
$$

The previously established output discard, bounded-radius remainder and orbital comparison remain strong. Equation (23) supplies the formerly missing adjoint step for this actual selected-row normal form.

## The original sharp filter stays on the left

Let $P_I(H_{s,c})$ be any of the original bounded stopped-band projections, and let $\zeta_c$ be its original free-center radius. The coefficient correction satisfies

$$
\|\zeta_c^{1/2}P_I(H_{s,c})\ell_c\|
\le R_0^{-1}\|\Omega_{\rm orig}^{3/2}\ell_c\|<\infty.
\tag{24}
$$

The projection commutes with the canonical $T_{\rm orig}$ and right Clifford action in its own terminal product. Since $B_{\rm orig}\ell_c$ is strong, applying the original block-diagonal sharp projection $\mathbf P$ to (23) yields

$$
\boxed{
\mathbf P S_c\mathscr L^c_{c,\alpha}\widehat\chi
=\mathbf P S_c[T_{A,\alpha},m_c]u^c
+(T_{{\rm orig},\alpha}-q\Gamma_\alpha^R)
       \mathbf P\ell_c
+\mathbf P\widetilde h_{c,\alpha},
\qquad
\Omega_{\rm orig}^{5/2}\widetilde h_c\in L^2.
}
\tag{25}
$$

Thus the common correction is removed on the original coefficient space before applying its original filter. Its difference from the old coefficient has the required center half-moment. The last source in (25) supplies both numerator classes $F_{5/2}$ and $G_{3/2}$ by the bounded stopped-charge estimate. The remaining selected scalar source is precisely
$\mathbf P S_c[T_A,m_c]u^c$.

The same procedure applies to the common smooth-filter correction (6). No sharp stopped projector has been commuted through $F_c$, $F_c^*$ or a scalar neck.

## One fixed finer output family

There is also a concrete common retained-space construction at the level of the unfiltered actual coefficients. Let $a_{N,\epsilon}\Omega$ be a polynomial macroscopic lower bound for every original or auxiliary selected gap appearing in the finitely many families $G_c$. All their local maps are the original fixed-radius maps.

Choose a proof-only universal analysis $F_\star$ on their common physical ancestor, independently of $c$, using the same accepted universal stop/split recipe at an activity scale
$\epsilon_\star\ll a_{N,\epsilon}$. Retain its complete scalar columns, common sections, gates, collars, phases and complete correction $B_\star$. The accepted universal-refinement theorem applies to this canonical input just as to a terminal input. Each output $C$ has

$$
r_{\mathrm{leaf},C}\le3\epsilon_\star\Omega_C,
\qquad |X-b_C|\le2N.
\tag{26}
$$

On an actual joint kernel $F_\star G_c^*$, continue the original nested spectral recipe of an old output $A$ from $X$ to $b_C$. The displacement is bounded by $2N$, while every old edge has gap at least $a_{N,\epsilon}\Omega$. At the sufficiently large proof neck the continued gaps remain at least half that size.

Because all nine components of $b_C$ are block diagonal in the $C$ leaf decomposition, each continued old spectral projector commutes with the $C$ leaf projectors, inductively through the nested recipe. If one $C$ leaf met both sides of an old selected edge, two unit vectors in that leaf would have selected-axis expectations separated by at least $a_{N,\epsilon}\Omega/2$. The two-point variance bound would force that leaf's traceless radius to exceed a fixed multiple of $a_{N,\epsilon}\Omega$, contradicting (26) when $\epsilon_\star$ is chosen sufficiently small. Therefore

$$
\boxed{
\text{each actual }C\text{ refines every continued old }A
\text{ on their joint kernel.}
}
\tag{27}
$$

This uses the same selected-gap continuation and variance mechanism as the accepted common refinement, now with the old auxiliary gap constant included. It requires no infinite sequence of smaller activity scales. It does not say that different outputs of $F_\star$ refine each other.

The common Hilbert space is the one fixed direct sum of the canonical $C$ products. Its real transition from an old family is

$$
V_c=F_\star G_c^*.
\tag{28}
$$

After the ordinary coordinate identification on a common gapped patch, the old coefficient is a function $\Xi_A(x,\tau)$, where $\tau$ comprises the newly resolved relative variables within old $A$ leaves. These are still input variables. The transition has the actual partial-integral form

$$
(V_c\xi)_C(x)
=\sum_A\int d\tau\,ds\;
\mathcal K_{CA}(x,\tau,s)\,
\Xi_A(x+\Delta_{CA}(x,\tau,s),\tau),
\tag{29}
$$

where $s$ denotes old extracted fast variables and $\mathcal K_{CA}$ contains both original Gaussian sections, every scalar factor at its original argument, coordinate and fermion implementations, half-densities, collars and gates. The accepted unequal-product coordinate representation, with the old auxiliary gap constant included, gives
$|\Delta_{CA}|\le P_N(|\tau|^2+|s|^2)/\Omega_C$ and
$\|D_x\Delta_{CA}\|\le P_N(|\tau|^2+|s|^2)/\Omega_C^2$.
Equation (29) is the composition (28), not a new input projection, removal of the orbital shift, or evaluation at $\tau=0$.

## Compatible reconstruction on that common family

Let $\xi_c$ be the actual refined coefficient of family $c$, including the accepted coefficient corrections and the understood proof-neck localizations. The original copied reconstruction and forced auxiliary capture give

$$
G_c^*\xi_c=r_cw-d_c,\qquad
\|\Omega^{3/2}d_c\|_{\ell^2(c)}<\infty.
\tag{30}
$$

For this use of (30), the extra auxiliary term is the actual
$(I-F_c^*F_c)$ defect on the original forced coefficient, transported by $P_c^*$. Its three-halves bound is the accepted forced-input capture statement. This is not an estimate on arbitrary old output vectors.

Put $u_\star=F_\star w$ and $R_\star=(r_c(b_C))_c$. The original scalar first-moment transport through $F_\star$ gives

$$
\boxed{
V_c\xi_c=r_c(b_C)u_\star+e_{\star,c},
\qquad
e_{\star,c}
=(F_\star r_c-r_c(b_C)F_\star)w-F_\star d_c,
\qquad
\|\Omega_C^{3/2}e_\star\|_{\ell^2(C,c)}<\infty.
}
\tag{31}
$$

In particular,

$$
\sum_c r_c(b_C)V_c\xi_c
=u_\star+e_{\star,\mathrm{rec}},
\qquad
\Omega_C^{3/2}e_{\star,\mathrm{rec}}\in L^2.
\tag{32}
$$

The selected coefficients have now been put over a single real output family before filtering. This is a coefficient reconstruction result. It is not an assertion that the canonical charges or original stopped projections intertwine with $V_c$.

## Exact remaining charge comparison

Define, on the actual localized charge core,

$$
\begin{aligned}
E_\star&=(T_\star+B_\star)F_\star-F_\star T,\\
E_c&=(T_A+B_A^c)G_c-G_cT,\\
\mathcal Q_\star&=T_\star+B_\star-q\Gamma^R.
\end{aligned}
\tag{33}
$$

All original complete corrections remain present. The exact transition defect is

$$
\boxed{
\mathcal Q_\star V_c-V_c\mathcal Q_A^c
=E_\star G_c^*-F_\star E_c^*.
}
\tag{34}
$$

The adjoint theorem (18) controls this type of column action on the particular corrections in (2), (6), because their weighted graph (5), (8) has been proved. It does not give a strong bound on (34) applied to an arbitrary $\xi_c$ from (30). The ordinary graph and three-halves reconstruction error in (30) do not supply the weighted graph needed for that conclusion.

In the common partial kernel (29), the remaining derivative columns act on $\Xi_A(x,\tau)$, and the newly resolved relative variables are still present. Local fast-fermion parity and the accepted Gaussian comparison indicate possible additional gains, but a summed estimate retaining these derivative columns, relative variables, original scalar amplitudes and suffixes has not been established here. In particular no curvature error is multiplied by an uncontrolled derivative of $\Xi_A$, and no local parity statement is promoted to a global transition theorem.

The one-sided leaf-window theorem from the fifty-second batch remains available for the actual module $F_c\kappa_cP_I(H_{s,c})$. Equation (31) concerns the unfiltered compatible coefficients. Transporting those modules through the additional $V_c$ to one common finest-leaf window requires the remaining comparison (34), or another actual module estimate in the same operator order. It does not follow by replacing the input in (31) with its sharp spectral projection.

The hard result of this batch is therefore (25): both known common charge corrections return to the original coefficient space with strong error, while the original sharp filter stays in place. The fixed common family, actual partial transition and compatible reconstruction (26)--(32) specify a concrete setting for the remaining selected-row gluing. They leave its charge and filtered-module requirements explicit. No full stopped-band moment theorem or conclusion about the original point spectrum is asserted.

## Source use

The derivation uses this unit's accepted [partial connection](stopped-partial-connection.md), [filtered connection](stopped-filtered-connection.md), [refined transport](stopped-refined-transport.md), [common refinement](stopped-common-refinement.md), [canonical frame connection](common-frame-connection.md), [first-cut source](stopped-first-cut-source.md), [resonant transport](stopped-resonant-transport.md), and [stopped-band propagation](stopped-band-propagation.md). No external literature, webpage or forum was consulted, and no numerical or symbolic research calculation was run. Only this new note was written in this batch.

## Fifty-fourth-batch continuation

The fifty-fourth-batch [common forced-charge theorem](stopped-common-charge-transport.md) closes transport of the complete actual compatible column when its original incoming forcing is retained. The apparent forcing-discard term cancels in the full equation. A common physical upper leaf window and an old normal derivative bound are also established. The full common connection, original sharp-filter order and canonical strong-source requirement are retained.
