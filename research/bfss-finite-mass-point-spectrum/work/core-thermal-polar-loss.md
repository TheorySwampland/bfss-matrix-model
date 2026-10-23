# Exact positive polar loss and its accumulation obstruction

**Batch 83 update.** The [actual Gibbs terminal-frame theorem](core-thermal-polar-terminal-frame.md) strengthens the deterministic palindrome limitation: at fixed rank, the scalar-weighted expectation of the polar factor has zero asymptotic decay rate, including the complete endpoint distribution. Its constants have no useful rank control, so it does not settle increasing rank or upper-bound true chronological entropy. The [exact weighted midpoint identity](core-thermal-gibbs-midpoint.md) retains the full endpoint trace through conditional operator means, while the [Gibbs Dirichlet formulation](core-thermal-gibbs-dirichlet.md) identifies the additional spatial information a quantitative bound must retain.

## Result

The full quadratic-Majorana trace has an additional exact positive loss beyond [the chronological relative entropy](core-thermal-path-entropy.md). A contraction on the complete one-particle space gives this loss as a positive log determinant. Its hard-band bound has no exponential deterioration, and keeps the possibility of a loss proportional to native heat time when the relevant cross-band singular values approach one exponentially.

The endpoint polar factor does not itself accumulate monotonically. Noncommuting palindromic paths in the actual scalar well have zero polar loss. For two nearby actual configurations, their complete temporal entropy also remains bounded as heat time tends to infinity at fixed rank. This rules out a deterministic extensive-time lower rate based only on hard occupancy, instantaneous noncommutativity or residence in that well. It does not settle the rate under the actual rough bridge and its scalar weight.

This is a batch-82 forward derivation, pending independent review.

## Complete trace identity

Let $T$ be the actual unpenalized quadratic-Majorana propagator, with one-particle action $R$ as in the chronological entropy note. Write its right one-particle polar decomposition as

$$
R=OP,\qquad P=(R^*R)^{1/2}>0,\qquad
O\in SO(m,\mathbb R),\qquad m=16d.
\tag{1}
$$

Complex orthogonality of $R$ implies that $P$ is complex orthogonal. The factor $O$ is both unitary and complex orthogonal, hence real orthogonal. The continuous lift from the identity fixes its determinant to one.

The full-spin character and positive-polar character satisfy

$$
|\operatorname{Tr}_{\mathcal F}T|^2=|\det(I+R)|,\qquad
\|T\|_1^2=\det(I+P).
\tag{2}
$$

For a diagonalizable complex orthogonal matrix, pair its eigenvalues as $e^{\lambda_j},e^{-\lambda_j}$. The Clifford trace is, up to the lift sign, the product of the two-level characters $2\cosh(\lambda_j/2)$. Squaring gives $\det(I+R)$. Diagonalizable elements are dense, so continuity proves the identity for every propagator here. For the positive factor there is no sign ambiguity: the left Fock polar factor $(TT^*)^{1/2}$ has one-particle action $P$, by the reversed product convention, and its trace is positive. This proves the second identity as well.

Put

$$
C=(I+P)^{-1},\quad D=I-C,\quad
K=C+\sqrt D\,O\sqrt D,\quad
A=\sqrt C\,(I-O)\sqrt D,\quad E=A^*A.
\tag{3}
$$

All these matrices act on the entire one-particle space. A direct calculation gives the crucial contraction identity

$$
\boxed{
I-K^*K
=\sqrt D\,(I-O^*)C(I-O)\sqrt D=E,\qquad 0\le E\le I.
}
\tag{4}
$$

Indeed, use $C+D=I$, $CD=DC$ and $O^*O=I$ when expanding $K^*K$. Also $D^{-1/2}KD^{1/2}=C+OD=(I+OP)(I+P)^{-1}$. Combining this similarity with (2)–(4) proves

$$
\boxed{
\begin{aligned}
\frac{|\operatorname{Tr}_{\mathcal F}T|}{\|T\|_1}
&=\det(I-E)^{1/4},\\
\mathcal L_{\rm pol}(T)
:=-\log\frac{|\operatorname{Tr}_{\mathcal F}T|}{\|T\|_1}
&=-\frac14\operatorname{Tr}\log(I-E)
\ge\frac14\|A\|_{\mathrm{HS}}^2.
\end{aligned}}
\tag{5}
$$

A vanishing trace means $\mathcal L_{\rm pol}=+\infty$. At finite $P$, both $C$ and $D$ are strictly positive. Therefore $\mathcal L_{\rm pol}=0$ if and only if $O=I$. The possible sign of its Fock lift does not affect the absolute trace.

For the full actual thermal path, write $\mathcal E_\beta$ for the accepted chronological relative entropy and $\mathfrak F_\beta(y)=\log\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)}$. The previous trace-norm identity is sharpened to the exact equality

