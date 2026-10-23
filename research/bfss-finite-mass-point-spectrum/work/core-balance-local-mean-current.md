# The actual local balance mean as a covariance current

Batch 85 continuation: the [mean-observation energy calculation](core-balance-mean-gradient-energy.md) pays the exact $h$-scale cost of sorting the required rough mean into natural-scale scalar bins, and gives an actual mean-tail bound under the established fourth-balance-moment premise. This cost cannot be omitted when retaining $q_L=o(h)$, but is not a universal heat barrier. The [current-transport theorem](core-balance-current-transport.md) adds the necessary graph coefficient $192$ and retains the full current in its cumulant identity. No competing sharp upper coefficient, small actual current fluctuation or well avoidance has been proved.

The complete charge equation controls the conditional balance mean in a negative Sobolev norm, with respect to the actual bosonic density. It does not directly control that mean in $L^2$. The missing part can be located quantitatively: at energy $o(h)$, every component below weighted spatial frequency $o(h^{-1})$ has mean-square $o(h)$.

Combining this identity with [the conditional Gaussian defect](core-balance-gaussian-defect.md) gives a necessary property of any low-energy well source whose connected fourth-moment defect is $o(h)$. Its conditional balance mean must have a nonzero component at weighted frequency of order $h^{-1}$, and its weighted gradient energy is at least $32(7-2\sqrt6)+o(1)$. A separate exact radial test relates this mean to the actual radial variance and normal-spin polarization.

These are actual-source constraints. The weighted operator below is defined by the source's own density and is used only to analyze its scalar conditional mean. It is not a new linear observation on the original source row, and it is not assigned a BFSS energy or a state count. The results do not prove that the unsmoothed mean-square is $o(h)$ or that the actual source avoids the scalar well. This batch-84 derivation awaits independent review.

## Actual charge and conditional density

Use the complete native physical charge system and full fermion module

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad n=9d,\qquad
L=-h^2\Delta+2\Phi+2U,\qquad B=\Phi+2U,\\
Q_\alpha=-ih\sum_{j=1}^{n}c(E_j e_\alpha)\partial_j+P_\alpha,
\qquad P_\alpha=c(sb(y)e_\alpha),\qquad
P_\alpha^2=2UI,\\
\|Q_\alpha\Psi\|^2=q_L[\Psi],\qquad
\{Q_\alpha,P_\alpha\}=2B
\quad\text{on the physical input}.
\end{gathered}
\tag{1}
$$

The matrices $E_j$ are the constant Cartesian Clifford coefficient maps. For every real coordinate vector $z$, $c(E(z)e_\alpha)^2=|z|^2I$. Let $\Psi$ be a normalized physical form input on a bounded native region where $U\le U_+$. An unchanged environment may be included when the native factor actually satisfies these physical charge identities. Mixed source covariance may be purified in that environment; no diagonalization or removal of its correlations is required.

Retain the actual bosonic density, conditional fermion state and local balance mean

$$
p(y)=\|\Psi(y)\|^2,\qquad
\sigma_y=\frac{\operatorname{Tr}_{\mathcal R}|\Psi(y)\rangle\langle\Psi(y)|}{p(y)},
\qquad
\mathfrak m(y)=\operatorname{Tr}\sigma_y B(y),
\qquad
\mathcal M=\int p\,\mathfrak m^2,
\qquad e=q_L[\Psi],\quad u=\int pU.
\tag{2}
$$

Values on $p=0$ are immaterial. The scalar $\mathfrak m$ and density $p$ are gauge invariant. The covariance of $\sigma_y$ need not be thermal, quasifree or close to any reference state.

## Exact local Ward identity

The all-sixteen current multiplier and its actual conditional expectation are

$$
\mathcal V_j(y)=\frac{i}{16}\sum_{\alpha=1}^{16}
c(E_j e_\alpha)P_\alpha(y),
\qquad
j_j(y)=\langle\Psi(y),\mathcal V_j(y)\Psi(y)\rangle,
\qquad v_j(y)=j_j(y)/p(y).
\tag{3}
$$

Each $\mathcal V_j$ is Hermitian after the sum. Indeed $\sum_\alpha\{c(E_j e_\alpha),P_\alpha\}=2s\operatorname{Tr}(E_j^Tb)=0$, by the trace of one spatial gamma matrix against the two-gamma potential coefficient. Thus the summed product before multiplication by $i$ is skew-Hermitian. These are quadratic fermion multipliers, so $v(y)$ depends only on the actual conditional one-particle covariance.

