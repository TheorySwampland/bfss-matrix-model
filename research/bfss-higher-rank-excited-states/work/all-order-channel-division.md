# All-order channel division

Date: 2026-10-12. Status: a complete extension of the Fourier division argument in [fractional channel moment](fractional-channel-moment.md), under the spectral and residual hypotheses stated below. This is a new deduction, not an independent review. It supplies the channel step at every finite polynomial weight; the actual BFSS residual and reconstruction estimates remain separate inputs.

## Theorem

Let $\mathcal H_{\mathrm{int}}$ be a Hilbert space, let $A\ge0$ be self-adjoint with compact resolvent, and define

\[
K=A-\frac12\Delta_y
\quad\text{on}\quad
L^2(\mathbb R^d_y;\mathcal H_{\mathrm{int}}),
\qquad d\ge1.
\]

Fix $E>0$ with $E\notin\sigma(A)$. For $u\in L^2$, define

\[
g=(1+K)^{-1}(K-E)u
:=\bigl[I-(1+E)(1+K)^{-1}\bigr]u.
\tag{1}
\]

The last expression defines the residual on all of $L^2$, without requiring $u\in D(K)$. For every finite real $s\ge0$, there is a finite constant $C_s$ such that

\[
\boxed{
\langle y\rangle^{s+1}g\in L^2
\quad\Longrightarrow\quad
\langle y\rangle^su\in L^2,
\qquad
\|\langle y\rangle^su\|
\le C_s\|\langle y\rangle^{s+1}g\|.
}
\tag{2}
\]

Here $\langle y\rangle=(1+|y|^2)^{1/2}$. The constant depends on $s,d,E$, the finitely many open-channel energies, and the positive gap between $E$ and the closed internal spectrum. There is no additional $\|u\|$ term in (2). No internal spatial derivative or internal spatial moment is asserted or used.

Compact resolvent is stronger than necessary. The same theorem holds if the spectral subspace of $A$ below $E$ is a finite sum of isolated finite-multiplicity eigenspaces, $E\notin\sigma(A)$, and the complementary spectrum lies in $[E+\delta,\infty)$ for some $\delta>0$. Continuous internal spectrum is allowed in that complementary subspace.

## Flat division

For any Hilbert space $\mathcal V$, write $z\in\mathbb R^{d-1}$ and $t\in\mathbb R$. If

\[
G\in H^{s+1}(\mathbb R^{d-1}_z\times\mathbb R_t;\mathcal V),
\qquad G(\cdot,0)=0,
\qquad s\ge0,
\]

then

\[
\frac{G(z,t)}t
=\int_0^1\partial_tG(z,at)\,da,
\qquad
\left\|\frac Gt\right\|_{H^s}
\le2\|\partial_tG\|_{H^s}
\le2\|G\|_{H^{s+1}}.
\tag{3}
\]

The trace is well defined because $s+1\ge1$. The convention for $d=1$ is that the tangential variable is absent.

For the proof, set $T_af(z,t)=f(z,at)$ for $0<a\le1$. Fourier transformation in $(z,t)$ gives, for every real $s\ge0$,

\[
\begin{aligned}
\|T_af\|_{H^s}^2
&=a^{-1}\int
\bigl(1+|\zeta|^2+a^2|\tau|^2\bigr)^s
\|\widehat f(\zeta,\tau)\|_{\mathcal V}^2\,d\zeta\,d\tau\\
&\le a^{-1}\|f\|_{H^s}^2.
\end{aligned}
\tag{4}
\]

There is no upper restriction on $s$ in this inequality. The map $a\mapsto T_af$ is strongly continuous on each compact subinterval of $(0,1]$, as follows first for smooth functions and then by density and (4). Consequently the integral in (3) is a Bochner integral in $H^s$, with norm at most $2\|\partial_tG\|_{H^s}$.

To identify this integral with $G/t$, regard $G$ as an element of $H^1(\mathbb R_t;L^2(\mathbb R^{d-1}_z;\mathcal V))$. Its locally absolutely continuous representative satisfies the fundamental theorem of calculus in that Hilbert space. The zero trace gives the first identity in (3) for almost every $t\ne0$. Thus no approximation preserving higher trace conditions is needed: only the value trace vanishes, even when $s$ is large.

