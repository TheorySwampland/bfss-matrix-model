# Mass-window transport budget

**Batch 90 continuation.** The [point-specific ledger and adjoint telescope](point-coordinate-correlated-source.md) retain the actual $O(q)$ prefix energy to obtain $\|\Omega^{3/2}EP_N\|\le C(N^{21}q+N^{19})$. The complete corrected charge has bounded radius velocity, giving explicit width cost $1+(\delta qR)^{-1}$ in the whole-atom return. The full first-response return is $o(q)$ at the stated larger radius, while the global off-band vector comparison and exterior capture remain separate.

**Batch 86 continuation.** The [compatible-image current](point-compatible-image-angular-current.md) controls a compatible curvature trace and bounded radial response at $R=N^{16}$, while the original unbounded coordinate input remains uncontrolled. The [bounded-probe core comparison](point-bounded-probe-core-capture.md) gives an explicit approximation in the retained root core, without exterior capture. At this floor the radius-curvature bound below is absolute $O(N^{-1/2})=O(q)$ decay, not $o(q)$.

## Result and scope

The complete connection has a substantially larger available rank bound than its geometric part alone. Retaining the common diagonal in the corrected charge, however, cancels the largest diagonal term from the all-form extraction error. The resulting explicit bookkeeping gives a corrected three-halves graph coefficient $CN^{21}$ and a sufficient fixed-width transport floor $R\gg N^{42}$ at the physical mass scale. That floor is sufficient for the stated estimates, not a necessary physical scale.

No increasing-rank theorem currently places the actual parent point mass or its Ward source outside this floor. Moreover, the fixed-rank angular limit cannot remove the symmetric coordinate-connection term when rank grows. The exact mass-window formula below retains that term, all first-variation insertions, and every inherited source row.

Let $N$ grow, and let an actual normalized primitive point multiplet satisfy

$$
H_N\Psi_N=q_N^2\Psi_N,\qquad
Q_{N,\alpha}\Psi_N=q_N\Psi_N\Gamma_\alpha,
\qquad
\frac a{2N}\le q_N^2\le\frac b{2N},
\qquad \|\Psi_N\|_{\rm col}=1.
\tag{1}
$$

Here $0<a<b<\infty$ are fixed. Use the original complete forest with spectator parameter $\delta_*=(8\sqrt N)^{-1}$ and root floor

$$
R\ge C N^{27/2},\qquad
\Omega_k=(R^2+r_k^2)^{1/2},\qquad
\eta=F_R\Psi_N,
\qquad D_\alpha=T_\alpha+B_\alpha.
\tag{2}
$$

The spectral width is denoted by $\delta$, independently of $\delta_*$. The all-form result in this note uses only the explicit floor in (2). It does not invoke an unstated numerical rank exponent for the stronger five-halves point-source theorem.

The main complete-connection bounds are

$$
\boxed{
\|B_\alpha\|\le\frac{CN^{15}}R,
\qquad
\|B_\alpha\Omega_m\|+\|\Omega_mB_\alpha\|
\le CN^{31/2},
\qquad
\|\Omega_m^{p+1}B_\alpha\Omega_m^{-p}\|
\le C_pN^{31/2}.
}
\tag{3}
$$

For the actual corrected error $E_\alpha=D_\alpha F_R-F_RQ_{N,\alpha}$, the new retained-diagonal bookkeeping gives

$$
\boxed{
\|\Omega_m^{3/2}E_\alpha u\|_{\rm rms}
\le CN^{21}\mathcal E_{N,R}(u),
\qquad
\mathcal E_{N,R}(u)
=\|H_N^{1/2}u\|+
\left(1+\frac{N^{18}}R\right)\|u\|.
}
\tag{4}
$$

Both statements concern the full correction, including the common diagonal, scalar geometry, inherited mixed kernels and Gram-defect feedback. No terminal compression is substituted for it.

## Complete connection ledger

