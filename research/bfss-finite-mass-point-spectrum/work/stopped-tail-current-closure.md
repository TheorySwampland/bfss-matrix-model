# Closing the new connection tail with a complete stopped forest

## Result and scope

The new internal connection can be made arbitrarily cheap in the actual growing current by changing the auxiliary complete forest. This is an existence statement for a family of physical tests; it does not assert that the tail of the fixed forest in the preceding batch vanishes.

For every sufficiently small $\varepsilon,\delta>0$, construct the complete internal analysis $G_{\varepsilon,\delta}$ below. It retains every stop/core/split row and every mixed connection kernel. On the actual internally escaping point-packet family, let $\rho_L=G_{\varepsilon,\delta}f(H_s)\xi_L$. Its complete new connection satisfies

$$
\boxed{
\limsup_{L\to\infty}
\frac{|\mathcal J_{U,u,L}|}{X_L}
\le C_{N,q,f}(\varepsilon+\delta).
}
\tag{1}
$$

The same bound holds for the remaining-stopped Euler current and its tail after a fixed sufficiently large stopped-radius cutoff. The constant in (1) is independent of $\varepsilon,\delta$. Constants in terms that vanish as $L\to\infty$ may depend on them.

The construction has two essential features. First, a terminal global stop is permitted only when the total remaining-stopped radius is small compared with every recorded split scale. Second, the activity column is completed before the selection/root column. Their Hermitian completions are composed in that order. Combining them into one minimally completed scalar column would reintroduce an uncontrolled stop-to-split selection term.

The complete inherited connection is retained independently. After a diagonal choice of the parameters and physical tests, the new connection disappears from the new-free current identity, leaving the full inherited weighted commutator. No sign or vanishing estimate for that inherited term is proved here. The finite-mass accumulation question remains open.

This is a sixty-seventh-batch forward derivation, pending independent review. The exact entry was reread in full. Accepted inputs are the [main connection current](stopped-main-connection-current.md), [new-free physical test](stopped-new-free-current.md), [internal refinement](stopped-internal-tail-current.md), [bounded internal module](stopped-common-refinement.md), [actual refined transport](stopped-refined-transport.md), [ordered compatible transport](stopped-compatible-range-transport.md), and [radial Euler estimate](stopped-free-clifford-transport.md). No old conclusion is independently re-audited.

## Actual point packet and preserved source

Use the complete canonical pattern sum and the conventions of the preceding batch:

$$
\begin{aligned}
\eta&=F\Psi,\qquad Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad q>0,\\
(T_\alpha+B_\alpha)\eta&=q\eta\Gamma_\alpha+e_\alpha,\qquad
T_\alpha=S_\alpha+D_{z,\alpha},\\
B_\alpha&=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,\\
h&=\frac{L\zeta}{L+\zeta},\qquad
\zeta=(R^2+|z|^2)^{1/2},\qquad w=\sqrt h,\\
X_L&=\|w\eta\|^2\longrightarrow\infty,\qquad
\xi_L=\frac{w\eta}{\sqrt{X_L}},\\
(T_\alpha-q\Gamma_\alpha^R)\xi_L&\longrightarrow0,\qquad
\|\mathbf1_{\{r\le A\}}\xi_L\|\longrightarrow0
\quad\text{for every fixed }A.
\end{aligned}
\tag{2}
$$

The old free coordinates are $z$. The input internal radius is
$r=(R_0^2+|y|^2)^{1/2}$.
Every new operation is internal, with $z$ an exact spectator. The actual cone
$|y|^2\le5NR_0^2+|z|^2/15$
and the old source estimates are unchanged.

Fix a smooth compact filter $0\le f(H_s)\le1$, equal to one on an interval containing $[0,q^2]$. The original off-band input tends to zero in canonical charge graph. All new operator modules below are internal modules on this fixed smooth energy band, tensored with the identity in $z$.

For any of the new complete forests write

