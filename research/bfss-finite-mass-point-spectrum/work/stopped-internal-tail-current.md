# Internal atomic observation and the remaining current scale

## Result and scope

The actual escaping packets admit a sharper internal spectral alternative. A genuinely compact internal observation can retain only the stopped point spectrum at energies in $[0,q^2]$. Every compact observation of the continuous stopped spectrum tends to zero. This conclusion uses the actual canonical charge residual and does not require the still unproved vanishing of free energy.

There is also a precise way to continue an internally escaping packet through the actual forest. After a smooth internal energy cutoff that changes the packet by a vanishing charge-graph error, the existing auxiliary frame gives a norm-preserving canonical charge-Weyl sequence on finer products. If all fixed internal compact observations vanish, its large-radius portion must undergo a nontrivial split. The stopped rank complexity decreases. Repetition ends at an internal atomic observation, possibly the zero-dimensional zero-energy factor of a fully free product.

The new statements do not close the stopped-tail current of the preceding batch. Internal refinement supplies errors measured in the internal radius. The original point-origin current uses the total radius, including the old free centers. Their ratio is unbounded on the part of configuration space where those centers are much farther away than the stopped internal coordinates. The exact new physical source below retains this distinction and the full inherited connection.

In particular, a retained internal atom may have energy below $q^2$, including zero. Its retained mass then carries positive free energy. Neither a positive compact-observation lower bound for the original packets nor the required total-radius current control is proved here.

This is a sixty-third-batch forward derivation. The new mathematical derivations are pending independent review. The exact entry was reread in full. The [total-coordinate current reduction](stopped-free-clifford-transport.md), [actual compatible escape current](stopped-compatible-escape-current.md), [weighted point-packet balance](stopped-weighted-charge-control.md), [bounded auxiliary module](stopped-common-refinement.md), [universal activity refinement](stopped-refined-transport.md), and [ordered module transport](stopped-compatible-range-transport.md) are used at their accepted scope. Only explicitly selected files in this research unit are used.

## Actual packet and internal energy

Retain the actual physical column and the hypothetical divergent weighted mass:

$$
\begin{aligned}
\eta&=F\Psi,\qquad F=HA,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad q>0,\\
X_L&=\|\sqrt{h_L(\Omega)}\eta\|^2\longrightarrow\infty,\qquad
\xi_L=\frac{\sqrt{h_L(\Omega)}\eta}{\sqrt{X_L}},\\
h_L(t)&=\frac{Lt}{L+t},\qquad
\|(T_\alpha-q\Gamma_\alpha^R)\xi_L\|\longrightarrow0 .
\end{aligned}
\tag{1}
$$

The last statement holds for all sixteen canonical charges. The actual compatible-range residual also tends to zero, as previously proved, although the first spectral argument needs only one charge.

Fix a retained canonical rank pattern. Keep its actual free coordinates, scalar labels and right multiplet as spectator factors, without changing any kernel. On this block write

$$
\mathcal H=\mathcal H_s\otimes\mathcal H_{\rm sp},\qquad
T_\alpha=S_\alpha+D_\alpha,\qquad
H_{\rm can}=H_s+H_f,\qquad
S_\alpha^2=H_s,\quad D_\alpha^2=H_f .
\tag{2}
$$

The two nonnegative Hamiltonians strongly commute. The finite rank-pattern decomposition commutes with the canonical charges, so (1) holds on each block. Its packet norm is at most one. Copies with the same canonical internal product may be included in the spectator Hilbert space; their actual scalar and phase kernels are not identified.

Since $T_\alpha$ commutes with the right involution $\Gamma_\alpha^R$, the scalar inequality $||t|-q|\le |t-q\gamma|$, $\gamma=\pm1$, gives

$$
\boxed{
r_L:=\|(\sqrt{H_{\rm can}}-q)\xi_L\|
\le\|(T_\alpha-q\Gamma_\alpha^R)\xi_L\|
\longrightarrow0,\qquad
\|\sqrt{H_{\rm can}}\xi_L\|\le q+r_L .
}
\tag{3}
$$

There is no assertion that $(H_{\rm can}-q^2)\xi_L$ tends to zero in norm.

Choose $E>q^2$ and $f\in C_c^\infty(\mathbb R)$ with $0\le f\le1$ and $f=1$ on $[0,E]$. The joint spectral calculus of $H_s,H_f$ gives the explicit bounds

