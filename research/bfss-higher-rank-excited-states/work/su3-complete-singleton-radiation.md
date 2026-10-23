# SU(3) complete singleton radiation

Date: 2026-10-23. Batch: 094. Status: construction of the physical three-singleton radiation map on the complete free Cartan coefficient space. The map retains both relative coordinates, their full radial and angular multiplicity, the complete slow Clifford module and the physical Weyl rule. A basis-free phase-space aperture of the unchanged filtered observation has an upper radiation-error estimate. The complementary observation remains uncontrolled; no completeness assertion for the physical absolutely continuous space or point-spectrum exclusion is made. These deductions await independent review.

The unit [ENTRY](../ENTRY.md) and the new part of [STATUS](../STATUS.md) were read. The actual coefficient input is [numerical regular charge graph](su3-numerical-regular-charge-graph.md), including its sharp retained cancellation and minimal complementary charge. The physical foot and its gradients are those of [regular normal foot](su3-numerical-regular-normal-foot.md). The compact-collar argument is adapted from [compact binary charge lift](su3-numerical-compact-charge-lift.md), and the bounded-output Hamiltonian identity from [static charge radiation](binary-static-charge-radiation.md). No existing coefficient or certificate is recomputed.

## Complete channel

Let

$$
\mathscr H_{\mathrm C}
=L^2(\mathbb R^{18};\mathscr F_{32})^{W},
\qquad \dim\mathscr F_{32}=2^{16},
\qquad K=-\tfrac12\Delta_A,
\qquad S^2=K,
\qquad Q^2=H=H_3^{\mathrm{phys}}.
\tag{1}
$$

The superscript includes the actual Weyl action on the full Cartan Clifford module and the fixed fast-vacuum phase. There is no imposed ordinary type, child state, angular band, radial profile, or eigenvalue of one charge. A labeled formula below is descended by this exact rule.

For a Cartan tuple with joint eigenvalues $a^1,a^2,a^3\in\mathbb R^9$, put

$$
r=|A|,\qquad t_{\alpha\beta}(A)=\frac{|a^\alpha-a^\beta|}{r}.
\tag{2}
$$

The intrinsic regular embedding $J$ uses all three normalized cut root vacua, the true density and physical gauge reconstruction. The uniqueness of the normal foot makes it one associated-bundle map rather than a sum over eigenvector charts. It is an exact isometry on its regular slow domain. A scalar restriction of this domain makes it a contraction on the whole channel.

## Compact regular correction

The numerical part uses

$$
\delta=\frac1{16},\qquad C_\delta=2^{88},\qquad L\ge2^{400}.
\tag{3}
$$

The active domain has $L<r<5L$, every $t_{\alpha\beta}>\delta$, and fast radius $s<1$. The input is supported in $2L\le r\le4L$ and every $t_{\alpha\beta}\ge2\delta$. Denote the retained and complementary fast projections by $P_0=JJ^*$ and $P_0^\perp$ and write

$$
B=P_0^\perp QJ,\qquad U=J^*QP_0^\perp,
\qquad C=P_0^\perp QP_0^\perp,
\qquad \Delta=J^*QJ-S.
\tag{4}
$$

Here $C$ has its minimal physical graph closure. The accepted regular estimates give

$$
\begin{aligned}
\|Bf\|&\le2^{88}L^{-1}\|f\|_{\mathcal V},\\
\|Uw\|&\le2^{88}L^{-3/2}\|Qw\|,\\
\|\Delta f\|&\le2^{88}L^{-5/2}\|f\|_{\mathcal V},\\
\|Cw\|&\ge\tfrac12\|Qw\|,
\qquad \|Cw\|\ge\lambda_L\|w\|,
\qquad \lambda_L=\frac{\sqrt L}{16},\\
\|w\|_{D(Q)}&\le3\|Cw\|,
\qquad \|f\|_{\mathcal V}^2=\|f\|^2+\|Sf\|^2.
\end{aligned}
\tag{5}
$$

The inverse $G$ on the closed range, extended by zero on $\ker C^*$, satisfies $CG=1-\Pi$, $\|G\|\le\lambda_L^{-1}$ and $\|G\|_{L^2\to D(Q)}\le3$. The projection $\Pi$ is retained throughout the construction.

The actual foot bound $\|D\pi\|<2$ gives $|\nabla_Xr|\le2$ and $|\nabla_Xt_{\alpha\beta}|<8/r$. Use three nested product cutoffs: radial boundaries move out by $L/6$ per step, each root-ratio boundary moves down by $\delta/8$ per step, and the fast boundary moves from $3/4$ towards $31/32$ as in the compact-lift input. They commute with $P_0$. Their physical charge commutator norms are below