There is also a useful converse observation. If $G\in H^1$ and $G/t\in L^2$, then its trace must vanish. Otherwise continuity of $t\mapsto G(\cdot,t)$ in tangential $L^2$ would give

\[
\|G(\cdot,t)\|_{L^2_z(\mathcal V)}\ge c>0
\]

for all sufficiently small $|t|$, contradicting the integrability of $\|G(\cdot,t)\|^2/t^2$.

## Open channel

Use the unitary Fourier transform in $y$. With the Bessel-potential convention for momentum Sobolev spaces,

\[
\|\widehat f\|_{H^q_p}=\|\langle y\rangle^qf\|_{L^2_y},
\qquad q\ge0.
\tag{5}
\]

Internal spectral projections commute with this transform and with the center weight. There are finitely many internal eigenvalues $a_j<E$. Let $\mathcal V_j$ be their eigenspaces, and write $u_j,g_j$ for the corresponding components. Put

\[
t_j(p)=a_j+\frac{|p|^2}{2}-E,
\qquad b_j(p)=1+a_j+\frac{|p|^2}{2}.
\]

Equation (1) gives

\[
t_j\widehat u_j=b_j\widehat g_j.
\tag{6}
\]

The set $\Sigma_j=\{t_j=0\}$ is the compact smooth sphere with radius $\sqrt{2(E-a_j)}>0$. In dimension one it consists of two points. Choose a finite family of smooth charts near $\Sigma_j$ whose last coordinate is exactly $t=t_j(p)$. Choose smooth cutoffs $\chi_{j\ell}$ compactly supported inside these charts so that

\[
\rho_j=\sum_\ell\chi_{j\ell}
\]

equals one on a neighborhood of $\Sigma_j$ and has compact support in the chart union.

In each chart, define $G_{j\ell}$ by expressing $\chi_{j\ell}b_j\widehat g_j$ in the $(z,t)$ coordinates and extending it by zero outside the coordinate domain. Since the cutoff has compact support strictly inside the chart, multiplication, coordinate change, and this zero extension define a bounded map on $H^q$ for every finite $q\ge0$. For integer $q$, this follows from the product and chain rules, the bounded chart derivatives on the cutoff support, and the upper and lower bounds on the Jacobian there. Interpolation between adjacent integers gives the claim for arbitrary real $q$. Applying it at $q=s+1$ yields

\[
\|G_{j\ell}\|_{H^{s+1}}
\le C_{j\ell,s}\|\widehat g_j\|_{H^{s+1}}.
\tag{7}
\]

By (6), the quotient $G_{j\ell}/t$ is the similarly transformed $\chi_{j\ell}\widehat u_j$, and therefore belongs to $L^2$. The converse observation after (4) shows that $G_{j\ell}$ has zero trace. Applying (3), then pulling back, gives

\[
\|\chi_{j\ell}\widehat u_j\|_{H^s}
\le C_{j\ell,s}\|\widehat g_j\|_{H^{s+1}}.
\tag{8}
\]

For the pullback, one can insert a second compactly supported chart cutoff equal to one on $\operatorname{supp}\chi_{j\ell}$. The quotient has the same support as $G_{j\ell}$ up to a null set, so this insertion does not change it and gives the same bounded coordinate operation as before.

Away from the sphere,

\[
(1-\rho_j)\widehat u_j=m_j\widehat g_j,
\qquad
m_j(p)=(1-\rho_j(p))\frac{b_j(p)}{t_j(p)}.
\tag{9}
\]

Set $m_j=0$ where $1-\rho_j$ vanishes near the sphere. This is a globally smooth multiplier, and every derivative is bounded. Indeed, on bounded sets its denominator stays away from zero wherever the numerator cutoff is nonzero; at infinity,

\[
\frac{b_j}{t_j}=1+\frac{1+E}{t_j},
\]

and the derivatives of the second term of order $m$ are $O(|p|^{-2-m})$. The product rule at integer orders and interpolation show that $m_j$ acts boundedly on every finite $H^s$. Combining (8) and (9) proves