$$
\boxed{
\begin{aligned}
\|(1-f(H_s))\xi_L\|
&\le\frac{r_L}{\sqrt E-q},\\
\|S_\alpha(1-f(H_s))\xi_L\|
&\le\frac{\sqrt E}{\sqrt E-q}\,r_L .
\end{aligned}}
\tag{4}
$$

For the second inequality, on $\lambda_s\ge E$, $\lambda_f\ge0$,
$\sqrt{\lambda_s}/(\sqrt{\lambda_s+\lambda_f}-q)
\le\sqrt E/(\sqrt E-q)$.
The filter is a new auxiliary smooth internal filter. It does not replace any original sharp stopped projector.

## A genuinely compact internal observation

Let $\rho_J(y)$ be a real smooth gauge-invariant multiplier supported in a fixed internal ball, with $\rho_J=1$ on $|y|\le J$. The following operators are compact on the internal Hilbert space:

$$
\boxed{
\rho_J(1+H_s)^{-1/2},\qquad
K_J:=\rho_J f(H_s),\qquad
K_{J,\alpha}:=\rho_JS_\alpha f(H_s).
}
\tag{5}
$$

To prove the first assertion, write the stopped charge as a constant-coefficient Dirac operator plus its potential. On a fixed slightly larger internal ball the potential is bounded. Applying the Dirac estimate after a cutoff bounds the local $H^1$ norm by the stopped charge graph norm. The image of $(1+H_s)^{-1/2}$ is bounded in that graph, and the compact embedding on the bounded ball proves the claim. Restriction to the physical gauge subspace preserves compactness.

The other two assertions follow by multiplying the first operator on the right by, respectively,
$(1+H_s)^{1/2}f(H_s)$ and
$(1+H_s)^{1/2}S_\alpha f(H_s)$.
Both are bounded. This also verifies compactness for the charge observation, rather than inferring it from compactness of a spatial multiplier.

After tensoring with the spectator identity, no compactness on the full product Hilbert space is asserted. Equations (4)--(5) nevertheless give

$$
\begin{aligned}
\|(\rho_J\otimes I)\xi_L-(K_J\otimes I)\xi_L\|
&\longrightarrow0,\\
\|(\rho_JS_\alpha\otimes I)\xi_L
 -(K_{J,\alpha}\otimes I)\xi_L\|
&\longrightarrow0 .
\end{aligned}
\tag{6}
$$

Thus a positive fixed-ball internal mass is equivalent, along the same subsequence, to a positive observation by an actual compact internal operator.

## Uniform disappearance of the continuous internal part

Let $P_c$ denote the continuous spectral projection of $H_s$, including both absolutely continuous and singular continuous spectrum. For any compact internal operator $K$, put

$$
\omega_K(\delta)
=\sup_{\lambda\in[-1,q^2+1]}
\|K P_c\,\mathbf1_{[\lambda-\delta,\lambda+\delta]}(H_s)\|,
\qquad 0<\delta<1 .
\tag{7}
$$

Then $\omega_K(\delta)\to0$ as $\delta\downarrow0$. Here uniformity in the interval center is essential.

For a finite-rank approximation to $K$, the square of the displayed norm is bounded by a finite sum of the spectral measures of the corresponding vectors, restricted to $P_c$. These finite measures have no atoms. Their masses on intervals of length $2\delta$ tend to zero uniformly for centers in a fixed compact interval: otherwise a convergent subsequence of centers would produce an atom at its limit. Approximation in operator norm proves the statement for $K$.

Let $\mathcal E_\delta=\mathbf1_{[q^2-\delta,q^2+\delta]}(H_{\rm can})$, where $0<\delta<\min(1,q^2/2)$. Equation (3) gives

$$
\|(1-\mathcal E_\delta)\xi_L\|
\le\frac{r_L}{d_{q,\delta}},\qquad
d_{q,\delta}
=\min\{q-\sqrt{q^2-\delta},\sqrt{q^2+\delta}-q\}>0 .
\tag{8}
$$

Resolve the spectator free Hamiltonian by its spectral theorem. On its fiber of energy $\lambda_f\ge0$, $\mathcal E_\delta$ is the internal spectral projection onto
$[q^2-\lambda_f-\delta,q^2-\lambda_f+\delta]$.
If this interval meets the nonnegative spectrum of $H_s$, its center belongs to $[-\delta,q^2]$. Thus the uniform bound in (7) applies on every nonzero fiber. Direct integration, followed by (8), proves

$$
\boxed{
\|(K P_c\otimes I)\xi_L\|
\le\omega_K(\delta)
+\frac{\|K\|}{d_{q,\delta}}\,r_L .
}
\tag{9}
$$