$$
\kappa=2^{12}.
\tag{6}
$$

Indeed the fast derivative costs less than $2^8$; the radial and three ratio derivatives together cost less than $2^{18}/L$. At (3) their sum is smaller than (6). These are physical scalar product rules, including every root-ratio collar.

For $h=Bf$ the interior maximal-domain identity $C(\xi u)=P_0^\perp[Q,\xi]u$, $u\in\ker C^*$, gives

$$
\|\Pi h\|\le(\kappa/\lambda_L)^3\|h\|.
\tag{7}
$$

Put $g_0=-Gh$. Trim it by two outer fast collars, followed by a scalar slow cutoff. The latter is one on the original input support and is supported in $3L/2<r<9L/2$, with every $t_{\alpha\beta}>3\delta/2$; its charge commutator is at most $2^{16}/L$. The fast trimming commutators are also bounded by (6). The same two applications of the minimal coercivity inequality used for the compact binary lift give

$$
\begin{aligned}
g&=\alpha\beta g_0,\\
\|h+Cg\|
&\le\left[\frac{2^{16}}{L\lambda_L}
+3\frac{\kappa^3}{\lambda_L^3}\right]\|h\|
\le2^{56}L^{-3/2}\|h\|,\\
\|g\|&\le\lambda_L^{-1}\|h\|,
\qquad \|g\|_{D(Q)}\le4\|h\|.
\end{aligned}
\tag{8}
$$

For the displayed fast factor, set $b=\kappa/\lambda_L<1/4$. The cokernel costs $b^3$, and the trimmed fast boundary costs at most $b[b^3(1+b)+b^2]$. Their sum is below $3b^3$. This retains the actual cokernel rather than replacing the minimal inverse by a surjective one.

Define $Z_Lf=g$. It has fast support $s<15/16$, is complementary to $J$, and satisfies the new regular compact estimate

$$
\boxed{\begin{aligned}
\|Z_Lf\|&\le2^{92}L^{-3/2}\|f\|_{\mathcal V},\\
\|Z_Lf\|_{D(Q)}&\le2^{90}L^{-1}\|f\|_{\mathcal V},\\
Q(J+Z_L)f-JSf&=\mathcal B_Lf,
\qquad \|\mathcal B_Lf\|
\le2^{184}L^{-5/2}\|f\|_{\mathcal V}.
\end{aligned}}
\tag{9}
$$

The exact residual is $J(\Delta f+UZ_Lf)+(Bf+CZ_Lf)$. Equations (5) and (8) bound its three terms by $2^{88}$, $2^{178}$ and $2^{144}$ times $L^{-5/2}\|f\|_{\mathcal V}$ respectively. Thus (9) leaves a factor greater than sixteen. No derivative of an unknown residual or second application of $Q$ is used.

## Static Hamiltonian identification

Let $a\ge2^{400}$ and $L_j=2^{j/2}a$. Use the static radial partition $\eta_j$ of the binary static-charge construction: it is supported on $[2L_j,4L_j]$, its sum $\xi_a$ is zero below $5a/2$ and one above $3a$, and at most three input and five enlarged output annuli overlap. Let $\theta(A)$ be the product of three switches equal to zero when the corresponding $t_{\alpha\beta}\le2\delta$ and one when $t_{\alpha\beta}\ge3\delta$. Put

$$
\vartheta_j=\eta_j\theta,\quad
\vartheta=\xi_a\theta,\quad
D=J\vartheta+\sum_jZ_{L_j}\vartheta_j.
\tag{10}
$$

The exact charge defect remains

$$
\mathcal R:=QD-DS
=\sum_j\mathcal B_{L_j}\vartheta_j
-\sum_jZ_{L_j}\vartheta_jS+J[S,\vartheta].
\tag{11}
$$

In particular every $Z_{L_j}[S,\vartheta_j]$ cancels before any estimate. Write $\mathcal E_a$ for the union of the initial radial switch and the three ratio-switch collars, and put $w_a=\mathbf1_{r\ge2a}r^{-3/2}$. Finite overlap, (9), and the physical scalar gradient bound give

$$
\boxed{
\|\mathcal Rf\|
\le2^{224}\left[
\sum_{j=0}^2\|w_aS^jf\|
+\|\mathbf1_{\mathcal E_a}r^{-1}f\|
\right].}
\tag{12}
$$