$$
\boxed{
|\operatorname{Tr}_{\mathcal F}T_\beta|
=\exp\left[
\int_0^1\mathfrak F_\beta(y(\theta))\,d\theta
-\mathcal E_\beta-\mathcal L_{\rm pol}(T_\beta)
\right].
}
\tag{6}
$$

Thus the actual matrix heat-path upper bound can retain $\mathcal E_\beta+\mathcal L_{\rm pol}$ with its original Dirichlet indicator and scalar path weight. No assertion about the distribution of either loss under that weight is made. These one-particle determinant formulas apply to the quadratic propagator; a nonlinear finite-Fock balance penalty is not silently included.

## Hard-band certificate

Let $H=\log P$, fix $a>0$, and put

$$
P_H^\pm=\mathbf1_{\{\pm H\ge a\}},\qquad
N_a=P_H^-OP_H^+,\qquad
c_a=(1+e^{-a})^{-1}.
\tag{7}
$$

If $\sigma_j$ are the singular values of $N_a$, then compression of $A$ gives $P_H^-AP_H^+=-\sqrt{C|_{P_H^-}}\,N_a\sqrt{D|_{P_H^+}}$. The two outside factors have smallest singular value at least $\sqrt{c_a}$, while compression cannot increase singular values. Hence $s_j(A)\ge c_a\sigma_j$, including zero padding. Monotonicity of $-\log(1-x)$ in (5) proves

$$
\boxed{
\mathcal L_{\rm pol}
\ge-\frac14\sum_j\log(1-c_a^2\sigma_j^2)
\ge\frac{c_a^2}{4}\|P_H^-OP_H^+\|_{\mathrm{HS}}^2.
}
\tag{8}
$$

The exact identity (5) retains every soft mode. Equation (8) discards only nonnegative contributions and makes no gap assumption. At intermediate normalized time $\theta$, its $H$ is $\log P_\theta=\theta\widehat G_\theta$, whereas the changing-Schatten memory covariance is $f(\widehat G_\theta)$. Those are different states except at $\theta=1$.

The quadratic certificate on the last line of (8) is at most $2d$, because the positive hard-band rank is at most $m/2=8d$. Consequently that certificate alone cannot pay the scalar-well growth $5td/4$ when $t>8/5$. This is a limit of that lower-bound expression, not an upper bound on the true loss.

The logarithmic certificate can instead retain an extensive-time rate. For example, suppose $a=\alpha t$ and at least $\kappa d$ of its singular values satisfy $\sigma_j^2\ge1-e^{-bt}$. Since $1-c_a^2\sigma_j^2\le2e^{-\alpha t}+e^{-bt}$,

$$
\boxed{
\mathcal L_{\rm pol}
\ge\frac{\kappa d}{4}
\left[\min\{\alpha,b\}t-\log3\right]_+.
}
\tag{9}
$$

Its leading rate exceeds $5td/4$ if $\kappa\min\{\alpha,b\}>5$, subject to the displayed finite-time debit. No such concentration of singular values has been proved for the actual weighted bridge. Formula (9) identifies the needed endpoint information precisely.

## Polar angular flow

The [exact polar-flow equation](core-thermal-polar-flow.md) also gives a simple evolution for $O_\theta$. Write $R_\theta=O_\theta P_\theta$, $P_\theta=e^{\theta\widehat G_\theta}$ and $\Omega_\theta=O_\theta^*O_\theta'$. From $R_\theta'=R_\theta G_\theta$ and Hermiticity of $P_\theta'$,

$$
\Omega_\theta P_\theta+P_\theta\Omega_\theta
=[P_\theta,G_\theta].
\tag{10}
$$

In an instantaneous eigenbasis of $\widehat G_\theta$, with eigenvalues $h_i$, this becomes

$$
\boxed{
(\Omega_\theta)_{ij}
=\tanh\!\left(\frac{\theta(h_i-h_j)}2\right)(G_\theta)_{ij},
\qquad
\|\Omega_\theta\|_{\mathrm{HS}}\le\|G_\theta\|_{\mathrm{HS}}.
}
\tag{11}
$$

The equation remains regular at every degeneracy. It describes a real orthogonal transport. Its length is not a dissipative loss: the endpoint can return to the identity after nonzero angular motion.

## Actual palindrome obstruction

For any Hermitian time-symmetric path $V(\theta)=V(1-\theta)$, let $B$ denote its first-half Fock propagator. Reversing the Hermitian product shows that the second-half propagator is $B^*$. Thus

$$
T_\beta=B^*B>0,\qquad O_1=I,\qquad
\mathcal L_{\rm pol}(T_\beta)=0.
\tag{12}
$$

This applies to continuous paths as well as piecewise constant paths by approximation. The first half may be noncommuting. In particular, no positive integral of the local angular speed in (11) can universally lower-bound the endpoint loss.

