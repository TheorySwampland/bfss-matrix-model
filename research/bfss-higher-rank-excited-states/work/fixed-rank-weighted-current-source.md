# Fixed-rank weighted current source

Date: 2026-10-20. Batch: 061. Status: the weighted version of the actual fixed-rank hybrid, refinement, projection, and finite-row source transfer. It holds for every fixed input exponent \(a\ge0\), with the full normalized-charge-orbit moment as input, and includes zero energy by its separate singleton convention. The correction is weighted only in its macro centers; no unproved position-weight bound on its nonlocal spectator inverse is used. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

## Result

Fix \(n<\infty\), \(M<\infty\), \(a\ge0\), and a physical eigenvector \(H_n\psi=E\psi\), \(0\le E\le M\). Let \(\rho=\langle X\rangle\). For \(E>0\), use the finite normalized-charge orbit \((\zeta_I)_I\), and assume

$$
M_a^2:=\sum_I\|\rho^a\zeta_I\|^2<\infty.
\tag{1}
$$

At \(E=0\), every physical charge annihilates \(\psi\); use the singleton family and \(M_a=\|\rho^a\psi\|\).

Use the actual finite partition-lattice construction of [fixed-rank hybrid current source](fixed-rank-hybrid-current-source.md). On the original physical annuli and genuine comparable-scale refinement collars, its bulk, covariant finite-row, and projection-switch defects satisfy the weighted budget