Here the product-cutoff charge coefficient is below $2^{20}/r$; $L_j\ge r/4$ on its input, and the overlap costs less than four. Even the largest term $2^{184+20+5}$ is below the allowance in (12). The bound is valid on the complete free charge graph of order two, without an angular or multiplicity restriction.

Set

$$
E=\mathbf1_{[0,9/4]}(K),\qquad
\mathcal P=\mathbf1_{[0,4]}(H),\qquad
\mathcal J=\mathcal P D E.
\tag{13}
$$

The same separated-charge-spectra identity as in static charge radiation gives

$$
\begin{aligned}
\|(D-J\vartheta)E\|&\le2^{110}a^{-3/2},\\
\|\mathcal R E\|&\le2^{228}a^{-1},\\
\|(1-\mathcal P)DE\|&\le2^{230}a^{-1},\\
H\mathcal J-\mathcal J K
&=Q\mathcal P\mathcal R E+\mathcal P\mathcal R S E.
\end{aligned}
\tag{14}
$$

This is an actual Hamiltonian identity: $\mathcal J$ has range in $D(H)$, and both terms on the last line are bounded. The sharp global output cutoff is unrelated to the compact Dirichlet observation below. It removes the need for an unfiltered $Q\mathcal R$ estimate.

## Exhaustion of the free coefficient space

Let $\mathscr D$ consist of smooth Fourier coefficients with compact momentum support away from $p=0$ and from the three collision sets $p^\alpha=p^\beta$, with the exact Weyl rule. This is dense in (1): each excluded collision set has codimension nine, and the origin also has measure zero. Every member is a finite sum of coefficients in strict regular velocity cones.

For a coefficient in one such cone choose a fixed $\delta'>0$ so its velocity ratios exceed $4\delta'$. The compact construction above applies with the accepted $C_{\delta'}=2^{40}(\delta')^{-12}$, a sufficiently large initial radius, and constants depending on that fixed cone. The role of (3)–(14) is numerical for the particular aperture; their domain and product-rule proofs do not depend on the value $1/16$. For a bounded momentum band outside (13), increase the bounded physical charge interval by one beyond the input charge interval. The separated-spectra argument is unchanged.

Free nonstationarity gives arbitrarily fast decay in every cutoff collar and on bounded spatial sets for $e^{-itK}f$, $f\in\mathscr D$, while its mass is at $r\asymp t$ inside its velocity cone. Thus (12) and (14) make the Hamiltonian defect integrable. They construct a limit with leading embedding $J$.

For clarity, take one globally bounded, covariant leading identification $J_\infty$: use the intrinsic cut-vacuum map wherever all root lengths exceed a sufficiently large fixed constant, multiply it by a scalar root-length switch, and extend by zero. The normal-foot theorem supplies the common physical tube. For the chosen coefficient,

$$
\|\mathcal J e^{-itK}f-J_\infty e^{-itK}f\|\longrightarrow0.
\tag{15}
$$

The correction in (9) vanishes by escape. For the discarded physical spectrum, use the separated-spectra integral with the fixed-$s$ multiplier $e^{sS}$; on compact momentum support it is smooth, the same outgoing decay applies, and the charge spectral gap supplies an integrable $e^{-s/2}$ majorant. The leading slow cutoffs become one in the velocity cone. This proves (15) without differentiating $J_\infty$.

All local constructions consequently agree with the single limit

$$
\boxed{
W_{\mathrm C}f
=\lim_{t\to\infty}e^{itH}J_\infty e^{-itK}f,
\qquad f\in\mathscr D.}
\tag{16}
$$

Asymptotic isometry of $J_\infty$ follows from the exact fiber normalization and free escape from its deleted region. Hence (16) extends uniquely to an isometry on the entire space (1). Boundedness of $J_\infty$ also extends the strong limit itself by density. A fixed time shift proves

$$
e^{-isH}W_{\mathrm C}=W_{\mathrm C}e^{-isK},\qquad
P_{\mathrm C}:=W_{\mathrm C}W_{\mathrm C}^*\text{ is reducing for }H.
\tag{17}
$$

The range is absolutely continuous because the complete free operator $K$ is, by polar momentum integration. The common covariant leading embedding makes $W_{\mathrm C}$ intertwine spatial rotations and the physical discrete symmetries. The arbitrary choice of one charge in the correction therefore leaves no charge-sign or ordinary-type restriction on its limiting range.