This proof retains all free variables and spectator multiplicities. It does not assume a product packet or select a free momentum. Taking $L\to\infty$ first and then $\delta\downarrow0$ shows that every compact internal observation of the continuous part vanishes.

## The retained atomic energy range

Let

$$
P_{\rm at}^{\le q^2}
=\mathbf1_{[0,q^2]}(H_s)P_{\rm pp}(H_s).
\tag{10}
$$

For every compact internal $K$,

$$
\boxed{
\|(K(I-P_{\rm at}^{\le q^2})\otimes I)\xi_L\|
\longrightarrow0 .
}
\tag{11}
$$

Equation (9) treats the continuous part. The component at internal energy above $q^2+\delta$ is bounded by $r_L/(\sqrt{q^2+\delta}-q)$. The remaining projection onto $(q^2,q^2+\delta]$ tends strongly to zero as $\delta\downarrow0$; multiplication on the left by compact $K$ makes this convergence hold in operator norm. This permits point energies accumulating at $q^2$ from above and uses no gap above that energy.

Combining (4)--(6) with (11) gives the actual local statements

$$
\boxed{
\begin{aligned}
\|(\rho_J(I-P_{\rm at}^{\le q^2})\otimes I)\xi_L\|
&\longrightarrow0,\\
\|(\rho_JS_\alpha(I-P_{\rm at}^{\le q^2})\otimes I)\xi_L\|
&\longrightarrow0 .
\end{aligned}}
\tag{12}
$$

In particular, if $H_s$ has no positive point energy in $(0,q^2]$, then

$$
\boxed{
\|(\rho_JS_\alpha\otimes I)\xi_L\|\longrightarrow0
\quad\text{for each fixed }J,\alpha .
}
\tag{13}
$$

Any retained local mass is then supplied only by the possible zero-energy sector. No zero state, finite-dimensional zero eigenspace or uniqueness is assumed.

A positive compact observation gives a little more than existence of some internal point spectrum. Suppose $\limsup_L\|(K\otimes I)\xi_L\|>0$. By (11), the same is true after $P_{\rm at}^{\le q^2}$. Approximate $K P_{\rm at}^{\le q^2}$ in operator norm by its restriction to a finite span of internal eigenvectors. At least one of the finitely many energies in that span then has a finite-rank internal subprojection $P_\varepsilon$ and a subsequence such that

$$
0\le\varepsilon\le q^2,\qquad
\operatorname{Ran}P_\varepsilon\subset\ker(H_s-\varepsilon),\qquad
\liminf_L\|(P_\varepsilon\otimes I)\xi_L\|^2>0 .
\tag{14}
$$

This finite-rank projection is used only to identify a retained canonical channel. It is not commuted through the physical analysis or declared to preserve its compatible range.

## Free energy of a retained lower threshold

The projection in (14) commutes with $H_{\rm can}$. Since the stopped energy is $\varepsilon$ on its image, (3) gives

$$
\boxed{
\left|
\mathfrak q_f[(P_\varepsilon\otimes I)\xi_L]
 -(q^2-\varepsilon)\|(P_\varepsilon\otimes I)\xi_L\|^2
\right|
\le 2q\,r_L+r_L^2 .
}
\tag{15}
$$

Indeed the difference is the expectation of $H_{\rm can}-q^2$ on that projected packet. Factor it into $\sqrt{H_{\rm can}}-q$ and $\sqrt{H_{\rm can}}+q$, and use (3). This is a form estimate, not a norm estimate for a second-order residual.

Thus positive retained mass at $\varepsilon<q^2$ has positive free energy. A zero-energy atom is included in this statement. If a separate current argument eventually proves $\mathfrak q_f[\xi_L]\to0$, then every retained atom furnished by (14) must instead have $\varepsilon=q^2>0$. At that point the earlier tensor-product point-spectrum argument supplies a positive point energy in a proper stopped factor. Without the current estimate, an atom below $q^2$ is an allowed outcome.

## Internal escape and an actual further refinement

There is a strict alternative at a fixed canonical rank pattern. Either some compact internal observation has positive limsup, or every compact internal observation tends to zero. In the second case, (6) implies

$$
\|( \mathbf1_{\{|y|\le J\}}\otimes I)\xi_L\|
\longrightarrow0
\qquad\text{for every fixed }J .
\tag{16}
$$

Conversely, (16) makes every compact internal observation tend to zero: compactness gives
$\|K\mathbf1_{\{|y|>J\}}\|\to0$, while the bounded-ball part vanishes. Thus this alternative is about the actual packet mass. It was not inferred from the size or sign of the current tail.