$$
\begin{aligned}
T'_\alpha&=\mathsf S_\alpha+D'_{z,\alpha},\qquad
\mathsf S_\alpha=S'_\alpha+D_{u,\alpha},\\
E_{G,\alpha}&=(T'_\alpha+U_\alpha)G-GT_\alpha,\qquad
D=I-G^*G,\\
K&=Gf,\qquad \phi=K\eta,\qquad
\rho_L=\frac{w\phi}{\sqrt{X_L}}=K\xi_L .
\end{aligned}
\tag{3}
$$

Here $u$ denotes all newly released free centers and $s$ all remaining stopped coordinates. On the output,
$r_s=(R_0^2+|s|^2)^{1/2}$;
the transported total internal radius $r$ includes both $u$ and $s$.

The full unfiltered source identity is preserved:

$$
\begin{aligned}
F'&=GF,\qquad B'_\alpha=U_\alpha+GB_\alpha G^*,\\
e'_\alpha&=E_{G,\alpha}\eta+Ge_\alpha-GB_\alpha D\eta .
\end{aligned}
\tag{4}
$$

In particular the inherited $B_\alpha$ is never initialized to zero. Only the newly constructed internal connection $U_\alpha$ has zero initial value.

## A complete forest with a common terminal condition

At a current history, let $a$ be the total radius of the remaining stopped coordinates. Previously released centers are excluded from $a$. Record the radii of the blocks that have actually been split, together with the initial internal radius. Each recorded radius is evaluated on the retained descendants of that block, including its released centers. Orthogonal extraction changes its square only by the removed fast norm. The fixed fast gates give a bounded total change over the finite forest.

Use a smooth minimum of these recorded radii, for example

$$
m=\left(\sum_{\ell=0}^{j} r_\ell^{-2}\right)^{-1/2}.
\tag{5}
$$

Then $m\le r_\ell$ for every recorded scale, $m$ is comparable with their minimum by constants depending only on $N$, and
$|\nabla\log m|\le C_N/m$.
The original positive radius floor is retained.

Choose a smooth angle $\Theta$ equal to $0$ on $(-\infty,0]$ and to $\pi/2$ on $[1,\infty)$. At this history set

$$
\begin{aligned}
\theta&=\Theta\!\left(1+\delta\log\frac{a}{\varepsilon m}\right),\\
v_0&=\cos\theta,\qquad v_1=\sin\theta,\qquad
V=\binom{v_0}{v_1},\\
\varepsilon_-&=\varepsilon e^{-1/\delta}.
\end{aligned}
\tag{6}
$$

The $v_0$ row stops the entire current history. The $v_1$ row selects a remaining nontrivial block of radius comparable with $a$ and applies its original complete local root analysis. A finite smooth near-maximum selection column performs this choice; its squared derivatives have the bound $C_N/a^2$. The original axis/root scalar columns, fast sections, gates, phases and extraction kernels are used inside the selected block.

On a nontrivial activity transition,

$$
\varepsilon_-m\le a\le\varepsilon m,\qquad
|\nabla\theta|\le C_N\delta/a.
\tag{7}
$$

The derivative in (7) includes the dependence of $m$ on previously released internal centers. No such center is omitted from the scalar connection.

Each exterior operation makes a genuine split and lowers the remaining rank complexity. Thus there are at most $N-1$ exterior splits. If a selected local root uses its fixed core row, near-maximum selection implies that every remaining stopped block has radius at most $C_NR_0$; that history can end in the complete bounded core. If no nontrivial stopped block remains, its stopped Euler operator is zero.

For every terminal global-stop row with large stopped radius, its actual kernel has

$$
\boxed{
r_s\le C_N\varepsilon r_\ell
\quad\text{for every recorded split scale }r_\ell.
}
\tag{8}
$$

The fixed fast losses are absorbed either by an enlarged fixed proof neck or by a bounded-radius remainder. The original $R_0$ and local maps are not changed. In particular (8) concerns the total remaining-stopped radius, including blocks outside any one selected subtree.

Every genuinely active selected block has radius at least a fixed multiple of $\varepsilon_-m$. Inductively, for fixed parameters and outside a fixed proof neck,

$$
r_{\rm selected}\ge
c_{N,\varepsilon,\delta}\,r_{\rm initial},
\qquad
c_{N,\varepsilon,\delta}>0 .
\tag{9}
$$

One may take a lower bound of the order of
$(c_N\varepsilon e^{-1/\delta})^{N}$,
with additional fixed rank constants. This lower bound is used only for module estimates at fixed parameters. No polynomial parameter cost is claimed.

All histories are retained as an orthogonal sum. The construction does not select a fully free terminal row. Norm estimates below use the original scalar isometries level by level, not a sum of unweighted terminal estimates.

## Nested Hermitian completion

Complete the activity isometry first. Let
$L_{V,\alpha}=[\mathsf S_{{\rm copy},\alpha},V]$
and

$$
C_{V,\alpha}=L_{V,\alpha}V^*+VL_{V,\alpha}^*.
\qquad
C_{V,\alpha}V=L_{V,\alpha},\qquad
V^*C_{V,\alpha}V=0.
\tag{10}
$$

It is Hermitian, and its only nonzero matrix entries are
$i\,c_\alpha(d\theta)$ and $-i\,c_\alpha(d\theta)$.
The corrected copied charge is $\mathsf S_{\rm copy}-C_V$.

Let $P_{\rm sel}$ denote the complete selection/root analysis on the active copy, with its original complete correction $U_{{\rm sel},\alpha}$. Put
$\widetilde P=\operatorname{diag}(I,P_{\rm sel})$.
The composite operation and its correction are

$$
\begin{aligned}
G_{\rm loc}&=\widetilde P V,\\
U_{{\rm loc},\alpha}
&=\operatorname{diag}(0,U_{{\rm sel},\alpha})
 -\widetilde P C_{V,\alpha}\widetilde P^* .
\end{aligned}
\tag{11}
$$

This is the ordinary exact compression recursion. Its source includes the complete Gram defect of $\widetilde P$.

The order in (11) is essential. If the merged column
$(v_0,v_1S_{\rm sel})$ were instead given its minimal completion directly, its stop-to-split block would contain a term proportional to
$v_0v_1\,dS_{\rm sel}$.
The stop row has stopped radius comparable with $a$, while
$dS_{\rm sel}$ has size $1/a$; that term has no small parameter. In (11), the non-small selection/root connection stays inside the active block. Only the activity connection crosses between stop and active rows, and (7) controls it by $\delta/a$.

For the proof, flatten (11) and the local root operations into their genuine scalar-isometry and extraction steps. Frozen stop rows are carried by the identity. There are at most $C_N$ operation levels, each a Hilbert direct sum of actual histories. Every local correction is Hermitian; denote it by $C_{j,\alpha}$. Scalar-isometry steps satisfy the exact cancellation in (10). Extraction steps carry the original diagonal correction.

## Module order and copied discard

The parameter-dependent construction needs only the following weak module template:

$$
\boxed{
\begin{aligned}
Df&\in\mathcal R_{3/2}^{(r)},\\
U_\alpha Gf&\in\mathcal R_1^{(r)},\\
E_{G,\alpha}f&\in\mathcal R_{3/2}^{(r)},\\
d(H_s)G^*U_\alpha Gf(H_s)&\in\mathcal R_{3/2}^{(r)}
\quad\text{if }df=f .
\end{aligned}
}
\tag{12}
$$

The ordered fixed-radius-weight bounds are included in this notation. The last two exponents are deliberately $3/2$. A global critical $1/r$ bound for a connection on arbitrary off-history vectors is not needed.

Here is the noncircular construction of these modules. Start from the bounded internal energy module. Suppose an actual prefix has canonical forcing with one radial power. Its selected active gaps are macroscopic by (9), so the accepted local bounded-module capture first gives the original $3/2$ copied-discard estimate. On the actual prefix, each main local connection source has one radial power by its selected-node scale and (9). A local connection acting on its discard uses only bounded fixed-weight conjugation, so it retains $3/2$ powers. This proves one-power canonical forcing for the next actual prefix. Complete all prefixes by this induction before using a suffix capture identity.

The required bounded conjugations hold for the fixed powers used here, including $p=1$ and $p=3/2$:

$$
\|r_j^p C_{j,\alpha}r_j^{-p}\|
 \le C_{N,\varepsilon,\delta,p}.
\tag{13}
$$

Scalar connections commute with scalar radial multipliers. The diagonal corrections are retained-coordinate multipliers. The actual gated analysis/synthesis changes total radius squared by only a bounded fast norm. Their fixed-power bounds therefore compose through the finite forest. Equation (13) is a boundedness statement, not a global $rC_j$ estimate.

Write $P_j$ for the actual prefix after operation $j$, $H_j$ for its actual suffix, and

$$
\eta_{j,L}=P_jf\xi_L,\qquad
G=H_jP_j,\qquad
d_{j,L}=(I-H_j^*H_j)\eta_{j,L}.
\tag{14}
$$

The complete suffix capture, with all original scalar copies and gates, gives

$$
(I-H_j^*H_j)P_jf\in\mathcal R_{3/2}^{(r)},
\qquad
\|r_jd_{j,L}\|\longrightarrow0 .
\tag{15}
$$

The second assertion follows from internal escape and the ordered first estimate: multiplication by one radius leaves a half-power gain. No derivative or improved weight of the copied discard is assumed.

The exact full connection and its action on the actual coefficient are

$$
\begin{aligned}
U_\alpha&=\sum_j H_jC_{j,\alpha}H_j^*,\\
U_\alpha\rho_L
&=\sum_jH_jC_{j,\alpha}\eta_{j,L}
 -\sum_jH_jC_{j,\alpha}d_{j,L}.
\end{aligned}
\tag{16}
$$

Every mixed kernel and coherent return weight occurs in (16). In particular $H_j^*\rho_L$ has not been replaced by $\eta_{j,L}$ without its exact error.

The second sum in (16) obeys

$$
\|r_sH_jC_{j,\alpha}d_{j,L}\|
 \le C_{N,\varepsilon,\delta}\|r_jd_{j,L}\|
 \longrightarrow0 .
\tag{17}
$$

Use $r_s\le r_{\rm out}$, the first-weight suffix bound and (13). Thus the full copied-discard contribution consumes only one of its original $3/2$ powers. Its smallness is taken at fixed parameters.

The first three lines of (12) now follow from the prefix construction and the exact composition source. For a next operation $\widehat G$ applied to the preceding prefix $\widehat P$, write $\widehat D=I-\widehat G^*\widehat G$ and let $\widehat U_\alpha$ be the preceding correction. Its inherited compression error is
$-\widehat G\widehat U_\alpha\widehat D\widehat P f$.
The prefix correction is bounded with fixed radial conjugations, and the actual local discard has $3/2$ powers. This proves the stated $3/2$ global error without assigning a global critical bound to an off-history correction.

For the final line of (12), set $M_j=H_j^*H_j=I-D_j^{\rm suf}$. Exact synthesis gives

$$
G^*U_\alpha G
 =\sum_jP_j^*M_jC_{j,\alpha}M_jP_j .
\tag{18}
$$

Expand each $M_j$. The term without a suffix discard vanishes exactly for every scalar-isometry step by (10). For an extraction step it is the accepted strong diagonal synthesized term on the actual bounded module. Every other term contains the actual suffix discard on the left, right, or both. The right side uses (15); the left side uses the adjoint of the same estimate with the smooth filter $d$. Bounded conjugation (13) preserves $3/2$ powers. This proves the last line of (12), with no inherited initial $B_\alpha$ inserted into it.

## Small left stopped-radius source

Fix $J_0>C_NR_0$ large enough to contain every selected bounded core. For $J\ge J_0$, apply $\mathbf1_{\{r_s>J\}}r_s$ to the first sum in (16).

For an activity step, its actual outgoing prefix is $V\eta_{\rm in}$. The correction acts as
$-C_VV\eta_{\rm in}=-L_V\eta_{\rm in}$.
On the transition, (7) gives

$$
\|a\,L_{V,\alpha}\eta_{\rm in}\|
 \le C_N\delta\|\eta_{\rm in}\|.
\tag{19}
$$

All subsequent remaining-stopped radii are bounded by the current total remaining-stopped radius, up to the fixed core convention. The actual positive weighted analysis estimate therefore transports (19) to a final stopped-radius bound $C_N\delta$. This includes the stopped side of the activity transition and every later active history.

For a selection/root scalar step, its actual outgoing prefix is again a genuine scalar isometry. The identity $C_VV=L_V$ is used before any norm estimate. The original squared derivative sum and near-maximum selection give one selected-node radial power with constant $C_N$. Every non-core history issuing from such a source makes the selected exterior split. Equation (8) subsequently gives

$$
\|\mathbf1_{\{r_s>J\}}\,r_s
 H_jC_{j,\alpha}\eta_{j,L}\|
 \le C_N\varepsilon
\tag{20}
$$

for that complete operation level. Core histories make no contribution because $J\ge J_0$. The same estimate holds for the original diagonal correction, using its own selected-node critical bound.

The weighted transfer in (19)--(20) is taken with the actual scalar-column weights. In the extraction Cauchy--Schwarz estimate, retain the normalized Gaussian and gate factors, then sum the original squared scalar column on each level. The pointwise kernel geometry supplies $r_s/r_{\rm selected}\le C_N\varepsilon$ for (20), or the nonincrease of remaining radius for (19). Equivalently one can use the corresponding radially localized block Schur bound. Iterate the finite levels. The kernels need not be positive; phases and fermionic maps remain in their actual order. There is no terminal-label counting and no independent renormalization of copied rows.

Bounded proof-neck pieces tend to zero under internal escape at fixed parameters. Summing the at most $C_N$ operation levels and using (17) proves the main source budget:

$$
\boxed{
\begin{aligned}
\limsup_{L\to\infty}
\|\mathbf1_{\{r_s>J\}}\,r_sU_\alpha\rho_L\|_{\rm rms}
&\le C_N(\varepsilon+\delta),\qquad J\ge J_0,\\
\limsup_{L\to\infty}\|r_sU_\alpha\rho_L\|_{\rm rms}
&\le C_N(\varepsilon+\delta).
\end{aligned}
}
\tag{21}
$$

For the second line, the part with $r_s\le J$ is bounded by $J\|U_\alpha\rho_L\|\to0$, using (12) and internal escape at fixed parameters. Equation (21) is an actual-source estimate. It is not a global small operator norm for $r_sU_\alpha$ on arbitrary output vectors.

## A stopped radial test bound with a uniform constant

The source budget needs a test bound whose limiting constant does not grow with the forest parameters. Such a bound follows from a separated output spectral window.

Choose $k=k(H'_{\rm int})$, where
$H'_{\rm int}=H'_s+H_u=\mathsf S_\alpha^2$,
smooth and compactly supported, equal to one on an interval strictly larger than the entire spectral support of $f(H_s)$. This is a stronger choice than merely requiring $k=1$ below $q^2$.

The canonical internal intertwining error is

$$
\mathscr I_\alpha
:=(\mathsf S_\alpha G-GS_\alpha)f
=E_{G,\alpha}f-U_\alpha Gf
\in\mathcal R_1^{(r)} .
\tag{22}
$$

Separated spectral calculus gives

$$
A:=(1-k)Gf\in\mathcal R_1^{(r)},\qquad
\mathsf S_\alpha A\in\mathcal R_1^{(r)} .
\tag{23}
$$

Here only the input-filtered error in (22) is used. No unfiltered graph of $G$ is assigned.

For a direct proof, choose $a<b$ such that the input charge spectrum on $\operatorname{supp}f$ lies in $[-a,a]$ and $1-k(\lambda^2)$ vanishes for $|\lambda|\le b$. Choose a smooth input cutoff $g(S_\alpha)$ equal to one on $\operatorname{supp}f$, still supported in a strictly smaller interval than $[-b,b]$. With $P_\pm$ the positive and negative output spectral signs, the separated Sylvester solution is

$$
\begin{aligned}
A_+
&=\int_0^\infty
 e^{-t\mathsf S_\alpha}(1-k)P_+\,
 \mathscr I_\alpha\,e^{tS_\alpha}g(S_\alpha)\,dt,\\
A_-
&=-\int_0^\infty
 e^{t\mathsf S_\alpha}(1-k)P_-\,
 \mathscr I_\alpha\,e^{-tS_\alpha}g(S_\alpha)\,dt,\\
A&=A_++A_- .
\end{aligned}
\tag{24}
$$

The output sign discontinuity is removed by the open interval where $1-k=0$. The smooth functions in (24) have fixed radial-conjugation bounds from finite propagation and $[\mathsf S_\alpha,r]$ bounded. Their seminorms grow polynomially in $t$ times an exponential strictly smaller than the output decay. The integrals therefore preserve every fixed ordered radial bound in (22). Finally
$\mathsf S_\alpha A=A S_\alpha+(1-k)\mathscr I_\alpha$;
the input charge is bounded on the fixed compact band. This proves the second statement in (23).

Internal escape and the ordered estimates imply

$$
\|\mathsf S_\alpha A\xi_L\|
+\|r^{1/2}A\xi_L\|
+\|A\xi_L\|\longrightarrow0 .
\tag{25}
$$

The constants may depend on the fixed forest parameters. This causes no problem because the limit is taken before changing them.

Put $\psi_L=A\xi_L=(1-k)\rho_L$. The canonical BFSS kinetic form has nonnegative quartic potential and a fermionic potential bounded in magnitude by $C_Nr_s$. Hence

$$
\nu\|\nabla_s\psi_L\|^2
\le\|\mathsf S_\alpha\psi_L\|^2
   +C_N\|r_s^{1/2}\psi_L\|^2
\longrightarrow0 .
\tag{26}
$$

This form argument uses no derivative of the source. It applies by form closure and radial truncation, since (25) supplies both required terms.

On the low output band, the accepted radial Ward/filter estimate gives

$$
\|r_s^{-1}A_s k(H'_{\rm int})\|
 \le C_{N,k},\qquad
A_s=-i(s\cdot\nabla_s+d_s/2).
\tag{27}
$$

To see the uniformity, decompose over the new free energy $\lambda\ge0$ and apply the stopped radial estimate to $k(H'_s+\lambda)$. These filters have a common compact upper energy window and uniform smooth seminorms; for sufficiently large $\lambda$ they vanish. There are only finitely many canonical rank patterns, and duplicate history labels do not alter the operator norm.

Since $|s|\le r_s$, (25)--(27) prove

$$
\boxed{
\limsup_{L\to\infty}\|r_s^{-1}A_s\rho_L\|
 \le C_{N,k},
}
\tag{28}
$$

with a constant independent of $\varepsilon,\delta$. This is a direct test bound on the actual coefficient. It is not a comparison of two growing currents from canonical graph closeness alone. The extra spectral gain in (23) is what controls the high-band ordinary stopped gradient.

## Tail current and total Euler transfer

By (12), $U_\alpha\rho_L\to0$. The canonical equation, (2), and the same modules give

$$
\|\rho_L\|\longrightarrow1,\qquad
(T'_\alpha-q\Gamma_\alpha^R)\rho_L\longrightarrow0 .
\tag{29}
$$

For any fixed stopped cutoff $\chi_J$ equal to one for $r_s\le J$ and supported in $r_s\le2J$, the symmetric local dilation
$A_{s,J}=\tfrac12\{\chi_J,A_s\}$
has a bounded local canonical graph on $\rho_L$. Consequently

$$
\operatorname{Im}
\langle U_\alpha\rho_L\Gamma_\alpha,A_{s,J}\rho_L\rangle
\longrightarrow0 .
\tag{30}
$$

This uses bounded stopped potential on that support and the full canonical graph in (29), with every free variable retained as a spectator.

Write $A_{s,{\rm tail},J}=A_s-A_{s,J}$. Its leading pairing is bounded by the product of (21) and (28). The derivative of $\chi_J$ contributes a bounded multiplier and is negligible by $U_\alpha\rho_L\to0$. Thus

$$
\boxed{
\begin{aligned}
\limsup_{L\to\infty}
\frac{|\mathcal J_{U,s,{\rm tail},J,L}|}{X_L}
&\le C_{N,q,f}(\varepsilon+\delta),\\
\limsup_{L\to\infty}
\frac{|\mathcal J_{U,s,L}|}{X_L}
&\le C_{N,q,f}(\varepsilon+\delta),
\qquad J\ge J_0 .
\end{aligned}
}
\tag{31}
$$

Here
$\mathcal J_{U,s,L}
=-2qX_L\operatorname{av}_\alpha
\operatorname{Im}\langle U_\alpha\rho_L\Gamma_\alpha,A_s\rho_L\rangle$,
with inner product linear in its second argument.

The total internal Euler cancellation from the preceding batch remains valid with the weaker exponent in (12). Let $A_{\rm in}$ be total input internal Euler,
$A'_{\rm int}=A_u+A_s$,
and $d=1$ on $\operatorname{supp}f$. The actual Euler transport and radial input estimate are

$$
X_A=A'_{\rm int}G-GA_{\rm in}\ \text{bounded},\qquad
r^{-1}A_{\rm in}f\ \text{bounded},\qquad
[A_{\rm in},f]\ \text{bounded}.
\tag{32}
$$

Their constants may depend on the fixed parameters. All scalar columns have bounded total Euler derivatives, and the old free Euler passes through exactly.

The exact three-term decomposition is

$$
\begin{aligned}
\langle U_\alpha Gf\xi_L\Gamma_\alpha,
              A'_{\rm int}Gf\xi_L\rangle
={}&\langle dG^*U_\alpha Gf\xi_L\Gamma_\alpha,
                    A_{\rm in}f\xi_L\rangle\\
&+\langle G^*U_\alpha Gf\xi_L\Gamma_\alpha,
                    (1-d)[A_{\rm in},f]\xi_L\rangle\\
&+\langle U_\alpha Gf\xi_L\Gamma_\alpha,
                    X_Af\xi_L\rangle .
\end{aligned}
\tag{33}
$$

The first term tends to zero because
$r\,dG^*U_\alpha Gf\xi_L\to0$:
its $3/2$ module still leaves a half-power after multiplication by $r$.
The other terms use $U_\alpha Gf\xi_L\to0$.
Therefore

$$
\mathcal J_{U,u,L}+\mathcal J_{U,s,L}=o_{\varepsilon,\delta}(X_L).
\tag{34}
$$

Combining (31) and (34) proves (1). The estimate concerns the complete mixed connection on the full output. No conclusion is extracted from a fully free component alone.

## Physical test and inherited connection

Every current is evaluated through the original physical point column. At fixed parameters and fixed $L$, start with the bounded symmetric test

$$
\boxed{
b_{\rm ph}F^*fG^*A_{u,L,R}GfF b_{\rm ph},
\qquad
A_{u,L}=hA_u,\quad
A_u=-i(u\cdot\nabla_u+d_u/2).
}
\tag{35}
$$

Remove its outer cutoffs using the displayed weighted pairings. The exact forced equation on its test coefficient is

$$
(T'_\alpha+U_\alpha)\phi
=q\phi\Gamma_\alpha+E_{G,\alpha}f\eta+Ke_\alpha-KB_\alpha\eta .
\tag{36}
$$

The $3/2$ error module in (12) suffices for the complete first source current:
$rE_{G,\alpha}f\xi_L\to0$.
The old source $Ke_\alpha$ is controlled as before. The positive mixed old/new kinetic estimate is unchanged: the actual extraction does not increase total retained internal norm, and all smooth filters are treated by radial quasilocality rather than strict support.

Thus the actual main current identity yields

$$
\limsup_{L\to\infty}
\left|
\frac{\mathcal V_{u,L}}{2X_L}
+\frac{\mathcal J_{B,K,u,L}}{X_L}
\right|
\le C_{N,q,f}(\varepsilon+\delta),
\tag{37}
$$

where $\mathcal J_{B,K,u,L}$ retains the full $KB_\alpha\eta$ on its source side.

The output filter $k$ may also be inserted into the physical test. The exact identity
$i[k,A_u]=2H_uk'(H'_{\rm int})$
and the weighted current comparison from the preceding batch still apply. Let
$D_K=I-K^*K$.
The complete source $-KB_\alpha D_K\eta$ has the same normalized bound
$C_k\|D_K\xi_L\|^{1/2}\to0$.
The inherited term can therefore be written as the weighted Hermitian commutator

$$
\begin{aligned}
\mathfrak D_{KB_\alpha K^*,w}(A)
&=w^{-1}i[KB_\alpha K^*,wAw]w^{-1},\\
\limsup_{L\to\infty}
\left|
\frac{\mathcal V_{u,L}}{2X_L}
+q\,\operatorname{av}_\alpha\operatorname{Re}
 \langle\rho_L\Gamma_\alpha,
  \mathfrak D_{KB_\alpha K^*,w}(kA_uk)\rho_L\rangle
\right|
&\le C_{N,q,f}(\varepsilon+\delta).
\end{aligned}
\tag{38}
$$

Equation (38) does not make $wB_\alpha w^{-1}$ Hermitian, suppress its weight commutator, or remove any mixed inherited kernel.

The original compatibility source
$M_I^{1/2}P(s-B_0\chi)+[T_I,M_I^{1/2}]P\chi$
still contains the full $\chi$. The angular orders
$P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$
are unchanged. No new filter is moved through them.

## Limit order and remaining obstruction

First fix $\varepsilon,\delta$, every smooth filter and every finite proof neck. Remove the outer physical-test cutoffs at fixed $L$. Then take $L\to\infty$ along the original internally escaping family. The copied-discard and bounded-neck errors vanish in this order. The fixed stopped cutoff $J\ge J_0$ can be kept throughout; no unproved tail-mass limit is needed.

Finally let $\varepsilon,\delta\downarrow0$. Equivalently choose $\varepsilon_n,\delta_n\to0$ and then choose $L_n\to\infty$ sufficiently large to control all fixed-parameter errors. This gives actual bounded physical tests for which

$$
\frac{\mathcal J_{U,u,L_n}}{X_{L_n}}\longrightarrow0,\qquad
\frac{\mathcal V_{u,L_n}}{2X_{L_n}}
+\frac{\mathcal J_{B,K_n,u,L_n}}{X_{L_n}}\longrightarrow0 .
\tag{39}
$$

Each test uses the full complete forest. A single ambient finite history sum can be used for all parameters. The active-scale lower bound and proof-neck constants can deteriorate exponentially in $1/\delta$ and with finite depth; this is compatible with the stated order of limits and is not a uniform polynomial-cost theorem.

The new conclusion is effective control of the complete new internal-connection current, including its remaining-stopped tail and all original copied-discard feedback. The full inherited current in (37)--(39) remains. Controlling that weighted commutator, or identifying a cancellation with the original current, is the next unresolved step toward the spectral question.

## Sixty-eighth-batch continuation

The [sixty-eighth-batch inherited-current theorem](stopped-inherited-current.md) closes the complete inherited old-plus-new free current using a concrete total-radius input-weighted physical test. Its extra weight source has a favorable radial-square sign. Together with the present new-current bound, actual complete-forest diagonal packets have vanishing total free energy and stopped energy concentrated at $q^2$. This is a new test, not separate vanishing of the old-radius weighted current; stopped compact observation or further compatible descent remains.