This is completeness of the coefficient space of the three-singleton channel. It is not $P_{\mathrm C}=P_{\mathrm{ac}}(H)$: binary channels with a bound child, other possible physical continuous states, and all point states remain outside any asserted coverage theorem.

## Unbounded second row

The construction includes actual ordinary types beyond the preceding singlet-child frame. At a generic pair of independent Cartan momenta, spatial rotations have stabilizer $\operatorname{Spin}(7)$. The complete Cartan coefficient has nonzero trivial $\operatorname{Spin}(7)$ multiplicity, as recorded in [Cartan fast cost](su3-cartan-fast-cost.md), equations (5)–(6). Its two-step branching formula (7), with the trivial stabilizer weight, gives

$$
V_{(n,b,0,0)}^{\operatorname{Spin}(7)}\ne0
\qquad(n\ge b\ge0,\ n,b\in\mathbb Z).
\tag{18}
$$

To implement the Weyl rule, choose a compact shape neighborhood whose generic $2\times2$ momentum Gram matrix has no nonidentity Weyl stabilizer. Its six Weyl images are disjoint in shape space. Spatial rotations preserve that shape neighborhood. A nonzero induced coefficient of any type in (18), multiplied by the shape bump and an energy bump in an arbitrary positive interval, can therefore be extended over the six images by the actual Weyl action without cancellation or a change of ordinary type. Frobenius reciprocity here is simply the matrix-coefficient construction from a nonzero stabilizer-fixed vector; the full Clifford coefficient is transformed along with it.

Isometry and covariance in (16)–(17) give a nonzero physical absolutely continuous channel of every type in (18), at every positive energy interval. In particular $b$ is unbounded, and $(3,3,0,0)$ is already outside the earlier frame's bound $\lambda_2\le2$. This is a statement about the actual radiation range. Incidence of each of these separate types with the unchanged observation is not inferred from it.

## Unchanged filtered observation

Keep exactly

$$
\begin{gathered}
R=2^{6019},\qquad S_R=R+2^{14},\qquad
P=e_{B_{S_R}}\mathbf1_{[0,4]}(H_{B_{S_R}}^{\mathrm{phys}})r_{B_{S_R}},\\
F(E)=E e^{-(E-3/4)^2},\qquad
\mathcal A=F(H)P.
\end{gathered}
\tag{19}
$$

Here $P$ is the complete physical Dirichlet observation; it is never substituted for $\mathcal P$ in (13). The known global filter satisfies $\|F(H)\|\le1$.

Let $\mathcal B$ be a Weyl-descended free phase-space aperture with exact momentum support in (13), and let $\eta$ be a scalar invariant spatial cutoff supported strictly inside the regular part of $B_R$. Put

$$
\mathcal C=J\eta\mathcal B,
\qquad
\mathcal A_{\mathrm{ap}}=F(H)\mathcal C\mathcal C^*P,
\qquad
\mathcal A_{\mathrm{rem}}=F(H)(1-\mathcal C\mathcal C^*)P.
\tag{20}
$$

Assume $\|\mathcal B\|\le1$, so $0\le\mathcal C\mathcal C^*\le1$, and suppose the quantitative outgoing calculation gives

$$
\|W_{\mathrm C}\mathcal B-\mathcal C\|\le\epsilon.
\tag{21}
$$

Then the explicit radiation approximation

$$
\mathcal A_{\mathrm{rad,ap}}
=W_{\mathrm C}F(K)\mathcal B\mathcal C^*P
=F(H)W_{\mathrm C}\mathcal B\mathcal C^*P
\tag{22}
$$

has range in $P_{\mathrm C}$, and its aggregate error obeys

$$
\boxed{\begin{aligned}
\|\mathcal A_{\mathrm{ap}}-\mathcal A_{\mathrm{rad,ap}}\|_{\mathrm{HS}}
&\le\epsilon\|\mathcal C^*P\|_{\mathrm{HS}}
\le\epsilon\|\mathcal B\|_{\mathrm{HS}},\\
\|(1-P_{\mathrm C})\mathcal A_{\mathrm{ap}}\|_{\mathrm{HS}}
&\le\epsilon\|\mathcal B\|_{\mathrm{HS}}.
\end{aligned}}
\tag{23}
$$

There is no number-of-columns factor: (21) is an operator estimate on the full infinite-dimensional aperture, and the final factor is its actual phase-space Hilbert–Schmidt norm. In particular (23) is an upper error for a specified piece of $\mathcal A$, rather than a lower overlap for selected vectors.

The exact unmodified observation is

