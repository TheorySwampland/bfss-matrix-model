# Free-center coercivity of the physical range form

## Result and scope

The positive physical range form of the preceding batch controls the canonical kinetic energy of all retained free centers on the same actual physical column, up to an explicit inverse-square error. This does not require its range contraction to commute with the fine-leaf Hamiltonian. The stopped/free mixed term has an exact completion of the square: its uncontrolled part is nonnegative, while its negative part is bounded by the already controlled normal charge residual.

There is also a uniform version with truncated total-radius weights. It controls the free kinetic form of the weighted actual coefficient by the correspondingly weighted positive range form and a lower-radius norm of the physical input. The proof uses the radial support of the actual gated kernels and the commutator of a smooth physical energy filter. It changes no phase, relative integral or local extraction.

A separate exact Gram comparison connects the old-center polar range to the physical range form. It controls the derivative portion in the high-return spectral subspace of a specified actual return operator. It does not assume that this subspace contains the whole physical coefficient or is invariant under the old free derivatives. A Schur estimate also makes its residual normal paired current small on test vectors with return Gram close to one.

The inverse-square remainder remains critical. No absorption margin, position half-moment, or original sharp-band estimate for $PB_0\chi$ follows without a further argument. The actual metric, original angular necks and complete inherited connection remain in place.

This is a fifty-ninth-batch forward derivation. The exact entry was read in full. The published [physical range form](stopped-physical-range-current.md) is used as an interface without a new review. The accepted [actual old-center polar construction](stopped-canonical-range-variation.md) and [ordered smooth-filter transport](stopped-compatible-range-transport.md) are also used at their stated scope.

## The actual column and its normal residual

Use the preceding batch's complete physical analysis and smooth physical energy filters:

$$
\begin{aligned}
F&=HA,\qquad M=F^*F,\qquad Z=Fb,\\
\Pi&=Fa^2F^*,\qquad K=I-\Pi,\qquad
W=2\Pi-\Pi^2=I-K^2,\qquad 0\le W\le I.
\end{aligned}
\tag{1}
$$

Here $a=1$ on the nonnegative spectral support of $b$. The input is the physical Hilbert space, and the output is the original direct sum of actual finer products. The complete correction is still
$B=B_{\rm aux}+HB_0H^*$.
Every phase, scalar column, Gaussian partial integral, relative variable, gate and collar remains in these maps.

On each output product split the canonical charge consistently into its fine stopped and free parts:

$$
T_\alpha=S_\alpha+D_\alpha,\qquad
S_\alpha^2=H_{\rm leaf},\qquad
D_\alpha^2=H_{\rm free},\qquad
\{S_\alpha,D_\alpha\}=0.
\tag{2}
$$

The free part in (2) includes all new centers released by the refinement. With the canonical normalization $\nu=1/2$,
$H_{\rm free}=-\nu\Delta_z$
on each output's complete center space. Equations (2) are canonical product identities; no commutation of $W$ with either summand is assumed.

Write $\mathcal R_s$ for the fixed weighted operator estimates used in the preceding batch. Its actual normal identity gives

$$
N_\alpha=KT_\alpha Z\in\mathcal R_1,\qquad
\mathcal N[u]:=\frac1{16}\sum_\alpha\|N_\alpha u\|^2
\le C\|\Omega_{\rm phys}^{-1}u\|^2.
\tag{3}
$$

The published range form is

$$
\begin{aligned}
\mathfrak h_W[u]
&=\frac1{16}\sum_\alpha
\|W^{1/2}T_\alpha Zu\|^2,\\
\mathfrak h_W[u]
&=\frac1{16}\sum_\alpha
\langle Q_\alpha bu,M Q_\alpha bu\rangle+\langle u,Ru\rangle,
\qquad R=R^*\in\mathcal R_{5/2}.
\end{aligned}
\tag{4}
$$

The metric $M$ in (4) is unchanged. In particular, (4) is not replaced by the physical Hamiltonian with the identity metric.

## Coercivity for every actual free center

For $\eta=Zu$, define the canonical stopped and free forms using the all-charge rms convention. Equations (1)--(3) give the exact identity

