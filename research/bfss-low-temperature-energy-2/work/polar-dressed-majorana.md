# Polar bound for a dressed Majorana

The actual polar estimate improves the Dirac-filtered probe in two ways. Its complete kinetic residual, multiplied by an inverse radius, has a rank-uniform bound that vanishes on an expanding exterior. Separately, the original bounded probe has vanishing thermal transition weight outside a shrinking interval of full-Hamiltonian energy differences. A positive real-time average converts this spectral concentration into an unscaled small full-Hamiltonian commutator while retaining the exterior thermal norm.

The first statement concerns the original multiplication probe. The second uses the energy differences of the original physical Hamiltonian, including its kinetic and interaction terms. Neither substitutes an auxiliary fermion trace for the actual Gibbs state. The [entry](../ENTRY.md) was read in full; this note uses the Markdown style skill. The new deductions have not undergone independent review.

## Input and convention

Fix \(N\ge2\), \(s,\beta>0\), and let

\[
H_s=T+V+\mathcal F+sW,
\qquad
\rho=\frac{e^{-\beta H_s}}{\operatorname{Tr}_{\rm phys}e^{-\beta H_s}},
\qquad
\|Y\|_\rho^2=\operatorname{Tr}(\rho Y^\dagger Y).
\tag{1}
\]

The trace is over physical singlets, and the energy zero is unchanged. Write \(r=|X|\), \(W=Nr^2/2\), \(u=\langle H_s\rangle/N^2\), and choose the radial cutoff from [polar thermal source](polar-thermal-source.md):

\[
r_0=\sqrt{2N}\,R,
\qquad f_R(X)=\chi(r/r_0),
\tag{2}
\]

where \(0\le\chi\le1\), \(\chi=0\) below one, and \(\chi=1\) above two. Constants may depend on this fixed smooth cutoff. Enlarge a universal constant in

\[
\mathcal E_R=C_\chi\left[
\frac u{R^2}+\frac1R+\frac1{N^4R^4}
\right]
\tag{3}
\]

so that the established actual-state estimates give, for every spinor index \(\alpha\),

\[
\left\langle f_R^2\frac VW\right\rangle\le\mathcal E_R,
\qquad
\|[H_s,f_RU_\alpha]\|_\rho^2\le\mathcal E_R,
\qquad
\frac1N\left\langle\frac{f_R}{r}T\frac{f_R}{r}\right\rangle
\le\mathcal E_R.
\tag{4}
\]

The fixed factor sixteen needed to pass from the spinor average to an individual index is included in \(C_\chi\). The last inequality controls the full kinetic form, including every angular and gauge direction.

Use the one-particle matrix and source from [Dirac-filtered Majorana](dirac-filtered-majorana.md):

\[
P_a=a(D_X^2+a)^{-1},\qquad
S_{a,\alpha}=\frac{(P_ac_\alpha)^{\mathsf T}\psi}{\sqrt W},
\qquad U_\alpha=\frac{c_\alpha^{\mathsf T}\psi}{\sqrt W},
\qquad a>0.
\tag{5}
\]

Set

\[
B_\alpha=f_RU_\alpha,
\qquad M_\alpha=f_RS_{a,\alpha},
\qquad q=a^{-1}+R^{-2}.
\tag{6}
\]

Both operators are physical Hermitian odd contractions. The exact CAR estimates imply

\[
\boxed{
\begin{aligned}
\|M_\alpha-B_\alpha\|_\rho^2&\le\frac{\mathcal E_R}{a},\\
0\le\langle f_R^2-M_\alpha^2\rangle&\le\frac{8\mathcal E_R}{a},\\
\|[\mathcal F,M_\alpha]\|_{\rm op}&\le\frac{\sqrt a}{2}.
\end{aligned}}
\tag{7}
\]

The first two inequalities use \(\|D_Xc_\alpha\|^2=8V\); no replacement of \(D_X^2\) by color inertia is made.

## Inverse-radius kinetic residual