Define the charge remainder, as a scalar in $L^2(p)$, by

$$
\mathfrak r_Q(y)=
\frac1{16p(y)}\sum_{\alpha=1}^{16}
\operatorname{Re}\langle Q_\alpha\Psi(y),P_\alpha\Psi(y)\rangle.
\tag{4}
$$

For every real smooth compact gauge-invariant scalar test $f$, the product rule $[Q_\alpha,f]=-ihc(E(\nabla f)e_\alpha)$ and (1) give

$$
\boxed{\quad
\int pf\mathfrak m
=\int pf\mathfrak r_Q+\frac h2\int\nabla f\cdot j.
\quad}
\qquad
p\mathfrak m=p\mathfrak r_Q-\frac h2\operatorname{div}j
\quad\text{in weak form}.
\tag{5}
$$

To verify the factor, pair $\{Q_\alpha,fP_\alpha\}=2fB-ihc(E(\nabla f)e_\alpha)P_\alpha$ with the actual input, sum the labels and divide by thirty-two. No derivative of $B\Psi$ or of a conditional density is estimated in this argument. Fixed-rank form approximation proves the same weak identity for actual form inputs and native scalar observations with the required boundary buffer.

Two rank-uniform bounds accompany (5):

$$
\boxed{\quad
|v(y)|\le\sqrt{2U(y)},\qquad
\|v\|_{L^2(p)}^2\le2u,
\qquad
\|\mathfrak r_Q\|_{L^2(p)}^2
\le\frac1{16}\sum_\alpha\int2U\,|Q_\alpha\Psi|^2
\le2U_+e.
\quad}
\tag{6}
$$

For the first bound test $v$ against a real unit vector $z$, then use Cauchy–Schwarz on the sixteen pairs $c(E(z)e_\alpha)\Psi$, $P_\alpha\Psi$. Their squared norms are respectively $p$ and $2Up$. The same row Cauchy–Schwarz proves the remainder bound. In particular $e=o(h)$ gives $\mathfrak r_Q=o(\sqrt h)$ in the actual weighted $L^2$ norm.

The coefficients have a large exact contracted derivative, despite their bounded directional norm:

$$
\boxed{\qquad
\sum_j\partial_j\mathcal V_j=-\frac{2}{h}\Phi.
\qquad}
\tag{7}
$$

Indeed sum $\{Q_\alpha,P_\alpha\}=2B$. The first-order term cancels because the summed scalar anticommutator above is zero. The remaining identity is $-ih\sum_{j,\alpha}c(E_j e_\alpha)\partial_jP_\alpha=32\Phi$, which is exactly (7). Thus a bound on $v$ does not imply that its divergence is small. Where the conditional state and density can be differentiated, (5) equivalently gives

$$
\frac h2\left[
 v\cdot\nabla\log p
+\sum_j\operatorname{Tr}\bigl((\partial_j\sigma_y)\mathcal V_j\bigr)
\right]
=\mathfrak r_Q-2U.
\tag{8}
$$

This last formula is only a differential interpretation of (5); the weak result does not require those derivatives to exist. The density score and the change of the conditional covariance both remain.

## Weighted negative-norm control

Work in the real scalar Hilbert space $L^2(p)$, restricted to gauge-invariant functions when necessary. Let $D_p$ be the closed weighted gradient with quadratic form $\int p|\nabla f|^2$, and write

$$
\mathcal A_p=D_p^*D_p\ge0,
\qquad
\mathfrak m=\mathfrak r_Q+\frac h2D_p^*v.
\tag{9}
$$

The second equality is (5). It implies membership of the displayed current in the required adjoint domain whenever $\mathfrak m,\mathfrak r_Q\in L^2(p)$; these hold on the bounded native cap. The bounded scalar product rule also permits bounded smooth tests, including constants: compact input support or the actual Dirichlet trace removes the boundary pairing. Use the closure of these tests for the weighted form, with its natural zero-flux realization, so constants are retained and no boundary flux is added.

For actual smooth spectral inputs and their continuous scalar observations at fixed rank, $p$ is continuous and the gradient form is closable: on every compact subset of the open set $\{p>0\}$ the weight is bounded below, which proves the standard gradient closability test. Closure over the actual support gives the realization used here. If one starts only with an arbitrary form vector without this regularity, the weak dual estimate (10) below remains valid on its test space; the spectral conclusions use an available closed weighted-gradient realization. No uniform regularity constant in rank is assumed.