$$
\boxed{
\mathfrak h_W[u]
=\mathfrak q_{\rm leaf}[\eta]
+\mathfrak q_{\rm free}[\eta]-\mathcal N[u].
}
\tag{5}
$$

Indeed $\|T_\alpha\eta\|^2=\|S_\alpha\eta\|^2+\|D_\alpha\eta\|^2$ on the canonical form domain, and
$\|x\|^2=\|W^{1/2}x\|^2+\|Kx\|^2$
is exact even though $\Pi$ is not a projection. The range of $Z$ is in that form domain by the accepted bounded physical module estimate.

Nonnegativity of the stopped Hamiltonian now yields

$$
\boxed{
\mathfrak h_W[u]\ge
\mathfrak q_{\rm free}[Zu]
-C\|\Omega_{\rm phys}^{-1}u\|^2.
}
\tag{6}
$$

Thus the full physical range form does have a free-energy lower bound on its actual column. The error is the normal energy already identified in the preceding batch. This statement covers all centers of each refined output; it does not require a common old spectator-center coordinate.

Equation (6) controls kinetic energy. It is not yet a threshold-uniform estimate of a center-position half-moment. In particular the inverse-square error cannot be declared absorbable merely by moving the proof neck outward.

## The exact stopped/free cross term

The mixed term can also be identified before estimating either part. Put

$$
n_{S,\alpha}=KS_\alpha Z,\qquad
n_{D,\alpha}=KD_\alpha Z,\qquad
L_\alpha=K(S_\alpha-D_\alpha)Z.
\tag{7}
$$

These are bounded operators on the physical input: the canonical form identity bounds both $S_\alpha Z$ and $D_\alpha Z$ by the bounded total canonical module. Their sum is $N_\alpha$, but no separate inverse-radius estimate for them is assumed.

Define the actual $W$-mixed form by

$$
\mathcal C_{SD}^{W}
=\frac1{16}\sum_\alpha
\bigl[(S_\alpha Z)^*WD_\alpha Z
 +(D_\alpha Z)^*WS_\alpha Z\bigr].
\tag{8}
$$

The ordinary mixed form vanishes by (2). Since $W=I-K^2$, the exact remaining mixed form is
$-\frac1{16}\sum_\alpha(n_{S,\alpha}^*n_{D,\alpha}
+n_{D,\alpha}^*n_{S,\alpha})$.
Completing the square gives

$$
\boxed{
\mathcal C_{SD}^{W}
=\frac1{32}\sum_\alpha L_\alpha^*L_\alpha
-\frac1{32}\sum_\alpha N_\alpha^*N_\alpha.
}
\tag{9}
$$

In particular,

$$
\langle u,\mathcal C_{SD}^{W}u\rangle
\ge-\frac12\mathcal N[u]
\ge-C\|\Omega_{\rm phys}^{-1}u\|^2.
\tag{10}
$$

The possibly large difference of stopped and free normal components enters with a positive sign. It need not be a strong remainder. Estimating the two normal components separately would conceal this sign.

Equivalently, on the original form core the mixed expression is
$Z^*([S_\alpha,W]D_\alpha+[D_\alpha,W]S_\alpha)Z$,
averaged over $\alpha$. Formula (9) controls its negative part without taking separate norms of those commutators. This is why no unsupported stopped/free commutation of the actual range operator is needed.

## Actual radial covariance

The coercivity estimate has a uniform weighted version. Fix $0\le\beta\le1$ and let $w_\Lambda(r)$ be smooth bounded truncations of $r^\beta$ satisfying, uniformly in $\Lambda$,

$$
0\le w_\Lambda(r)\le r^\beta,\qquad
|w_\Lambda'(r)|\le C_\beta r^{\beta-1},
\qquad
w_\Lambda(r)\longrightarrow r^\beta.
\tag{11}
$$

Use the same scalar profile on the physical and output total radii. Write
$w=w_\Lambda(\Omega_{\rm out})$ and
$w_0=w_\Lambda(\Omega_{\rm phys})$.

On the actual kernel of $F$, orthogonality of the retained and removed coordinates and the original fast gates imply

$$
0\le\Omega_{\rm phys}^2-\Omega_{\rm out}^2\le C_N.
\tag{12}
$$