At one active child the [common diagonal](common-fast-band.md#common-diagonal) has the ordinary bound $\|W_\alpha\|\le Cn^{14}/B$, where $B$ is that child's slow radius. Its actual collar is scalar and its active support gives

$$
B\ge cR,\qquad B\ge c\delta_*\Omega.
\tag{5}
$$

The local scalar geometric connection has the smaller weighted coefficient $C\delta_*^{-1}n^2$. The complete local insertion $U_\alpha=W_\alpha-K_\alpha$ therefore obeys

$$
\|U_\alpha\|\le CN^{14}/R,
\qquad
\|\Omega_{\rm new}^{p+1}U_\alpha\Omega_{\rm new}^{-p}\|
\le C_p\delta_*^{-1}N^{14}.
\tag{6}
$$

The actual inherited recurrence is $B_{k+1,\alpha}=U_{k,\alpha}+G_kB_{k,\alpha}G_k^*$. There are at most $N-1$ operations. The [weighted analysis and synthesis identities](adaptive-forest-frame.md#total-radius-under-a-split) accumulate an additive squared-radius loss at most $4N$; their fixed-weight constants are uniformly bounded under (2). Thus

$$
\beta_{k,p}:=
\max_\alpha\|\Omega_k^{p+1}B_{k,\alpha}\Omega_k^{-p}\|
\le C_p\delta_*^{-1}kN^{14}.
\tag{7}
$$

Using $\delta_*^{-1}=8\sqrt N$ and $k\le N$ proves (3), with self-adjointness supplying its right-weight bound. The ordinary estimate uses $B\ge cR$ directly and therefore avoids the extra factor $\delta_*^{-1}$.

The available coefficients are summarized here.

| Actual term | Ordinary norm | One-radius coefficient |
| --- | ---: | ---: |
| One geometric insertion | $CN^2/R$ | $C\delta_*^{-1}N^2$ |
| One common diagonal | $CN^{14}/R$ | $C\delta_*^{-1}N^{14}$ |
| Complete geometric connection | $CN^3/R$ | $CN^{7/2}$ |
| Complete connection $B$ | $CN^{15}/R$ | $CN^{31/2}$ |

The $N^{7/2}$ coefficient therefore cannot be assigned to the complete $B\Omega$ row.

## Retained-diagonal cancellation in the source

The [all-form common-frame calculation](common-frame-connection.md#all-form-analysis-estimate) bounds its intrinsic and transition row at weight $3/2$ by

$$
C\left(N^{77/4}\mathcal F^{1/2}+N^{65/4}\|u\|\right).
\tag{8}
$$

Its original geometric-only convention leaves a separate $-W\eta$ in the error. In the adaptive weighted calculation, estimating that term by the stronger diagonal-curvature bound produces the coefficient $N^{51/2}R^{-1/4}$ before the remaining form and spectator factors.

For the correction used here, the diagonal is retained in $D=T+B$. The actual identity in [the forced-child decomposition](forced-child-fast-source.md#retained-diagonal-and-intrinsic-error) is

$$
E^{\rm loc}_\alpha u
=\widetilde{\mathcal R}_\alpha Vu
+\mathcal A\mathcal C_\alpha d,
\qquad
d=(I-\mathcal A^*\mathcal A)Vu,
\tag{9}
$$

and $\widetilde{\mathcal R}$ contains no $-W\eta$ term. This is an exact cancellation from retaining $W$ in the charge. It neither deletes $W$ from $B$ nor asserts that the common fast section is annihilated by every charge.

Convert the intrinsic bound (8) to total radius using $B\ge c\delta_*\Omega$. The original gate can be paid by a fixed third or higher Gaussian moment; its rank coefficient is below the one in (8). The scalar geometry is paid by its critical coefficient and the actual half-power copied-discard estimate. The resulting local corrected bound is

$$
\|\Omega_{k+1}^{3/2}r_{k,\alpha}[u]\|_{\rm rms}
\le C\delta_*^{-3/2}N^{77/4}
\bigl(\|H_k^{1/2}u\|+\|u\|\bigr).
\tag{10}
$$

No five-halves forced constant is used in (10). The ordinary prefix graph estimate bounds the last bracket by $C\mathcal E_{N,R}(u_0)$ on $u=F^{(k)}u_0$.

The complete correction retains the exact inherited feedback

$$
E_{k+1}u_0
=G_kE_ku_0+r_k[F^{(k)}u_0]
-G_kB_k(I-G_k^*G_k)F^{(k)}u_0.
\tag{11}
$$

The [actual all-form discard estimate](adaptive-forest-frame.md#weighted-reconstruction) is

$$
\|\Omega_k^{1/2}(I-G_k^*G_k)F^{(k)}u_0\|
\le C\delta_*^{-1/2}N^{9/4}\mathcal E_{N,R}(u_0).
\tag{12}
$$

Combine (7) at $p=1/2$ with (12). The feedback at stage $k$ costs at most $C\delta_*^{-3/2}kN^{65/4}\mathcal E_{N,R}(u_0)$. Summing (10)--(12), with every later analysis contractive at weight $3/2$, gives

$$
\begin{aligned}
\|\Omega_m^{3/2}E u_0\|_{\rm rms}
&\le C\delta_*^{-3/2}
\left(N^{81/4}+N^{73/4}\right)\mathcal E_{N,R}(u_0)\\
&\le C\left(N^{21}+N^{19}\right)\mathcal E_{N,R}(u_0).
\end{aligned}
\tag{13}
$$

This proves (4). If the old diagonal-source estimate is retained instead of canceled, the conservative ledger is $C(N^{21}+N^{221/8}R^{-1/4}+N^{19})\mathcal E_{N,R}$, which reduces to $CN^{97/4}\mathcal E_{N,R}$ under (2). The improvement to $N^{21}$ comes from the exact convention in (9), with the same complete connection on the source side.

## Input weight and coordinate row

The radial-annulus argument from [the regularized source transport](point-regularized-source-transport.md#promotion-of-the-input-weight) has uniformly bounded overlap under (2). The squared-radius kernel displacement is $O(N)$, while $R^2\gg N$. The scalar charge-symbol constant for a radial cutoff is rank independent. Thus (4) gives the explicit promoted estimate

$$
\boxed{
\|E_\alpha\Omega_0u\|_{\rm rms}
\le CN^{21}R^{-1/2}\mathcal E_{N,R}(u).
}
\tag{14}
$$

This is the graph-bounded extension from the physical compact core. It introduces no derivative of $E$ or of the discarded vector.

The coordinate defect also has a useful floor-dependent bound. Define $Z_\alpha=C_\alpha F_R-F_RC_{{\rm ph},\alpha}$. The original gate gives $\|Z_\alpha\|\le\sqrt2(N-1)$. For the common Gaussian, the accepted first moment is bounded by $C\sqrt{n_f\rho/g}$, where $n_f\le CN^2$, $\rho\le CN^{3/2}$ and $g\ge cB/N^{3/2}$. At one extraction this gives $CN^{5/2}B^{-1/2}$ for the omitted fast-position row. Scalar copying exactly intertwines the coordinate Clifford. Telescoping at most $N-1$ operations therefore proves

$$
\boxed{
\max_\alpha\|Z_\alpha\|
\le z_{N,R}:=
\min\left\{\sqrt2(N-1),\ CN^{7/2}R^{-1/2}\right\}.
}
\tag{15}
$$

The original scalar partition and fast row Cauchy--Schwarz estimate sum the branches before taking this norm. No chart count enters (15), and no charge graph is assigned to $Z_\alpha$.

## Ordered filter cost

Use precisely the ordered symbols and first variation of [regularized transport](point-regularized-source-transport.md#ordered-symbol-and-first-variation). In particular,

$$
\begin{gathered}
\mathcal L^{\rm ph}
=\frac{\sqrt H+q}{3q}\chi_\delta(H/q^2)P^{\rm ph},
\qquad S^{\rm ph}=(\sqrt H-q)\mathcal L^{\rm ph},\\
S^{\rm can}=\mathscr S_{q,\delta}(T),\qquad
S^{\rm cov}=\mathscr S_{q,\delta}(T+B),\qquad
\mathcal A=D\mathscr S_{q,\delta}(T)[B],\\
\mathscr S_{q,\delta}(A)
=q\,u_\delta(A_1/q)K_1(A_1)\cdots K_{16}(A_{16}).
\end{gathered}
\tag{16}
$$

The right Clifford factors stay in their original positions. The corrected charges in $S^{\rm cov}$ are not assigned a common Hamiltonian or Clifford algebra.

Insert (14) into the weighted resolvent proof. With $h_{N,R}=1+N^{18}/R$, it gives

$$
\boxed{
\|(F_RS^{\rm ph}-S^{\rm cov}F_R)\Omega_0\|
\le C_\delta N^{21}h_{N,R}R^{-1/2}
\left(1+\frac1{qR}\right)^{18}.
}
\tag{17}
$$

The constant $C_\delta$ uses the fixed scalar profiles and finitely many of their derivatives. Its width dependence is left explicit as $C_\delta$; no unproved uniform bound as $\delta\downarrow0$ is used. It has no further rank dependence.

The weighted Taylor estimate has sharper explicit width dependence. Put $b_{N,R}=CN^{15}/R$ and $w_N=CN^{31/2}$ from (3). One connection insertion absorbs the radius, while a second costs the ordinary norm. The scalar Fourier moments of $u_\delta$ have orders $1$, $\delta^{-1}$ and $\delta^{-2}$ at moment orders one, two and three. Consequently

$$
\boxed{
\begin{aligned}
\|\mathcal A\|&\le CN^{15}/R,\\
\|\mathcal A\Omega_m\|
&\le C\left(N^{31/2}+\frac{N^{15}}{\delta qR}\right),\\
\|(S^{\rm cov}-S^{\rm can}-\mathcal A)\Omega_m\|
&\le C\left(
\frac{N^{61/2}}{\delta qR}
+\frac{N^{30}}{\delta^2q^2R^2}
\right).
\end{aligned}
}
\tag{18}
$$

These are full ordered first-variation and remainder bounds. They retain cross-polarization insertions and every component of $B$. The leading $N^{31/2}$ in the response norm does not become small by enlarging $R$.

## Exact growing-rank source formula

Set

$$
\begin{aligned}
X&=q^{-1}\chi_\delta(H/q^2)W
=\mathcal L^{\rm ph}\mathsf B_{\rm ph}\Psi,\\
V^{\rm ph}&=\operatorname{av}_\alpha C_{{\rm ph},\alpha}\Psi\Gamma_\alpha,
\qquad
V^{\rm can}=\operatorname{av}_\alpha C_\alpha\eta\Gamma_\alpha,\\
Z_V&=\operatorname{av}_\alpha Z_\alpha\Psi\Gamma_\alpha,
\qquad
g_\alpha=e_\alpha-B_\alpha\eta,
\qquad e_\alpha=E_\alpha\Psi.
\end{aligned}
\tag{19}
$$

The exact identities are $FV^{\rm ph}=V^{\rm can}-Z_V$ and

$$
\begin{aligned}
\mathcal L^{\rm ph}\mathsf B_{\rm ph}\Psi
&=-iS^{\rm ph}V^{\rm ph},\\
\mathcal L^{\rm can}\mathsf B_{\rm can}\eta
&=-iS^{\rm can}V^{\rm can}
+i\mathcal L^{\rm can}\operatorname{av}_\alpha C_\alpha g_\alpha.
\end{aligned}
\tag{20}
$$

The physical $S^{\rm ph}$ annihilates the whole $q^2$ atom. No sharp physical atom is moved through $F_R$. Since $\|\Omega^{-1}V\|\le C$ for the normalized column, (17)--(18) pay these coordinate inputs without any upper position moment.

For $0<q\le1$, define the explicit error budget

$$
\begin{aligned}
\tau_{N,q,R,\delta}:={}&
C_\delta N^{21}h_{N,R}R^{-1/2}
\left(1+\frac1{qR}\right)^{18}\\
&+C\left[
\frac{N^{61/2}}{\delta qR}
+\frac{N^{30}}{\delta^2q^2R^2}
+\left(\frac{N^{15}}R+\delta q\right)z_{N,R}
\right].
\end{aligned}
\tag{21}
$$

The point error in (4) obeys $\|\operatorname{av}C_\alpha e_\alpha\|\le CN^{21}R^{-1/2}(q+h_{N,R})$, which is absorbed by the first term after increasing $C_\delta$. The first-variation action on $Z_V$ costs $CN^{15}z_{N,R}/R$, and $S^{\rm can}Z_V$ costs $C\delta qz_{N,R}$. Thus (20) gives

$$
\boxed{
\left\|F_RX-
\left(
\mathcal L^{\rm can}\mathsf B_{\rm can}\eta
+i\mathcal L^{\rm can}\operatorname{av}_\alpha C_\alpha B_\alpha\eta
-i\mathcal A V^{\rm can}
\right)\right\|
\le\tau_{N,q,R,\delta}.
}
\tag{22}
$$

This estimate uses only the explicit all-form floor (2). Every source-side coefficient remains the full $\eta=F_R\Psi$.

To compare with the fixed-rank notation, put

$$
\mathsf K_B=i\operatorname{av}_\alpha[C_\alpha,B_\alpha],
\qquad
Y=\mathcal L^{\rm can}\mathsf B_{\rm can}\eta
+\frac12\mathcal L^{\rm can}\mathsf K_B\eta
-i\mathcal A V^{\rm can}.
\tag{23}
$$

Then the growing-rank formula is

$$
\boxed{
F_RX
=Y+\frac i2\mathcal L^{\rm can}
\operatorname{av}_\alpha\{C_\alpha,B_\alpha\}\eta
\quad\hbox{up to an error of norm at most }\tau_{N,q,R,\delta}.
}
\tag{24}
$$

The symmetric correction in (24) is mandatory at the present scope. Its vanishing in the fixed-rank point limit does not imply vanishing as $N$ grows. Its available ordinary bound, like that of $\mathsf K_B$, is $CN^{31/2}$. In particular no cancellation of the complete first variation with only $\tfrac12\mathcal L^{\rm can}\mathsf K_B\eta$ has been proved here.

## Mass-scale implication and capture obstruction

At (1), $q\asymp N^{-1/2}$. For $R\ge CN^{18}$, the harmless factors in the first line of (21) are bounded. The sharper coordinate bound (15) absorbs its last term into that first line. Hence

$$
\boxed{
\tau_{N,q,R,\delta}
\le C_{a,b,\delta}\frac{N^{21}}{\sqrt R}
+C_{a,b}\left(
\frac{N^{31}}{\delta R}
+\frac{N^{31}}{\delta^2R^2}
\right).
}
\tag{25}
$$

For a fixed spectral width, a sufficient choice is $R/N^{42}\to\infty$. The first weighted filter error determines this conservative sufficient scale; the weighted second-order connection error by itself requires only $R\gg N^{31}/\delta$. For shrinking widths one must retain all three conditions from (25), including the unspecified scalar factor $C_{a,b,\delta_N}$. No uniform shrinking-width power is inferred from the fixed-width statement.

Equation (25) controls the error in the full formula (22), including the physical core. It does not show that its exterior projection retains a nonzero part of the original point state or of $X$. The root core is the original physical charge with a radial multiplier supported on $r\lesssim R$. Making $R$ large improves the transport estimates while leaving the amount of physical mass in that core undetermined.

The same issue prevents using the fixed-rank symmetric-defect limit in (24). Its scalar moving-floor Euler row contains the explicit coefficient $R^2/R_c^2$. Summing the original scalar columns and using the total-radius conversion gives the bound

$$
C N^2\left\|\frac{R^2}{R^2+r^2}\Psi_N\right\|.
\tag{26}
$$

No accepted increasing-rank estimate makes (26) small at $R\gg N^{42}$. Fixed-rank wavelength escape supplied that input for the previous diagonal construction; it cannot be applied to a sequence whose rank changes. The available commuting-cone concentration also has to be combined with its actual rank coefficients before removing any remaining diagonal angular row.

The accepted low-window small-ball result concerns a radius of order $\mathfrak s_N=\sqrt{N^2-1}N^{-1/6}\asymp N^{5/6}$. It supplies no parent capture beyond $N^{42}$. Nor does the fixed-rank source bound $\|X\|\le K_N$ provide a useful uniform rank bound: the signed form-envelope constant entering it has no proved useful upper growth estimate. Consequently the fixed-rank exterior norm-transfer argument cannot be repeated by replacing its constants with the symbols $C_N$ or $K_N$.

## Boundary of the five-halves budget

The stronger [forced-child point-source theorem](forced-child-fast-source.md) names its local constant $A_N$ as polynomial without publishing its degree. It also requires a local floor polynomial, denoted here by $P_N(1+E)$. With the complete critical coefficient from (3), the recursive feedback absorption requires at least

$$
R_*(N,E)\ge
\max\left\{
CN^{27/2},\ P_N(1+E),
C\bigl[N A_N(1+N^{31/2})\bigr]^{2/3}
\right\}.
\tag{27}
$$

If $A_N\le CN^a$, the last displayed contribution is $N^{11+2a/3}$. This does not by itself bound the separate local polynomial $P_N$. A single numerical exponent for the complete five-halves floor therefore does not follow from the current statements. Equations (4), (14), and (22)--(25) avoid that unspecified budget by using the all-form three-halves theorem throughout.

## Radial diagnostic without a Hardy constant

The [radial charge-graph proof](point-radial-charge-graph.md#closing-the-exterior-graph-estimate) can retain the signed-envelope constant before its fixed-rank absorption. Let $C_N^{\rm env}$ be the constant in the physical signed form envelope and set $c_N=1+C_N^{\rm env}$. For a physical form vector supported on $r\ge R\ge1$, its radial response quadratic inequality gives

$$
\boxed{
\max_\alpha\|H_N^{1/2}\widehat C_\alpha u\|
+\|\mathscr T u\|
\le C\left[
\left(1+\frac{c_N}R\right)\|H_N^{1/2}u\|
+\frac{c_N}R\|u\|
\right].
}
\tag{28}
$$

Indeed the coefficient of the unknown normalized-Clifford graph norm in that quadratic inequality is $O(c_N/R)$; completing its quadratic bound gives (28). This uses the physical signed pairing and its actual scalar product rule, with no reduced-Hardy constant and no strong absolute-value estimate for the quadratic multiplier.

For the whole physical interval $\Pi_N=\mathbf1_{[0,b/(2N)]}(H_N)$, cut at a sufficiently small fixed multiple of $\mathfrak s_N\asymp N^{5/6}$. The accepted exponential small-ball estimate applies both to $\Pi_Nu$ and to $Q_\alpha\Pi_Nu$, since the charge preserves that spectral interval. The compact contribution is polynomial in $N$ times that exponential loss by local ellipticity. Apply (28) to the exterior contribution and use the exact scalar cutoff commutator. This gives

$$
\boxed{
\|\mathscr T\Pi_N\|
+\max_\alpha\|H_N^{1/2}\widehat C_\alpha\Pi_N\|
\le C_b\left(N^{-1/2}+c_NN^{-5/6}\right).
}
\tag{29}
$$

The [actual envelope lower bound](commuting-forest-squeeze-gram.md#prescribed-mean-energy-and-rank-lower-bound) gives $C_N^{\rm env}\ge2\sqrt2\cot(\pi/(2N))\gtrsim N$. Thus the right side of (29) cannot certify an improvement over the previously available $N^{1/6}$ radial scale merely by calling the graph estimate charge-scale at each fixed rank.

For a normalized exterior vector of charge norm $O(q)$, the sufficient condition in (28) for a rank-independent $O(q)$ radial bound is $R\gtrsim c_N/q$. At the mass scale this is at least of order $N^{3/2}$. This is a condition for that estimate to certify charge-scale radial control, not a necessary radius for the actual state. It still supplies no parent capture at the much larger sufficient transport floor in (25).

## Filtered radial curvature

One local structural cost is much smaller than the complete filter budget. Let $f=r_{\rm can}^2/2$ on the full coefficient space. Each actual mixed kernel of $B$ has $|f_{\rm out}-f_{\rm in}|\le CN$, by the finite original fast gates. Partitioning the spectrum of $f$ into intervals of that length makes $B$ a matrix with uniformly finitely many nonzero block diagonals. On each diagonal subtract the common interval endpoint before taking the commutator. The resulting bounded spectral-block calculation gives

$$
\boxed{
\|[B_\alpha,f]\|\le CN\|B_\alpha\|
\le CN^{16}/R,
\qquad
\|[B_\alpha,f]\Omega_m\|
\le CN\|B_\alpha\Omega_m\|
\le CN^{33/2}.
}
\tag{30}
$$

The weight commutes with $f$, so the same block argument applies to $B\Omega_m$. This uses the complete mixed kernels, not only the multiplication diagonal.

Let $L_0$ be a bounded real canonical energy cutoff supported on $H^{\rm can}\le c q^2$. The actual equation is $D_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha$. Since $D_\alpha L_0$ is bounded by $Cq+CN^{15}/R$, the left-filtered commutator has its closed form meaning without assuming that $[B_\alpha,f]\eta$ lies in a charge domain. Equation (30) gives

$$
\boxed{
\left\|L_0\operatorname{av}_\alpha
[D_\alpha,[B_\alpha,f]]\eta\right\|
\le \frac{CN^{16}}R
\left[\left(q+\frac{N^{15}}R\right)\|\eta\|
+\|e\|_{\rm rms}\right].
}
\tag{31}
$$

No derivative of $B$ is estimated in this argument. The source remains the complete actual $e$. From (4), $\|e\|_{\rm rms}\le CN^{21}R^{-3/2}(q+h_{N,R})$ on the normalized point column. At the mass scale, (31) is therefore bounded by

$$
C_{a,b}\left[
\frac{N^{31/2}}R+\frac{N^{31}}{R^2}
+\frac{N^{37}}{R^{5/2}}
\left(1+\frac{N^{18}}R\right)
\right].
\tag{32}
$$

For example, the concrete sufficient choice $R=N^{16}$ makes every term in (32) tend to zero. This controls the displayed radius-curvature row at a much smaller floor than the sufficient global filter scale $N^{42}$. It still concerns the full analysis: its physical core remains present and can carry the parent mass. No actual exterior point or source capture beyond $N^{16}$ has been proved, so this small row does not give mass access to a free exterior or a rank-uniform point gap.

## Remaining question

The useful new cancellation removes the common diagonal from the corrected extraction error while retaining it in the first connection response. The complete rank ledger then gives the explicit all-form transport budget (25) and the growing-rank correction (24).

The leading response and coordinate-connection rows remain large at their available rank bounds. Their structural cancellation, or a sharper estimate on their actual compatible image, remains a separate question. Enlarging the root floor alone does not resolve it and does not supply exterior point or source capture. These conclusions leave the increasing-rank finite-mass existence problem open; they do not reopen a hypothetical fixed-rank accumulation argument.

## Provenance

The own-unit entry was reread in full for batch 85. The complete common-band diagonal, adaptive all-form frame, original inherited recurrence, weighted regularized transport and radial graph identity are accepted inputs. The new work extracts the full connection rank powers, uses the retained-diagonal cancellation to obtain $N^{21}$, tracks the weighted filter and coordinate errors, and records the symmetric term required at growing rank. A focused helper supplied the detailed source ledger and identified the unspecified five-halves local polynomial. The radial diagnostic was derived in a parallel focused branch and is included here without a separate note. The Markdown style skill is applied. Only this new note is written; no other unit, forum action, external source, old-proof audit, shared metadata edit or commit is involved. The new conclusions await independent review.
