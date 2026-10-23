# Actual thermal entropy at every native time

**Batch 82 update.** The [native-time commutator theorem](core-thermal-commutator-rate.md) proves a positive sufficient entropy loss linear in time after a fixed startup, with the actual exceptional scalar weight paid. Its explicit rate remains quantitatively insufficient for the scalar well. The [exact polar-loss identity and palindrome limitation](core-thermal-polar-loss.md) retain additional endpoint information; neither that deterministic limitation nor the insufficient entropy certificate upper-bounds the true stochastic entropy.

## Result

On an actual bounded capped annulus, the complete chronological fermion entropy has an extensive lower threshold outside an exponentially small Brownian-loop event at every fixed native time. The proof uses the exact Gaussian covariance, its physical noise floor and the bounded variation of its transported memory. It does not use the bounded-generator Hessian factor $e^{-L}$ or the cubic polar-logarithm approximation.

Let

$$
d=N^2-1,\qquad h=d^{-1},\qquad \beta=td,\qquad t>0,
\qquad
\mathscr H_D=-h^2\Delta_D+2U+2\Phi
\tag{1}
$$

be the original doubled native Dirichlet operator, with the full fermion module. Suppose the actual domain satisfies

$$
D\subset
\left\{y:\ r_0\le |y|\le R,\quad
\tau(y)\le M_0/\sqrt N\right\},
\qquad 0<r_0\le R,\quad M_0>0.
\tag{2}
$$

Use the complete moving-field scalar operator

$$
\mathscr L_{\beta,D}=-h^2\Delta_D+2U-\beta^{-1}\mathfrak F_\beta,
\qquad
\mathfrak F_\beta(y)=\log\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)}.
\tag{3}
$$

There is an explicit positive number $\epsilon_*(t,r_0,R,M_0)$, independent of rank, for which

$$
\boxed{
\operatorname{Tr}e^{-td\mathscr H_D}
\le e^{-d\epsilon_*}\operatorname{Tr}e^{-td\mathscr L_{td,D}}
+e^{-d}.
}
\tag{4}
$$

The displayed choice below has order $t^4$ as $t\downarrow0$ and order $t^{-4}$ as $t\to\infty$, with the geometric parameters fixed. These powers describe a proved conservative threshold, not the true entropy asymptotic. In particular, no exponentially weak generator-norm constant is required.

The scalar trace in (4) remains the full actual comparison. The estimate does not say that this scalar trace has a nonpositive exponent, or that the entropy threshold defeats a negative scalar energy of order one. No original positive point-spectrum conclusion is asserted.

This is a batch-81 derivation, pending independent review. It uses the exact [chronological entropy identity](core-thermal-path-entropy.md), and the new exact covariance estimates proved in [the polar-flow note](core-thermal-polar-flow.md).

## Actual covariance process

For each endpoint $x\in D$, let $Y_\theta$ be the original Cartesian Brownian bridge for $-h^2\Delta$, written on $0\le\theta\le1$:

$$
Y_\theta=x+\sqrt{\frac{2t}{d}}\,B_\theta,
\qquad
dY_\theta=-\frac{Y_\theta-x}{1-\theta}\,d\theta
+\sqrt{\frac{2t}{d}}\,dW_\theta.
\tag{5}
$$

The Wiener representation in (5) is used only before $\theta=3/4$. It is the unconditioned bridge law; no Gibbs or domain-conditioned probability is inserted.

Let $G_\theta$ be the actual $16d$-dimensional one-particle thermal generator of $2\beta\Phi(Y_\theta)$. Let $\widehat G_\theta$ be its exact positive-polar memory generator, as in the entropy theorem. Define

$$
C_\theta=(I+e^{G_\theta})^{-1},\qquad
\widehat C_\theta=(I+e^{\widehat G_\theta})^{-1},\qquad
e_\theta=C_\theta-\widehat C_\theta.
\tag{6}
$$

These are matrices on the one-particle Hilbert space, not density matrices on the exponentially larger Fock space. The exact full-Fock relative entropy controls them:

$$
\boxed{
\mathcal E_\beta[2\Phi(Y)]
\ge\int_0^1\|e_\theta\|_{\mathrm{HS}}^2\,d\theta.
}
\tag{7}
$$

The memory is adapted to the path and has finite variation on every interval bounded away from zero. It is not independent of the current covariance.

Set

$$
L=12tM_0,\qquad
C_2=\int_0^\infty\frac{s^2\,ds}{\sinh(\pi s)}
=\frac{7\zeta(3)}{2\pi^3},
\tag{8}
$$

and introduce the explicit constants

$$
\begin{aligned}
q&=\frac{2t\,r_0^2\tanh^2(6tM_0)}{81M_0^4}>0,\\
B&=16\sqrt2\,tR+288C_2t^3+16L,\\
K&=8\log2+8\sqrt2\,tR
+\frac92\log\frac{eR^2}{18t}.
\end{aligned}
\tag{9}
$$

