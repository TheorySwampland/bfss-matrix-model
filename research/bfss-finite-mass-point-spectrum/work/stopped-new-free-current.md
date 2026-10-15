# A physical filtered test for the newly released free current

## Result and scope

Two complete source contributions can now be controlled in actual physical tests for the newly released free directions.

First, put a smooth internal energy filter into the test factor $K=Gf(H_s)$. Its refinement error is exactly $E_Gf$, because the filter commutes with the original canonical charges. On an internally escaping normalized family, the entire refinement-source current for this physical test is $o(X_L)$. No estimate on $E_G(1-f)\xi_L$ is used. The complete inherited connection and its nonisometric source combine to the current of $KB\eta$, retaining the original unfiltered $\eta$ on that input side.

Second, for the original unfiltered composition $GF$, an output internal energy filter on both sides of the new free test makes the full source term $-GBD_G\eta$ small. Its normalized current is bounded by $C\|D_G\xi_L\|^{1/2}$. It therefore vanishes under internal escape. The adjustable complete column of the preceding batch gives a limsup bound $C J^{-1/2}$ without assuming escape.

The mixed old/new kinetic term also admits a complete positive estimate. The actual support cone, internal finite propagation and the radius behavior of the extraction preserve a cone margin after the smooth test filter. No extra spatial partition is inserted. The sum of the old and new free virials retains strictly positive coefficients on both free kinetic forms.

The principal new internal-connection current remains. The current of $KB\eta$ in the first test is retained as well. These results close source terms and the mixed kinetic loss; they do not establish vanishing total free energy.

This is a sixty-fifth-batch forward derivation, pending independent review. The exact entry was reread in full. Accepted inputs are the [old-free current bridge](stopped-two-scale-current.md), [internal atomic observation and refinement](stopped-internal-tail-current.md), [actual compatible escape current](stopped-compatible-escape-current.md), [weighted internal energy](stopped-weighted-energy.md), and [ordered module transport](stopped-compatible-range-transport.md). No old proof is re-audited here.

## Actual column and internal module

Work on the complete finite orthogonal sum of canonical patterns, retaining all mixed kernels of the original correction. Coordinates and dimensions are written blockwise. Keep

$$
\begin{aligned}
\eta&=F\Psi,\qquad Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad q>0,\\
T_\alpha&=S_\alpha+D_{z,\alpha},\\
(T_\alpha+B_\alpha)\eta&=q\eta\Gamma_\alpha+e_\alpha,\\
B_\alpha&=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,\qquad
e_\alpha=E_\alpha\Psi .
\end{aligned}
\tag{1}
$$

The old free coordinates are $z$, and the stopped internal radius is $r=(R_0^2+|y|^2)^{1/2}$. Set

$$
\zeta=(R^2+|z|^2)^{1/2},\qquad
h=h_L(\zeta)=\frac{L\zeta}{L+\zeta},\qquad
w=\sqrt h,\qquad
X_L=\|w\eta\|^2\longrightarrow\infty,\qquad
\xi_L=\frac{w\eta}{\sqrt{X_L}} .
\tag{2}
$$

The inner product is linear in its second argument and includes the finite right multiplet. Write $\operatorname{av}_\alpha=16^{-1}\sum_{\alpha=1}^{16}$ and $\nu=1/2$.

The actual cone and the old total-radius source estimates imply

$$
\begin{aligned}
|y|^2&\le5NR_0^2+\frac{|z|^2}{15}
\quad\text{on }\eta\text{ and its local old-free derivatives},\\
\delta_{\alpha,L}
&:=(T_\alpha-q\Gamma_\alpha^R)\xi_L\longrightarrow0,\\
\|(1-f)\xi_L\|
+\|T_\alpha(1-f)\xi_L\|
+\|\nabla_z(1-f)\xi_L\|&\longrightarrow0 .
\end{aligned}
\tag{3}
$$

Here $0\le f=f(H_s)\le1$ is a fixed smooth compactly supported filter equal to one on $[0,E]$, where $E>q^2$. The last line follows from the square-root spectral inequality for $H_s+H_z$ and is an input graph statement only. The cone is the accepted equation (8) of the weighted internal-energy note. Its persistence under the actual refinement and for local free derivatives is the geometric input recorded before equation (21) of the compatible escape-current note.

