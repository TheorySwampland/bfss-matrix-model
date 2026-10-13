# Actual transport of the stopped radial current

The thirty-third-batch [spectator comparison](stopped-free-comparison.md) controls the actual spectator insertion current, and the thirty-fourth-batch [current-limit comparison](stopped-current-limit.md) proves compatibility with the common regularization. The thirty-fifth-batch [descendant-current comparison](stopped-descendant-current.md) now proves the actual radial comparison on a common output in the canonical and free graphs, yielding the favorable radial square. Its summed stopped-energy cost is $CN\tau^{-2}E_{\rm stop}$, with spectator cost $C\delta^2\sum_k E_o[\xi_{k,\tau}]$ retained explicitly. The angular and local-diagonal descendant currents remain open. These forward updates supersede the corresponding gap descriptions below without changing this note's derivation.

## Result and scope

Two parts of the stopped-current problem can be transported through the actual fast maps and future suffix.

* Dilation of **all** surviving coordinates descended from one marked ancestor, including every released relative center, has a bounded intertwining row through the actual suffix. The current of the original retained insertion under this dilation is therefore a bounded operator of order $R_0^{-1}$. Summing these insertion currents is perturbative on the physical massive band at a conservative polynomial floor $R_0\gg N^{18}$.
* An ancestor radial Clifford multiplier $c_\alpha(d\rho)$ passes through every actual contraction with a five-halves weighted error. Pairing that error with the actual weighted stopped dilation gains a factor $R_0^{-1}$. This transport retains the core, angular scalar partition, original fast gate, common band, moving floor, and every future map.

These statements do not identify stopped partial dilation with ancestor-total dilation. The exact remaining generator for an insertion at ancestor $v$ is

$$
A_{\rm stop}-A_v^{\rm all}
=-A_{v,\rm free}+A_{v^c,\rm stop}.
\tag{1}
$$

The canonical negative radial square from [Radial redistribution in the stopped geometric current](stopped-geometric-current.md) applies to the first term after a further coefficient comparison. That comparison, and the differently stopped spectator fields in the second term, are still unresolved. The terminal coefficient mismatch is kept explicitly below rather than removed by norm capture.

This is a thirty-second-batch derivation, pending independent review. The entry was reread in full. The inputs are the actual maps and source budgets in [Adaptive physical forest frame](adaptive-forest-frame.md), [Recursive eigenstate source](recursive-eigenstate-source.md), [Rank costs in the actual homogeneous current](homogeneous-current-rank.md), and [Stopped-child current and internal energy](stopped-child-current.md). No individual child eigenstate or common terminal-product premise is used.

## Actual insertion and ancestor marking

Use the exact recursive correction convention

$$
(T_{j,\alpha}+B_{j,\alpha})\eta_j
=q\eta_j\Gamma_\alpha+s_{j,\alpha},\qquad
\eta_{j+1}=G_j\eta_j,
\qquad q=\sqrt\varepsilon.
\tag{2}
$$

Write the final correction as

$$
B_{m,\alpha}=\sum_{k=0}^{m-1}\mathcal B_{k,\alpha},\qquad
\mathcal B_{k,\alpha}=H_kU_{k,\alpha}H_k^*,\qquad
U_k=W_k^{\rm loc}-K_k^{\rm loc},\qquad
H_k=G_{m-1}\cdots G_{k+1}.
\tag{3}
$$

The number of stages is $m\le N-1$. The analysis maps and their adjoints are the original contractions, including the core. The local correction satisfies

$$
\|\Omega_{k+1}U_k\|\le a_N,
\qquad
\|\Omega_{k+1}^{5/2}U_k\Omega_{k+1}^{-3/2}\|\le a_N.
\tag{4}
$$

Mark the complete chosen child $v$ immediately before operation $k$. After that operation, mark its retained core or all of its child factors and released center. Propagate the mark to every later descendant and released center. Every later active factor lies wholly inside or wholly outside this marked set. Define

$$
A_{v,j}^{\rm all}
=-i\left(x_{v,j}\cdot\partial_{x_{v,j}}+\frac{d_{v,j}}2\right)
\tag{5}
$$

on each current canonical component, where $x_{v,j}$ contains every surviving marked coordinate. This is a direct-sum self-adjoint dilation. It is different from the dilation of only the stopped descendants of $v$.

## Compatible ancestor dilation through the actual suffix

At one future operation define

$$
X_{v,j}=A_{v,j+1}^{\rm all}G_j-G_jA_{v,j}^{\rm all}.
\tag{6}
$$

This is bounded, with

$$
\boxed{\quad \|X_{v,j}\|\le C(n_j+1).\quad}
\tag{7}
$$