All actual phases and half-densities stay in the kernel. The mean-value theorem in the squared radius, followed by the original collective Gaussian row and column bounds, gives

$$
\boxed{
wF-Fw_0\in\mathcal R_{2-\beta},
}
\tag{13}
$$

uniformly in $\Lambda$. To see the gain, (11)--(12) bound the scalar kernel difference by $C_N\Omega^{\beta-2}$. Inserting that bounded scalar factor in the original collective analysis estimate proves (13), before summing labels. The identity stop rows have zero difference. No Gaussian phase comparison or derivative of a spectral-gap cutoff is required.

For a smooth compact physical energy filter, the canonical scalar commutator
$[Q_\alpha,w_0]$ has size $C_\beta\Omega_{\rm phys}^{\beta-1}$.
Weighted Duhamel functional calculus for $a(H_{\rm phys})^2$, using its smooth compact charge function and the accepted polynomial weighted wave bound, therefore gives

$$
[w_0,a^2]\in\mathcal R_{1-\beta}.
\tag{14}
$$

This estimate is also uniform in $\Lambda$. Combining the actual analysis, synthesis and filter terms in their original order,

$$
\begin{aligned}
[w,\Pi]
={}&(wF-Fw_0)a^2F^*
 +F[w_0,a^2]F^*\\
&+Fa^2(w_0F^*-F^*w),
\end{aligned}
\qquad
\boxed{[w,\Pi]\in\mathcal R_{1-\beta}.}
\tag{15}
$$

The filter term has the weaker order and is retained. Formula (15) does not identify a fine-center radius with the physical total radius.

## Uniform weighted free-energy control

For $\eta=Zu$, put

$$
\begin{aligned}
\mathfrak h_{W,w}[u]
&=\frac1{16}\sum_\alpha
\|W^{1/2}wT_\alpha Zu\|^2,\\
N_{\alpha,w}
&=KwT_\alpha Z
=wN_\alpha+[w,\Pi]T_\alpha Z.
\end{aligned}
\tag{16}
$$

The accepted bounded module gives $T_\alpha Z\in\mathcal R_0$. Equations (3), (15) thus imply

$$
\boxed{
N_{\alpha,w}\in\mathcal R_{1-\beta},\qquad
\frac1{16}\sum_\alpha\|N_{\alpha,w}u\|^2
\le C_\beta\|\Omega_{\rm phys}^{\beta-1}u\|^2,
}
\tag{17}
$$

uniformly in the truncation. No projection property of $\Pi$ is used. In fact,

$$
\frac1{16}\sum_\alpha\|wT_\alpha\eta\|^2
=\mathfrak h_{W,w}[u]
 +\frac1{16}\sum_\alpha\|N_{\alpha,w}u\|^2
\tag{18}
$$

is exact.

Apply the canonical form inequality
$\mathfrak q_{\rm free}[w\eta]\le\mathfrak q_T[w\eta]$.
The ordinary charge product rule and (11) bound
$[T_\alpha,w]\eta$ by $C_\beta\Omega_{\rm out}^{\beta-1}\eta$.
Weighted boundedness of $F$ and $b$ transfers the latter norm to the physical input. For every fixed $\epsilon>0$, (17)--(18) therefore prove

$$
\boxed{
\mathfrak q_{\rm free}[w_\Lambda(\Omega_{\rm out})Zu]
\le(1+\epsilon)\mathfrak h_{W,w_\Lambda}[u]
+C_{\beta,\epsilon}\|\Omega_{\rm phys}^{\beta-1}u\|^2.
}
\tag{19}
$$

The constant is independent of $\Lambda$. The free form on the left contains every actual retained free coordinate. Its derivation applies the canonical product identity to the weighted coefficient itself, so it does not require $w_\Lambda$ to commute with the stopped charge.

In particular $\beta=1/2$ gives a weighted free-gradient estimate with only the controlled input norm $\|\Omega_{\rm phys}^{-1/2}u\|$ on the error side. A uniform bound on the weighted range form would then bound the distributional free derivatives of the weighted coefficient by a weak compactness limit. Its weighted $L^2$ norm would still require a separate argument. The needed uniform range-form bound is not inferred from the unweighted identity (4). Neither weighted gradient control nor (19) alone is a position half-moment theorem.