Let $G$ be the actual internal refinement, keeping the old free coordinates as spectators. Its canonical output charge is
$T'_\alpha=S'_\alpha+D_{u,\alpha}+D'_{z,\alpha}$,
where $u$ consists of the newly released centers. The complete internal correction is $U_\alpha$. Retain

$$
\begin{aligned}
M&=G^*G,\qquad D=I-M,\\
E_{G,\alpha}&=(T'_\alpha+U_\alpha)G-GT_\alpha,\qquad
D'_{z,\alpha}G=GD_{z,\alpha},\\
Df&\in\mathcal R_{3/2}^{(r)},\qquad
E_{G,\alpha}f\in\mathcal R_{5/2}^{(r)},\qquad
U_\alpha Gf\in\mathcal R_1^{(r)} .
\end{aligned}
\tag{4}
$$

These are accepted internal modules, with the input and output radial weights in their specified order. On the output, $r$ includes both $u$ and the surviving stopped coordinates; in particular $|u|\le r$.

For the first test assume actual internal escape:

$$
\|\mathbf1_{\{r\le A\}}\xi_L\|\longrightarrow0
\qquad\text{for every fixed }A.
\tag{5}
$$

The preceding batch also gives the corresponding local escape of $\nabla_z\xi_L$. No current tail is used to infer (5).

## A filter in the physical test

Define $K=Gf$ as a test factor. The new free dilation is

$$
A_{u,L}=hA_{u,0},\qquad
A_{u,0}=-i\left(u\cdot\nabla_u+\frac{d_u}{2}\right).
\tag{6}
$$

Start with smooth outer cutoffs in the old and new free coordinates, making its differential coefficients bounded. For a smooth physical energy cutoff $b_{\rm ph}$ equal to one on $\Psi$, the bounded symmetric physical test is

$$
\boxed{
b_{\rm ph}F^*K^*A_{u,L,R}KF b_{\rm ph}.
}
\tag{7}
$$

The free $u$ graph of $Gf$ is bounded by (4), and the physical cutoff supplies the original input graph. Thus (7) is a valid bounded test before removal of the outer cutoffs. Every current identity below is evaluated on the original physical point column, either through (7) or through its equivalent exact forced equation.

Set

$$
\phi=K\eta,\qquad
\rho_L=\frac{w\phi}{\sqrt{X_L}}=K\xi_L .
\tag{8}
$$

Neither $\phi$ nor $\rho_L$ is asserted to be a physical point state. They are the vectors occurring on the two sides of the test. Since $f(H_s)$ commutes with every $T_\alpha$,

$$
\boxed{
(T'_\alpha+U_\alpha)K-KT_\alpha=E_{G,\alpha}f,
}
\tag{9}
$$

and the test vector obeys the exact equation

$$
(T'_\alpha+U_\alpha)\phi
=q\phi\Gamma_\alpha
+E_{G,\alpha}f\eta+Ke_\alpha-KB_\alpha\eta .
\tag{10}
$$

The last input is the full original $\eta$, not $f\eta$.

## Complete inherited-source bookkeeping

The complete correction can be retained in the same algebraic form as before:

$$
\begin{aligned}
M_K&=K^*K=fMf,\qquad
D_K=I-M_K=(I-f^2)+fDf\ge0,\\
B_{K,\alpha}&=U_\alpha+KB_\alpha K^*,\\
e_{K,\alpha}
&=E_{G,\alpha}f\eta+Ke_\alpha-KB_\alpha D_K\eta .
\end{aligned}
\tag{11}
$$

Then $(T'_\alpha+B_{K,\alpha})\phi=q\phi\Gamma_\alpha+e_{K,\alpha}$ exactly. The inherited piece contains the full $KHB_{0,\alpha}H^*K^*$ with its mixed kernels. No $f$ is commuted through $B_\alpha$.

The inherited connection current initially contains
$\langle KB_\alpha M_K\eta\Gamma_\alpha,A_{u,L}\phi\rangle$.
Moving the final source term of (11) to the same side adds the input $D_K\eta$. The identity $M_K+D_K=I$ therefore gives exactly the current of $KB_\alpha\eta$ in (10).

This is a different, explicitly filtered physical test from the unfiltered one. Its error is $E_Gf$ by (9). It is not an estimate of the old term $E_G(1-f)\eta$.

The defect satisfies precisely the smallness needed for the old-free current bridge:

$$
\boxed{
\|D_K\xi_L\|+\|D_K\nabla_z\xi_L\|\longrightarrow0,\qquad
\|\rho_L\|\longrightarrow1 .
}
\tag{12}
$$

The $(I-f^2)$ part follows from (3); the $fDf$ part follows from (4)--(5) and local old-free gradient escape. Thus the old-free current and its positive kinetic form are preserved for this same test factor.

## The complete refinement-source current vanishes

Equations (3)--(5) and (9) give

$$
\boxed{
(T'_\alpha-q\Gamma_\alpha^R)\rho_L
=K\delta_{\alpha,L}
+E_{G,\alpha}f\xi_L-U_\alpha K\xi_L
\longrightarrow0 .
}
\tag{13}
$$

Thus the canonical free derivatives $\nabla_z\rho_L,\nabla_u\rho_L$ are bounded. This uses the filtered module and does not assign any new internal graph to $G(1-f)\xi_L$.

The stronger weighted source statement needed here is

$$
\|rE_{G,\alpha}f\xi_L\|\longrightarrow0 .
\tag{14}
$$

The operator in (14) has positive internal order at least $3/2$. Split its right-weighted module at a fixed internal radius, use (5), and then let that radius tend to infinity.

The old weight commutes with all internal operators. Hence the entire refinement-source current of (7) is

$$
\begin{aligned}
\frac{\mathcal J_{E_K,L}}{X_L}
&=-2q\,\operatorname{av}_\alpha
\operatorname{Im}
\langle E_{G,\alpha}f\xi_L\Gamma_\alpha,A_{u,0}\rho_L\rangle,\\
\left|\frac{\mathcal J_{E_K,L}}{X_L}\right|
&\le C\|rE_Gf\xi_L\|_{\rm rms}
\left(\|\nabla_u\rho_L\|+\|\rho_L\|\right)
\longrightarrow0 .
\end{aligned}
\tag{15}
$$

Here $r^{-1}A_{u,0}$ is bounded relative to $1+|\nabla_u|$. The estimate justifies removal of the outer cutoff for this complete source pairing.

The old physical source also satisfies

$$
\left|\frac{\mathcal J_{Ke,L}}{X_L}\right|
\le\frac{C\|\Psi\|}{\sqrt{X_L}}
\left(\|\nabla_u\rho_L\|+\|\rho_L\|\right)
\longrightarrow0 .
\tag{16}
$$

Indeed internal radial locality gives
$\|rKwe_\alpha\|\le C\|\Omega^{3/2}e_\alpha\|\le C\|\Psi\|$.
Equations (15)--(16) concern complete sources of the chosen test, not a low-energy part of an unestimated source pairing.

## Propagation of the actual cone through the test

Let $\kappa=1/\sqrt{15}$ and choose $\kappa<\kappa_a<\kappa_1<1$. Equation (3) gives $r\le\kappa\zeta+A$ on the actual input, for fixed $A$.

Here $G$ is the raw internal column from [universal activity refinement, equations (19)--(21)](stopped-refined-transport.md): the new activity pair is scalar and the local column is $F=PA$. Its exterior row is $\sigma_jJ_j^*U_j\zeta_j a_j$ in [common frame connection, equations (6)--(7)](common-frame-connection.md). The common-band factor is the slow-background multiplier $\sigma(b)=f(e_0(b)/\delta_0(b))$ from [common fast band, equations (9)--(10)](common-fast-band.md), not a canonical energy filter. The canonical $f(H_s)$ used here is separate, on the right of $G$. The actual retained kernels obey $B_j^2=r_j^2-|t_j|^2$ and $\Omega_{j+1}^2=\Omega_j^2-|t_j|^2$ in [common refinement, equations (7) and (9)](stopped-common-refinement.md). Core rows, scalar multipliers, gauge maps and half-densities do not enlarge this radius. These give a precise radius interface for the chosen $G$.

Use its weaker, weighted quasilocal consequence in the proof below. For fixed $z$, put
$P_z=\mathbf1_{\{r\le\kappa\zeta+A\}}$
and
$Q_z=\mathbf1_{\{r_{\rm out}>\kappa_1\zeta\}}$.
Also put $P_{a,z}=\mathbf1_{\{r\le\kappa_a\zeta\}}$. Then
$\|Q_z(r_{\rm out}/\zeta)G P_{a,z}\|\le C_N\langle\zeta\rangle^{-N}$.
For the present raw column this follows directly from the kernel radius relation, allowing the fixed proof-floor difference. It is also the quasilocal form preserved by a finite insertion of smooth canonical energy filters: write each such filter as a Schwartz Fourier integral of a canonical charge wave group. Across a composition, the radius can grow by at most $C_0+\sum_jv_j|t_j|$. Crossing the gap $(\kappa_1-\kappa_a)\zeta$ forces a large total propagation time; the product Schwartz tail, with one radius factor included, gives the displayed bound. This is the actual-kernel-plus-smooth-filter argument of [ordered module transport, equation (9) and the following paragraph](stopped-compatible-range-transport.md), not a consequence of a two-sided polynomial radial norm alone.

Write $f(H_s)=g(S_\alpha)$, with $g$ even and Schwartz. The stopped Dirac charge has finite propagation speed in the internal coordinates. Its Fourier representation gives
$\|(r_{\rm in}/\zeta)(1-P_{a,z})fP_z\|\le C_N\langle\zeta\rangle^{-N}$:
the wave time must be at least $((\kappa_a-\kappa)\zeta-A)_+/v$, and the accessible input radius is at most $\kappa\zeta+A+v|t|$. Now split exactly

$$
\begin{aligned}
Q_z\frac{r_{\rm out}}{\zeta}GfP_z
={}&Q_z\frac{r_{\rm out}}{\zeta}G P_{a,z}fP_z\\
&+\bigl[Q_zr_{\rm out}G r_{\rm in}^{-1}\bigr]
\left[\frac{r_{\rm in}}{\zeta}(1-P_{a,z})fP_z\right].
\end{aligned}
$$

The first term uses the quasilocal bound for $G$; the second uses its bounded first radial conjugation and the finite-propagation tail of $f$. Thus, for every fixed integer $N$,

$$
\boxed{
\left\|Q_z\frac{r_{\rm out}}{\zeta}GfP_z\right\|
\le C_N\langle\zeta\rangle^{-N}.
}
\tag{17}
$$

Bounded $\zeta$ is absorbed in the constants. The proof does not assert strict radial support for a composite $G e^{itS_\alpha}$ containing canonical energy filters.

Both $f$ and $G$ commute with $\partial_z$. The actual input derivative is supported in $P_z$ and has norm at most $C\|\Psi\|$. Since $h_L(\zeta)\le\zeta$, (17) proves the uniform bound

$$
\boxed{
\int h\,\frac{|u|^2}{\zeta^2}|\nabla_z\phi|^2
\le\kappa_1^2\int h|\nabla_z\phi|^2+C\|\Psi\|^2 .
}
\tag{18}
$$

Only the integral is divided into these regions. No cone cutoff is inserted into a differential test, so this step creates no new angular commutator.

## The positive free-energy budget

Let $\mathcal V_{z,L}[\phi]$ denote the old-free radial virial from the preceding batch, and let
$\mathcal V_{u,L}[\phi]=
\langle\phi,i[H_z+H_u,A_{u,L}]\phi\rangle$.
The complete new free form is

$$
\begin{aligned}
\mathcal V_{u,L}[\phi]
={}&2\nu\int h|\nabla_u\phi|^2\\
&+2\nu\int\frac{h'}{\zeta}
\operatorname{Re}
\bigl((z\cdot\nabla_z\phi)^*(u\cdot\nabla_u\phi)\bigr)\\
&-\frac{\nu d_u}{2}\int(\Delta_z h)|\phi|^2 .
\end{aligned}
\tag{19}
$$

Using $\zeta h'/h\le1$ and (18) gives

$$
\boxed{
\begin{aligned}
\mathcal V_{z,L}[\phi]+\mathcal V_{u,L}[\phi]
\ge{}&\nu\int h|\nabla_u\phi|^2\\
&+\nu(2-\kappa_1^2)\int h|\nabla_z\phi|^2
-C\|\Psi\|^2 .
\end{aligned}}
\tag{20}
$$

The old radial Hessian contributes an additional nonnegative longitudinal term. All scalar divergence terms are uniformly bounded by $C\|\Psi\|^2$. Both displayed kinetic coefficients are strictly positive.

The derivatives of $w$ give only a vanishing normalized correction:
$|\nabla_z\log w|\le C/\zeta$ and
$\|\zeta^{-1}\rho_L\|\le C\|\Psi\|/\sqrt{X_L}$.
Thus

$$
\frac{\mathcal V_{z,L}[\phi]+\mathcal V_{u,L}[\phi]}{X_L}
\ge\mathfrak q_u[\rho_L]
+(2-\kappa_1^2)\mathfrak q_z[\rho_L]-o(1).
\tag{21}
$$

Here the free forms use the canonical normalization $\nu\|\nabla\rho\|^2$.

## The graph bound needed for the current identity

A separate weighted graph bound connects this positive form to the charge current. It cannot be inferred only from the mixed density in (18). Put $m=r/\zeta$ on the relevant input or output internal ancestor.

The input $\xi_L$ and its local canonical residual $\delta_{\alpha,L}$ are supported in the actual cone. Therefore $\|m\xi_L\|$ and $\|m\delta_{\alpha,L}\|$ are bounded. Radial locality of $K$ gives the same bounds after $K$. Multiplying (13) by $m$, and using the modules $rE_Gf$ and $rUGf$, yields

$$
\|m\rho_L\|+\|mT'_\alpha\rho_L\|\le C .
\tag{22}
$$

The scalar commutator obeys
$|dm|\le C(\zeta^{-1}+r\zeta^{-2})$,
so $\|[T'_\alpha,m]\rho_L\|\le C$.
Apply the canonical nonnegative form to a bounded truncation of $m\rho_L$ and pass to the limit. This proves

$$
\boxed{
\left\|\frac r\zeta\nabla_u\rho_L\right\|\le C .
}
\tag{23}
$$

The old-free derivative of the scalar $m$ is also controlled by (22); no high-internal-energy source graph enters this argument.

The exact normalized first-order commutator is

$$
L_{u,\alpha,L}
:=w^{-1}i[T'_\alpha,A_{u,L}]w^{-1}
=D_{u,\alpha}+c_{z,\alpha}(d\log h)A_{u,0}.
\tag{24}
$$

Since $|d\log h|\le C/\zeta$, equations (13) and (23) give
$\|L_{u,\alpha,L}\rho_L\|\le C$.
Define

$$
\begin{aligned}
\mathcal C_{u,L}
&=q\,\operatorname{av}_\alpha\operatorname{Re}
\langle\phi\Gamma_\alpha,i[T'_\alpha,A_{u,L}]\phi\rangle,\\
\mathcal J_{U,L}
&=-2q\,\operatorname{av}_\alpha\operatorname{Im}
\langle U_\alpha\phi\Gamma_\alpha,A_{u,L}\phi\rangle,\\
\mathcal J_{B,K,L}
&=-2q\,\operatorname{av}_\alpha\operatorname{Im}
\langle KB_\alpha\eta\Gamma_\alpha,A_{u,L}\phi\rangle .
\end{aligned}
\tag{25}
$$

The forced equation (10) gives
$\mathcal C_{u,L}+\mathcal J_{U,L}+\mathcal J_{B,K,L}
=\mathcal J_{E_K,L}+\mathcal J_{Ke,L}$.
Moreover, in the charge-form identity
$\mathcal V_{u,L}/2-\mathcal C_{u,L}
=\operatorname{av}_\alpha\operatorname{Re}
\langle(T'_\alpha-q\Gamma_\alpha^R)\phi,
i[T'_\alpha,A_{u,L}]\phi\rangle$,
the normalized first factor is

$$
\frac{w(T'_\alpha-q\Gamma_\alpha^R)\phi}{\sqrt{X_L}}
=(T'_\alpha-q\Gamma_\alpha^R)\rho_L
-\frac{[T'_\alpha,w]\phi}{\sqrt{X_L}}
\longrightarrow0 .
\tag{26}
$$

The commutator numerator is bounded by $C\|\Psi\|$. Combining (15)--(16) and (23)--(26) proves the leading budget

$$
\boxed{
\frac12\mathcal V_{u,L}[\phi]
+\mathcal J_{U,L}+\mathcal J_{B,K,L}
=o(X_L).
}
\tag{27}
$$

Both principal currents on the left remain.

## The Clifford curl and its source scale

The marking $h\,c_{u,\alpha}(u)$ satisfies

$$
\{T'_\alpha,h\,c_{u,\alpha}(u)\}
=2\nu A_{u,L}+\mathcal R_{\alpha,L},\qquad
\mathcal R_{\alpha,L}
=-i\,c_{z,\alpha}(dh)c_{u,\alpha}(u).
\tag{28}
$$

The Hermitian curl has $\|r^{-1}\mathcal R_{\alpha,L}\|\le C$. For the complete canonical forcing
$g_\alpha=E_{G,\alpha}f\eta+Ke_\alpha-KB_\alpha\eta-U_\alpha\phi$,
each displayed term has $r$-weighted norm at most $C\|\Psi\|$. For $KB\eta$ use the original $\Omega B$ bound and the radial locality of $K$. Hence

$$
|\langle g_\alpha\Gamma_\alpha,\mathcal R_{\alpha,L}\phi\rangle|
\le C\|\Psi\|^2 .
\tag{29}
$$

This controls the displayed complete source-curl contraction. It is not a replacement for the main current. Further commutators would have to be retained if a different Ward expansion differentiates the curl itself.

## An output-filtered test for the original Gram source

Return to the original unfiltered composition, retaining

$$
\boxed{
\eta'=G\eta,\qquad
B'_\alpha=U_\alpha+GB_\alpha G^*,\qquad
e'_\alpha=E_{G,\alpha}\eta+Ge_\alpha-GB_\alpha D\eta .
}
\tag{30}
$$

The following estimate controls the final term of (30) itself. Choose a fixed smooth compactly supported filter of the complete new internal Hamiltonian,

$$
k=k(H'_{\rm int}),\qquad H'_{\rm int}=H'_s+H_u .
\tag{31}
$$

The old $H_z$ is not included. Thus $k$ commutes with $w,\zeta,T'_\alpha$, has bounded internal radial conjugations, and $\|\nabla_u k\|\le C_k$.

The symmetric output test $kA_{u,L,R}k$ has actual physical pullback

$$
b_{\rm ph}F^*G^*k A_{u,L,R}kG F b_{\rm ph}.
\tag{32}
$$

It leaves the input of every source in (30) unfiltered. Put $\theta_L=kG\xi_L$. Then

$$
\|r^{-1}A_{u,0}\theta_L\|\le C_k .
\tag{33}
$$

This requires neither $E_G(1-f)\xi_L$ nor an internal charge graph of $D\xi_L$.

## Weighted defect interpolation

On the original canonical sum set $W_L=\sqrt{h_L(\Omega)}$ and $m_L=W_L/w$. Globally,

$$
m_L^2
=\frac{h_L(\Omega)}{h_L(\zeta)}
\le\frac{\Omega}{\zeta}
\le C\left(1+\frac r\zeta\right).
\tag{34}
$$

The defect commutes with $\zeta$, and $rDr^{-1}$ is bounded. The actual input cone therefore gives
$\|(r/\zeta)D\xi_L\|
\le\|rDr^{-1}\|\,\|(r/\zeta)\xi_L\|\le C$.
Cauchy--Schwarz applied to the remaining first moment in (34) proves

$$
\boxed{
\|m_LD\xi_L\|^2
\le C\bigl(\|D\xi_L\|^2+\|D\xi_L\|\bigr),\qquad
\|m_LD\xi_L\|\le C\|D\xi_L\|^{1/2}.
}
\tag{35}
$$

This uses a norm defect and a relative radial moment, without a defect charge graph.

Let $\mathcal B_{\alpha,L}=wB_\alpha w^{-1}$. The accepted total-radial conjugation gives
$\|\Omega W_LB_\alpha W_L^{-1}\|\le C$ uniformly in $L$.
Internal radial locality of $kG$ then implies

$$
\boxed{
\|r kG\mathcal B_{\alpha,L}D\xi_L\|
\le C_k\|m_LD\xi_L\|
\le C_k\|D\xi_L\|^{1/2}.
}
\tag{36}
$$

Factor the operator as $r kG(w/W_L)\Omega^{-1}$, then $\Omega W_LB_\alpha W_L^{-1}$, then $m_LD$. The first factor is bounded by the internal $r$-conjugation of $kG$, since $r(w/W_L)/\Omega\le1$. This argument imposes no cone support on $B_\alpha D\xi_L$.

## The complete original nonisometric source is small

The current of the final source in (30), using (32), is

$$
\mathcal J_{-GBD,k,L}
=-2q\,\operatorname{av}_\alpha\operatorname{Im}
\langle-GB_\alpha D\eta\Gamma_\alpha,
kA_{u,L}kG\eta\rangle .
\tag{37}
$$

Move $w$ through the internal operators and apply (33), (36). The full source obeys

$$
\boxed{
\frac{|\mathcal J_{-GBD,k,L}|}{X_L}
\le C_k\|D\xi_L\|^{1/2}
\longrightarrow0
\quad\text{under internal escape}.
}
\tag{38}
$$

This also proves convergence of the complete source pairing as the outer cutoff is removed. The source input remains the original $\eta$.

For the adjustable complete column $G_J$ of the preceding batch,
$D_J=b_JD_Gb_J$,
the norm $\|rD_Jr^{-1}\|$ is uniform in $J$, and
$\limsup_L\|D_J\xi_L\|\le C/J$.
Thus the same argument gives the unconditional ordered-limit estimate

$$
\boxed{
\limsup_{L\to\infty}
\frac{|\mathcal J_{-G_JBD_J,k,L}|}{X_L}
\le C_k J^{-1/2}.
}
\tag{39}
$$

The same smooth scalar output filter is used on the finitely many canonical internal blocks, including the unsplit identity row. Its constants are uniform in $J$.

## The output test retains the escaping energy

Choose $0\le k\le1$ equal to one on $[0,E']$, where $E'>q^2$. Under internal escape,

$$
\boxed{
\|\theta_L-\rho_L\|
+\|T'_\alpha(\theta_L-\rho_L)\|
\longrightarrow0,\qquad
\|\theta_L\|\longrightarrow1 .
}
\tag{40}
$$

Indeed
$\theta_L-\rho_L=kG(1-f)\xi_L-(1-k)\rho_L$.
For the first term, $k$ bounds the new internal graph, while its old free derivative is controlled by $G\nabla_z(1-f)\xi_L$. Both tend to zero by (3); no unfiltered new graph is assigned to $G(1-f)\xi_L$.
For the second, use (13) and the joint nonnegative spectrum of $H'_{\rm int},H_z$: the internal energy above $E'>q^2$ has vanishing norm and total canonical graph by the square-root spectral inequality.

Thus the output-filtered test retains the old and new canonical free forms of the input-filtered test up to $o(1)$ in normalized variables. This graph comparison does not interchange their growing current identities. Their correction and source filters remain in their displayed orders.

## Remaining principal current

For the input-filtered test, (15)--(16) close the complete source terms and (20) controls the mixed kinetic loss. The leading identity is (27). Its remaining currents have only the bounds

$$
\begin{aligned}
\frac{|\mathcal J_{U,L}|}{X_L}
&\le C\|rUK\xi_L\|_{\rm rms}
\left(\|\nabla_u\rho_L\|+\|\rho_L\|\right),\\
\frac{|\mathcal J_{B,K,L}|}{X_L}
&\le C\|rK\mathcal B_L\xi_L\|_{\rm rms}
\left(\|\nabla_u\rho_L\|+\|\rho_L\|\right).
\end{aligned}
\tag{41}
$$

These right sides are bounded. Neither their signs nor constants small enough for absorption have been proved. The factor $r$ in the main dilation cancels the $r^{-1}$ connection decay; smallness of a radial-weight difference does not control this main current.

For the output-filtered test, (38)--(39) close the original full $-GBD\eta$ source. The terms involving $E_G\eta$ and $U_\alpha G\eta$ retain their output filters. Equation (40) does not bound their unbounded source pairings by those of the input-filtered test.

The original compatibility source
$M_I^{1/2}P(s-B_0\chi)+[T_I,M_I^{1/2}]P\chi$
with the full $\chi$, and the angular operator orders
$P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$,
remain unchanged. No filter is moved through those expressions.

The new conclusions are the complete filtered-test refinement-source estimate (15), the positive kinetic and leading current budget (20)--(27), and the estimate of the original nonisometric source in an output-filtered physical test (38)--(40). The principal connection current, including its interaction with the retained inherited current, remains the obstacle to a full new-free current descent. The finite-mass accumulation question remains open.

## Sixty-sixth-batch continuation

The sixty-sixth-batch [main connection-current analysis](stopped-main-connection-current.md) proves complete internal total-Euler closure and transfers the new-free principal current to remaining stopped tails. The actual inherited commutator and original copied-discard source remain; no closure is inferred from one selected fully-free component.
