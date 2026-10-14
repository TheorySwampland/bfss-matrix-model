# Binary geometric and interaction response

## Result

The remaining even column in the [slow contraction calculation](binary-slow-contraction.md#remaining-physical-column) has a response below the target charge scale. Put

$$
r_{\mathrm{geom}}=Q(\mathcal F_b+V_c)Ju,
\qquad
r_{LM}=Q\frac12\sum_A\{L_A,M_A\}Ju.
\tag{1}
$$

For the same completed moving inverse and ordered finite Schur operator,

$$
\begin{gathered}
M=N-1,\quad d\asymp N^{5/6},\quad
t=\frac{\sqrt{NM}}d,\quad\delta=\frac t{\sqrt d},\quad\rho=N^{-1/2},\\
S=QsQ,\quad B=E+S,\quad R=B^{-1},\quad K=\{E,S\},\\
\widehat s=J^*sJ,\quad\Lambda_r=\widehat s^2+2r(c),\\
G=G_0+G_1=C^*,\quad
W_\chi=\chi_1R^2-\chi_2RV\chi_1R^2-\chi_2R^2V\chi_1R,
\end{gathered}
\tag{2}
$$

the bounds proved below are

$$
\boxed{
\begin{aligned}
\|GW_\chi r_{\mathrm{geom}}\|
&\le C\left(\frac{\sqrt N}{d^3}+\frac{t^2}{d^{5/2}}
                     +\frac{N^2}{d^6}\right)
       \|[U,U]u\|_{\mathrm{HS}},\\
\|GW_\chi r_{LM}\|
&\le C\left(\frac{\sqrt N}{d^3}+\frac{t^2}{d^{5/2}}
                     +\frac{N^2}{d^6}\right)\|p_*u\|
       +C\frac{tN\sqrt M}{d^3}\|u\|.
\end{aligned}}
\tag{3}
$$

Here $[U,U]$ denotes the finite collection of child commutators, with the Hermitian bracket convention of the existing work. Thus both terms in (1) have complete response $O(N^{-7/12})$ when

$$
\|u\|\le C,\qquad
\|p_*u\|+\|[U,U]u\|_{\mathrm{HS}}\le CN^{7/6},\qquad
|U|_{\mathrm{HS}}\le Ld\text{ on the compact physical support}.
\tag{4}
$$

The curvature allowance in (4) follows from the initial physical slow square and the usual small initial selected charge; its derivation is given below. It is not imposed on intermediate inverse responses. The entire child charge and its Gauss action on intermediate nonsinglets remain in $S$ and $\widehat s$.

The odd result additionally uses $\|\widehat su\|\le CN^{1/6}$. With that explicit extra premise, its complete ordered response is also $O(N^{-7/12})$; the proof appears below. The scope is therefore:

| Contribution | Initial premise | Complete response |
| --- | --- | --- |
| $Q(\mathcal F_b+V_c)Ju$ | Compact support and curvature part of (4) | $O(N^{-7/12})$ |
| $Q\frac12\sum_A\{L_A,M_A\}Ju$ | Compact support and kinetic part of (4) | $O(N^{-7/12})$ |
| $(Y_z+\sum_AS_AL_A)Ju$ | (4) and $\|\widehat su\|\le CN^{1/6}$ | $O(N^{-7/12})$ |

The stronger low-charge hypothesis in the earlier finite Schur reduction was explicitly conditional on the availability of the chosen initial state. This note preserves that qualification.

This is forty-third-batch exploration, pending independent review. [ENTRY.md](../ENTRY.md) was read in full. The completed [transport theorem](binary-transport-defect.md), [slow-denominator contraction](binary-slow-contraction.md), and [full response graph](binary-response-form.md) are inputs, not reaudited. The new argument concerns the actual remaining physical columns. The odd interaction is treated separately below; the original point-spectrum question and compact-child probability premise remain unresolved.

## Initial curvature allowance

Write $s_{\mathrm{can}}$ for the canonical slow selected charge acting on the initial slow coefficient $u$, before the scalar Berry connection is added. Equivariance of $J$ identifies a physical initial $Ju$ with a slow coefficient satisfying the child Gauss law. On this initial coefficient only, the canonical square is

$$
\|s_{\mathrm{can}}u\|^2
=\frac12\|p_bu\|^2
 +\frac12\sum_{i<j}\|[U_i,U_j]u\|^2
 +\langle u,Y_s(U)u\rangle.
\tag{5}
$$

The relative center contributes its positive kinetic term and does not enter the child commutators or child Yukawa multiplier. To bound the latter, its antisymmetric Clifford coefficient matrix is a fixed spin sum of $\operatorname{ad}(U_i)$. The adjoint Casimir gives its Hilbert–Schmidt norm at most $C\sqrt N|U|_{\mathrm{HS}}$. Its matrix dimension is $O(N^2)$, so its trace norm is at most $CN^{3/2}|U|_{\mathrm{HS}}$. Diagonalizing a real antisymmetric coefficient matrix into two-dimensional blocks bounds its quadratic Clifford multiplier by a fixed multiple of that trace norm. Consequently

$$
Y_s(U)\ge-CN^{3/2}|U|_{\mathrm{HS}},
\qquad
\|[U,U]u\|_{\mathrm{HS}}^2
\le C\|s_{\mathrm{can}}u\|^2
   +CN^{3/2}d\|u\|^2.
\tag{6}
$$

Since $N^{3/2}d=O(N^{7/3})$, the curvature part of (4) follows whenever $\|s_{\mathrm{can}}u\|=O(N^{7/6})$; the small-charge initial data satisfy a stronger premise. Equation (5) is used before any curvature or Clifford insertion. It is not used on $\theta_q u$, on the components of $[U,U]u$, or on their nonlocal responses. On those vectors the full slow charge, including its nonzero Gauss action, remains unchanged.

## Pair-column extension

The preceding transport proof applies to a larger concrete class than the first vacuum derivative. Let $F_h$ be a scalar fast-even, central-neutral occupation-two column whose pair coefficient is an absolutely convergent sum

$$
d^{-1}A T_h B,
\tag{7}
$$

with fixed spin and spatial multiplicities. Undifferentiated factors are analytic functions of the dimensionless completed background. Their product-norm majorant and its first two degree-weighted derivatives are summable on the chosen smaller tube. The scalar on slow Clifford space condition is essential. The same spectral saturation as in the transport theorem is used outside the physical region.

The scalar trace Gram, tensorized with the slow Hilbert space, and the differentiated pair expansion give

$$
\begin{aligned}
\left\|\sum_hF_hg_h\right\|_{X_k}
&\le C_kd^{-1}\|g\|_{\ell^2_*},\\
\mathcal L_h^F:=SF_h-F_h\widehat s
&=-i\sum_k a_k^s(Q\partial_kF_h-F_h\mathcal A_k),\\
\left\|\sum_h\mathcal L_h^Fg_h\right\|_{X_k}
&\le C_k(t/d)\|g\|_{\ell^2_*}.
\end{aligned}
\tag{8}
$$

For the last line, differentiation of a pair coefficient produces a two-insertion word. Contract its differentiated insertion with $a_k^s$ and use the two color-Dirac orientations, of norm $C\sqrt N$. Vectorization leaves a scalar Gram map in the free insertion $T_h$, so the occupation-two output is bounded by $C\sqrt N/d^2$. The occupation-four output factors as the contracted vacuum-derivative pair creator, of norm $Ct$ on occupation two, times the first line of (8). This gives $Ct/d$. Neither argument requires that $F_h$ itself be a derivative of $J$. Saturation derivatives have the same one- and two-insertion integral forms already established for the actual completion.

Put $T=(E^2-2r)\Pi_2$ on the neutral space. The exact intertwiner is

$$
R^2F_h=F_h\Lambda_r^{-1}
 -R^2(TF_h+S\mathcal L_h^F
             +\mathcal L_h^F\widehat s+KF_h)\Lambda_r^{-1}.
\tag{9}
$$

The retained numerator $G_0F_h$ is a connected trace with two color insertions. At scalar children, for each fixed spatial slot,

$$
G_0F_{i,q}(c,0)
=d^{-2}\omega_q\sum_\mu f_{i\mu}(c)\theta_{q\mu},
\qquad |f_{i\mu}|\le C.
\tag{10}
$$

The moving difference obeys

$$
\left\|\sum_h\bigl(G_0F_h(c,U)-G_0F_h(c,0)\bigr)g_h\right\|
\le C\frac{\sqrt N|U|_{\mathrm{HS}}}{d^3}
       \|g\|_{\ell^2_*}.
\tag{11}
$$

Indeed each remainder trace has two external insertions and one internal $U/d$. As a tensor in the normalized input insertion and output child color, its Euclidean norm is at most $C\sqrt M|U|_{\mathrm{HS}}/d^3$: cyclically place the internal $U$ on one factor of the map $X\mapsto AXB$, whose Hilbert–Schmidt norm is $\|A\|_{\mathrm{HS}}\|B\|_{\mathrm{HS}}$. One factor then costs $|U|_{\mathrm{HS}}$ and the other $\sqrt M$. The normalized center trace functional is smaller. The scalar Clifford norm in each output entry and Cauchy–Schwarz in the normalized input give (11) on arbitrary Hilbert-valued arrays.

There are two input classes used here. The first is $f_h=p_hu$. The second has only child colors and is $f_{i,q}=v_{i,q}(U)u$, where $i$ ranges over a fixed finite list and the coefficients are real. In the first class the adjacent constant-coefficient kinetic Clifford sum obeys

$$
\left\|\sum_q\omega_q\theta_{q\mu}p_{i,q}u\right\|
\le C\sqrt N\|p_*u\|.
\tag{12}
$$

In the second class the pointwise Clifford relation instead gives

$$
\left\|\sum_q\theta_{q\mu}v_{i,q}(U)u\right\|
\le C\left(\sum_q\|v_{i,q}(U)u\|^2\right)^{1/2}.
\tag{13}
$$

For both classes, move $\theta$ through $\Lambda_r^{-1}$ by the exact identity

$$
\theta\Lambda_r^{-1}
=\Lambda_r^{-1}\theta
 +\Lambda_r^{-1}[\Lambda_r,\theta]\Lambda_r^{-1}.
\tag{14}
$$

The established commutator is Clifford-linear multiplication. Its BFSS row is at most $C\sqrt N|U|_{\mathrm{HS}}$, with zero center entry, and its weighted Berry row is at most $CN^2/d^2$. The established coordinate moment estimate on every compact component of $f$ is

$$
\||U|_{\mathrm{HS}}\Lambda_r^{-1}f\|_{\ell^2_*}
\le C\left(1+\frac N{d^{3/2}}\right)\|f\|_{\ell^2_*}.
\tag{15}
$$

Together with (10)–(14), this bounds the leading term $G_0\chi_1\sum_hF_h\Lambda_r^{-1}f_h$ by

$$
C\left(\frac{\sqrt N}{d^3}+\frac{N^2}{d^6}\right)
\|f\|_{\ell^2_*}.
\tag{16}
$$

The energy term in (9) uses precisely the already proved retained energy bound $\|G_0\chi_1T\|\le C\sqrt N$ and the exact commutation of $T$ through $R^2$. Its proof needs only the first line of (8), not a special identity for $D_h$. The energy commutator and the three transport terms therefore cost $Ct^2d^{-5/2}\|f\|_{\ell^2_*}$. The $G_1$ part gains the same even-source parity factor as before and costs $C\rho t d^{-2}\|f\|_{\ell^2_*}$, which is smaller at the stated separation. Finally the ordered correction bound $\|GW_{\mathrm{corr}}r\|\le C\delta^2d^{-1/2}\|r\|_{X_k}$ and (8) give $Ct^2d^{-5/2}\|f\|_{\ell^2_*}$. This proves the concrete extension

$$
\boxed{
\left\|GW_\chi\sum_hF_hf_h\right\|
\le C\left(\frac{\sqrt N}{d^3}+\frac{t^2}{d^{5/2}}
                     +\frac{N^2}{d^6}\right)\|f\|_{\ell^2_*}
}
\tag{17}
$$

for these two input classes. No claim is made for arbitrary $f_h$ in the principal Clifford contraction (12)–(13). All cutoff orders and the actual inverse remain those of (2).

## Curvature factorization

The column $J_{\mathrm{geom}}=Q(\mathcal F_b+V_c)J$ is scalar on slow Clifford space, fast-even, central-neutral, and has occupation two. Applying a quadratic bosonic differential operator or the fast Yukawa quadratic to their actual Gaussian and fermion vacua gives only a scalar plus a pair; $Q$ removes the scalar. The quadratic $V_c$ has the same property.

At every commuting child tuple, $J_{\mathrm{geom}}$ vanishes. To see this, diagonalize the commuting children by a residual child rotation. Each cross-color channel is then an ordinary separated scalar oscillator, with its own center vector. Its selected charge vacuum is the physical supersymmetric oscillator vacuum; the reconstructed $L_A^2$ term is included in this assertion. The sum $\mathcal F_b$ therefore preserves the selected vacuum line. Also $V_c=0$ because the child commutators vanish. This reasoning uses commuting children only to identify a zero of the coefficient, not as an approximation on the support.

Here is the required algebraic consequence of that zero. In the instantaneous pair frame its coefficient is a convergent noncommuting matrix series of the form

$$
d\sum_{n\ge0}\sum_{|w|=n}c_w(c/d)\,w(U_1/d,\ldots,U_9/d).
\tag{18}
$$

The finite spin and spatial matrix entries can be considered separately; color matrices occur only in the words. There is no color trace factor in this pair coefficient: vacuum energy and normalization traces are scalar vacuum contributions removed by $Q$. The analytic oscillator construction supplies a product-norm majorant at a fixed radius larger than the physical tube.

Choose a fixed order of the nine letters. For every homogeneous degree, commuting scalar substitutions of arbitrary small eigenvalues imply that the sum of coefficients of every commutative monomial is zero. Tracelessness does not prevent these substitutions: one diagonal child entry can be prescribed arbitrarily and another can compensate its trace. Subtract the sorted version of each word from that word. Its sorted coefficients sum to zero, and at most $n(n-1)/2$ adjacent swaps sort a word of length $n$. Each adjacent difference is exactly

$$
XU_iU_jY-XU_jU_iY=X[U_i,U_j]Y,
\tag{19}
$$

with the harmless fixed factor converting the matrix commutator to the Hermitian convention. Thus (18) equals an absolutely convergent sum

$$
d^{-1}\sum_{i<j,\nu}
A_{ij\nu}(U/d)[U_i,U_j]B_{ij\nu}(U/d).
\tag{20}
$$

The extra factor $n^2$ from sorting is summable on the smaller tube. Differentiation adds polynomial factors in $n$, still summable there. Equation (20) is an exact factorization into the commutator ideal, not an inference that an arbitrary smooth function vanishing on commuting tuples has such a factorization.

Expand each child curvature in the trace-orthonormal basis, $[U_i,U_j]=\sum_q f_{ijq}T_q$. Pair creation applied to (20) gives

$$
J_{\mathrm{geom}}u=\sum_{i<j,q}F_{ijq}\,f_{ijq}u,
\tag{21}
$$

where $F_{ijq}$ has exactly the structure (7). Extend its undifferentiated factors with the same saturation as before; the compact curvature source $f_{ijq}u$ uses the physical unsaturated $U$. On the source support (21) remains exact. Each $f_{ijq}$ is real in the Hermitian convention, so this is the second input class of (17), with norm $\|[U,U]u\|_{\mathrm{HS}}$. Equations (17) and (21) prove the first line of (3).

## Ordered orbit contribution

Write the reconstructed slow operator exactly as

$$
M_A=\sum_hm_{Ah}p_h,
\qquad
B_h^{\mathrm{orb}}=\frac12\sum_A\{L_A,m_{Ah}\},
\qquad K_h^{\mathrm{orb}}=QB_h^{\mathrm{orb}}J.
\tag{22}
$$

Only transverse $h$ occur. The coefficients $m_{Ah}$ depend on $b_e,z$, so these transverse derivatives do not differentiate $m_{Ah}$. They are linear in $z$ with one inverse $K_e$. Expanding the ordered anticommutator before applying it to $Ju$ gives

$$
\boxed{
\begin{aligned}
r_{LM}={}&\sum_hK_h^{\mathrm{orb}}p_hu
 -iQ\sum_hB_h^{\mathrm{orb}}D_hu
 -i\sum_hK_h^{\mathrm{orb}}\mathcal A_hu\\
&-\frac i2Q\sum_{A,h}m_{Ah}(\partial_hL_A)Ju.
\end{aligned}}
\tag{23}
$$

In particular the last line is present even at a transverse scalar jet. It is not permissible to set that background to zero before the derivative acts.

In oscillator units $B_h^{\mathrm{orb}}$ is a scalar quadratic fast operator. Its coefficient is $d^{-1}AT_hB$, with bounded factors including $K_r/d$ and $dK_e^{-1}$. Normal ordering shows that $K_h^{\mathrm{orb}}$ is precisely a scalar neutral occupation-two column of the class (7). Its first term in (23) is therefore the first input class of (17).

For the three static terms in (23), the bound is

$$
\left\|Q\sum_hB_h^{\mathrm{orb}}D_h\right\|_{X_k}
 +\left\|\sum_hK_h^{\mathrm{orb}}\mathcal A_h\right\|_{X_k}
 +\left\|Q\sum_{A,h}m_{Ah}(\partial_hL_A)J\right\|_{X_k}
\le C_k\frac{N\sqrt M}{d^2}.
\tag{24}
$$

The following normal-order decomposition accounts for every contribution. Write $B_h^{\mathrm{orb}}=b_h+B_h^{+}+B_h^{-}+B_h^0$ in its instantaneous frame, with $B_h^0$ number preserving and vacuum expectation zero. The term $B_h^-D_h$ is scalar and disappears under $Q$. In $\sum_hB_h^0D_h$, summing the repeated insertion gives the two Casimir orientations $\sum_qAT_qBT_qC$; their operator-matrix norm is $CN/d^2$ and their pair Hilbert–Schmidt norm is $CN\sqrt M/d^2$. The same diagonal contraction describes $\sum_{A,h}m_{Ah}(\partial_hL_A)J$, including its normal-order scalar removed by $Q$.

The four-excitation term $\sum_hB_h^+D_h$ has norm at most $CN/d^2$. Both pair families have Gram bounded by $Cd^{-2}\operatorname{diag}(\omega_h)$; the squared norm of their unsymmetrized contracted tensor is at most the product of their Gram Hilbert–Schmidt norms, hence $Cd^{-4}\sum_h\omega_h^2\le CN^2/d^4$. Symmetrization or exterior multiplication costs only a fixed occupation factor.

The scalar expectation $b_h$ must also be retained. It is a single color trace divided by $d$, so scalar Gram duality gives $\|(b_h)\|_{\ell^2_{*^{-1}}}\le C\sqrt M/d$. Since $\omega_h\le N$, its weighted norm is at most $CN\sqrt M/d$. The first vacuum Gram then bounds $\sum_hb_hD_h$ by $CN\sqrt M/d^2$. Finally the known vacuum phase bound on the natural child ball is $|\mathcal A|\le C/d$; the first line of (8) bounds its term by $C\sqrt N/d^2$, which is smaller. This proves (24).

The complete even-source row bound is $\|GW_\chi r\|\le C(t/d)\|r\|_{X_k}$. Applying it to (24), and (17) to the first term of (23), proves the second line of (3). The static response has size $tN\sqrt M/d^3=O(N^{-5/6})$. This includes both ordered finite Schur corrections.

## Remaining odd interaction

The only physical nonmetric column left after (3) and the previously completed contributions is

$$
Z u=\left(Y_z+\sum_AS_AL_A\right)Ju.
\tag{25}
$$

It is fast-odd, has one boson and one fermion, and is linear in slow Clifford generators. The continuation below retains this entire multiplier and the actual ordered $W_\chi$. Closing (3) alone does not prove the complete corrected-charge error, a compact-child probability estimate, or a positive spectral atom.

## Low-charge odd comparison

There is a useful additional input for the odd calculation:

$$
\|\widehat su\|\le CN^{1/6}.
\tag{26}
$$

This premise is explicit. It was unnecessary for the preceding derivative theorem and is not inferred from its first kinetic assumption. The low-charge condition $\|s_{\mathrm{can}}u\|=O(N^{-1/2})$ identified in the [finite Schur reduction](binary-schur-algebra.md#remaining-condition), when available for the chosen initial state, implies (26), since the natural-support Berry multiplier is $O(d^{-1})$. The comparison below is conditional on (26) as well as (4).

Writing $a=(q,\mu)$, the exact odd column has a finite spin decomposition

$$
Zu=\sum_a F_a\theta_a u,
\tag{27}
$$

where $F_a$ is scalar on slow spin, fast-odd, central-neutral, and creates one boson and one fermion. Its pair coefficient is a summable series $d^{-1/2}AT_qB$. For $Y_z$ this follows directly from its linear $z$ coefficient and the actual boson/fermion frames. For $S_AL_AJ$, first act with the fast momentum on the Gaussian and then contract $A$; the result again has one boson, one fermion and one slow-color insertion, with bounded additional factors $K_r/d$ and $dK_e^{-1}$. Thus

$$
\left\|\sum_aF_ag_a\right\|_{X_k}
\le C_kd^{-1/2}\|g\|_{\ell^2_*},
\qquad
\left\|\sum_a\mathcal L_ag_a\right\|_{X_k}
\le C_k\frac t{\sqrt d}\|g\|_{\ell^2_*},
\tag{28}
$$

where the signed transport is

$$
\mathcal L_a=SF_a+F_a\widehat s
=-i\sum_h a_h^s(Q\partial_hF_a-F_a\mathcal A_h).
\tag{29}
$$

The full slow potential cancels with this sign because $F_a$ is fast-odd and anticommutes with slow Clifford generators. The proof of (28) is the same explicit two-sector factorization used in (8), with the pair coefficient larger by $\sqrt d$. Its two-excitation part is bounded by $C\sqrt N/d^{3/2}$, and its four-excitation part by $Ct/\sqrt d$.

Define the actual slow-inverse comparison and its local companion by

$$
g_a=\Lambda_r^{-1}\theta_a u,\qquad
h_a=\ell\theta_a u,\qquad
\ell=(2r)^{-1},\qquad
\Phi=\sum_aF_ag_a,\qquad
\Phi_{\mathrm{loc}}=\ell Zu.
\tag{30}
$$

No inverse in (2) has been replaced. The difference in (30) has an exact form identity,

$$
e_a:=g_a-h_a=-(\Lambda_r^{-1}\widehat s)\widehat sh_a,
\tag{31}
$$

obtained from $\Lambda_rh_a=\theta_a u+\widehat s^2h_a$. This identity requires only $h_a\in\operatorname{Dom}\widehat s$ and uses the form extension of its last expression. Positivity gives

$$
\|\Lambda_r^{-1}\widehat s\|\le Cd^{-1/2},
\qquad
\|\widehat s\Lambda_r^{-1}\widehat s\|\le1.
\tag{32}
$$

The second inequality follows directly from $\Lambda_r\ge\widehat s^2$ as a quadratic form, without commuting $r$ and $\widehat s$.

Set

$$
\mathfrak k_u=N\|\widehat su\|+\|p_*u\|
 +\|[U,U]u\|_{\mathrm{HS}}+\frac Nd\|u\|.
\tag{33}
$$

The exact relation $\widehat s\theta_a=-\theta_a\widehat s+\{\widehat s,\theta_a\}$ yields

$$
\| (\widehat s\theta_a u)_a\|_{\ell^2_*}
\le C\mathfrak k_u.
\tag{34}
$$

Indeed $\sum_a\omega_a\|\theta_aw\|^2=O(NM)\|w\|^2$. The anticommutator has scalar kinetic coefficients, whose weighted square sum is bounded by $C\|p_*u\|^2$, and scalar quadratic charge coefficients, whose square sum is bounded by $C\|[U,U]u\|_{\mathrm{HS}}^2$. The latter have no center entry. The Berry contribution is smaller than $CN/d$. This calculation retains the actual action of $\widehat s$ on $\theta_a u$; it never applies a child-singlet square to that vector.

Since $|\nabla\ell|\le Cd^{-2}$, equations (31)–(34) give

$$
\|e\|_{\ell^2_*}\le Cd^{-3/2}\mathfrak k_u,
\qquad
\|\widehat se\|_{\ell^2_*}\le Cd^{-1}\mathfrak k_u.
\tag{35}
$$

The signed transport and the finite occupation bound for $E$ then give a closed $B$-graph estimate for the actual difference $\Psi=\Phi-\Phi_{\mathrm{loc}}$:

$$
\|\Psi\|_{X_k}\le C_kd^{-2}\mathfrak k_u,
\qquad
\|B\Psi\|_{X_k}\le C_kd^{-3/2}(1+\delta)\mathfrak k_u.
\tag{36}
$$

For example $S\sum F_ae_a=-\sum F_a\widehat se_a+\sum\mathcal L_ae_a$; (28) and (35) bound both terms. Approximation in the initial first-charge graph makes (31) and (36) domain statements, without demanding a second derivative of $u$. By (4) and (26), $\mathfrak k_u=O(N^{7/6})$, so (36) is $O(\delta^2)$ in norm and $O(t\delta)$ in the $B$ graph. The actual retained derivative-row estimate therefore implies

$$
\boxed{
\|G_1\chi_1(\Phi-\Phi_{\mathrm{loc}})\|
\le C\rho d^{-3/2}\mathfrak k_u
=O(N^{-7/12}).
}
\tag{37}
$$

Here $\Psi=RB\Psi$ uses the same completed $R$ as (2). The cutoff and its differentiated contribution stay inside the established $G_1\chi_1R$ row.

## Local odd differential numerator

Write the exact reconstructed charge as $R_\partial=\sum_hH_hp_h$, with

$$
H_h=-\theta_f(\Gamma^ev)\cdot K_e^{-1}[z_r,q],
\qquad h=(r,q),\quad r\ne e.
\tag{38}
$$

The scalar pair contraction $B_{ha}=J^*H_hF_a$ is a connected trace with two color insertions and size $d^{-2}$. Thus

$$
A_h:=\sum_a B_{ha}\theta_a
\tag{39}
$$

has scalar-child part $d^{-2}\omega_q$ times a fixed bounded finite spin combination of $\theta_q$. Its moving remainder has the row bound $C\sqrt N|U|_{\mathrm{HS}}/d^3$, by the same two-insertion tensor calculation as (11). Applying the differential row to the local comparison, in its actual order, gives

$$
G_1\chi_1\Phi_{\mathrm{loc}}
=\chi_1\ell\sum_hA_hp_hu
 -i\sum_{h,a}J^*H_h\partial_h(\chi_1\ell F_a)\theta_a u.
\tag{40}
$$

The first term has bound $C\sqrt N d^{-3}\|p_*u\|$, using the constant-coefficient kinetic Clifford relation for its scalar-child part and the Hilbert-valued row bound for its moving remainder. The latter uses $|U|_{\mathrm{HS}}\le Ld$ on the cutoff.

Every non-phase occupation-two coefficient of $\partial_hF_a$ has two color insertions and size $d^{-3/2}$. The occupation-four part has zero contraction with $J^*H_h$, since $H_h$ has degree two. The remaining contracted static coefficient in (40) is therefore a sum of three-insertion traces, with the repeated $h$ summed by a Casimir and the free $a$ summed by the scalar Clifford norm. Its norm is bounded by $CN\sqrt{NM}/d^3$ before the factor $\ell$, hence by $CN\sqrt{NM}/d^4$ afterward. This estimate follows by first bounding the Casimir-summed matrix by $CN$, then its Hilbert–Schmidt norm by $CN\sqrt M$, and finally allowing the relative-center trace weight $\sqrt N$. The degree-weighted analytic majorant is summable. The phase term and the derivatives of $\chi_1\ell$ are smaller, using $|\mathcal A|\le C/d$, $|\nabla\ell|\le Cd^{-2}$, and $|\nabla_*\chi_1|\le C\sqrt N/d$.

Consequently the local expression is an actual first-order operator with bound

$$
\|G_1\chi_1\Phi_{\mathrm{loc}}\|
\le C\frac{\sqrt N}{d^3}\|p_*u\|
    +C\frac{N\sqrt{NM}}{d^4}\|u\|.
\tag{41}
$$

Combining (37) and (41) closes the previously problematic leading odd contraction, conditionally on (26):

$$
\boxed{\quad\|G_1\chi_1\Phi\|=O(N^{-7/12}).\quad}
\tag{42}
$$

This step uses an exact comparison error in the full slow graph. It does not commute a moving two-index coefficient through $\Lambda_r^{-1}$, and does not assert that the coefficient commutator vanishes.

## Signed transport error

The remaining terms of the actual leading inverse satisfy the exact identity

$$
\begin{aligned}
B^2F_a&=F_a\Lambda_r+TF_a
             +S\mathcal L_a-\mathcal L_a\widehat s+KF_a,\\
\eta:=R^2Zu-\Phi
&=-R^2\left(T\Phi+S\sum_a\mathcal L_ag_a
                  -\sum_a\mathcal L_a\widehat sg_a+K\Phi\right).
\end{aligned}
\tag{43}
$$

The sign in the third term follows by applying $S$ twice to $SF_a=-F_a\widehat s+\mathcal L_a$. As in the even intertwiner, $2r$ is added as multiplication on the right of $F_a$; no derivative of $r$ is lost. All identities extend through their displayed graph compositions.

The raw coefficient arrays obey

$$
\|g\|_{\ell^2_*}\le CN/d=O(t),\qquad
\|\widehat sg\|_{\ell^2_*}\le CN/\sqrt d=O(t\sqrt d),
\qquad \|\Phi\|_{X_k}=O(\delta).
\tag{44}
$$

The actual energy defect has the connected source bound

$$
\|TZ(b)\|\le C\frac{\sqrt N|\widetilde U|_{\mathrm{HS}}}{\sqrt d}.
\tag{45}
$$

To obtain it, subtract the scalar-center one-particle matrices in the exact number-preserving fast square. Their remaining matrices have Hilbert–Schmidt norm at most $C|\widetilde U|_{\mathrm{HS}}$. Acting on the pair coefficient $d^{-1/2}AT_qB$ replaces it by the sum of its left and right products with those matrices. The two Casimir orientations then bound the sum of squared scalar coefficients over $q$ and the fast pair indices by $CN|\widetilde U|_{\mathrm{HS}}^2/d$. The scalar Clifford norm in each pair entry and the bounded pair-tensor-to-vacuum map prove (45). Thus a one-particle operator norm is not substituted for the needed Hilbert–Schmidt contraction.

Using the local comparison and its coefficient error (35), rather than assuming the inverse remains in the compact child ball, gives

$$
\begin{aligned}
\|T\Phi\|_{X_k}
&\le\|T\Phi_{\mathrm{loc}}\|_{X_k}
     +\left\|\sum_aTF_ae_a\right\|_{X_k}\\
&\le C_k\left(\frac{\sqrt N}{\sqrt d}\|u\|
                         +\frac{\mathfrak k_u}{d}\right)
=O(t^2).
\end{aligned}
\tag{46}
$$

In the second term only the global bound $\|\sum TF_ae_a\|\le C\sqrt d\|e\|_{\ell^2_*}$ is used. Equations (28), (43)–(46), the actual inverse graph, and $\|K\|_{X_{k+1}\to X_k}\le Ct\sqrt d$ yield

$$
\boxed{
\|\eta\|_{X_k}\le C_k\delta^2,
\qquad \|B\eta\|_{X_k}\le C_kt\delta.
}
\tag{47}
$$

For the term containing $S$, the bounded maps are $R^2S=O(d^{-1/2})$ and $RS=O(1)$. Its source $\sum\mathcal L_ag_a$ is $O(t\delta)$, while each other source in (43) is $O(t^2)$. This proves (47) without a second derivative of $u$. The retained odd row now gives

$$
\|G_1\chi_1\eta\|\le C\rho t\delta=O(N^{-7/12}).
\tag{48}
$$

## Connected even retained row

Parity alone gives an additional factor for the first three sources in (43). With $R'=(-E+S)^{-1}$, the exact identity

$$
\tfrac12(R^2-R'^2)=-R^2KR'^2
\tag{49}
$$

implies, on fast-odd inputs,

$$
\|G_0\chi_jR^2\|\le C\delta^2/\sqrt d,
\qquad
\|G_0\chi_jR^2S\|\le C\delta^2.
\tag{50}
$$

The second bound uses $R'^2S=O(d^{-1/2})$ in (49). Their contributions to $G_0\chi_1\eta$ are at most $Ct\delta^3=O(N^{-7/12})$.

For $K\Phi$, the connected occupation-two bound is

$$
\left\|\Pi_2K\sum_aF_ag_a\right\|_{X_k}
\le C_k\frac{\sqrt N}{d}\|g\|_{\ell^2_*}.
\tag{51}
$$

Indeed $EP=PE=0$ gives $K=Q\{E,s\}Q$. In $\{E,s\}$ all slow derivatives and the complete child potential cancel by the Clifford grading, leaving the slow Clifford contraction of the derivatives of the fast coefficient matrix. In instantaneous oscillator units this is a quadratic boson–fermion operator with one slow-color insertion and scale $d^{-1/2}$. Its number-preserving part acting on $F_a$ contracts one fast index. Vectorizing the resulting pair matrix places the contracted insertion on one of its two indices; the actual color-Dirac bound is $C\sqrt N$, and the sole remaining free insertion obeys the scalar Gram. The two coefficient scales give $d^{-1}$, proving (51). The projection $Q$ removes occupation zero; the only other output is occupation four.

The actual retained row has a further gain on this occupation-four output:

$$
\boxed{\quad
\|G_0\chi_jR^2\Pi_4\|_{X_k\to L^2}
\le C_k\frac{t\delta}{d}.
\quad}
\tag{52}
$$

Since $C_0$ has occupation two, $G_0\Pi_4=0$. Put $A_4=[S,\Pi_4]$ and $C_4=[K,\Pi_4]$. The exact number-preserving fast square gives

$$
[B^2,\Pi_4]=SA_4+A_4S+C_4,
\qquad
[R^2,\Pi_4]=-R^2(SA_4+A_4S+C_4)R^2.
\tag{53}
$$

The finite-band moving-frame bounds are $A_4=O(t)$ and $C_4=O(t\sqrt d)$. Combine these with $G_0\chi_jR^2S=O(\delta)$, $G_0\chi_jR^2=O(t/d)$, $SR^2=O(d^{-1/2})$, and $R^2=O(d^{-1})$. Every term in (53) has size at most $Ct\delta/d$, proving (52). The commutator extension uses fixed excitation weights and does not suppose $R^2\Pi_4$ retains finite occupation.

The occupation-two response to (51) is $O(N^{-5/6})$, by (44) and the ordinary $G_0\chi_jR^2$ bound. The occupation-four source is at most $Ct\sqrt d\|\Phi\|=Ct^2$; (52) makes its response $Ct\delta^3=O(N^{-7/12})$. This proves

$$
\|G_0\chi_1R^2Zu\|=O(N^{-7/12}).
\tag{54}
$$

Together with (42), (47) and (48), both retained parity rows of the actual leading inverse are now closed.

## Ordered Schur correction

Write $V=V_0+V_1$, where $V_0=Q(\mathcal B_2+\mathcal C_3)Q$ is a fast-even multiplier and $V_1=QR_\partial Q$ is fast-odd. At every fixed excitation weight, the local signed maps used in the [full response graph](binary-response-form.md#signed-local-map) retain their separate sizes

$$
V_0\chi R, R\chi V_0=O(\delta),\qquad
V_1\chi R, R\chi V_1=O(\rho).
\tag{55}
$$

The second pair follows by keeping the established reconstructed derivative allowance $\rho$ in that same finite-band proof and its negative-weight adjunction. Its cutoff commutator is $O(\sqrt N/d^3)$, smaller than $\rho$. No new local derivative or domain premise is introduced. The multiplier has the all-occupation local map $V_0:X_{k+1}\to X_k$ of size $Ct$: the bosonic quadratic part costs $C(M+n)/d\le Ct(n+1)$ on occupation $n$, and the orbit part obeys the previously established creation-row bound. This is the map used on the non-finite-occupation vector $\eta$ below.

Since $\|Zu\|_{X_k}=O(t\sqrt d)$, every Schur correction containing $G_1$ or $V_1$ is bounded by

$$
C\rho\delta d^{-1/2}\|Zu\|_{X_k}
\le C\rho t\delta=O(N^{-7/12}).
\tag{56}
$$

For the second ordered correction, one may factor the additional outer inverse before the signed map $R\chi V_j$; the signed graph and its adjunction give the same sizes. This keeps the differential row on its established inverse graph.

It remains to combine the two terms containing $G_0$ and $V_0$:

$$
-G_0\chi_2RV_0\chi_1R^2Zu
-G_0\chi_2R^2V_0\chi_1RZu.
\tag{57}
$$

Substitute $R^2Zu=\Phi+\eta$ and $RZu=B\Phi+B\eta$. The errors involving $\eta$ or $B\eta$ have norm at most $Ct\delta^3$ by (47), $V_0=O(t)$, $G_0\chi_2R=O(\delta)$ and $G_0\chi_2R^2=O(t/d)$. For the second principal term use

$$
B\Phi=E\Phi-\sum_aF_a\widehat sg_a
                  +\sum_a\mathcal L_ag_a.
\tag{58}
$$

The last two terms of (58) are fast-odd with total norm $O(t)$. Multiplication by $V_0$ preserves that parity, so (50) bounds their response by $Ct\delta^3$.

In the first principal term use the exact factorization $R=R^2(E+S)$. Its $S$ part is

$$
-G_0\chi_2R^2S(V_0\chi_1\Phi).
\tag{59}
$$

The parenthesized vector is fast-odd of norm $O(t\delta)$, so the second estimate in (50) gives $Ct\delta^3$. This graph composition retains the derivative of $V_0\chi_1$; neither $S$ nor a slow derivative is passed through the cutoff.

The two remaining principal terms in (57) therefore combine exactly as

$$
\boxed{\quad
-G_0\chi_2R^2\{E,V_0\}\chi_1\Phi.
\quad}
\tag{60}
$$

Only $[E,\chi_1]=0$ was used, since $E$ differentiates fast coordinates only. No cutoff has moved across an inverse.

The anticommutator in (60) has the same concrete coefficient class as $K$ in (51). To verify this reduction, use $EP=PE=0$ to write $\{E,V_0\}=Q\{E,\mathcal B_2+\mathcal C_3\}Q$. Both multipliers have one slow Clifford generator and a fast-even factor. Moving the fast-odd $E$ past the slow generator converts this anticommutator to an ordinary commutator with that fast factor. The required elementary identities are

$$
[z_iz_j,p_k]=i(\delta_{jk}z_i+\delta_{ik}z_j),
\qquad
[\theta_{f,i}\theta_{f,j},\theta_{f,k}]
=\delta_{jk}\theta_{f,i}-\delta_{ik}\theta_{f,j}.
\tag{61}
$$

Thus the quadratic normal term gives a linear boson times a fast fermion, and the orbit term gives a fast fermion times a linear bosonic coordinate or momentum. The fast-scalar density commutes and contributes zero. In oscillator units their coefficient is $d^{-1/2}AT_qB$ multiplying one slow Clifford generator. The $z^2$ commutator supplies the first scale; the orbit coefficient $d^{-1}$ times $E=O(\sqrt d)$ supplies the second. All center-angle and moving-frame factors remain bounded on the physical support.

Consequently (51) applies to $\{E,V_0\}\Phi$ with the same proof: its occupation-two part has bound $C\sqrt N d^{-1}\|g\|_{\ell^2_*}$, and its occupation-four part has norm $Ct^2$. Equations (51)–(53), now with $\chi_2$ in the retained row and $\chi_1$ multiplying the source, bound (60) by $CN^{-7/12}$. The source cutoff is scalar and does not change its occupation. Combining (56)–(60) proves the conditional complete odd result

$$
\boxed{
\left\|GW_\chi\left(Y_z+\sum_AS_AL_A\right)Ju\right\|
\le CN^{-7/12}.
}
\tag{62}
$$

## Scope

Equations (3) and (62) close the remaining geometric and interaction responses in the actual physical square column, with the extra initial low-charge premise (26) used for the odd part. Combining them with the already completed metric, vacuum-derivative, quartic, orbit-square and mixed $SM$ contributions bounds the full square-column contraction by $O(N^{-7/12})$ on these conditional data; the reconstructed metric retains its form interpretation. All statements use the same moving $R$, both finite Schur corrections, and the full slow Gauss action on intermediate states.

This does not establish the availability of a normalized compact initial child state satisfying all the premises. In particular the earlier small initial selected charge was an additional hypothesis when available, and the compact-child probability requirement remains separate. No common correction for all sixteen charges, final positive-energy localization, exact positive spectral atom, or resolution of the original finite-mass accumulation problem is inferred here.

## Forty-fourth-batch continuation

The [compact-child continuation](binary-compact-charge-data.md) derives all initial premises here from a normalized physical child in a fixed natural ball with energy $O(n^{1/3})$. A stronger $O(n^{-1})$ child gives a physical parent energy lift with error $O(N^{-13/12})$ and a 256-dimensional Dirichlet trial space. True spectral concentration and a weighted radial-resistance criterion isolate the missing data. No required child-state existence or exact spectral atom is established.