The Clifford estimate in [full dressed kinetic bound](dressed-majorana-kinetic.md#clifford-principal-contraction) supplies, on the physical form core,

\[
\|[T,M_\alpha]\Psi\|^2
\le C_\chi\left[
\frac qN\langle\Psi,T\Psi\rangle
+Nq^2\|\Psi\|^2
\right].
\tag{8}
\]

It also gives the directional coefficient bound

\[
\|dM_\alpha[Y]\|^2\le C_\chi q|Y|^2.
\tag{9}
\]

The radial cutoff used here differs from a cutoff expressed as a smooth function of \(W/(N^2R^2)\) only by a fixed smooth reparametrization, so the same estimates hold with changed numerical constants.

Put \(g=f_R/r\). This is a globally smooth bounded scalar function, since it vanishes near the origin. It obeys

\[
\|g\|_\infty\le r_0^{-1},
\qquad \|\nabla g\|_\infty\le C_\chi r_0^{-2}.
\tag{10}
\]

The multiplication nature of \(M_\alpha\) gives the exact double commutator

\[
[[T,M_\alpha],g]
=-\frac1N dM_\alpha[\nabla g].
\tag{11}
\]

Apply (8) to \(g\Psi\), use (9)–(11), and then sum over the actual Gibbs spectral decomposition. The result is

\[
\begin{aligned}
\|g[T,M_\alpha]\|_\rho^2
\le C_\chi\bigg[
\frac qN\langle gTg\rangle
+Nq^2\langle g^2\rangle
+\frac q{N^2}\langle|\nabla g|^2\rangle
\bigg].
\end{aligned}
\tag{12}
\]

The first term is precisely the weighted kinetic expectation controlled in (4), rather than a product of two unrelated means. Inserting (4) and (10) yields

\[
\boxed{
\left\|\frac{f_R}{r}[T,f_RS_{a,\alpha}]\right\|_\rho^2
\le C_\chi\left[
q\mathcal E_R+\frac{q^2}{R^2}
+\frac q{N^4R^4}\right].}
\tag{13}
\]

All other bosonic multiplication terms commute with \(M_\alpha\). The last line of (7) gives

\[
\|g[\mathcal F,M_\alpha]\|_\rho^2
\le\frac a4\langle g^2\rangle
\le\frac{a}{8NR^2}.
\]

Consequently the complete weighted residual satisfies

\[
\boxed{
\left\|\frac{f_R}{r}[H_s,f_RS_{a,\alpha}]\right\|_\rho^2
\le C_\chi\left[
q\mathcal E_R+\frac{q^2}{R^2}
+\frac a{NR^2}+\frac q{N^4R^4}\right].}
\tag{14}
\]

The weight in (13)–(14) is outside the commutator. These formulas do not identify it with \([T,(f_R/r)M_\alpha]\) or with \([H_s,(f_R/r)M_\alpha]\). They also do not estimate the unweighted residual by deleting the inverse radius.

This improves the available kinetic budget for the original dressed multiplication probe: it uses the logarithmic total-energy budget in \(\mathcal E_R\), and has no residual factor \(N\) multiplying its right side. Every ambient derivative and the matrix first-order term from the Clifford contraction remain included through (8).

## Thermal energy-difference representation

Let \(\mathscr H_\rho\) be the completion of bounded operators in the norm (1). At fixed positive mass the physical Hamiltonian has a discrete spectral decomposition \(H_s|n\rangle=E_n|n\rangle\), with Gibbs weights \(\rho_n\). The map \(Y\mapsto Y\rho^{1/2}\) identifies this completion with a Hilbert–Schmidt space. In this representation

\[
\|Y\|_\rho^2=\sum_{m,n}\rho_n|Y_{mn}|^2,
\qquad
(\mathcal L Y)_{mn}=(E_m-E_n)Y_{mn},
\quad \mathcal L=\operatorname{ad}_{H_s}.
\tag{15}
\]

Thus \(\mathcal L\) is self-adjoint on the domain defined by square summability after multiplication by \(E_m-E_n\). This is an operator Hilbert space for the original physical Gibbs state. It does not assume that \(Y\) commutes with \(\rho\).

The second bound in (4) says \(B_\alpha\in\operatorname{Dom}\mathcal L\), with \(\|\mathcal LB_\alpha\|_\rho\le\sqrt{\mathcal E_R}\). The first bound in (7) then gives spectral estimates for the original \(M_\alpha\), without differentiating its filter. For \(b>0\),

\[
\begin{aligned}
\|\mathbf1_{\{|\mathcal L|>b\}}M_\alpha\|_\rho
&\le\frac{\sqrt{\mathcal E_R}}b
+\sqrt{\frac{\mathcal E_R}a},\\
\|\mathbf1_{\{|\mathcal L|\le b\}}\mathcal LM_\alpha\|_\rho
&\le\sqrt{\mathcal E_R}
+b\sqrt{\frac{\mathcal E_R}a}.
\end{aligned}
\tag{16}
\]

The low-energy-difference expression is well-defined for any \(M_\alpha\in\mathscr H_\rho\), since \(\lambda\mathbf1_{\{|\lambda|\le b\}}\) is bounded. In particular, at \(b=\sqrt a\),

\[
\boxed{
\sum_{m,n}\rho_n|(M_\alpha)_{mn}|^2
\mathbf1_{\{|E_m-E_n|>\sqrt a\}}
\le\frac{4\mathcal E_R}{a},}
\tag{17}
\]

\[
\boxed{
\|\mathbf1_{\{|\mathcal L|\le\sqrt a\}}
\mathcal LM_\alpha\|_\rho^2\le4\mathcal E_R.}
\tag{18}
\]

This is a full-Hamiltonian transition-weight estimate for the original Dirac-filtered observable. It is stronger than a statement about its pointwise Yukawa commutator. The high-energy-difference tail in (17) is not weighted by \((E_m-E_n)^2\), so (17) alone is not an unweighted bound on \(\|[H_s,M_\alpha]\|_\rho\).

## Positive time filter

Define the spectral multiplier

\[
G_b=\frac{b^2}{\mathcal L^2+b^2},
\qquad
Z_\alpha=G_bM_\alpha.
\tag{19}
\]

It has the positive time-average representation

\[
Z_\alpha
=\int_{\mathbb R}\frac b2e^{-b|t|}
e^{itH_s}M_\alpha e^{-itH_s}\,dt.
\tag{20}
\]

The integral defines a bounded Hermitian odd contraction on the physical Hilbert space. It preserves the gauge constraint and fermion parity because the original Hamiltonian does. Its kernel has unit mass. Both \(H_s\) and the kernel are independent of \(\beta\), so the same observable works at every temperature in a fixed interval.

The elementary multiplier bounds are

\[
\|G_b\|\le1,\qquad
\|\mathcal LG_b\|\le\frac b2,\qquad
\left\|\frac{1-G_b}{\mathcal L}\right\|\le\frac1{2b},
\tag{21}
\]

where the quotient is assigned its continuous value zero at the origin. Split \(M_\alpha=B_\alpha+(M_\alpha-B_\alpha)\) and apply (4), (7), and (21). This proves

\[
\boxed{
\begin{aligned}
\|Z_\alpha-B_\alpha\|_\rho
&\le\sqrt{\frac{\mathcal E_R}a}
+\frac{\sqrt{\mathcal E_R}}{2b},\\
\|[H_s,Z_\alpha]\|_\rho
&\le\sqrt{\mathcal E_R}
+\frac b2\sqrt{\frac{\mathcal E_R}a}.
\end{aligned}}
\tag{22}
\]

The second statement is an unscaled estimate for the full commutator of a bounded physical observable. At \(b=\sqrt a\), its squared right side is \(9\mathcal E_R/4\).

The exterior thermal norm is retained at the stronger squared-error scale. Since \(G_b\) is a contraction on \(\mathscr H_\rho\),

\[
\begin{aligned}
0\le\langle M_\alpha^2-Z_\alpha^2\rangle
&=\|(1-G_b^2)^{1/2}M_\alpha\|_\rho^2\\
&\le\mathcal E_R\left(\frac{\sqrt2}{b}+\frac1{\sqrt a}\right)^2.
\end{aligned}
\tag{23}
\]

For the last line, use \(0\le1-G_b^2\le2\mathcal L^2/b^2\) on \(B_\alpha\) and \(\|(1-G_b^2)^{1/2}\|\le1\) on \(M_\alpha-B_\alpha\). Combining with (7), at \(b=\sqrt a\), gives

\[
\boxed{
0\le\langle f_R^2-Z_\alpha^2\rangle
\le(11+2\sqrt2)\frac{\mathcal E_R}{a}
<14\frac{\mathcal E_R}{a}.}
\tag{24}
\]

This is positivity of the expectation, not an assertion that \(f_R^2-Z_\alpha^2\) is a positive operator. The operator \(1-Z_\alpha^2\) is positive because \(Z_\alpha\) is a Hermitian contraction.

The same conclusion applies to real combinations of the sixteen probes. Indeed \(U_v=\sum_\alpha v_\alpha U_\alpha\) satisfies \(U_v^2=|v|^2\), and the coefficient filter and time filter are both linear. Increasing \(C_\chi\) by a fixed numerical factor makes the preceding estimates uniform for real unit \(v\). Therefore the real symmetric thermal Gram matrix

\[
\mathsf G_{\alpha\beta}
=\frac12\langle Z_\alpha Z_\beta+Z_\beta Z_\alpha\rangle
\]

satisfies

\[
\boxed{
0\preceq\langle f_R^2\rangle I_{16}-\mathsf G
\preceq C_\chi\frac{\mathcal E_R}{a}I_{16}.}
\tag{25}
\]

This is an approximate Clifford relation in the actual thermal mean. Pointwise Majorana linearity is retained by \(M_\alpha\), but is not claimed for the time-averaged \(Z_\alpha\).

## Resolved kinetic residual

The complete kinetic residual also has an unscaled estimate after applying the full-Hamiltonian energy filter. At fixed positive mass it belongs to \(\mathscr H_\rho\) by the existing dressed-kinetic estimate, and

\[
G_b[T,M_\alpha]
=\mathcal LG_bM_\alpha-G_b[\mathcal F,M_\alpha].
\tag{26}
\]

Use (7), (21), and (22) to obtain

\[
\boxed{
\|G_b[T,M_\alpha]\|_\rho
\le\sqrt{\mathcal E_R}
+\frac b2\sqrt{\frac{\mathcal E_R}a}
+\frac{\sqrt a}{2}.}
\tag{27}
\]

In particular,

\[
\boxed{
\|G_{\sqrt a}[T,f_RS_{a,\alpha}]\|_\rho^2
\le C_\chi(\mathcal E_R+a).}
\tag{28}
\]

This filters the full original kinetic commutator, including its second derivative and every vertical contribution. It is generally different from \([T,Z_\alpha]\). The small Yukawa term used in (26) is \(G_b[\mathcal F,M_\alpha]\); no bound on \([\mathcal F,Z_\alpha]\) is inferred by commuting \(G_b\) through \(\operatorname{ad}_{\mathcal F}\).

## Mass window and domain

On a compact positive inverse-temperature interval \(I\), the established total-energy bound gives \(u\le C_I\ell(s)\), with \(\ell(s)=\log(e/s)\). Choose

\[
R^2=s^{-\delta},\qquad a=s^\kappa,
\qquad 0<\delta<1,\qquad 0<\kappa<\frac\delta2.
\tag{29}
\]

Then

\[
\mathcal E_R\le C_{I,\chi}
\left[s^\delta\ell(s)+s^{\delta/2}\right],
\qquad
\frac{\mathcal E_R}{a}\le C_{I,\chi}
\left[s^{\delta-\kappa}\ell(s)+s^{\delta/2-\kappa}\right]
\longrightarrow0
\tag{30}
\]

uniformly in rank. For small \(s\), \(q\le2s^{-\kappa}\), so (13)–(14) give

\[
\boxed{
\left\|\frac{f_R}{r}[H_s,f_RS_{a,\alpha}]\right\|_\rho^2
\le C_{I,\chi}\left[
s^{\delta-\kappa}\ell(s)
+s^{\delta/2-\kappa}
+s^{\delta-2\kappa}
+s^{\delta+\kappa}
\right]\longrightarrow0.}
\tag{31}
\]

Faster-decaying terms from (14) have been absorbed in this displayed envelope. The same window makes (17), (24), (25), and (28) tend to zero and makes the time-averaged full commutator in (22) tend to zero. The original Dirac-filtered probe therefore concentrates its thermal transitions into energy differences \(|E_m-E_n|\le s^{\kappa/2}\). The condition \(\delta<1\) is useful for compatibility with the existing interior-source removal; the local spectral and weighted-residual estimates themselves only require \(\delta>0\) and \(\kappa<\delta/2\).

All multiplication probes and weights vanish near the origin. Start (8)–(14) with compact physical core vectors, use smooth outer cutoffs, and pass to each Gibbs eigenvector. The fixed-positive-mass polynomial and weighted first-derivative bounds from the existing kinetic analysis justify the commutators. The right side of (12) is controlled by the actual weighted form (4), which permits summation and cutoff removal. Thus the new inverse-radius estimate does not assume a factorization between the coefficient and momentum densities.

The spectral arguments require no additional coordinate derivatives: (15) defines their domains, and the bounded multipliers in (16), (19), and (21) establish the displayed thermal norms directly. The time integral (20) is a bounded-operator average on the same physical space. It changes the observable, not the Hamiltonian, regulator, or Gibbs state.

These estimates control a weighted raw residual and the bounded probe's full energy-difference distribution. The original mass-response current still contains a growing radius weight. None of (14), (22), or (28) removes that weight or evaluates its signed temperature difference.