The physical covariance calculation in the polar-flow note gives the following three bounds while the path remains in $D$:

$$
\begin{gathered}
\sum_a\|\partial_a C(Y_\theta)\|_{\mathrm{HS}}^2
\ge\frac{d^2r_0^2\tanh^2(6tM_0)}{81M_0^4},\\
\|D_y C\|_{\mathbb R^{9d}\to\mathrm{HS}}
\le2\sqrt2\,t\sqrt d,\qquad
\|\Delta_y C\|_{\mathrm{HS}}\le288C_2t^2d^{3/2}.
\end{gathered}
\tag{10}
$$

The first line is an actual BFSS adjoint-Clifford estimate, not a gap assumption on the current fermion matrix. It follows from the complete force commutator gap and the particle-hole trace identity, with all soft modes retained.

The exact polar flow separately gives

$$
\|\widehat C_\theta'\|_{\mathrm{HS}}
\le8L\sqrt d\left(1+\frac1{4\theta}\right)
\le16L\sqrt d
\quad\left(\frac14\le\theta\le\frac34\right).
\tag{11}
$$

To see why this estimate has no exponential dependence, in a memory-generator eigenbasis its derivative coefficient is $(f(h_i)-f(h_j))\coth(\theta(h_i-h_j))$, where $f(a)=(1+e^a)^{-1}$. Its absolute value is at most $1+(4\theta)^{-1}$, using both $|f(a)-f(b)|\le1$ and $|f(a)-f(b)|\le|a-b|/4$. The complete generator difference has Hilbert–Schmidt norm at most $2L\sqrt{16d}$.

## Stopped matrix semimartingale

Stop the path and both covariance processes at the first exit $\tau_D$ from $D$, freezing them afterwards. This makes the following stochastic calculation legitimate without requiring any estimate outside the actual cap. On the event $Y\subset D$, the stopped and original processes agree throughout the interval used below.

On $1/4\le\theta\le3/4$, before stopping, write

$$
de_\theta=b_\theta\,d\theta+dM_\theta.
\tag{12}
$$

Itô's formula, (5), (10), and (11) give

$$
\boxed{
\|b_\theta\|_{\mathrm{HS}}\le B\sqrt d,\qquad
\operatorname{tr}a_\theta\ge qd,\qquad
\|a_\theta\|\le16t^3.
}
\tag{13}
$$

Here $a_\theta$ is the covariance operator of the Hilbert–Schmidt matrix martingale $M_\theta$. The norm in its last bound is its operator norm on that real Hilbert space. The middle bound follows by multiplying the first line of (10) by $2t/d$. The last follows by multiplying the square of the Jacobian bound in (10) by $2t/d$.

For the drift bound, the bridge drift in (5) has Euclidean norm at most $8R$ on this interval, giving $16\sqrt2\,tR\sqrt d$. The Itô Hessian term is $(t/d)\Delta_y C$, giving $288C_2t^3\sqrt d$. The remaining term is the exact memory velocity (11). No derivative of a sharp fermion projection or a heat-conditioned drift is used.

Choose the fixed tent function

$$
w(\theta)=
\begin{cases}
4\theta-1,&1/4\le\theta\le1/2,\\
3-4\theta,&1/2\le\theta\le3/4,\\
0,&\text{otherwise}.
\end{cases}
\qquad
\int w=\frac14,\quad \int w^2=\frac16,\quad
\|w\|_\infty=1,\quad \|w'\|_\infty=4.
\tag{14}
$$

The deterministic function is continuous and piecewise differentiable, so integration by parts with the stopped semimartingale is valid directly, or by smooth approximation. Since its endpoint values vanish,

$$
0=\int w'\|e_\theta\|_{\mathrm{HS}}^2\,d\theta
+2\int w\langle e_\theta,b_\theta\rangle\,d\theta
+\int w\operatorname{tr}a_\theta\,d\theta+\mathcal M,
\qquad
\mathcal M=2\int w\langle e_\theta,dM_\theta\rangle.
\tag{15}
$$

Every integral in (15) is over $[1/4,3/4]$, with the coefficients stopped as described. On the event that the path survives this interval and $\int\|e_\theta\|^2\,d\theta\le\epsilon d$, (13)–(15) imply

$$
\mathcal M
\le-d\left(\frac q4-4\epsilon
-\frac{2B}{\sqrt6}\sqrt\epsilon\right),
\qquad
\langle\mathcal M\rangle\le64t^3\epsilon d.
\tag{16}
$$

The bracket bound follows from $4\int w^2\langle e_\theta,a_\theta e_\theta\rangle\,d\theta$. This uses the operator bound in (13), rather than its dimension-sized trace.

If

$$
0<\epsilon\le
\min\left\{\frac q{64},\frac{3q^2}{512B^2}\right\},
\tag{17}
$$

