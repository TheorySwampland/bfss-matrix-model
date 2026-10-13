# SU(3) zero-uniform resolvent

Date: 2026-10-13. Status: an actual reduced SU(3) resolvent bound uniform through zero with critical physical weight, and an operator-norm zero limit with every strictly stronger weight. The proof assembles the homogeneous current, compact child cutoff, relative current tail and homogeneous model-energy insertion. It removes only the parent zero eigenspace, and has no angular restriction. No arbitrary-positive-energy or higher-rank conclusion follows. These deductions await independent review.

## Statement

Let $H=H_3=Q^2$ be the specified physical BFSS Hamiltonian, $\Pi_0$ its zero projection, $P=1-\Pi_0$, and $\rho=\langle X\rangle$. There are $\delta>0$ and $C<\infty$ such that

$$
\boxed{
\sup_{|\operatorname{Re}z|\le\delta,\ 0<|\operatorname{Im}z|\le1}
\|\rho^{-1}P(H-z)^{-1}P\rho^{-1}\|\le C.
}
\tag{1}
$$

For every $s>1$, set $T_s=H^{-1/2}P\rho^{-s}$, with the inverse half-power defined on the parent ground complement. This is a compact bounded operator, and

$$
\boxed{
\lim_{\substack{z\to0\\\operatorname{Im}z\ne0}}
\rho^{-s}P(H-z)^{-1}P\rho^{-s}=T_s^*T_s
\quad\hbox{in operator norm}.
}
\tag{2}
$$

There is no angular restriction on the approach in (2). The limit agrees with the reduced zero Green operator constructed earlier. The critical bound (1) does not assert a norm limit at $s=1$. The unreduced resolvent contains its ground-state pole and is not claimed bounded at zero.

The already established compact-low-positive-energy physical LAP supplies the boundary values for $0<\lambda<\delta$. For $s>1$, these boundary values also converge to $T_s^*T_s$ as $\lambda\downarrow0$. Indeed the off-axis convergence (2) is uniform in a punctured complex neighborhood of zero, and one may take the existing positive boundary limit at each fixed $\lambda$.

## Fixed current

Use the self-adjoint filtered operator constructed in [low-current domain](su3-low-current-domain.md):

$$
A=\overline{F(H)P\mathcal A_{\rm raw}PF(H)}.
\tag{3}
$$

Choose $F=1$ on a neighborhood of zero, with fixed upper support in the small positive-current range. This operator preserves $P\mathcal H$, is zero on the parent ground space, and has $H\in C^1(A)$. On the ground complement its bounded first commutator is

$$
B=i[H,A]
=F(H)\bigl(2H+H\widehat KQ+Q\widehat KH\bigr)F(H),
\qquad \widehat K\in\mathcal B.
\tag{4}
$$

These are the actual assembled identities in [homogeneous positive current](su3-homogeneous-positive-current.md), including the signed angular cancellation and the child ground correction. In particular

$$
|B[u,v]|\le C\|H^{1/2}u\|\,\|H^{1/2}v\|
\tag{5}
$$

globally, because $F$ has compact upper-energy support. The current group acts on the homogeneous energy space and its dual with locally bounded norm.

Take a real smooth compact $\chi$ equal to one near $[0,2\delta]$, with nonnegative spectral support in a sufficiently small plateau of $F$. Shrinking that support in (4) gives

$$
N=\chi(H)B\chi(H)\ge cH\chi(H)^2\ge0,
\qquad c>0.
\tag{6}
$$

This is positivity proportional to energy, not a positive constant at zero. On $P\mathcal H$, $H$ is injective; a positive spectral gap is not used.

## Relative regularity

Use $\|V\|_{\rm rel}=\|H^{-1/2}VH^{-1/2}\|$ for a homogeneous form on $P\mathcal H$. Since the chosen charge differs from $H^{1/2}$ by a commuting unitary on this space, this norm equals the one used with inverse charges in the preceding calculations.

The exact extracted charge pair, followed by its charge-square conversion, decomposes the localized current into

$$
N=2H\chi(H)^2+\sum_a V_a+E_{\rm dec}+E_{\rm ins}.
\tag{7}
$$

The finite sum is over genuine proper channels after grouping auxiliary frame subdivisions. Each $V_a$ is the actual cut lift of the doubly model-energy-localized ground-compressed child Hamiltonian remainder. The scalar charts have no such child remainder. The error forms retain the compact radial, omitted-mass, bulk, signed overlap and spectral-insertion terms. This decomposition uses fixed filters with nested plateaus; it does not assume that a filtered coefficient remains inside its original cone.