The reasons are specific to the actual construction. If the selected factor lies inside $v$, the marked dilation scales its whole physical radius, its whole slow output, and its fast coordinate. The homogeneous common Gaussian gives the same normal squeeze row as ordinary child dilation, of norm at most $Cn_j$. The original fast-gate Euler row is bounded. If the selected factor is outside $v$, neither its slice, Gaussian, common band, nor fast gate is differentiated.

The moving scalar partition is also controlled in both cases. Let $s_{v,j}$ denote the marked part of the current spectator vector $s_j$, and put $\iota_j=1$ when the selected factor is marked and zero otherwise. Then, exactly,

$$
E_v\left(\frac{r_j}{R_c(s_j)}\right)
=\left(\iota_j-\frac{\delta^2|s_{v,j}|^2}{R_c(s_j)^2}\right)
\frac{r_j}{R_c(s_j)},
\qquad
\left|\iota_j-\frac{\delta^2|s_{v,j}|^2}{R_c(s_j)^2}\right|\le1.
\tag{8}
$$

Each original angular root factor is homogeneous of degree zero under full selected-factor dilation. It is unchanged when the selected factor is outside $v$. Thus (8) controls the complete scalar row, with its original quadratic partition sum and no root-label count. The auxiliary collar is on its plateau after the actual branch factor. The core component contributes only this scalar row and is included in (7).

These explicit bounded rows give the dilation-domain inclusion by differentiating the actual conjugated map along the dilation flow. The adjoint relation holds as well. Telescoping (6) through the actual suffix therefore proves

$$
\boxed{
X_{v,H}:=A_{v,m}^{\rm all}H_k-H_kA_{v,k+1}^{\rm all}
=\sum_{j=k+1}^{m-1}
G_{m-1}\cdots G_{j+1}X_{v,j}G_{j-1}\cdots G_{k+1},
\qquad \|X_{v,H}\|\le CN^2.
}
\tag{9}
$$

In particular, the exact suffix compression is

$$
\boxed{
H_k^*A_{v,m}^{\rm all}H_k
=\tfrac12\{H_k^*H_k,A_{v,k+1}^{\rm all}\}
+\tfrac12(H_k^*X_{v,H}+X_{v,H}^*H_k).
}
\tag{10}
$$

The Gram operator in (10) has not been replaced by the identity.

## Bound for the actual ancestor insertion current

The original local insertion has a bounded ancestor-total commutator:

$$
\boxed{
\|[U_{k,\alpha},A_{v,k+1}^{\rm all}]\|
\le K_N/R_0,
\qquad
a_N+K_N\le C\delta^{-1}N^{14}
}
\tag{11}
$$

after harmless fixed-gate weight constants. This conservative estimate concerns the local insertion in (3), not the complete recursively compressed correction.

For the diagonal, full selected-child slow dilation differentiates the degree-minus-one $W$. Its actual auxiliary extension adds a bounded $q h'(q)W$ term, with $q=B/R_c$ and the spectator floor held fixed. The bound $\|W\|\le Cn^{14}/B$ and $\Omega/B\le C\delta^{-1}$ give the diagonal part of (11).

For the geometric part, write $K=\Gamma\mathcal C\Gamma^*$ before the local fast contraction. Let $A$ be the common selected-child physical dilation on the copied space and $A'$ its whole-child output dilation, including the retained core. Put $\Xi=A'\Gamma-\Gamma A$. The exact identity is