$$
\mathcal A=\mathcal A_{\mathrm{ap}}+\mathcal A_{\mathrm{rem}},
\qquad
\|(1-P_{\mathrm C})\mathcal A\|_{\mathrm{HS}}
\le\epsilon\|\mathcal B\|_{\mathrm{HS}}
+\|(1-P_{\mathrm C})\mathcal A_{\mathrm{rem}}\|_{\mathrm{HS}}.
\tag{24}
$$

The second term remains an actual missing quantity. Neither orthogonality of the two pieces nor additivity of their squared deficits is asserted.

## Numerical aperture

The companion [regular Cartan aperture](regular-cartan-aperture.md) supplies a concrete $\mathcal B$ for (20). In trace-orthogonal coordinates take

$$
\begin{gathered}
e=(u/\sqrt2,0,-u/\sqrt2),\qquad |u|=1,\\
r_0=2^{6016},\qquad a=r_0/16,\qquad
A_0=r_0e,\qquad p_0=\sqrt{3/2}\,e,\\
\delta_p=2^{-12},\qquad 0<\ell\le r_0/1024.
\end{gathered}
\tag{25}
$$

Before Weyl descent the aperture is $B=m(D)\chi$, where $0\le\chi\le1$ is supported in the cube of side $\ell$ about $A_0$, and $m$ is the specified product $C^{24}$ plateau on $|p_\nu-(p_0)_\nu|\le\delta_p$. Its momentum support is in $I=[3/4-1/128,3/4+1/128]$ for $K$. Summing its six conjugates gives the physical contraction $\mathcal B$: both input cubes and output momentum supports are mutually disjoint. All $2^{16}$ Clifford components and every spatial coefficient are retained.

Choose the Weyl-invariant $\eta$ from that note, equal to one in the six balls of radius $r_0/8$ about $wA_0$, supported in their enlargements of radius $r_0/4$, with $|\nabla\eta|\le2^8/r_0$. On its support every root ratio exceeds $1/4$ and $3r_0/4\le r\le5r_0/4$. In particular $\vartheta=1$ there. The normalized physical fast cut places $J\eta\mathcal B$ strictly inside $B_{3r_0}\subset B_R$.

The new kernel calculation in the companion note gives, as operator norms on the entire channel,

$$
\begin{aligned}
\int_0^\infty\|w_a e^{-itK}S^j\mathcal B\|\,dt
&\le2^{10}r_0^{-1/2},\\
\int_0^\infty
\|\mathbf1_{\mathcal E_a}r^{-1}e^{-itK}S^j\mathcal B\|\,dt
&\le2^{850}\ell^9r_0^{-15},\\
\|(1-\eta)S^j\mathcal B\|
&\le2^{850}\ell^9r_0^{-15},
\qquad 0\le j\le3,\\
\|\mathcal B\|_{\mathrm{HS}}&\le2^{-89}\ell^9.
\end{aligned}
\tag{26}
$$

Its wall set contains every static collar in (12). The factor $\ell^9$ comes from the actual eighteen-dimensional spatial volume; the Clifford and Weyl multiplicities have already been included. The operator integrals in the first line do not have this volume loss.

Combining (12), (14), and (26) gives

$$
\begin{aligned}
&\int_0^\infty
\bigl[2\|\mathcal R e^{-itK}\mathcal B\|
+\|\mathcal R e^{-itK}S\mathcal B\|\bigr]dt\\
&\qquad\le9\cdot2^{234}r_0^{-1/2}
+3\cdot2^{1074}\ell^9r_0^{-15}.
\end{aligned}
\tag{27}
$$

The domain-correct Hamiltonian Duhamel formula and the common limit (16) now prove

$$
\begin{aligned}
\|W_{\mathrm C}\mathcal B-J\eta\mathcal B\|
\le{}&9\cdot2^{234}r_0^{-1/2}
+3\cdot2^{1074}\ell^9r_0^{-15}\\
&+2^{230}a^{-1}+2^{110}a^{-3/2}
+2^{850}\ell^9r_0^{-15}\\
<{}&2^{260}r_0^{-1/2}=2^{-2748}.
\end{aligned}
\tag{28}
$$

The last line uses $\ell^9\le r_0^9$ and the fixed values (25). All terms are numerical. The replacement of $J\vartheta\mathcal B$ by $J\eta\mathcal B$ costs the last initial-tail term, because both scalar factors are one on the initial good balls. Thus no unbounded free-to-physical Hamiltonian residual is hidden in (28).

Equations (23), (26), and (28) give two useful absolute examples:

