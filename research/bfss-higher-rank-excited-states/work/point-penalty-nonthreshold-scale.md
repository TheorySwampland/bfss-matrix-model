# Point penalty nonthreshold scale

Date: 2026-10-20. Batch: 057. Status: the actual strict current gives the sharp second-moment continuum penalty exponent away from cluster thresholds, with a quantitative parent-band expansion at rank three. No parent eigenspace is shown to be nonzero. New deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [rank-three nonthreshold current](su3-nonthreshold-continuous-resolvent.md), [rank-four parent point removal](su4-nonthreshold-point-removal.md), [threshold penalty scale](point-penalty-continuum-scale.md), the [exact singleton form packets](superspin-route.md#transfer-to-the-exact-operator), and the local finite-source column in [dressed annular packets](threshold-lap-scaling-obstruction.md#dressed-annular-packet). The existing current and source constructions are used at their proved scopes; they are not rerun.

## Result

For $H=H_3$, fix a positive energy $e$ outside the child threshold set. Put

$$
P=\mathbf1_{\{e\}}(H),\qquad Q=1-P,\qquad d=\operatorname{rank}P,
$$

and let $\lambda_j(\delta,e)$ be the ordered eigenvalues of the compact-resolvent form

$$
\mathfrak a_{\delta,e}[u]
=\|(H-e)u\|^2+\delta\|\rho u\|^2,
\qquad \rho=\langle X\rangle.
\tag{1}
$$

The actual reduced current gives

$$
\boxed{\lambda_{d+1}(\delta,e)\ge c_e\delta^{1/2}.}
\tag{2}
$$

At rank three, the actual point-space moment matrix
$M=P\rho^2P|_{P\mathcal H}$ is bounded and the low band satisfies

$$
\boxed{
\lambda_j(\delta,e)=\delta\mu_j+O_e(\delta^{3/2}),
\quad 1\le j\le d,\qquad
\|\Pi_\delta-P\|=O_e(\delta^{1/2}).
}
\tag{3}
$$

Here $\mu_j$ are the eigenvalues of $M$, and $\Pi_\delta$ projects onto these $d$ auxiliary levels. The assertions include $d=0$.

An actual all-singleton form packet, smoothed by the physical resolvent while retaining its position moment, supplies the matching upper bound. For every fixed $k\ge1$,

$$
\boxed{
c_e\delta^{1/2}\le\lambda_{d+k}(\delta,e)
\le C_{e,k}\delta^{1/2}.
}
\tag{4}
$$

This conclusion requires no positive child eigenstate. It also holds at rank four outside its cluster threshold set, although the parent expansion (3) remains a rank-three statement. The upper packet construction itself works at every fixed rank and every fixed positive energy on the full physical Hilbert space. It makes no assertion that every prescribed rotation or superspin type admits the same singleton packet.

This is different from the exponent $2/3$ at an actual child threshold in the preceding note. Both statements concern the same polynomial second-moment penalty. The new exponent $1/2$ is obtained directly from the strict current, without taking an unsupported endpoint limit in a family of weighted LAP estimates.

## Residual and position uncertainty

Here is the abstract implication needed for (2). Suppose $P$ is a finite-rank reducing projection, and a self-adjoint reduced current $A$ strongly reduces $Q\mathcal H$ and satisfies

$$
\begin{gathered}
H\in C^1(A),\qquad B=i[H,A]\in\mathcal B,\\
D(\rho)\subset D(A),\qquad \|A\rho^{-1}\|\le K_A.
\end{gathered}
\tag{5}
$$

Assume there is a real $g\in C_c^\infty(\mathbb R)$ with $0\le g\le1$, equal to one for $|\lambda-e|\le a$, $a>0$, and a strict localized estimate

$$
Qg(H)Bg(H)Q\ge c\,Qg(H)^2Q,\qquad c>0.
\tag{6}
$$

The original current may have a compact error. Its absorption on a sufficiently small reduced spectral neighborhood is part of obtaining (6), rather than an extra positivity assumption about the unreduced parent.

The $C^1$ functional calculus gives the bounded commutator
$[A,g(H)]$. Put

$$
C_A=K_A+\|[A,g(H)]\|.
$$

For $u\in D(\rho)$,

$$
\|Ag(H)u\|
\le \|g(H)Au\|+\|[A,g(H)]u\|
\le C_A\|\rho u\|.
\tag{7}
$$

This proves the required current-domain statement for the filtered vector. No assumption that $g(H)$ preserves the full position domain is made.

Let $u\in D(H)\cap D(\rho)\cap Q\mathcal H$ have norm one and write
$r=\|(H-e)u\|$. The spectral theorem gives

$$
\|(1-g(H))u\|\le r/a.
\tag{8}
$$

When $r\le a/2$, the vector $v=g(H)u$ has norm at least $1/2$, remains in $Q\mathcal H$, and has residual at most $r$. The bounded commutator form, (6), and (7) imply

$$
\frac c4
\le\langle v,Bv\rangle
\le2\|(H-e)v\|\,\|Av\|
\le2C_A r\|\rho u\|.
\tag{9}
$$

The middle inequality uses the real scalar center $e$ only to cancel its contribution to the commutator. It does not require $Av\in D(H)$. The weak commutator is defined on $D(H)\cap D(A)$ and agrees there with the bounded extension in (5).

If $r>a/2$, use $\|\rho u\|\ge1$. Consequently, with

$$
\kappa_e=\min\left\{\frac a2,\frac{c}{8C_A}\right\}>0,
$$

the normalized global inequality on the reduced space is

$$
\boxed{
\|(H-e)u\|\,\|\rho u\|\ge\kappa_e.
}
\tag{10}
$$

It holds for every vector in the form domain of (1), not only for a vector already supported in the narrow spectral band. The energy filter in the proof controls the discarded band using the actual residual.

Writing $m=\|\rho u\|^2$, equation (10) gives

$$
\mathfrak a_{\delta,e}[u]
\ge\frac{\kappa_e^2}{m}+\delta m
\ge2\kappa_e\delta^{1/2}.
\tag{11}
$$

Homogeneity extends this to all unnormalized vectors in the reduced form domain. Every $(d+1)$-dimensional trial space in the full form domain has a nonzero vector orthogonal to $P\mathcal H$. Min-max therefore proves (2), with $c_e=2\kappa_e$. This codimension argument does not require $P$ to preserve $D(\rho)$.

## Actual current input

At rank three, the [nonthreshold current](su3-nonthreshold-continuous-resolvent.md#parent-point-removal) is a bounded correction of the realized parent energy-filtered generator. The true finite point projection has the required current domain, its compression is a bounded finite-rank change, and the physical comparison gives $A\rho^{-1}\in\mathcal B$. The Hamiltonian commutator is bounded. On a sufficiently small neighborhood of $e$, remove its actual parent eigenspace and absorb the compressed compact error. These are precisely (5)–(6).

Only the eigenspace at $e$ needs to be removed. Local finiteness of the parent point spectrum allows a neighborhood with no other parent atom. Equivalently, one can first remove a larger finite point band and then restrict to such a neighborhood; the spectral pieces separated from $e$ are controlled by (8).

At rank four the same inputs follow from [nonthreshold point removal](su4-nonthreshold-point-removal.md#reduced-current) and its [physical-weight comparison](su4-nonthreshold-point-removal.md#physical-weight-and-scope). Thus (2) also holds there with $d=\dim\ker(H_4-e)$ at a positive nonthreshold energy. The auxiliary form has compact resolvent by the existing physical elliptic and confinement argument.

The rank-four current gives the codimension lower bound, and the singleton trial spaces below give its sharp upper scale. Its known parent half-position moment does not put the parent eigenspace in $D(\rho^2)$, so the expansion (3) is not asserted for rank four. Current-domain regularity alone is not a replacement for that spatial moment.

The constants in (10) depend on the strict current margin, the physical current bound, the chosen filter, and its energy width. They are finite at the fixed nonthreshold energy. No lower bound uniform at a child threshold or at increasing physical energy has been obtained.

## Parent block

For rank three, all-label decay gives

$$
\rho^2P\in\mathcal B.
\tag{12}
$$

Define $B_P=Q\rho^2P$. Restrict (1) to $Q\mathcal H$ and call its associated operator $T_\delta$. The exact bounded off-diagonal form decomposition is

$$
A_{\delta,e}
=
\begin{pmatrix}
\delta M&\delta B_P^*\\
\delta B_P&T_\delta
\end{pmatrix},
\qquad
T_\delta\ge2\kappa_e\delta^{1/2}.
\tag{13}
$$

This is a form decomposition. It does not presume that the unbounded sum
$(H-e)^2+\delta\rho^2$ has the naive intersection operator domain.

Min-max on the parent space puts the first $d$ levels below $C\delta$. For any one of these levels, the complementary component of an eigenvector is exactly

$$
y=-\delta(T_\delta-\lambda)^{-1}B_Px,
\qquad
\|y\|\le C_e\delta^{1/2}\|x\|.
\tag{14}
$$

Its finite parent equation subtracts the positive matrix
$\delta^2B_P^*(T_\delta-\lambda)^{-1}B_P$, whose norm is $O_e(\delta^{3/2})$. Finite-dimensional min-max and equality of the two low-band dimensions prove (3), by the same exact Schur argument as in the threshold note.

Therefore, for every fixed $1/2<\zeta<1$ and sufficiently small $\delta$,

$$
\operatorname{rank}\mathbf1_{[0,\delta^\zeta)}(A_{\delta,e})=d.
\tag{15}
$$

As before, the onset is not numerically known, and the equality does not establish that either side is positive.

## Unconditional physical continuum upper bound

The required trial vectors can be constructed without an internal eigenstate. At any fixed rank $N\ge2$ and fixed $e>0$, the [singleton charge estimate](singleton-threshold.md#charge-estimate-under-dilation) and the [two-charge application](superspin-route.md#transfer-to-the-exact-operator) give normalized physical form-domain vectors $\psi_R$ with

$$
cR\le\rho\le CR\quad\text{on their support},\qquad
\|(H_N+1)^{-1/2}(H_N-e)\psi_R\|\le C_{N,e}R^{-1}.
\tag{16}
$$

The source amplitude is supported on a fixed regular singleton shape patch and annulus, with the radial oscillation at energy $e$. It carries the exact fast vacuum, slice density, gauge reconstruction and finite normalizer action. A small labeled patch and its disjoint finite translates provide a nonzero physical amplitude at every fixed rank.

The restriction $N\ge5$ in the complete superspin admission theorem is needed to admit every prescribed superspin type. It does not restrict the local charge computation producing (16) in the unrestricted physical Hilbert space. No claim about all fixed types at rank three or four is imported.

Equation (16) is a form residual; using it directly as the unweighted residual in (1) would be invalid. Instead set

$$
S_e=(1+e)(H_N+1)^{-1},\qquad v_R=S_e\psi_R,
\qquad w_R=(H_N+1)^{-1/2}(H_N-e)\psi_R.
$$

Spectral calculus gives the actual Hilbert-space identities

$$
\begin{aligned}
v_R-\psi_R&=-(H_N+1)^{-1/2}w_R,\\
(H_N-e)v_R&=(1+e)(H_N+1)^{-1/2}w_R.
\end{aligned}
\tag{17}
$$

Thus $v_R\in D(H_N)$, its norm tends to one, and both displayed norms are $O_{N,e}(R^{-1})$.

The first position norm also survives this nonlocal smoothing. Choose one self-adjoint physical charge $\mathcal Q$ normalized by $\mathcal Q^2=H_N$. Its first-order differential symbol gives bounded $[\mathcal Q,\rho]$. For a domain proof use bounded smooth increasing truncations $\rho_L$ with uniformly bounded gradients. They preserve the charge domain by the scalar product rule, and

$$
[\rho_L,(\mathcal Q\pm i)^{-1}]
=(\mathcal Q\pm i)^{-1}
[\mathcal Q,\rho_L](\mathcal Q\pm i)^{-1}
\tag{18}
$$

is uniformly bounded. Passing $L\to\infty$ yields

$$
\|\rho(\mathcal Q\pm i)^{-1}u\|
\le \|\rho u\|+C_N\|u\|,
\qquad u\in D(\rho).
$$

Factor $(H_N+1)^{-1}=(\mathcal Q-i)^{-1}(\mathcal Q+i)^{-1}$. It follows that

$$
\boxed{
\|(H_N-e)v_R\|\le C_{N,e}R^{-1},\qquad
\|\rho v_R\|\le C_{N,e}R.
}
\tag{19}
$$

The intermediate charge need not preserve a fermion parity, but its product resolvent is the actual function of $H_N$ and does preserve every reducing symmetry. The construction here only needs the full physical space.

For any fixed integer $m$, choose $m$ input packets in disjoint radial shells at fixed multiples of $R$. Their synthesis $T_R:\mathbb C^m\to\mathcal H_N$ is an isometry. The estimates above hold on this entire finite span:

$$
\begin{aligned}
\|(S_e-I)T_R\|&\le C_{N,e,m}R^{-1},\\
\|(H_N-e)S_eT_R\|&\le C_{N,e,m}R^{-1},\\
\|\rho S_eT_R\|&\le C_{N,e,m}R.
\end{aligned}
\tag{20}
$$

In particular $S_eT_R$ has a uniformly positive Gram matrix for large $R$. Its output vectors need not have disjoint support; (20) replaces that property. Min-max and $R=\delta^{-1/4}$ prove the unconditional bound

$$
\boxed{
\lambda_m^{(N)}(\delta,e)\le C_{N,e,m}\delta^{1/2},
\qquad e>0,\quad N\ge2,\quad m<\infty.
}
\tag{21}
$$

All three parameters are fixed before $\delta\downarrow0$. No uniformity in growing rank, energy or trial dimension is claimed.

At a nonthreshold rank-three or rank-four energy, take $m=d+k$. Combined with (2), equation (21) proves (4). This upper bound requires no parent trial vector or parent spatial moment. Thus the sharp rank-four continuum conclusion does not silently assume the moment needed for (3).

## Upper crossover near a positive child threshold

The finite positive-child column gives a stronger upper estimate near its actual opening threshold. Fix a positive SU(2) child eigenvalue $\tau$, and let
$0\le\kappa\le\kappa_0$ be the center kinetic energy. Choose a normalized smooth angular vector $a$ in the actual binary angular channel and a scalar $\chi\in C_c^\infty((1,2))$ of unit $L^2$ norm. With $k=\sqrt{2\kappa}$, set

$$
f_R(r,\omega)
=R^{-1/2}r^{-4}\chi(r/R)e^{ikr}a(\omega).
\tag{22}
$$

The $r^{-4}$ factor identifies the nine-dimensional radial measure with $dr$. In this identification the center kinetic operator is

$$
T_y=-\frac12\partial_r^2+
\frac{-\Delta_{S^8}+12}{2r^2}.
$$

Hence

$$
\|(T_y-\kappa)f_R\|
\le C_a(\sqrt\kappa R^{-1}+R^{-2}).
\tag{23}
$$

All fixed outer Sobolev norms are bounded uniformly for $0\le\kappa\le\kappa_0$. The existing finite-source identity for $W_\tau=I_\tau+X_7$ in [opening dressing](opening-threshold-fast-dressing.md#smooth-opening-gain-beyond-five-halves) therefore gives, after normalization,

$$
\begin{aligned}
\|(H_3-\tau-\kappa)W_\tau f_R\|
&\le C_{\tau,a,\kappa_0}
(\sqrt\kappa R^{-1}+R^{-2}+R^{-3}),\\
\|\rho W_\tau f_R\|&\le C_{\tau,a,\kappa_0}R.
\end{aligned}
\tag{24}
$$

This is the actual Hilbert-space remainder of the finite column, rather than its weaker form-dual extension. The column is local and properly supported, so fixed finite families in separated shells give controlled trial spaces. Squaring the first line and choosing

$$
R=\max\{\delta^{-1/6},(\kappa/\delta)^{1/4}\}
$$

gives the uniform upper estimate

$$
\boxed{
\lambda_m^{(3)}(\delta,\tau+\kappa)
\le C_{\tau,m,\kappa_0}
\left(\delta^{2/3}+\sqrt{\kappa\delta}\right),
\qquad 0\le\kappa\le\kappa_0.
}
\tag{25}
$$

At $\kappa=0$ this recovers the threshold scale. For $\kappa=O(\delta^{1/3})$, it remains $O(\delta^{2/3})$; at fixed positive nonthreshold $\kappa$, the nonthreshold theorem gives the different sharp exponent $1/2$. Equation (25) is a uniform upper crossover, not a matching two-parameter lower theorem. The strict-current constants have not been quantified as $\kappa\downarrow0$.

For a prescribed ordinary Spin(9) type, the positive-child packet is available only when its actual Spin(8) branching multiplicity in the binary channel is nonzero. Choose and normalize that angular amplitude first; multiplying by the radial phase then does not change its type or its norm. There is no equal-block outer exchange condition for $2+1$. In the full physical space one nonzero angular amplitude suffices. Also, $\kappa=0$ in (25) does not authorize replacing the positive child energy $\tau$ by zero: the accepted finite column uses positive-child Schwartz words. Its proof is not extended here to a zero child.

## Scope

The two continuum exponents now have distinct actual mechanisms. A strict nonthreshold current forces residual times first position norm to stay positive, while a slowly varying threshold opening can have residual of order $R^{-2}$. Resolvent smoothing converts the already available singleton form packets into admissible operator-domain penalty trials without losing their position scale.

At nonthreshold energies the polynomial penalty has a sharp $\delta^{1/2}$ continuum scale for ranks three and four. At rank three any actual parent band is linear with the finer error and projection rate in (3). At positive child thresholds, the preceding $\delta^{2/3}$ result still applies. These scales can guide a certified spectral enclosure, but none supplies the missing actual linear band.

No moment constant, strict-current margin or auxiliary spectral enclosure has been numerically evaluated. The new results do not construct or exclude positive point spectrum, do not bound it at unbounded energy, and do not settle the higher-rank assertion.