$$
[K,A']
=\Gamma[\mathcal C,A]\Gamma^*
+\Gamma\mathcal C\Xi^* -\Xi\mathcal C\Gamma^*.
\tag{12}
$$

The Gaussian and gate parts of $\Xi$ cost $Cn$. Differentiating the scalar connection along selected-child Euler dilation costs $C(n^2+\delta)/(R_c+r)$. No angular Hessian is required: homogeneity differentiates the original angular covector exactly. The moving radial profile and its spectator derivative contribute only its fixed first and second profile derivatives. Thus (12) costs at most $C\delta^{-1}n^3/R_0$, below the diagonal bound in (11). This argument retains all cross-chart connection kernels.

Combine (9) and (11) directly at the actual insertion, before substituting an actual-range coefficient. One obtains the bounded commutator

$$
\boxed{
\begin{aligned}
[\mathcal B_{k,\alpha},A_{v,m}^{\rm all}]
={}&H_k[U_{k,\alpha},A_{v,k+1}^{\rm all}]H_k^*\\
&+H_kU_{k,\alpha}X_{v,H}^*
-X_{v,H}U_{k,\alpha}H_k^*,\\
\|[\mathcal B_{k,\alpha},A_{v,m}^{\rm all}]\|
&\le\frac{K_N+CN^2a_N}{R_0}.
\end{aligned}
}
\tag{13}
$$

This proves $\mathcal B_{k,\alpha}\in C^1(A_{v,m}^{\rm all})$. It neither differentiates a discarded vector nor assumes that $H_k$ is isometric.

For $\eta=\mathfrak F\Psi$, $M=\|\Psi\|$, define the summed actual ancestor contribution

$$
\mathcal J_{\rm anc}
=\frac q{16}\sum_{k,\alpha}
\operatorname{Re}\langle\eta\Gamma_\alpha,
i[\mathcal B_{k,\alpha},A_{v(k),m}^{\rm all}]\eta\rangle.
\tag{14}
$$

Equations (11)--(13) imply

$$
\boxed{
|\mathcal J_{\rm anc}|
\le\frac{CqN(K_N+N^2a_N)}{R_0}M^2
\le\frac{Cq\delta^{-1}N^{17}}{R_0}M^2.
}
\tag{15}
$$

At $\delta=(8\sqrt N)^{-1}$ and $a_*/(2N)\le q^2\le b_*/(2N)$, its relative energy cost is at most $C_{a_*,b_*}N^{18}/R_0$. Thus $R_0\ge C\epsilon^{-1}N^{18}$ makes this actual portion at most $\epsilon q^2M^2$, in addition to the already required source floor. This is a bound on the original insertions under their compatible ancestor-total generators, not a bound on the full stopped current.

For comparison with the primitive expansion of the preceding note, write $u=\eta_{k+1}$, $\Delta_H=I-H_k^*H_k$, and suppose $\|\Omega^{3/2}\Delta_Hu\|\le D_NM$. Its replacement of the backward coefficient $H_k^*\eta$ by $u$ still costs

$$
\frac{Cq a_ND_N}{R_0}M
\|\Omega_m^{-3/2}A_{v,m}^{\rm all}\eta\|.
\tag{16}
$$

The weighted generator estimate for stopped dilation applies unchanged to the subset dilation (5). Hence (16) is controlled by the existing source/reconstruction budget. The stronger direct bound (15) avoids this replacement entirely.

## Radial Clifford transport through the actual maps

Fix an ancestor decomposition into its marked coordinate vector $x$ and all other coordinates $s$. For a fixed smooth profile $\rho$ whose derivative is supported in $1\le r/R_c\le2$, put

$$
r=|x|,\qquad R_c=\sqrt{R_0^2+\delta^2|s|^2},\qquad
h_\alpha=c_\alpha\bigl(d\rho(r/R_c)\bigr).
\tag{17}
$$

The profile may be either actual radial factor $\rho_0$ or $\rho_1$. Transport its defining ancestor subsets through the forest as above; let $h_{j,\alpha}$ be the same formula in the surviving canonical radii. This changes the multiplier after fast removal and does not assert commutation with the radius.

Every selected factor is wholly marked or wholly unmarked. In its exact orthogonal chart,

$$
c_\alpha(x_{\rm old})
=c_\alpha(x_{\rm new})+c_{\alpha,\rm fast}(t)
\tag{18}
$$

when the selected factor is marked, with the corresponding formula for $s$ otherwise. Its squared radius loses exactly $|t|^2$. The common section is even, so slow Clifford multiplication intertwines with $J$ in the fixed graded identification.

For one actual exterior branch, with $G=\sigma J^*U\zeta$ and the auxiliary collar included, the exact difference row is therefore

$$
G h_{\rm old}-h_{\rm new}G
=\sigma J^*(h_{\rm chart}-h_{\rm new})U\zeta.
\tag{19}
$$

All scalar partition and collar factors remain in this identity. On a core branch the coordinate map is the identity, so its difference is zero.

Let $\Omega$ be the current total canonical radius with $R_0$ added in quadrature. On a nonzero difference row, differentiation of the two squared radii gives

$$
\|h_{\rm chart}-h_{\rm new}\|
\le C_\rho\left(
\delta^{-2}\Omega^{-2}|t|
+\delta^{-3}\Omega^{-3}|t|^2\right).
\tag{20}
$$

For example, the marked coefficient is $\rho'(r/R_c)/(rR_c)$; its size is $O(R_c^{-2})$ and its squared-radius derivative is $O(R_c^{-4})$. The spectator coefficient has the additional factor $\delta^2r^2/R_c^2$. The transition relation $R_c\ge c\delta\Omega$ gives (20). Interpolation between old and new squared radii is harmless on the fixed fast gate $|t|\le2$ at $R_0\ge4$.

The actual common Gaussian moments are

$$
\||t|J\|\le Cn^{5/2}B^{-1/2},\qquad
\||t|^2J\|\le Cn^5B^{-1}.
\tag{21}
$$

On every active moving-floor branch, $B\ge c\delta\Omega$. Equations (19)--(21), with the original quadratic scalar partition sum, prove the operator-row estimate

$$
\boxed{
\|\Omega_{j+1}^{5/2}(G_jh_j-h_{j+1}G_j)\|
\le C_\rho\left(
\delta^{-5/2}N^{5/2}
+\delta^{-4}N^5R_0^{-3/2}\right).
}
\tag{22}
$$

There is no Berry phase derivative in (22). Angular factors commute with the multiplication row and retain their scalar square-sum bound; they have not been differentiated or discarded.

For any actual consecutive suffix $H=G_{b-1}\cdots G_a$, telescope exactly:

$$
Hh_a-h_bH
=\sum_{j=a}^{b-1}G_{b-1}\cdots G_{j+1}
(G_jh_j-h_{j+1}G_j)G_{j-1}\cdots G_a.
\tag{23}
$$

Weighted analysis contractivity supplies

$$
\boxed{
\|\Omega_b^{5/2}(Hh_a-h_bH)\|\le P_N,
\quad
P_N=C_\rho N\left(
\delta^{-5/2}N^{5/2}
+\delta^{-4}N^5R_0^{-3/2}\right).
}
\tag{24}
$$

The same proof for the scalar profile uses only the fixed fast gate and yields

$$
\|\Omega_b^2(H\rho_a-\rho_bH)\|
\le C_\rho N\delta^{-2}.
\tag{25}
$$

These are identities and bounds for the actual contractions, including every future core choice. They do not require a compatible stopped partial field.

For the actual final coefficient, let

$$
K_A=\|\Omega_m^{-3/2}A_{\rm stop}\eta\|
\le C\left(R_0^{-1/2}E_{\rm can}^{1/2}
+N^{3/4}M+N^2R_0^{-3/2}M\right).
\tag{26}
$$

Every radial-row transport error $e=(Hh_a-h_bH)u$ consequently obeys

$$
\boxed{
q|\langle e\Gamma_\alpha,A_{\rm stop}\eta\rangle|
\le\frac{qP_N}{R_0}\|u\|K_A.
}
\tag{27}
$$

This is the required actual-current gain. It needs no outer moment and no derivative of a source. Summed matching rows use Cauchy--Schwarz, not the number of terminal labels.

## Actual radial row and coefficient mismatch

At one insertion write $G_k=\Gamma_kV_k$, $u=\eta_k$, and $d=(I-\Gamma_k^*\Gamma_k)V_ku$. Split $L=[T,V]$ into the radial row and its original angular row. The radial components are

$$
(L_{\rm rad}u)_0=-ih_0u,
\qquad
(L_{\rm rad}u)_j=-i\chi_jh_1u,
\qquad h_a=c_\alpha(d\rho_a).
\tag{28}
$$

The exact relation $\mathcal C V=L$ gives the geometric insertion on the actual coefficient as

$$
-K_kG_ku=-\Gamma_kL_ku+\Gamma_k\mathcal C_kd.
\tag{29}
$$

The last term has the already proved five-halves weight, since $d$ has weight three-halves and $\mathcal C$ has inverse-radius weight. It is controlled in the current by the same pairing as (27).

For each initial root label, let $H_{k,j}$ denote the actual later suffix in that component and put

$$
\xi_0=H_{k,0}u,\qquad
\xi_j=H_{k,j}\Gamma_{k,j}\chi_ju,\qquad
\eta_j=H_{k,j}\Gamma_{k,j}\rho_1\chi_ju
\tag{30}
$$

for exterior labels, with the analogous $\rho_0$ formula on the core. The matching root factors give $\sum_j\|\xi_j\|^2+\|\xi_0\|^2\le2\|u\|^2$. Formula (24) transports (28) to the terminal row $-ih_{a,\rm final}\xi_j$, with a controlled error of the form (27). Thus the radial part of the primitive current has the actual representation

$$
2q\operatorname{Im}\sum_j
\langle-i h_{a(j),\rm final}\xi_j\Gamma_\alpha,
A_{{\rm stop},j}\eta_j\rangle
+\mathcal R_{\rm tr},
\qquad
|\mathcal R_{\rm tr}|
\le\frac{Cq(P_N+a_ND_N)}{R_0}M K_A.
\tag{31}
$$

The normalized charge average and stage sum are understood when inserting (31) into the full current. Equation (25) also gives a controlled scalar error in $\eta_j-\rho_{a(j),\rm final}\xi_j$. It is not permissible to divide by $\rho_a$, or to identify the different $\xi_j$ with one common canonical vector. Formula (31) retains both coefficients and the actual stopped generator; it is not the ideal scalar-frame identity of the preceding batch.

## What graph reconstruction does provide

There is a useful stronger reconstruction statement on actual forced vectors. For any actual contraction $F$ between canonical products, define the canonical strong errors

$$
E_\alpha=T'_\alpha F-FT_\alpha,\qquad
S_\alpha=T_\alpha F^*-F^*T'_\alpha,\qquad
\Delta=I-F^*F.
\tag{32}
$$

If $T_\alpha u=qu\Gamma_\alpha+g_\alpha$, then exactly

$$
\boxed{
T_\alpha\Delta u
=q\Delta u\Gamma_\alpha+\Delta g_\alpha
-S_\alpha Fu-F^*E_\alpha u.
}
\tag{33}
$$

In particular, if both strong errors have bound $\kappa$ times the relevant canonical charge norm plus $a$ times the Hilbert norm, then

$$
\|T_\alpha\Delta u\|_{\rm rms}
\le q\|\Delta u\|+\|g\|_{\rm rms}
+\kappa(2+\kappa)\|T_\alpha u\|_{\rm rms}
+a(2+\kappa)\|u\|.
\tag{34}
$$

Thus the reconstructed physical vector is close in its physical charge graph norm, using actual forcing and both intertwining directions. At the root, $g=0$. The already available conservative full-forest bounds have $\bar\kappa=CN^{81/4}R_0^{-3/2}$ and $\bar a=CN^{18}/R_0$; hence $R_0\gg N^{37/2}$ makes their graph error small compared with $qM$ on the massive band. This is a consequence of the existing two-sided strong comparison at a larger floor, not an independent improvement of that comparison.

Once two vectors have been placed in the **same** canonical product, such graph closeness would control the radial current: the free derivative in the radial operator satisfies

$$
\|J_{\rm rad}w\|
\le C_\rho\left(\|D_{\rm free}w\|
+\frac{d_{\rm free}+1}{R_0}\|w\|\right).
\tag{35}
$$

Consequently a coefficient mismatch $w$ with $\|w\|=o(M)$ and $\|D_{\rm free}w\|=o(qM)$ would contribute $o(q^2M^2)$ to the physical radial contraction. Equation (33) concerns common reconstructed physical coordinates; it does not supply a common canonical product or an intertwiner for these label-dependent free derivatives. That is the missing comparison needed to apply the negative square in the preceding note to (31).

## Exact remaining stopped current

The ancestor contribution (14) may be subtracted from the known actual stopped-current limit. To specify the residual without asserting individual stopped-current limits, use the bounded spectral regularizations $A_{{\rm stop},\epsilon}$ and $A_{v,\epsilon}^{\rm all}$ and define

$$
\mathcal J_{\rm rem}
=\frac q{16}\lim_{\epsilon\downarrow0}
\sum_{k,\alpha}\operatorname{Re}\langle\eta\Gamma_\alpha,
i[\mathcal B_{k,\alpha},
A_{{\rm stop},\epsilon}-A_{v(k),\epsilon}^{\rm all}]\eta\rangle.
\tag{36}
$$

The limit exists for the finite sum: the stopped-current limit is the one already proved from the corrected forced equation, and the ancestor commutator converges by (13). Therefore

$$
\boxed{
\mathcal J_B^{\rm stop}=\mathcal J_{\rm anc}+\mathcal J_{\rm rem},
\qquad
|\mathcal J_{\rm anc}|\le C_{a_*,b_*}\frac{N^{18}}{R_0}
\varepsilon M^2.
}
\tag{37}
$$

On compact canonical cores the residual generator is exactly (1). The original angular tensor, different spectator stopping choices, and all cross-label fast kernels remain in (36). Neither ancestor homogeneity nor (24) removes them. A sufficient next estimate is an upper bound on this actual residual by retained stopped energy plus a small multiple of $\varepsilon M^2$; equivalently, the radial coefficient comparison can be supplied at the free-derivative scale in (35), together with a bound for the remaining angular and spectator current.

Equations (13), (24), (27), (31), and (37) are actual fast/suffix statements. They isolate a perturbative portion of the primitive current and transfer its radial multiplier with the source weight needed for the physical pairing. They do not yet bound the complete $\mathcal J_B^{\rm stop}$ or decide the finite-mass point-spectrum question.
