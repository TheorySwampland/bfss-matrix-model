# Core capture of a bounded radial Ward probe

## Result and scope

A quadratically saturated radial probe produces an actual atom-free Ward source whose analyzed image stays in the original root core, up to a uniform smooth-filter tail. The complete corrected filter gives the same core response. The proof uses exact local agreement before the charge evolution reaches the root cutoff; it requires neither the large weighted-coordinate transport floor nor a global reducing property of the core.

This gives a concrete limitation of bounded-probe regularization. An order-one source would require a probe radius at least of order $1/(\delta q)$. Probes inside the accepted natural small-ball scale have exponentially small source. Even a larger probe with $1/(\delta q)\ll L\ll R$ is still captured by the untouched physical core at extraction floor $R$. No exterior source lower bound is obtained.

Let $\Psi$ be an actual normalized primitive point multiplet at rank $N$:

$$
H_N\Psi=q^2\Psi,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
q>0,\qquad \|\Psi\|_{\rm col}=1.
\tag{1}
$$

Let $F_R$ be the original complete forest with its stopped root-core branch, $\iota_0$ the isometric embedding of the original physical Hilbert space into that branch, and $J_0=\iota_0^*$, $J_{\rm ext}=I-\iota_0\iota_0^*$ the corresponding coefficient projections, with the usual identification of the core component. Keep the full correction

$$
D_\alpha=T_\alpha+B_\alpha,
\qquad \eta=F_R\Psi.
\tag{2}
$$

Every common diagonal, scalar geometric row, inherited mixed kernel and contraction-defect feedback remains in $B_\alpha$. Take an admissible all-form floor $R\ge CN^{27/2}$ and a probe radius satisfying

$$
2L<r_*(N,R):=\sqrt{R^2-4(N-1)},
\qquad d=R-2L>0.
\tag{3}
$$

For instance $L\le R/4$ satisfies this condition once the harmless floor constant is large enough.

## The complete bounded probe

Choose once and for all a real smooth radial profile $h$ with

$$
h(t)=t^2/2\quad(0\le t\le1),\qquad
h(t)=h_\infty\quad(t\ge2),
\qquad
\|h\|_\infty+\|h'\|_\infty<\infty.
$$

The origin is smooth because of its quadratic form there. Put

$$
f_L(X)=L^2h(r/L),\qquad
C_{f,\alpha}=c_\alpha(df_L),\qquad
\mathsf B_f=\operatorname{av}_\alpha[Q_\alpha,[Q_\alpha,f_L]],
\qquad
V_f^{\rm ph}=\operatorname{av}_\alpha C_{f,\alpha}\Psi\Gamma_\alpha.
\tag{4}
$$

Then $\|f_L\|\le C_hL^2$, $\|C_{f,\alpha}\|\le C_hL$, and $C_{f,\alpha}$ is supported on $r\le2L$. In particular,

$$
\|V_f^{\rm ph}\|\le C_hL\mu_L,
\qquad
\mu_L=\|\mathbf1_{\{r\le2L\}}\Psi\|_{\rm col}\le1.
\tag{5}
$$

The radial derivative term in $\mathsf B_f$ is essential. If $g_L(r)=f_L'(r)/r$, smoothly extended at zero, and $\mathsf B=i\operatorname{av}_\alpha[C_\alpha,Q_\alpha]$ is the original angular Ward operator, the exact scalar product rule gives

$$
\boxed{
C_{f,\alpha}=g_LC_\alpha,
\qquad
\mathsf B_f=g_L\mathsf B-\frac12r g_L'(r).
}
\tag{6}
$$