the two error terms in the first bound of (16) sum to at most $q/8$. Thus $\mathcal M\le-qd/8$ on that event. The exponential martingale inequality $\mathbb P\{\mathcal M\le-a,\langle\mathcal M\rangle\le v\}\le e^{-a^2/(2v)}$ then gives

$$
\boxed{
\mathbb P_x\left\{
Y\subset D,\quad \mathcal E_\beta[2\Phi(Y)]\le\epsilon d
\right\}
\le
\exp\left[-\frac{q^2}{8192t^3\epsilon}d\right],
\qquad x\in D.
}
\tag{18}
$$

Indeed (7) makes the entropy event a subset of the event used in (16). The bound is uniform over the endpoint. Stopping only supplies bounded adapted coefficients for the martingale; paths exiting the domain are not assigned physical mass or replaced by a conditioned typicality assertion.

## Heat consequence with the original scalar weight

Insert (18) into the actual entropy-weighted heat path from the preceding theorem. On the complement of the event in (18), the fermion factor loses at least $e^{-\epsilon d}$. On the bad event, retain an absolute bound: $U\ge0$ and $\|\Phi(y)\|\le4\sqrt2R$ give

$$
\mathfrak F_\beta(y)\le8d\log2+8\sqrt2\,\beta R,
\qquad
|D|(4\pi\beta h^2)^{-9d/2}
\le\left(\frac{eR^2}{18t}\right)^{9d/2}.
\tag{19}
$$

The second inequality is the Gaussian volume bound for the containing ball. These estimates apply to the same actual killed paths. They do not assume that the scalar Gibbs weight preserves the small-entropy probability.

For every $\epsilon$ in (17), the result is

$$
\boxed{
\operatorname{Tr}e^{-td\mathscr H_D}
\le e^{-d\epsilon}\operatorname{Tr}e^{-td\mathscr L_{td,D}}
+\exp\left[d\left(K-\frac{q^2}{8192t^3\epsilon}\right)\right].
}
\tag{20}
$$

This bound is valid at every $t>0$. A concrete choice proving (4) is

$$
\boxed{
\epsilon_*=
\min\left\{
\frac q{64},\quad
\frac{3q^2}{512B^2},\quad
\frac{q^2}{8192t^3(\max\{K,0\}+1)}
\right\}>0.
}
\tag{21}
$$

With fixed positive $r_0,R,M_0$, direct substitution in (9) gives

$$
\boxed{
\epsilon_*=\Theta_{r_0,R,M_0}(t^4)\quad(t\downarrow0),
\qquad
\epsilon_*=\Theta_{r_0,R,M_0}(t^{-4})\quad(t\to\infty).
}
\tag{22}
$$

For the first limit, $q$ has order $t^3$, $B$ has order $t$, and $K$ has order $|\log t|$. For the second, $q$ has order $t$, $B$ has order $t^3$, and $K$ has order $t$. In both regimes the middle entry of (21) is eventually the minimum. The estimate remains uniform in $N$; neither limit is an interchange with rank.

## Remaining heat rate and provenance

The key new mechanism is that the instantaneous covariance has an extensive quadratic-variation floor, while its exact transported covariance is a finite-variation adapted process with a polynomially bounded speed. Small integrated mismatch forces a rare scalar martingale fluctuation. The full-Fock entropy controls precisely that mismatch. This avoids replacing the memory by a commuting past average, and avoids requiring path typicality after an unproved heat conditioning.

The theorem still multiplies the complete scalar trace by $e^{-\epsilon_*d}$. It gives spectral exclusion only if that remaining trace and every other source factor have a sufficiently smaller rate. In particular the conservative large-time threshold in (22) is not a proof of an entropy cost proportional to $td$. The [actual scalar-balance well](core-scalar-balance-well.md) gives a quantitative limitation: on its bounded capped annulus, the unpenalized scalar trace is at least $\exp[td(5/4-o(1))]$, while the explicit threshold (21) is too small to pay this rate at every fixed time. That result does not bound the true entropy from above. The nonperturbative hard-rotation term in the polar-flow note and possible polar loss retain stronger information, but their required actual contribution has not been bounded here.

Indeed, a nonempty capped annulus has $M_0\ge r_0$, and (21) obeys $\epsilon_*\le q/64\le t r_0^2/(2592M_0^4)\le t/(2592r_0^2)$. The scalar well has $r_0^2$ close to three, so the first term of (4) still has a positive exponential rate there. A stronger entropy or polar loss, or actual source avoidance of that well, remains necessary for this heat route.

The exact own-unit ENTRY was read in full. The accepted inputs are the original full-fermion chronological identity and bounded-domain heat representation. A focused helper derived the exact polar-flow, complete adjoint-Clifford covariance noise floor, and derivative estimates used in (10)–(11); they are recorded with full derivations in the linked note. The new argument here is the stopped bridge semimartingale estimate, the small-entropy event bound, and its actual all-time heat consequence. No numerical certificate, external source, forum, partner material, other research unit, AGENTS2.md, shared metadata edit or commit is part of this work. All new conclusions await independent review.