Polar decomposition of $D_p$ gives the exact negative-norm estimate

$$
\boxed{\quad
\|\mathcal A_p^{-1/2}(\mathfrak m-\mathfrak r_Q)\|_{L^2(p)}
\le\frac h2\|v\|_{L^2(p)}
\le h\sqrt{u/2}.
\quad}
\tag{10}
$$

The inverse is taken on the orthogonal complement of the kernel. All zero modes are retained through $\mathbf1_{\{0\}}(\mathcal A_p)\mathfrak m =\mathbf1_{\{0\}}(\mathcal A_p)\mathfrak r_Q$. Equivalently, (10) is the bound $|\langle f,\mathfrak m-\mathfrak r_Q\rangle_p| \le h\sqrt{u/2}\,\|D_pf\|_p$. It is not an $L^2$ upper bound on the unsmoothed mean.

For the source-dependent scalar spectral projector $P_\Lambda=\mathbf1_{[0,\Lambda]}(\mathcal A_p)$, equations (6) and (10) prove

$$
\boxed{\qquad
\|P_\Lambda\mathfrak m\|_p
\le\sqrt{2U_+e}+h\sqrt{u\Lambda/2}.
\qquad}
\tag{11}
$$

Consequently, for actual source sequences with bounded $u,U_+$,

$$
e=o(h),\qquad h\Lambda_h\longrightarrow0
\quad\Longrightarrow\quad
\|P_{\Lambda_h}\mathfrak m\|_p^2=o(h).
\tag{12}
$$

There is also a smoothing formulation:

$$
\boxed{\qquad
\|e^{-t\mathcal A_p/2}\mathfrak m\|_p
\le\sqrt{2U_+e}+h\sqrt{\frac{u}{2\mathrm e\,t}},
\qquad t>0.
\qquad}
\tag{13}
$$

Here $\mathrm e$ is Euler's number. The bound follows from $\sup_{\lambda\ge0}\sqrt\lambda e^{-t\lambda/2}=1/\sqrt{\mathrm e t}$. Thus $t/h\to\infty$ removes the mean at the $\sqrt h$ scale under $e=o(h)$. The spectral and smoothing operations act only in this scalar analysis space and do not modify the original BFSS source.

## A necessary mean roughness

Retain the actual Wick-defect notation of the preceding batch:

$$
\mathcal W=\int p\left[
\operatorname{Var}_{\sigma_y}(\Phi)
-V_{\rm qf}(C_y,J_y)\right],
\qquad
k_0:=8\sqrt6-8>0.
\tag{14}
$$

Suppose a normalized actual source is supported in a shrinking version of the scalar well, with its localization costs paid, and satisfies $r^2\to3$, $U\to4$, $e=o(h)$ and $\|B\Psi\|^2=O(h)$. The proved conditional-moment inequality gives $\liminf(\mathcal M+\mathcal W)/h\ge k_0$. If its actual connected defect also obeys $\mathcal W\le o(h)$, then (12) implies

$$
\boxed{\qquad
\liminf\frac1h
\|(I-P_{\Lambda_h})\mathfrak m\|_p^2\ge k_0,
\qquad h\Lambda_h\to0.
\qquad}
\tag{15}
$$

A fixed scaled frequency has an explicit version. For every $c>0$, (11) and $u\to4$ give

$$
\boxed{\qquad
\liminf\frac1h
\|\mathbf1_{(c/h,\infty)}(\mathcal A_p)\mathfrak m\|_p^2
\ge(k_0-2c)_+.
\qquad}
\tag{16}
$$

In particular, at least $k_0h/2+o(h)$ of the conditional mean-square lies above $k_0/(4h)$. These frequencies refer to the actual weighted gradient, not to a substituted Euclidean Fourier or Gaussian measure. The result gives a necessary oscillation of the actual conditional mean, rather than assuming that mean is negligible.

There is a related weighted gradient bound. If $\mathfrak m$ belongs to the weighted form domain, put $\mathcal D_m=\int p|\nabla\mathfrak m|^2$. Testing (5) with $\mathfrak m$ and using (6) yields

$$
\mathcal M
\le\sqrt{2U_+e}\sqrt{\mathcal M}
+h\sqrt{u/2}\sqrt{\mathcal D_m},
\qquad
\boxed{\quad
\mathcal D_m\ge\frac{2}{u h^2}
\left(\mathcal M-\sqrt{2U_+e\mathcal M}\right)_+^2.
\quad}
\tag{17}
$$