Thus this observable is the complete double commutator, not merely the localized angular term $g_L\mathsf B$. The annular scalar term in (6) cancels the localized atom identified in [the angular-flux calculation](point-resonant-angular-flux.md#the-exact-derivative-term-created-by-localization).

Use the actual physical simultaneous polarization $P^{\rm ph}$ and the full physical energy atom $P_E=\mathbf1_{\{q^2\}}(H_N)$. Define

$$
\begin{aligned}
\mathcal L^{\rm ph}
&=\frac{\sqrt{H_N}+q}{3q}
\chi_\delta(H_N/q^2)P^{\rm ph},\\
S^{\rm ph}&=(\sqrt{H_N}-q)\mathcal L^{\rm ph},\qquad
X_f=\mathcal L^{\rm ph}\mathsf B_f\Psi,
\qquad 0<\delta\le1/4.
\end{aligned}
\tag{7}
$$

Here $\chi_\delta(t)=\chi((t-1)/\delta)$ uses the fixed smooth profile supported in $|t-1|<2\delta$. The source $X_f$ is the charge-normalized probe counterpart of the original Ward source.

Set $\mathcal D_\alpha=Q_\alpha-q\mathsf R_\alpha$, where $\mathsf R_\alpha U=U\Gamma_\alpha$. The point equation and scalar symbol give $\mathcal D_\alpha(f_L\Psi)=-iC_{f,\alpha}\Psi$. Hence the exact identities are

$$
\boxed{
\begin{aligned}
P^{\rm ph}\mathsf B_f\Psi
&=(\sqrt{H_N}-q)^2P^{\rm ph}f_L\Psi,\\
X_f&=-iS^{\rm ph}V_f^{\rm ph},\qquad
P_EX_f=0.
\end{aligned}
}
\tag{8}
$$

All multiplicities in $P_E$ are included. The vector $\mathsf B_f\Psi$ itself may have other charge-sign sectors at that energy; the cancellation in (8) is for the complete resonant source. Primitive regularity gives its strong meaning; the same filtered identities also follow from finite-energy compression of the double-commutator form. Boundedness of $f_L$ is not a claim that $\mathsf B_f$ is bounded on the entire Hilbert space.

Since a constant multiple of $\Psi$ is annihilated by the squared factor in (8), one may replace $f_L$ there by $f_L-h_\infty L^2$, which is supported on $r\le2L$. Equations (5) and (8) prove the rank-independent bound

$$
\boxed{
\|X_f\|
\le C_h\min\{\delta qL,\ \delta^2q^2L^2\}\,\mu_L.
}
\tag{9}
$$

Thus a positive order-one lower bound for this normalized source would require $\delta qL$ bounded below. The estimate supplies no such lower bound.

## What is exact in the root core

Write the first scalar column as $V=(a_0,a_\beta)_\beta$, where $a_0=1$ and every $a_\beta=0$ on $r<R$. On that plateau all their derivatives vanish. The first core extraction is the identity, its common diagonal is zero, and its scalar geometric connection has the form $\Gamma(LV^*+VL^*)\Gamma^*$ with $L_\alpha=[Q_\alpha,V]$. Its entire column from a core vector supported in $r<R$ is therefore zero.

Every later operation acts as the identity on this stopped root-core branch. Its new local insertion has zero column there, and inherited compression preserves the preceding zero column. Thus the complete correction obeys

$$
\boxed{
B_\alpha\iota_0 u=0,
\qquad
D_\alpha\iota_0u=\iota_0Q_\alpha u,
\qquad
\operatorname{supp}u\subset\{r<R\}.
}
\tag{10}
$$

The charge identity is understood on its ordinary physical domain and then through the bounded coupling formula. Self-adjointness also removes the reverse coupling to such localized core vectors. Outside this plateau the actual core/exterior kernels can be nonzero. The root core is not claimed to be a globally reducing subspace of $D_\alpha$.

The analysis itself has the exact local identity $F_Ru=\iota_0u$ for $r<R$. Every exterior output arises from a root input with $r\ge R$; subsequent original gates remove at most $4(N-1)$ from the squared total radius. Therefore every actual exterior analysis kernel has output radius at least $r_*(N,R)$. Condition (3) implies the exact coordinate-probe relation

$$
\boxed{
C_{f,\alpha}^{\rm can}F_R
=F_RC_{f,\alpha}^{\rm ph}
=\iota_0C_{f,\alpha}^{\rm ph},
\qquad
V_f^{\rm can}:=\operatorname{av}_\alpha
C_{f,\alpha}^{\rm can}\eta\Gamma_\alpha
=\iota_0V_f^{\rm ph}.
}
\tag{11}
$$

This is a statement about the actual analysis and its root core. It is not obtained by discarding an exterior row or by declaring the ambient corrected charges to have a Clifford algebra.

## Finite propagation before the boundary

Each physical charge has the rank-independent scalar symbol bound

$$
\|[Q_\alpha,a]\|\le\frac1{\sqrt2}\|da\|_\infty.
\tag{12}
$$

Its charge evolution therefore propagates radial support at speed at most $v_0=1/\sqrt2$. This follows directly by differentiating the norm outside a moving radial cutoff: the zero-order matrix potential commutes with that cutoff, and the principal-symbol flux is bounded by $v_0$ times its gradient. Compact-core approximation and unitarity extend the result to $L^2$ input. Gauge-invariant radial cutoffs preserve the physical space throughout.

The same finite-speed statement is not assumed for the globally nonlocal corrected connection. Instead, the ordinary self-adjoint domains give the bounded intertwining relation $D_\alpha\iota_0-\iota_0Q_\alpha=B_\alpha\iota_0$. Duhamel's formula and (10) show that, for $u$ supported on $r\le2L$,

$$
\boxed{
e^{itD_\alpha}\iota_0u
=\iota_0e^{itQ_\alpha}u
\quad\hbox{whenever }v_0|t|<R-2L.
}
\tag{13}
$$

Indeed the physical vector in the Duhamel integrand has not reached the support of the root-core coupling. This proves equality of the actual evolutions until the boundary is reached, while retaining all connection terms outside it.

The argument iterates for any ordered list of charge evolutions. If their physical times are $t_0/q,\ldots,t_{16}/q$, equality holds whenever

$$
v_0\sum_{k=0}^{16}|t_k|<q(R-2L).
\tag{14}
$$

Right Clifford matrices preserve spatial support and stay in their original positions. No two corrected charge factors are commuted.

## Uniform-width tail of the ordered source

Use the actual ordered symbol from [regularized source transport](point-regularized-source-transport.md#ordered-symbol-and-first-variation):

$$
\begin{gathered}
u_\delta(t)=\frac{t^2-1}{3}
\chi\left(\frac{t^2-1}{\delta}\right),\qquad
v(t)=\vartheta(t^2),\qquad
w(t)=\operatorname{sgn}(t)\vartheta(t^2),\\
K_\alpha(A_\alpha)
=\frac12\left[v(A_\alpha/q)+w(A_\alpha/q)\mathsf R_\alpha\right],\\
\mathscr S_{q,\delta}(A)
=q\,u_\delta(A_1/q)K_1(A_1)\cdots K_{16}(A_{16}),\\
S^{\rm ph}=\mathscr S_{q,\delta}(Q),\qquad
S_D=\mathscr S_{q,\delta}(D).
\end{gathered}
\tag{15}
$$

The fixed smooth $\vartheta$ is supported away from zero and equals one on the source shell. In $S_D$, (15) means only the indicated bounded ordered product. It is not a simultaneous projection.

For each fixed nonnegative integer $m$, rescaling the two support intervals around $\pm1$ gives

$$
\int |t|^m|\widehat u_\delta(t)|\,dt
\le C_m\delta^{1-m}.
\tag{16}
$$

The corresponding moments of $v,w$ are fixed. Expand the finite sums in the sixteen $K_\alpha$ factors and Fourier expand each resulting word. Let $\tau=\sum_{k=0}^{16}|t_k|$ and let $d\nu_\delta$ denote the sum of the absolute Fourier product measures, including the fixed factors $1/2$ and Fourier normalization. Equation (16) implies

$$
\int(1+\delta\tau)^m\,d\nu_\delta\le C_m\delta.
\tag{17}
$$

For $\tau<q d/v_0$, the physical word stays in $r<R$, its analysis is exactly its root-core embedding, and the corrected word agrees with that embedding by (14). On the complementary Fourier times all factors are bounded by unitarity, irrespective of rank or of the size of the connection. Markov's tail bound in (17), together with (5), therefore gives

$$
\boxed{
\begin{aligned}
\|(F_R-\iota_0)X_f\|&\le\varepsilon_m,\\
\|S_DV_f^{\rm can}-\iota_0S^{\rm ph}V_f^{\rm ph}\|
&\le\varepsilon_m,\\
\varepsilon_m
&=C_m\delta qL\mu_L
\left[1+\delta q(R-2L)\right]^{-m}.
\end{aligned}
}
\tag{18}
$$

The constants depend on the fixed scalar profiles and $m$, not on $N,R,q,L,\delta$. This is the sharper width dependence; it does not replace a shrinking-width constant by an unspecified fixed-width bound.

The second estimate in (18) retains the whole corrected product. In particular it neither drops the first connection response nor replaces $i\operatorname{av}C_fB$ by a commutator half. If this covariant source is expanded into canonical angular terms, the symmetric coordinate-connection contribution and the nonlocal $[B,f_L]$ term must still be retained wherever that expansion requires them. The local evolution proof controls their complete combination instead.

## Actual core capture and the whole atom

The same physical Fourier tail bounds $\|\mathbf1_{\{r\ge R\}}X_f\|$ by $\varepsilon_m$. The original root-core component is exactly $J_0F_RX_f=a_0X_f$, with $a_0=1$ on $r<R$ and $0\le a_0\le1$. Therefore

$$
\boxed{
\begin{aligned}
\|J_{\rm ext}F_RX_f\|&\le\varepsilon_m,\\
\|J_0F_RX_f-X_f\|&\le\varepsilon_m,\\
0\le\|X_f\|^2-\|J_0F_RX_f\|^2&\le\varepsilon_m^2,\\
\|F_RX_f+iS_DV_f^{\rm can}\|&\le2\varepsilon_m.
\end{aligned}
}
\tag{19}
$$

These are absolute norm comparisons for the actual source. A relative core fraction tending to one would additionally require $\varepsilon_m/\|X_f\|\to0$; no suitable lower bound for $\|X_f\|$ is proved. In particular the approximating component is the physical root core, not a free exterior.

The exact whole-atom cancellation in (8) also survives this comparison. Since $F_R^*\iota_0=a_0$, (18) and the physical tail imply

$$
\boxed{
\|P_EJ_0(-iS_DV_f^{\rm can})\|\le\varepsilon_m,
\qquad
\|P_EF_R^*(-iS_DV_f^{\rm can})\|\le2\varepsilon_m.
}
\tag{20}
$$

Neither statement assigns separate atom cancellation to individual corrected factors. The physical projection $P_E$ is always the entire original energy atom.

## Mass-window consequence

Suppose $a/(2N)\le q_N^2\le b/(2N)$ and take $R_N=N^{16}$, which lies above the accepted all-form floor for large $N$. For fixed $\delta>0$ and any polynomial probe radius $L_N\ll R_N$, one has $q_N(R_N-2L_N)\asymp N^{31/2}$. For every fixed $A>0$, choosing $m$ large enough in (18) proves

$$
\varepsilon_m=O_{A,\delta}(N^{-A}).
\tag{21}
$$

For shrinking widths the explicit condition and error remain those in (18): $\delta_Nq_N(R_N-2L_N)\gg1$ is the relevant propagation separation. No uniform fixed-width constant is used to conceal this dependence.

There is genuine source vanishing for probes inside the natural small-ball radius. The accepted whole-low-window bound from [the balanced core observation](core-balanced-barrier.md) gives, after choosing a sufficiently small fixed $c_b>0$,

$$
L_N\le c_b\mathfrak s_N,
\qquad
\mathfrak s_N=\sqrt{N^2-1}N^{-1/6}
\quad\Longrightarrow\quad
\mu_{L_N}\le C_be^{-c_bN^2}.
\tag{22}
$$

Apply (9), with the entire physical point multiplet in that low interval. Then

$$
\boxed{
\|X_{f_{L_N}}\|
\le C_b\delta_Nq_NL_N e^{-c_bN^2}.
}
\tag{23}
$$

Thus a probe at or below this sufficiently small natural-radius scale has exponentially small actual resonant source. For $\delta qL\ll1$, the bounded-primitive estimate in (9) also prevents order-one source regardless of small-ball information. For $L\gg1/(\delta q)$ but $L\ll R$, the theorem still places the complete observable's source in the untouched root core. None of these alternatives supplies parent point or Ward-source capture in a free exterior.

For comparison, the unweighted corrected all-form estimate from [the mass-window budget](point-mass-window-transport-budget.md) would give an $O_\delta(LN^{-1})$ bounded-probe transport error at $R=N^{16}$. Equations (10)--(18) improve it to the propagation tail because the probe input lies entirely in the exact core plateau. The improvement does not remove the original physical Hamiltonian from that plateau.

The [compatible-image angular current](point-compatible-image-angular-current.md#a-bounded-radial-response-at-the-same-floor) also gives a global bounded radial response at this floor. Its ordinary filter comparison preserves all physical-core sectors; the local argument above identifies the core component more precisely for saturated probes.

## Remaining question

The global quadratic Ward input has gradient $X$, extending through all radii. Replacing it by $f_L$ removes that outer coordinate input. The difference is an actual outer source involving $C_\alpha-C_{f,\alpha}$, for which the bounded-probe estimates give no uniform norm control. One cannot recover the global source by taking $L\to\infty$ while retaining $L\ll R$ and assuming the omitted outer input is negligible.

The completed result is therefore a uniform core-capture theorem for the complete bounded radial probe, with its exact atom cancellation and explicit width-dependent tail. It explains why this regularization can give a very accurate smaller-floor comparison without proving useful exterior capture. A positive lower bound for the global atom-free source, or a cancellation on its actual outer compatible image, remains open. No increasing-rank point exclusion or new fixed-rank accumulation claim is made.

## Provenance

The own-unit entry was reread in full for batch 86. The original scalar root plateau, stopped-core convention, complete connection recurrence, finite gated radius loss, exact physical charge symbol, primitive domains and balanced small-ball estimate are accepted inputs. The new work derives the complete saturated-probe source, the local corrected-charge agreement, the uniform shrinking-width Fourier tail and the actual root-core/whole-atom comparisons. A focused helper checked the ordered local-evolution argument and derived the bounded-probe identities; no unchanged proof was reviewed. The Markdown style skill is applied. Only this new note is written; no other unit, forum action, external source, metadata edit or commit is involved. The conclusions await independent review, and the finite-mass existence question remains open.