$$
\boxed{
\begin{aligned}
\mathfrak S_{n,M,a}^2
:={}&\sum_{\mathcal P,R}R^{2a+5}
\bigl(\|B_{\mathcal P,R}\|^2+\|B'_{\mathcal P,R}\|^2\bigr)\\
&+\sum_{\ell,R}R^{2a+5}
\bigl(\|F_{\Gamma_\ell,R}\|^2+\|G_{\Gamma_\ell,R}\|^2\bigr)\\
&+\sum_{\iota,R}R^{2a+5}
\bigl(\|\kappa_{\iota,R}\|^2+\|\kappa'_{\iota,R}\|^2\bigr)\\
&+\sum_{\ell,R}R^{2a+3}\|e_{\ell,R}\|_{\mathcal V_\ell}^2\\
&+\sum_{\iota,R}
\left(R^{2a+3}\|p_{\mathrm{macro},\iota}g_{\iota,R}\|^2
+R^{2a+1}\|g_{\iota,R}\|^2\right)
\le C_{n,M,a}M_a^2 .
\end{aligned}}
\tag{2}
$$

Both partner columns are included. The notation is the same as in the linked theorem: \(e\) is a retained common-row difference, and \(g\) is a physical inner complementary coefficient. The ordinary cutoff columns are assembled before their norms are taken.

An abstract completed extension is instead counted by its own active scale \(L\), with macro radius \(r=\langle y\rangle\le C L\). Its corresponding weighted bounds are given explicitly below; \(r\asymp L\) is not assumed there. These extension contributions also sum to \(C_{n,M,a}M_a^2\).

Let a common bounded-regularized principal field have potential degree

$$
p=5+2a,
\qquad
|\partial^jv_\nu|\le C_{a,j}R^{p-1-j}
=C_{a,j}R^{2a+4-j},
\qquad 0\le j\le3,
\tag{3}
$$

with the same exact plateau and refinement compatibility as in the unweighted theorem. Suppose its positive current energy satisfies

$$
\|R^{-(a+5/2)}A_\nu u\|^2
+\|R^{-(a+5/2)}i[S,A_\nu]u\|^2
\le C_{n,a}\mathcal E_{\nu,a}[u].
\tag{4}
$$

Then the actual assembled source and interface current obeys

$$
\boxed{
|\mathfrak R_{\nu,a}|
\le\epsilon\mathcal E_{\nu,a}
+C_{\epsilon,n,M,a}M_a^2,
}
\tag{5}
$$

uniformly in the bounded-current parameter \(\nu\). If the separate principal-field theorem supplies positive mass comparable to a regularization of \(R^{2a+1}\), absorption and reconstruction give

$$
\boxed{
\sum_I\|\rho^{a+1/2}\zeta_I\|^2
\le C_{n,M,a}M_a^2 .
}
\tag{6}
$$

This note proves the source transfer and reconstruction required for this implication. It does not prove principal-field positivity. In particular, the restriction \(a<2\) suggested by a degree-\(p<9\) field is not a restriction of the source theorem: all of (2) and (5) hold for each fixed \(a\ge0\) under the stated field hypotheses.

## Physical shell input

The [weighted bulk theorem](fixed-rank-bulk-threshold-source.md) already has the center source weight \(a+5/2\). The [weighted eigenvector complement theorem](fixed-rank-eigenvector-complement.md) supplies, on the same actual padded annuli,

$$
\begin{aligned}
\sum_RR^{2a}n_R^2&\le C_{n,M,a}M_a^2,\\
\sum_{\mathcal P,R}R^{2a}
\left(
\|f_{\mathcal P,R}\|_{\mathcal V_{\mathcal P}}^2
+R^3\|g_{\mathrm{ext},\mathcal P,R}\|^2
+R^2\|g_{\mathrm{ext},\mathcal P,R}\|_{\mathcal Q_n}^2
\right)
&\le C_{n,M,a}M_a^2 .
\end{aligned}
\tag{7}
$$

The finite sequence \(n_R\) contains the needed bounded number of neighboring physical masses, charge graphs, and small coercive source terms. Its weighted estimate follows by multiplying the local eigenvalue identity by the shell constant \(R^{2a}\), not by differentiating an already weighted eigenvector inside a coordinate comparison.

The ordinary localizer derivatives are \(O(R^{-1})\). Fixed-fast, potential, and incompatible-shape derivative pieces have every required polynomial weight by [transverse localization](transverse-eigenfunction-localization.md), applied before projection. For any fixed \(a\), one chooses the finite transverse polynomial order large enough for (7). Since \(\rho\ge1\), its unweighted right side is bounded by \(M_a^2\).

The center radius is comparable to \(\rho\) only on the original physical channel support. We use that fact before extraction. It is not assigned to the output of a nonlocal correction or an internal spectral truncation.

## Weighted charge decomposition

For \(E>0\), the projections onto \(q=\pm\sqrt E\) for one fixed charge \(Q\) are unweighted contractions. They need not be contractions after multiplication by \(\rho^a\). The orbit in (1) removes this issue exactly:

$$
\Pi_\pm(E)\zeta_I
=\tfrac12\bigl(\zeta_I\pm E^{-1/2}Q\zeta_I\bigr)
=\tfrac12(\zeta_I\pm\zeta_{I'}),
\tag{8}
$$

with a possible fixed sign absorbed into \(I'\). Therefore the sum of the weighted squared input norms after this decomposition is bounded by a finite multiple of \(M_a^2\), uniformly as \(E\downarrow0\).

Apply each \(q\)-dependent corrected lift only to its own component. Linearity for fixed \(q\) gives \(h=qf\) and \(G=qF\) at every subsequent step. No simultaneous charge eigenbasis is used. At zero energy set \(q=h=G=0\), as proved directly in the endpoint section of the fixed-rank source theorem.

For a uniform moment bootstrap over all eigenvectors of energies in \([0,M]\), a previously established bound of exponent \(a\) applies to every normalized-charge partner, which is another eigenvector of the same norm and energy. It therefore supplies (1) with \(M_a^2\le C_{n,M,a}\|\psi\|^2\). This is different from inferring a uniform weighted orbit estimate from a moment of one state alone.

## A weighted local correction without a weighted inverse

Fix one actual direct or simultaneous-product refinement. Use the notation

$$
S_o^2=H_{\mathrm{act},o}+H_{\mathrm{sp}}+T_y,
\qquad
S_f^2=H_{\mathrm{act},f}+H_{\mathrm{sp}}+T_x+T_y,
\qquad
r=\langle y\rangle,
\tag{9}
$$

with complete \(H_{\mathrm{sp}}\ge0\). The active inner centers \(x\) lie in a shell \(L\), with all simultaneously resolved scales comparable. Inputs are supported in the active separated cones and \(|y|\le C L\). The actual local correction, already constructed using the minimal compressed charge, obeys

$$
\begin{aligned}
\|Z_{q,L}v\|_{\mathcal V_o}
&\le C_{n,M}L^{-1}\|v\|_{\mathcal V_f},\\
\|Z_{q,L}v\|
&\le C_{n,M}L^{-3/2}\|v\|_{\mathcal V_f},\\
\|\mathcal D_{q,L}v\|
&\le C_{n,M}L^{-5/2}\|v\|_{\mathcal V_f},\\
\mathcal D_{q,L}
&=(S_o-q)(T+Z_{q,L})-T(S_f-q),\qquad T^*Z_{q,L}=0 .
\end{aligned}
\tag{10}
$$

Its active output shell is comparable to \(L\), and its macro output is supported in \(r\le C'L\). It can be nonlocal in the unchanged spectator child coordinates. The complete spectator graph and the product complement gap were already justified in [fixed-rank hybrid source](fixed-rank-hybrid-current-source.md#local-correction-and-unrestricted-spectator); they are not replaced by a spectator position bound here.

The output support alone gives the exact weighted Hilbert estimates

$$
\boxed{
\begin{aligned}
\|r^{a+5/2}\mathcal D_{q,L}v\|
&\le C_{n,M,a}L^a\|v\|_{\mathcal V_f},\\
\|r^{a+1/2}Z_{q,L}v\|
&\le C_{n,M,a}L^{a-1}\|v\|_{\mathcal V_f}.
\end{aligned}}
\tag{11}
$$

Neither estimate commutes a weight through the inverse defining \(Z_{q,L}\). Their factors \(L^a\) and \(L^{a-1}\) are scalars for this fixed local shell.

There is also the needed macro weighted-domain statement

$$
\boxed{
\|r^a Z_{q,L}v\|_{\mathcal V_o}
\le C_{n,M,a}L^{a-1}\|v\|_{\mathcal V_f}.
}
\tag{12}
$$

To prove it, multiply the already constructed output by \(r^a\), using a smooth bounded extension of that multiplier on its compact macro support. In the complete product charge,
\([S_o,r^a]\) is a bounded center Clifford multiplier of size \(C_a r^{a-1}\). The main graph term costs \(L^a L^{-1}\). For \(a\ge1\), its commutator costs at most \(L^{a-1}L^{-3/2}\); for \(0\le a<1\), \(r\ge1\) makes that derivative bounded, and its cost \(L^{-3/2}\) is bounded by \(L^{a-1}\). This proves (12) by the closed product graph. No child-position weight occurs in this argument.

The temporary spectral truncations used in the spectator domain proof commute with \(r^a\), since they act on different factors. Their removal therefore causes no new domain issue for (12). We do not assert that \(Z_{q,L}\) preserves \(\langle B_{\mathrm{sp}}\rangle^a\) or the complete physical weight \(\rho^a\) on its output.

## Inner-shell assembly and a small macro radius

Use the extension region \(L\ge c r\), and a squared partition \(\sum_j\beta_j(x)^2=1\) in the active inner scale alone. Put

$$
\mathcal L_qv
=\sum_j\beta_j(T+Z_{q,L_j})(\beta_jv),
\qquad
\mathcal D_q=(S_o-q)\mathcal L_q-T(S_f-q).
\tag{13}
$$

The exact cancellation \(\sum_j\beta_j\,d\beta_j=0\) eliminates both principal partition terms. The remaining correction commutator has size
\(L_j^{-1}\|Z_{q,L_j}\beta_jv\|=O(L_j^{-5/2})\|\beta_jv\|_{\mathcal V_f}\).
It has the same output support \(r\le C'L_j\). Finite overlap in the active shell then gives

$$
\boxed{
\begin{aligned}
\|r^{a+5/2}\mathcal D_qv\|^2
&\le C_{n,M,a}\sum_jL_j^{2a}
\|\beta_jv\|_{\mathcal V_f}^2,\\
\|r^a(\mathcal L_q-T)v\|_{\mathcal V_o}^2
+\|r^{a+1/2}(\mathcal L_q-T)v\|^2
&\le C_{n,M,a}\sum_jL_j^{2a-2}
\|\beta_jv\|_{\mathcal V_f}^2.
\end{aligned}}
\tag{14}
$$

Differentiating the output \(\beta_j\) in the graph term gains an extra \(L_j^{-1}\), so it is smaller than the displayed right side. The identities are first proved for finitely many active shells. The corresponding weighted Hilbert and graph bounds make those partial sums Cauchy; their limits lie in the indicated closed weighted spaces.

For an actual direct-fine input in this extension, its complete fine center radius is
\(\langle(x,y)\rangle\asymp L_j\).
Its original physical support has \(\rho\asymp\langle(x,y)\rangle\), including the terminal relative cones. Consequently (7), with the bounded-overlap active-shell partition, gives

$$
\sum_jL_j^{2a}\|\beta_jv\|_{\mathcal V_f}^2
\le C_{n,M,a}M_a^2 .
\tag{15}
$$

This is the place where the physical input weight enters (14). After the correction is applied, no physical support assertion is needed. The complete spectator inverse may spread its output in spectator variables; every weight in (14) is only a macro-center weight.

In particular, when \(L\gg r\), the estimate uses \(r^{a+5/2}\le C L^{a+5/2}\). It never replaces an inner source \(L^{-5/2}\) by \(r^{-5/2}\) with the opposite scale ordering. In the deep coarse regime \(L\ll r\), the correction is not applied: the hybrid row is the exact coarse row, with its original outer weighted bulk estimate.

## Weighted radial and lateral match

For a hybrid row
\(u_o=(1-\kappa_o)f_o+\mathcal L_q(\kappa_ff_f)\),
the exact charge identity and radial support placement are those of the fixed-rank source theorem. Its genuine radial transition has \(L\asymp r\asymp R\). There the actual matching and symbol estimates remain

$$
\|f_o-Tf_f\|\le C_{n,M}R^{-3/2}n_R,\qquad
\|([S_o,t_o]T-T[S_f,t_f])v\|
\le C_nR^{-5/2}\|v\|.
\tag{16}
$$

Multiplication by the shell constant \(R^a\), followed by (7), pays their \(R^{a+5/2}\) radial-source norm. The direct-fine bulk source is inserted only where \(L\gtrsim r\), and is weighted by its own fine center radius, which dominates \(r\). The correction residual is paid by (14)–(15). Hence

$$
\|r^{a+5/2}
\bigl[(S_o-q)u_o-N_{\mathrm{lat}}\bigr]\|
\le C_{n,M,a}M_a .
\tag{17}
$$

All lateral ordinary columns remain in \(N_{\mathrm{lat}}\). The source on a completed abstract extension is counted in its active shells as in (14), rather than forcing an artificial comparability of \(r\) and \(L\).

On every common-refinement collar, the original physical radius, the common fine center radius, and all newly active scales are comparable. The accepted actual extraction estimate, direct-sum curvature argument, and charge-equation graph upgrade therefore give the same shellwise bounds

$$
\|f_{j,R}-f_{k,R}\|_{\mathcal V_{\mathcal F}}
\le C_{n,M}R^{-3/2}n_R,\qquad
\|b_{j,R}\|\le C_{n,M}R^{-5/2}n_R .
\tag{18}
$$

Weighting these estimates by the scalar \(R^a\) introduces no derivative of a coordinate pullback, no derivative of the corrected inverse, and no weight on an uncontrolled child graph. Their sums are finite by (7).

The identity \(T^*\mathcal L_q=1\) is unchanged. A hybrid retained row is the same blend of the actual nested and direct-fine rows, and its completed extension has exactly the direct-fine retained coefficient. Thus (18) remains the comparison for the retained rows only; it is not an improved full graph bound on \(Zf\) or the physical inner complement.

For the finite-row connection
\(\Gamma_j=[P_\theta,\partial_jP_\theta]\),
the exact two-column covariant source contains derivatives of the squared partition only multiplied by the differences in (18). The formulas are identical to the unweighted construction. Since \(d\theta=O(R^{-1})\), they give

$$
\|F_{\Gamma,R}\|+\|G_{\Gamma,R}\|
\le C_{n,M}R^{-5/2}n_R,\qquad
\|e_R\|_{\mathcal V_{S_\Gamma^2}}
\le C_{n,M}R^{-3/2}n_R .
\tag{19}
$$

Equations (7) and (19) prove the weighted finite-row terms of (2). Radial annuli here localize these already formed sources; their cutoffs are not newly inserted into the covariant equation.

## Weighted projection and extension current

On a genuine comparable-scale projection switch, the accepted padded high-macro-momentum argument gives

$$
\|g_R\|_{\mathcal V_o}\le C_{n,M}R^{-1}n_R,\qquad
\|g_R\|+\|p_y g_R\|
\le C_{n,M}R^{-3/2}n_R,
\qquad
\|\kappa_R\|+\|\kappa'_R\|
\le C_{n,M}R^{-5/2}n_R .
\tag{20}
$$

Its use in the weighted theorem does not commute \(\rho^a\), \(r^a\), or a shell weight through a Fourier momentum projection. The high-momentum argument is applied to each padded physical shell as before, and its entire resulting Hilbert or graph norm is multiplied by the scalar \(R^a\). This proves the corresponding terms of (2) using (7).

For an abstract correction shell, write \(z_L=Z_{q,L}v_L\). The same three padded charge equations and \(T^*(T+Z)=1\) give

$$
\|z_L\|+\|p_yz_L\|
\le C_{n,M}L^{-3/2}n_L,
\qquad
\sum_LL^{2a}n_L^2\le C_{n,M,a}M_a^2 .
\tag{21}
$$

All ordinary lifted symbols have macro derivative bounds \(C_\alpha L^{-1-|\alpha|}\), \(|\alpha|\le2\). Here \(L\) is the physical scale of the actual fine input. The output has \(r\le C L\), but \(r\) can be much smaller than \(L\).

The principal-field derivative bound in (3) now gives, throughout that output,

$$
\boxed{
\begin{aligned}
|\mathfrak C_{\nu,a}[z_L]|
&\le C_a\left(
L^{2a+3}\|p_yz_L\|^2
+L^{2a+1}\|z_L\|^2
\right)\\
&\le C_{n,M,a}L^{2a}n_L^2 .
\end{aligned}}
\tag{22}
$$

The first line uses upper bounds only, \(r^{2a+3}\le C L^{2a+3}\) and \(r^{2a+1}\le C L^{2a+1}\). No lower bound on \(r/L\) is needed. The full complementary graph is still only \(O(L^{-1})\); it is never inserted in place of the improved free macro derivative in (22).

A squared active-shell partition localizes this macro current without an additional IMS loss: its multipliers depend only on the newly active \(x\), while the current differentiates only \(y\). Finite overlap controls cross terms between the finitely overlapping local corrections. Thus (22) sums with the sequence in (21), even when many different \(L\)-shells have outputs at a fixed small macro radius.

The same coefficient estimates give
\(\|A_{\nu,a}z_L\|\le C L^{2a+5/2}n_L\)
and
\(\|i[S_o,A_{\nu,a}]z_L\|\le C L^{2a+3/2}n_L\).
A local bulk column \(O(L^{-5/2})n_L\) therefore has direct complementary pairing \(O(L^{2a})n_L^2\). This is sufficient when subtracting the bulk part from the joint ordinary complementary current. It does not require a weighted differentiated source.

Inner modifications of the center field have bounded coefficients on a fixed macro ball. Even though such a ball need not bound child coordinates, their error is controlled by the complete product graph, which is summable by (7) and (14). They are not declared compact in the full child-plus-center space.

## Signed partition and complete weak identity

The finite-row current still preserves the coherent row projection exactly. Its quadratic mismatch bound now has degree \(p-2=2a+3\):

$$
|\mathfrak C_{\Gamma,\nu,a}[e_R]|
\le C_{n,a}R^{2a+3}\|e_R\|_{\mathcal V_{S_\Gamma^2}}^2
\le C_{n,M,a}R^{2a}n_R^2 .
\tag{23}
$$

There is no term linear in \(e\). The signed ordinary IMS multiplier is now of order \(R^{2a+1}\); the exact covariant compression cancels it on the common row before estimates, just as in the degree-five case. It is not charged to the higher moment being sought. Connection-curvature terms have the same bound (23).

The physical retained projection commutes exactly with the macro current on every switch. Its complete two-column weak identity is

$$
\mathfrak C_{\nu,a}[u]
=2\operatorname{Re}i
\left(\langle G,A_{\nu,a}u\rangle
-\langle A_{\nu,a}v,F\rangle\right)
+2\operatorname{Re}\langle F,i[S,A_{\nu,a}]u\rangle,
\quad Su=v+F,\quad Sv=Eu+G .
\tag{24}
$$

Retain both columns while subtracting the coarse and fine identities. The exact projection defects \(\kappa,\kappa'\) in (20), paired using (4), cost
\(\epsilon\mathcal E_{\nu,a}+C_{\epsilon,n,M,a}R^{2a}n_R^2\).
The actual complementary current is paid by (20) or (22). Subtracting only the controlled bulk part leaves the same bound for the complete ordinary complementary column, including every inherited cutoff.

Equations (2), (14)–(15), (22)–(24), and weighted Cauchy–Schwarz prove (5). The source weight in (4) is exactly the required one: the derivative part of
\(R^{-2a-5}|A_{\nu,a}u|^2\)
has degree \(R^{2a+3}\), matching the principal kinetic energy, while its zero-order part has degree \(R^{2a+1}\), matching the desired mass remainder.

At fixed \(\nu\), the chosen regularization has bounded current coefficients. Every hybrid row is already in the unweighted complete charge graph, by (7) and the unweighted part of (14). The same compact approximation used in the unweighted theorem therefore justifies (24); it is removed at fixed \(\nu\). The weighted estimates only bound its source pairings and permit absorption. They do not change the operator domain or presume the output moment.

## Reconstruction at the larger moment

Assume the separate principal-field theorem bounds the regularized mass of degree \(2a+1\). After (5) is absorbed, it controls that mass for the assembled coherent retained rows. The actual comparison and discarded components have sufficient extra decay for the same target:

$$
\begin{aligned}
R^{2a+1}
\bigl(\|g_{\mathrm{ext},R}\|^2+\|g_R\|^2
+\|e_R\|^2\bigr)
&\le C_{n,M}R^{2a-2}n_R^2,\\
\|r^{a+1/2}(\mathcal L_q-T)v\|^2
&\le C_{n,M,a}\sum_LL^{2a-2}
\|\beta_Lv\|_{\mathcal V_f}^2 .
\end{aligned}
\tag{25}
$$

Both sums are bounded by \(C_{n,M,a}M_a^2\), since exterior scales are at least one. If necessary, enlarge \(n_R\) by \(R^{3/2}\|g_{\mathrm{ext},R}\|\) and its controlled graph term in (7); its weighted square sum remains bounded by that equation.

The reconstruction uses (25) only on the actual comparison supports, or for the complementary part of an abstract lift. It does not assert that the entire completed hybrid coefficient differs slightly from the original coarse extraction everywhere. In a completed extension, its retained part is exactly the direct-fine row by \(T^*\mathcal L_q=1\); that is the row used for reconstruction there. In a deep coarse region the coefficient is the exact original coarse row. On their comparable interface, (18), (20), and (25) pay the change.

On each original physical channel support its center radius is comparable with \(\rho\), and the actual normalized extraction and reconstruction respect that center weight. The coercive pieces have every finite moment before extraction. Thus the regularized physical moment of degree \(2a+1\) is uniformly bounded. Monotone convergence proves (6). The weighted charge decomposition (8) returns the estimate to arbitrary orbit members with a finite constant.

The argument never applies a full physical position weight to a nonlocal spectator output. Only the original physical vectors use \(\rho\); a hybrid model output uses its center weight, with the explicit support and row identifications above.

## Scope

The new input is the shellwise weighted correction estimate (11)–(15), together with the small-macro-radius current bound (22). It resolves the possible loss from nonlocal spectator variables and from an extension with \(L\gg r\). The actual source, retained-row, and physical projection estimates then have precisely the power needed by a degree-\(5+2a\) principal field.

The source theorem holds for every fixed \(a\ge0\). If the geometric current is established for \(0\le a<2\), the resulting step is \(a\mapsto a+1/2\). Starting from the accepted first moment, finitely many such steps give input exponent \(2\); applying a step at any \(a<2\) then gives every output exponent \(s<5/2\). This conditional implication retains all inherited thresholds and the complete child continua.

No endpoint \(s=5/2\), Schwartz decay, threshold monopole cancellation, or exclusion of positive eigenstates follows from the source transfer. The endpoint and the usable range of the common principal field remain separate questions.