The same proof works for other fixed powers when the corresponding input norm on the right is available. At powers requiring an unknown positive input moment, it does not create that moment. This is one concrete form of the remaining critical absorption issue.

## The old polar range and the physical return Gram

There is an exact comparison with the actual old-center polar construction. Choose one original endpoint, its original bounded stopped band, and the universal activity refinement used in (1). On the old-center exterior where the permitted purely radial proof neck is one, let $U$ be the actual polar isometry from the preceding construction, included in the same common output space. Retain the original angular factors in the physical return $F^*$.

Define the actual return and its two Gram operators by

$$
\mathcal K_a=aF^*U=aA^*H^*U,\qquad
G=\mathcal K_a^*\mathcal K_a,\qquad
G_W=U^*WU,\qquad
M_a=aMa.
\tag{20}
$$

Direct multiplication, without commuting any of these factors, gives

$$
\boxed{
G_W=\mathcal K_a^*(2I-M_a)\mathcal K_a,\qquad
G\le G_W\le2G,\qquad
0\le G_W\le I.
}
\tag{21}
$$

Here $0\le M_a\le I$. Thus the physical range form sees the old polar range through its actual return to the physical energy window. The isometry $U^*U=I$ does not make $G=I$.

For $0<\gamma\le1$, let
$E_\gamma=\mathbf1_{[\gamma,1]}(G)$.
This is a specified spectral subspace of the actual return Gram, not a substituted canonical product projection. Equation (21) supplies the unconditional bound

$$
\boxed{
\|W^{1/2}Uv\|^2
\ge\gamma\|E_\gamma v\|^2.
}
\tag{22}
$$

The old-center derivative of $U$ has the accepted critical estimate
$\|(\partial_jU)v\|\le C\|\zeta^{-1}v\|$,
where $\zeta$ is the old center radius. Applying (22) to $\partial_jv$ and using
$\partial_j(Uv)=U\partial_jv+(\partial_jU)v$
gives

$$
\boxed{
\sum_j\|W^{1/2}\partial_j(Uv)\|^2
\ge\frac{\gamma}{2}\sum_j\|E_\gamma\partial_jv\|^2
-C\|\zeta^{-1}v\|^2.
}
\tag{23}
$$

The derivatives on the left are the actual old-center derivatives on the selected output block. This controls their high-return portion without assuming $[E_\gamma,\partial_j]=0$. The complementary derivative $(I-E_\gamma)\partial_jv$ remains explicit. No lower bound on $G$ over the entire actual coefficient has been established, and no invariance of the high-return subspace is assumed.

## A Schur bound for its paired normal current

The high-return subspace gives a second useful control. Let
$E^\delta=\mathbf1_{[1-\delta,1]}(G)$ with $0<\delta<1$, and let
$P_U=UU^*$ be the exact old polar projection. Since $W$ is a positive contraction,

$$
\begin{aligned}
\bigl((I-P_U)WU\bigr)^*\bigl((I-P_U)WU\bigr)
&=U^*W^2U-G_W^2\\
&\le G_W-G_W^2\le I-G_W .
\end{aligned}
\tag{24}
$$

Equations (21), (24) imply the actual off-diagonal estimate

$$
\boxed{
\|(I-P_U)WU E^\delta\|\le\sqrt\delta.
}
\tag{25}
$$

This is a Schur bound for the physical $W$ relative to the old polar range. It does not replace $W$ by $P_U$.

Use the previously proved actual derivative decomposition
$\partial_jU=L_j+UA_j$,
where $L_j=(I-P_U)\partial_jU$ is critical and
$A_j=U^*\partial_jU$ has old-center weight $5/2$.
For a test vector $e=E^\delta u$ and an old-band form-domain vector $v$,

$$
\begin{aligned}
\langle Ue,W\partial_j(Uv)\rangle
={}&\langle e,G_W\partial_jv\rangle
 +\langle e,G_WA_jv\rangle\\
&+\langle(I-P_U)WUe,L_jv\rangle .
\end{aligned}
\tag{26}
$$

The last two terms satisfy