\[
\|\widehat u_j\|_{H^s}
\le C_{j,s}\|\widehat g_j\|_{H^{s+1}}.
\tag{10}
\]

## Closed complement

Let $Q$ be the internal spectral projection onto $(E,\infty)$. On its range, $A\ge E+\delta$ for some $\delta>0$. If this range is zero, omit this part of the proof. Otherwise (1) gives

\[
\widehat u_Q(p)=M(p)\widehat g_Q(p),
\qquad
M(p)=I+(1+E)R(p),
\qquad
R(p)=\left(A+\frac{|p|^2}{2}-E\right)^{-1}.
\tag{11}
\]

All these are bounded operator-valued multipliers. In particular,

\[
\|R(p)\|\le\left(\delta+\frac{|p|^2}{2}\right)^{-1}.
\tag{12}
\]

For a multi-index $\alpha$ with $|\alpha|=m$, repeated differentiation expresses $\partial^\alpha R$ as a finite sum of terms

\[
c_{\alpha,\beta,k}\,p^\beta R^{k+1},
\qquad
\left\lceil\frac m2\right\rceil\le k\le m,
\qquad |\beta|=2k-m.
\tag{13}
\]

For $m=0$, this is the single term $R$. The formula follows inductively from $\partial_iR=-p_iR^2$: differentiating the polynomial lowers its degree by one and keeps $k$ fixed, while differentiating the resolvent raises $k$ by one and raises the polynomial degree by one. All operators in this calculation commute because they are functions of $A$.

Equations (12) and (13), with $p=\sqrt\delta\,q$, give

\[
\sup_p\|\partial^\alpha R(p)\|
\le C_{\alpha,d}\,\delta^{-1-m/2}.
\tag{14}
\]

The scalar functions that remain after this substitution are bounded: their numerator degree is $2k-m$ and their denominator is $(1+|q|^2/2)^{k+1}$. In particular $M$ has bounded operator-norm derivatives of every finite order.

The Hilbert-valued product rule implies, for every integer $n\ge0$,

\[
\|MF\|_{H^n}
\le C_n\left(\max_{|\alpha|\le n}\sup_p\|\partial^\alpha M(p)\|\right)\|F\|_{H^n}.
\tag{15}
\]

Interpolation between adjacent integer Sobolev spaces gives the same boundedness on every finite real $H^s$, and hence

\[
\|\widehat u_Q\|_{H^s}
\le C_s\|\widehat g_Q\|_{H^s}
\le C_s\|\widehat g_Q\|_{H^{s+1}}.
\tag{16}
\]

This proof differentiates only in the center momentum $p$. It neither applies nor estimates an internal spatial derivative of $u$, $g$, or an internal spectral projection.

The open-channel projections and $Q$ are orthogonal and commute with momentum Sobolev operators. Summing (10) and (16) and using (5) proves (2).

## Bootstrap use

Taking $s=a+\tfrac12$ in (2) gives, for every finite $a\ge0$,

\[
\boxed{
\|\langle y\rangle^{a+1/2}u\|
\le C_{a+1/2}\|\langle y\rangle^{a+3/2}g\|.
}
\tag{17}
\]

Thus a separate residual argument that supplies the right side at each finite $a$ can use this channel theorem for each half-power gain. The finite-order shell-division step introduces no upper cutoff on the bootstrap exponent. Transfer back to a full BFSS wavefunction, control of the orthogonal fast component, and replacement of the center weight by a full configuration-space weight still require their own estimates at that order.

If one fixed residual $g$ has every polynomial center moment, then the corresponding $u$ has every polynomial center moment. The proof gives a finite constant separately for each order; it supplies no factorial or other quantitative control on the sequence of weighted norms. It therefore does not establish an exponential moment. Even the smooth scalar function $\exp[-(1+|y|^2)^{1/4}]$ has every polynomial moment but no positive exponential moment.

At a threshold $E\in\sigma(A)$, the relevant shell collapses to $p=0$ and the smooth normal coordinate used above fails. No threshold conclusion is included in this theorem.