For the well sequence used in (15), $\mathcal M/h$ is bounded above by the actual balance coefficient and bounded below by $k_0+o(1)$. Therefore

$$
\boxed{\qquad
\liminf\mathcal D_m
\ge\frac{k_0^2}{2}
=32(7-2\sqrt6)>0.
\qquad}
\tag{18}
$$

If the mean has no finite weighted gradient energy, this roughness requirement is already met in the extended sense. The conclusion applies to arbitrary actual states with small connected defect, including conditional quasifree states. It does not assert that the existing source equations make $\mathcal D_m$ small.

## Radial covariance of the local mean

The same current retains the actual normal-spin observable. With $R_\alpha=c(E(y)e_\alpha)$ and $\overline C=(1/16)\sum_\alpha iR_\alpha P_\alpha$,

$$
y\cdot v(y)=\operatorname{Tr}\sigma_y\overline C(y),
\qquad c_\Psi=\langle\Psi,\overline C\Psi\rangle,
\qquad V_r=\int p(r^2-\langle r^2\rangle)^2.
\tag{19}
$$

Use the scalar test $f=r^2-\langle r^2\rangle$, with a buffer equal to one on the actual support. Equation (5) becomes

$$
\langle\mathfrak m,f\rangle_p
=\langle\mathfrak r_Q,f\rangle_p+h c_\Psi,
\qquad
\boxed{\quad
h c_\Psi
\le\left(\sqrt{\mathcal M}+\sqrt{2U_+e}\right)\sqrt{V_r}.
\quad}
\tag{20}
$$

This bound is useful when the retained spin expectation is positive. The signed estimate in [the physical uncertainty note](core-balance-graph-uncertainty.md#finite-uncertainty) supplies that sign in a low-energy well sequence with a finite positive actual balance coefficient. Namely, if $\|B\Psi\|^2/h\le C_B$, then

$$
\boxed{\qquad
\liminf c_\Psi\ge\frac{96}{C_B}>0.
\qquad}
\tag{21}
$$

To see this directly, use its exact bound $|6u+\langle B\rangle|\le(\sqrt{A+6c_\Psi}+\sqrt A)\|B\Psi\|/\sqrt h$, where $A\le\rho^2e/h\to0$, while $u\to4$ and $\langle B\rangle\to0$. The resulting $24\le\sqrt{6c_\Psi C_B}+o(1)$ proves (21). The coefficient $C_B$ remains the actual available upper coefficient; it is not assumed small.

Equations (20)–(21) give a further necessary alternative:

$$
\boxed{\qquad
\mathcal M=o(h),\quad e=o(h),\quad\|B\Psi\|^2/h\le C_B<\infty
\quad\Longrightarrow\quad V_r/h\longrightarrow\infty
\qquad}
\tag{22}
$$

on the same well sequence. If instead $V_r\le C_rh$, then the finite inequality (20) forces a positive conditional mean-square coefficient, at least $(96/C_B)^2/C_r$ in the limit. No $O(h)$ radial-variance bound for the actual source is assumed here. The scalar Gaussian trial used to exhibit the negative scalar well does not supply that bound for a physical source.

## Domain and remaining control

The local identities first hold for compact smooth physical inputs and real gauge-invariant tests. At fixed rank, the actual coefficient multipliers and their derivatives are bounded on the native cap, so form approximation gives (5)–(6) without a rank-uniform graph estimate. The closed weighted-gradient statements use the actual density and the realization specified after (9). Scalar well observations retain their normalization, energy and first-derivative costs from the previous source construction. A nonzero captured component must be proved before any normalized conclusion is applied to it.

This work controls the coarse part of the conditional mean and identifies two exact requirements on its remaining part: weighted spatial roughness when the connected fourth moment is small, and radial width when the mean-square itself is small. It leaves the full conditional mean-square, the connected fourth moment and actual well capture unresolved. The companion [fourth-moment current](core-balance-fourth-moment-current.md) retains the angular matrix current appearing in the actual balance variance. Neither current is removed using only $\|B\Psi\|=O(\sqrt h)$ or a small global mean.

The own-unit entry was reread in full. Accepted inputs are the original actual charge identities, complete scalar product rule, batch-83 finite balance uncertainty and conditional Wick-defect theorem. The local current, weighted negative-norm estimate, spectral and gradient consequences, and radial covariance identity are derived here. No other unit, forum, `AGENTS2.md`, shared metadata, old-note edit or commit is part of this work. The increasing-rank finite-mass point-spectrum question remains unresolved.