Each term in (7) now has relative Dini regularity for a stated reason:

* The [homogeneous zero-current calculation](su3-homogeneous-zero-current.md), equations (6)--(8), proves relative power approximation and a polynomial relative commutator bound for $E_{\rm dec}$.
* The [compact child cutoff](ground-preserving-homogeneous-cutoff.md) supplies the homogeneous identification and polynomial generator comparison. The [relative child-current tail](relative-child-current-tail.md), equations (25)--(26), (36), and (38)--(40), then proves a relative Hölder orbit for each $V_a$. Its product space retains all positive child spectrum, and its compact child cutoff annihilates the complete child ground space.
* The [homogeneous model-energy insertion](homogeneous-model-energy-insertion.md), equations (3), (25)--(30), and (34), proves a power-rate relative approximation and relative Hölder orbit for $E_{\rm ins}$. Its Hamiltonian defect is controlled in the dual model charge graph; the small neck mismatch is never assigned an unproved derivative bound. The pure outer frame subdivision is grouped before spectral insertion. The compact-kernel argument uses enough local derivatives for its actual finite differential order, supplied by $H^k\psi(Q)PQ^{-1}=Q^{2k-1}\psi(Q)P$ and local Hardy control.

For completeness the principal term also has a direct relative commutator bound. Set $\varphi(x)=2x\chi(x)^2$. The almost-analytic resolvent formula expresses its relative commutator using two copies of $(H-z)^{-1}$ and the bounded form representative $H^{-1/2}[A,H]H^{-1/2}$. Thus

$$
\|H^{-1/2}[A,\varphi(H)]H^{-1/2}\|
\le C\int|\bar\partial\widetilde\varphi(z)|\,
|\operatorname{Im}z|^{-2}\,d^2z<\infty.
\tag{8}
$$

Choose the almost-analytic extension of sufficiently high order. The identity is first tested with lower spectral cutoffs and then extended by the integral bound. It does not multiply an ordinary commutator estimate by unbounded inverse half-powers. Integration under the locally bounded homogeneous group gives a relative Lipschitz orbit for $\varphi(H)$.

Taking the minimum of the positive Hölder exponents for the finite decomposition proves

$$
\|e^{itA}Ne^{-itA}-N\|_{\rm rel}\le C|t|^\gamma,
\qquad |t|\le1,\quad\gamma>0.
\tag{9}
$$

In particular its relative Dini integral is finite. The earlier ordinary localized Dini theorem alone would not yield (9); the homogeneous cutoff, insertion and domain estimates are essential to this assembly.

## Physical source and limit

The [all-rank zero Green calculation](all-rank-zero-green.md) gives

$$
H^{-1/2}P\rho^{-1}\in\mathcal B,
\qquad H^{-1/2}P\rho^{-s}\in\mathcal K\quad(s>1),
\tag{10}
$$

where $\mathcal K$ denotes compact operators. The actual mixed generator estimate is stronger than separate inverse-energy and generator bounds:

$$
H^{-1/2}AP\rho^{-1}\in\mathcal B.
\tag{11}
$$

It follows from [homogeneous zero current](su3-homogeneous-zero-current.md), equation (5), after replacing inverse charge by inverse energy root. The domain of $A$ contains $D(\rho)$. The range of $P\rho^{-1}$ lies there because $\rho P\rho^{-1}=1-\rho\Pi_0\rho^{-1}$ is bounded by the known first ground moment. Thus the source $W=P\rho^{-1}$ satisfies both the domain and mixed source hypotheses of the [relative zero criterion](relative-mourre-zero-criterion.md).

Equations (3)--(6) and (9) verify its current hypotheses. Applying that criterion with (10)--(11) proves (1). For $s>1$, use $W=P\rho^{-s}$ and the bounded factor $\rho^{-(s-1)}$. Compactness in (10) then gives (2), with limit exactly $T_s^*T_s$.

Only the zero eigenspace was removed anywhere in this application. The small positive interval is already purely absolutely continuous by the previous local LAP; the new result strengthens its control at its zero endpoint. It does not extend the interval to arbitrary positive energies, make constants quantitative in rank, or establish an interacting higher-rank product theorem. The question of unbounded positive point spectrum remains open.