$$
\boxed{\begin{aligned}
\ell=2^{12}:\qquad
\|(1-P_{\mathrm C})\mathcal A_{\mathrm{ap}}\|_{\mathrm{HS}}
&<2^{-2728},\\
\ell=2^{24}:\qquad
\|(1-P_{\mathrm C})\mathcal A_{\mathrm{ap}}\|_{\mathrm{HS}}
&<2^{-2618}.
\end{aligned}}
\tag{29}
$$

For these two lines use respectively $\|\mathcal B\|_{\mathrm{HS}}<2^{20}$ and $<2^{130}$. The same upper bounds apply to the explicit approximation error against (22). Its aperture has infinite rank, while the selected component $\mathcal A_{\mathrm{ap}}$ has finite rank because the unchanged $P$ does. No column enumeration or finite angular frame is used.

## Nonzero observed component

The second choice in (29) captures a component whose operator norm is bounded below independently of the enormous observation radius. Take $\ell=2^{24}$ and let $\chi$ equal one on the inner half-cube. In that half-cube choose a unit product of first Dirichlet sine functions, extended by zero, multiply it by $e^{ip_0\cdot A}$ and a unit Clifford vector, and call it $f_0$. Then

$$
\|(D-p_0)f_0\|=\frac{6\sqrt2\pi}{\ell},\qquad
\|(1-m(D))f_0\|
\le\frac{12\sqrt2\pi}{\delta_p\ell}
<\frac1{64}.
\tag{30}
$$

Here $1-m$ vanishes when every momentum coordinate differs from its carrier by at most $\delta_p/2$, so its discarded spectral mass is bounded by the displayed first momentum moment. Normalize the Weyl extension of $f_0$ over its six disjoint input cubes and call the result $f$. The six output momentum supports are also disjoint, hence $\|\mathcal Bf\|=\|Bf_0\|>63/64$.

Equation (26), the exact support geometry of $\eta$, and the accepted first-order regular charge graph give

$$
\|\mathcal Cf\|>\frac{15}{16},\qquad
\|Q\mathcal Cf\|<\frac9{10},\qquad
\|P\mathcal C\|>\frac45.
\tag{31}
$$

For the middle inequality, $\|S\mathcal Bf\|\le\sqrt{3/4+1/128}<7/8$, the scalar cutoff commutator is bounded by $2^8/r_0$, and the physical regular charge error is less than $2^{90}/r_0$ on this support. Their sum is below $9/10$. The last inequality uses the actual compact Dirichlet form, $\|(1-P)\mathcal Cf\|\le\|Q\mathcal Cf\|/2$, and $(15/16)^2-(9/20)^2>(4/5)^2$. Thus the observation is involved through its unchanged low-energy spectral definition.

Let $\epsilon=2^{-2748}$. Since $F(K)>2/3$ on $I$, (22) and (28) imply

$$
\begin{aligned}
\|\mathcal A_{\mathrm{ap}}\|
&\ge\frac23\|\mathcal B\mathcal C^*P\|-\epsilon\\
&\ge\frac23\|\mathcal C\mathcal C^*P\|
-\frac53\epsilon\\
&\ge\frac23\|P\mathcal C\|^2-\frac53\epsilon
>\frac14.
\end{aligned}
\tag{32}
$$

The third line follows by left-compressing with the orthogonal projection $P$: $\|\mathcal C\mathcal C^*P\|\ge\|P\mathcal C\mathcal C^*P\|=\|P\mathcal C\|^2$. Hence (29) controls a nonzero component of substantial norm. This lower bound only establishes that the upper-coverage statement is substantive; it does not replace its aggregate estimate.

## Remaining coverage

The whole free three-singleton coefficient space is now realized physically, including unbounded second-row type and unrestricted radial and internal free multiplicity. Its fixed-aperture observation piece has the explicit upper error (29), and the larger fixed-width example has norm greater than $1/4$.

For a macroscopic aperture, (28) remains a uniform operator estimate on every coefficient, but the absolute Hilbert–Schmidt bound in (23) grows as $\ell^9$. That estimate cannot be summed over all spatial, momentum and channel apertures at the required tolerance without an additional aggregate argument. The untouched remainder in (24) includes the other spatial and momentum components, collision channels, and the physical core. Neither of the absolute bounds in (29) reaches the full criterion's Hilbert–Schmidt tolerance $2^{-9015}$, and neither is offered as a bound on the complete filtered deficit. The original point-spectrum assertion remains unresolved.