$$
\boxed{
|\langle e,G_WA_jv\rangle|
\le C\|u\|\,\|\zeta^{-5/2}v\|,\qquad
|\langle(I-P_U)WUe,L_jv\rangle|
\le C\sqrt\delta\,\|u\|\,\|\zeta^{-1}v\|.
}
\tag{27}
$$

Thus the normal paired current has a small critical coefficient on high-return test vectors, while its tangential Berry term remains strong. The leading current retains the exact $G_W$. Equations (25)--(27) require no derivative of the spectral projection $E^\delta$ and do not apply that projection to an eigen-equation.

The unresolved condition is whether the required actual coefficient and its derivatives lie predominantly in this high-return part. The kernel of $\mathcal K_a=aA^*H^*U$ contains the original physical return, including its relative partial integrals and angular factors. Neither the old polar normalization nor the auxiliary capture alone supplies a uniform lower bound for it.

## A spectral gap criterion and the label boundary

For any one actual column, the Hilbert-space triangle inequality also gives a simple exact criterion. Put
$E_S^W=\frac1{16}\sum_\alpha\|W^{1/2}S_\alpha Zu\|^2$
and define $E_D^W$ similarly. Then

$$
\boxed{
E_D^W\ge
\bigl(\sqrt{\mathfrak h_W[u]}-\sqrt{E_S^W}\bigr)_+^2.
}
\tag{28}
$$

For an actual point-multiplet input, a proved stopped bound strictly below its mass in this same form would give a positive free-energy gap by (4), (28), with the strong error retained. The existing common upper leaf window is above the physical energy and does not supply that strict bound. Projecting the coefficient into a different spectral or label subspace would require its own compatibility estimate.

For example, let $E_1$ select the actual direct-sum outputs whose leaves all have rank one. Then $SE_1=0$ and $[E_1,T]=0$, but its normal residual is

$$
\boxed{
KT_\alpha E_1Z
=E_1N_\alpha-[\Pi,E_1]T_\alpha Z.
}
\tag{29}
$$

The first term is controlled. No inverse-radius estimate for the displayed actual label commutator has been supplied. Thus the rank-one condition removes the stopped charge on that output, but it does not by itself transfer the full-column normal estimate to the selected coefficient. An actual compatible zero-leaf submodule would be a useful controlled case; its existence or coverage of the point coefficient is not asserted here.

## Remaining source and propagation requirement

Equations (6), (9), (19) are coercivity statements on the same complete physical column, before any original sharp stopped projection. The negative part of the stopped/free range cross term is controlled, and its positive leakage square is retained. The old-center return bounds (21)--(27) identify a concrete part of a true polar subspace where the physical range form controls derivatives and paired normal currents.

The remaining losses are specific. The global free-energy estimate has a critical inverse-square remainder with no established absorption margin. The weighted range form has not been bounded in the way needed for the desired center-position moment. The old polar comparison leaves the low-return derivative component, and selecting new-center or rank-one outputs produces the explicit commutator in (29).

No original sharp stopped projector has moved through $F$, $H$, $U$ or an angular neck. The old orders $P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$ remain unchanged. The inherited operator $U^*HB_0H^*U$ remains complete, and the original source is still $P(s-B_0\chi)$ with the full coefficient $\chi$. In particular the present positive current estimates do not delete $PB_0\chi$.

Closing one of the stated absorption, return-Gram or compatible-submodule requirements is still necessary to turn these kinetic and current estimates into the full stopped-band moment theorem. The finite-mass point-spectrum question remains open.

## Source use

The derivation uses this unit's published [physical range form](stopped-physical-range-current.md), [actual old-center polar transport](stopped-canonical-range-variation.md), [ordered compatible-range theorem](stopped-compatible-range-transport.md), [universal activity refinement](stopped-refined-transport.md), and [common leaf transport](stopped-common-leaf-transport.md). No external literature, webpage or forum was consulted, and no numerical or symbolic research calculation was run. Only this new note was written in this batch.

## Sixtieth-batch continuation

The [sixtieth-batch weighted balance](stopped-weighted-charge-control.md) controls the actual point-multiplet energy minus its weighted mass, with leading coefficient one, and compares physical/output weighted Gram masses. Divergence produces a compatible weak escape family. A strict propagation margin is still needed for a position moment; the original sharp projector and $PB_0\chi$ are retained.