The obstruction can be realized inside the actual open scalar well around $|y|^2=3$, $U=4$. Choose a nonzero interior point $y_A$. The complete adjoint–Clifford gap from the polar-flow note gives $\sum_{i,a}\|[B_{ia},G_{y_A}]\|_{\mathrm{HS}}^2\ge8N\|G_{y_A}\|_{\mathrm{HS}}^2>0$. Therefore some arbitrarily small Cartesian perturbation $y_B$ remains in the same open well and satisfies $[G_{y_A},G_{y_B}]\ne0$. The quadratic Clifford representation has an injective Lie-algebra action, so the corresponding full-Fock generators $A=2\Phi(y_A)$ and $B=2\Phi(y_B)$ do not commute either.

Take $A$ on the two endpoint quarters and $B$ on the middle half. Its propagator and complete scalar free-energy average are

$$
T_\beta=e^{-\beta A/4}e^{-\beta B/2}e^{-\beta A/4}>0,\qquad
\int_0^1\log Z_\beta(\theta)\,d\theta
=\frac12\log\operatorname{Tr}e^{-\beta A}
+\frac12\log\operatorname{Tr}e^{-\beta B}.
\tag{13}
$$

At fixed rank, let $a_0,b_0$ be the ground energies, $P_A,P_B$ the ground projections, and $r_A,r_B$ their ranks. Choose the perturbation sufficiently small that $\operatorname{Tr}P_AP_B>0$. This requires no uniform fermion gap: the finite-dimensional gap $g_A>0$ above the ground space of the nonconstant operator $A$ suffices. If $\|A-B\|<g_A/4$, any unit ground vector $v$ of $B$ obeys $\langle v,(I-P_A)v\rangle\le2\|A-B\|/g_A<1/2$, by comparing its $A$-Rayleigh quotient with $a_0$. Hence the overlap is positive.

Cyclicity and the finite-dimensional spectral expansions now give

$$
\begin{aligned}
\operatorname{Tr}T_\beta
&=\operatorname{Tr}e^{-\beta A/2}e^{-\beta B/2}\\
&=e^{-\beta(a_0+b_0)/2}
\left[\operatorname{Tr}P_AP_B+o(1)\right],\\
\log\operatorname{Tr}e^{-\beta A}
&=-\beta a_0+\log r_A+o(1),
\end{aligned}
\tag{14}
$$

and similarly for $B$. Equations (6), (12)–(14) prove the finite limiting total loss

$$
\boxed{
\mathcal E_\beta+\mathcal L_{\rm pol}(T_\beta)
\longrightarrow
\frac12\log(r_A r_B)-\log\operatorname{Tr}P_AP_B
<\infty
\qquad(\beta\to\infty,\ N\text{ fixed}).
}
\tag{15}
$$

Nonnegativity is consistent with $\operatorname{Tr}P_AP_B\le\sqrt{r_A r_B}$. Thus genuine noncommutativity and residence in the actual well do not force a loss proportional to elapsed heat time. The memory can adjust to a new hard eigenspace within a short initial part of a constant segment.

If continuous actual paths are desired, round the two transitions inside a sufficiently small convex neighborhood of these interior points and impose exact time symmetry. Positivity (12) survives. At every fixed rank and $\beta$, the propagator and the positive scalar partition functions depend continuously on this interpolation in integrated norm. Choose the rounding widths sufficiently small, depending on $\beta$, to change the logarithmic quantities in (13)–(15) by $o(1)$. This gives continuous paths with the same obstruction; no uniform rank estimate or probability for those neighborhoods is claimed.

## Native implication and provenance

The exact heat integrand now has two nonnegative losses, $\mathcal E_\beta$ and $\mathcal L_{\rm pol}$, with the latter expressed entirely through the actual terminal polar factor. The hard-band log determinant can in principle pay the $5td/4$ scalar-well rate, but its required near-unit cross-band singular values are a substantive new random-path condition. Local angular variation alone cannot supply it. The palindrome example is a deterministic and fixed-rank large-time obstruction, not a refutation of an extensive loss at fixed native time as rank increases under the actual bridge.

The [actual commutator diffusion theorem](core-thermal-commutator-rate.md) does prove a positive linear $td$ entropy rate after a fixed startup time, with the exceptional bridge event and its scalar weight paid explicitly. It is consistent with the deterministic palindrome obstruction because it is a probabilistic estimate; its current explicit rate still does not pay the scalar well.

The own-unit ENTRY was reread in full. The accepted inputs are the complete Clifford normalization, chronological entropy identity, actual scalar well and adjoint–Clifford gap. The contraction determinant, hard-band singular-value certificate, exact angular flow and actual-well bounded-loss example are derived here. A focused algebra helper supplied the contraction and singular-value formulas; no independent review was commissioned. No numerical certificate, external premise, forum, partner material, other unit, AGENTS2.md, old-file edit, shared metadata edit or commit is part of this work. The original increasing-rank spectral question remains unresolved.