Set $v_L=f(H_s)\xi_L$. Since $f(H_s)$ commutes with every canonical charge and with the right multiplet, (1) and (4) show

$$
\boxed{
\|v_L-\xi_L\|
 +\|T(v_L-\xi_L)\|_{\rm rms}\longrightarrow0,\qquad
\|(T-q\Gamma^R)v_L\|_{\rm rms}\longrightarrow0 .
}
\tag{17}
$$

The internal escape in (16) is preserved. This smooth cutoff supplies a bounded right internal energy module for the next actual extraction.

Let $r=(R_0^2+|y|^2)^{1/2}$, and apply the accepted universal auxiliary activity construction to the internal product alone, keeping all old free centers as spectators. On an internal child of radius $r_j$ use the complete scalar stop/split pair at $r_j/(\epsilon r)$, with fixed sufficiently small $\epsilon>0$. Every active child is macroscopic relative to this internal ancestor radius. Its fixed-radius local frame, fast gate, common section, angular collar and phase are the original ones. The complete core and stop rows remain.

Denote this actual internal analysis by $G$, its canonical output charge by $T'_\alpha$, its complete new connection by $U_\alpha$, and its error by

$$
D_G=I-G^*G,\qquad
E_{G,\alpha}=(T'_\alpha+U_\alpha)G-GT_\alpha .
\tag{18}
$$

The map is independent of the old free variables and transports their Clifford grading. Consequently their free charge passes through $G$ exactly; the new canonical free charge also contains the newly released relative centers.

The bounded right-module and radial-locality arguments apply with $r$, not $\Omega$, as ancestor radius. In the notation $\mathcal R_s^{(r)}$ for the corresponding two-sided internal radial bounds, they give

$$
\boxed{
D_G f(H_s)\in\mathcal R_{3/2}^{(r)},\qquad
E_{G,\alpha}f(H_s)\in\mathcal R_{5/2}^{(r)},\qquad
U_\alpha Gf(H_s)\in\mathcal R_1^{(r)} .
}
\tag{19}
$$

These are precisely bounded internal modules with arbitrary old free spectators. Finite propagation of the internal canonical charge supplies the smooth-filter off-diagonal bound. The actual fast gates give bounded loss of squared internal radius. Thus the ordered two-sided argument applies without changing any partial integral or phase. The constants depend on the fixed $\epsilon$, ranks, filter and internal proof floor.

For any one of the operators $Jf(H_s)$ in (19), of order $s>0$, use its right-weighted variant and split the input at internal radius $A$:

$$
\|Jv_L\|
\le C\|\mathbf1_{\{r\le A\}}\xi_L\|
 +C A^{-s}\|\xi_L\| .
\tag{20}
$$

Take $L\to\infty$ and then $A\to\infty$. Equation (16) proves that all three expressions in (19), applied to $\xi_L$, tend to zero. Therefore

$$
\boxed{
\|Gv_L\|^2-\|v_L\|^2\longrightarrow0,\qquad
\|(T'_\alpha-q\Gamma_\alpha^R)Gv_L\|\longrightarrow0
\quad\text{for every }\alpha .
}
\tag{21}
$$

The norm statement uses
$\|v_L\|^2-\|Gv_L\|^2=\langle v_L,D_Gv_L\rangle$.
For the charge statement the exact equation is

$$
(T'_\alpha-q\Gamma_\alpha^R)Gv_L
=G(T_\alpha-q\Gamma_\alpha^R)v_L
 +E_{G,\alpha}v_L-U_\alpha Gv_L .
\tag{22}
$$

No incoming forcing has been discarded.

## Strict rank descent at the charge level

For a stopped rank pattern define the nonnegative integer
$\kappa=\sum_j(n_j-1)$, summing over its nontrivial internal factors. A split of rank $n$ into $n_1+n_2=n$ decreases $\kappa$ by one.

Choose $\epsilon$ so that $4m\epsilon^2<1$, where $m$ is an upper bound for the number of current internal factors. A row on which no nontrivial split occurs has each child either in its activity stop region $r_j\le2\epsilon r$ or in the bounded original local core. Consequently

$$
r^2\le C_{m}R_0^2+4m\epsilon^2r^2
\qquad\text{on every no-split row}.
\tag{23}
$$

Such rows have bounded internal radius. Their norm on $v_L$ tends to zero by (16). Thus the asymptotically retained part of $Gv_L$ has strictly lower stopped rank complexity.

At fixed rank there are only finitely many rank patterns. If the original block has positive asymptotic norm, one may pass to a finer pattern with positive asymptotic norm and normalize it. Equations (21)--(22) remain charge-Weyl statements. Apply the compact-observation alternative afresh there; if it again gives internal escape, repeat the actual internal refinement and the harmless smooth energy cutoff.

After at most the original value of $\kappa$ such steps, this process reaches a positive compact internal observation or a product with no nontrivial stopped coordinate. In the latter case the internal Hilbert factor is finite-dimensional, its Hamiltonian is zero, and its identity is a compact internal observation. The retained energy $q^2$ is then free energy.

This is a finite descent of actual canonical packets. It gives no contradiction: a fully free charge-Weyl packet at positive energy is compatible with continuous spectrum. The cutoffs in (17) and the successive analyses have not been shown to transport the growing point-origin current with a uniform remainder.

## Exact physical source and the two radial scales

To identify the missing step without replacing the original connection, also consider the unfiltered physical composition $F'=GF$. Keep

$$
\begin{aligned}
B_\alpha&=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,\qquad
E_\alpha=(T_\alpha+B_\alpha)F-FQ_\alpha,\\
B'_\alpha&=U_\alpha+GB_\alpha G^*,\qquad
\Pi'=F'a^2F'^*=G\Pi G^* .
\end{aligned}
\tag{24}
$$

Its exact source is

$$
\boxed{
E'_\alpha
=(T'_\alpha+B'_\alpha)F'-F'Q_\alpha
=E_{G,\alpha}F+GE_\alpha-GB_\alpha D_GF .
}
\tag{25}
$$

The last term is the actual nonisometric inherited-source correction. In particular $GB_\alpha G^*$ contains the full $GHB_{0,\alpha}H^*G^*$, including its mixed kernels. Neither a diagonal compression nor a sharp-band replacement is made.

Equations (19)--(22) control an internal energy-filtered canonical packet. Equation (25) is a separate exact identity for the original physical column. Passing between those assertions requires estimates in their displayed order; norm or charge-graph closeness of packets alone does not bound a current whose coefficients grow quadratically in the total radius.

Even at the level of the local module estimates, the available orders are
$r^{-1}$ for the new connection and $r^{-5/2}$ for its forward error. The original current uses $\Omega=(R^2+|y|^2+|z|^2)^{1/2}$. The ratios

$$
\frac{\Omega}{r},\qquad
\frac{\Omega^{5/2}}{r^{5/2}}
\tag{26}
$$

are unbounded when the old free center radius is much larger than the internal radius. Internal escape allows precisely this region. Thus (19) cannot be read as the total-radius bounds needed to repeat the preceding point-origin current argument. The inherited correction in (25) also retains both scales rather than automatically becoming a total five-halves source.

The newly released free-center marking must be included in $T'$ and its positive virial. It is not obtained by preserving only the old spectator free charge in (22). A successful current descent must estimate the complete new connection current and the term $GBD_GF$ with those new markings, while controlling the two scales in (26).

## Remaining tail criterion

The preceding batch leaves, for each fixed $J$, the actual identity

$$
\mathcal P_L(C_{{\rm f},L})
=-\mathcal P_L((1-\chi_J)Y_L)+O(C_J\|\Psi\|^2),
\qquad
Y_L=h_L(\Omega)C_{\rm stop}
 +(h_L(\Omega)-h_L(\zeta))C_{\rm free}.
\tag{27}
$$

The tail pairing retains its previously defined weak meaning. The present compact-observation theorem does not bound that derivative pairing by the packet mass in the same tail. The finite charge-level descent likewise does not prove
$\mathcal P_L(C_{{\rm f},L})=o(X_L)$.

The original source $M_I^{1/2}P(s-B_0\chi)+[T_I,M_I^{1/2}]P\chi$, with the full $\chi$, remains. The original angular orders $P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$ are unchanged. None of the new internal filters is moved through those expressions.

The unconditional advance is the compact internal atomic-observation theorem (9)--(14), its lower-threshold free-energy balance (15), and the actual finite internal refinement at the canonical charge level (19)--(23). The outstanding task is to transport the point-origin current through that refinement with sufficient control of both radial scales, or to prove the required current bound and a positive compact observation directly on the original family. The finite-mass accumulation question remains open.

## Sixty-fourth-batch continuation

The sixty-fourth-batch continuation controls the old free-center current through a weak physical Gram-defect identity and complete adjustable internal column. The new free principal current remains open. See the [new derivation](stopped-two-scale-current.md).
