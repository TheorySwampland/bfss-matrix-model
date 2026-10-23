# Physical instability of the linear balance dual

The balance penalty admits an exact quadratic-fermion lower comparison. For every nonzero constant dual parameter, however, that comparison is unitarily equivalent to a rescaled BFSS operator with a strictly negative quartic term added. Actual physical commuting packets make its quadratic form unbounded below. This is a failure of the quadratic dual reference itself, before any instantaneous scalarization.

A second consequence uses the accepted actual zero state and the bosonic filling bound: its dilated image gives a negative native Rayleigh quotient with a rank-uniform coefficient at fixed nonzero dual parameter. Compact approximation preserves the negative sign at each rank, but no rank-uniform containing radius or color cap is supplied. The result therefore leaves bounded-domain, position-dependent dual fields available, with their actual spatial and chronological costs retained.

These are batch-82 derivations, pending independent review. They concern a comparison operator, not the nonnegative physical BFSS Hamiltonian or the genuine nonnegative balance penalty. The original positive point-spectrum question remains unresolved.

## Exact quadratic dual

On the full physical space use the doubled native operator and its separate ordinary forms

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
\mathscr H=K+V+F,\\
K=-h^2\Delta,\qquad V=2U\ge0,\qquad F=2\Phi,
\qquad B=\Phi+2U=F/2+V.
\end{gathered}
\tag{1}
$$

The prescribed physical realization has $\mathscr H\ge0$. For $\kappa>0$ the genuine joint reference is $\mathscr H_\kappa=\mathscr H+\kappa B^2\ge0$. A bounded real scalar field $v(y)$ commutes with $B(y)$, and completing the square gives the exact multiplication identity

$$
\kappa B^2-vB+\frac{v^2}{4\kappa}
=\kappa\left(B-\frac v{2\kappa}\right)^2\ge0.
\tag{2}
$$

Thus, on every bounded Dirichlet domain with the same boundary condition,

$$
\boxed{
\mathscr H_\kappa\ge\mathscr H_v,
\qquad
\mathscr H_v
=K+(1+v)V+(1+v/2)F-\frac{v^2}{4\kappa}.
}
\tag{3}
$$

All finite-Fock modes remain. The comparator is quadratic in fermions, whereas $B^2$ need not be. No derivative of $v$ is taken in (2)–(3). Since bounded-domain matrix potentials are bounded and the Dirichlet operators have compact resolvent, min--max gives the genuine trace comparison

$$
\operatorname{Tr}e^{-\beta\mathscr H_{\kappa,D}}
\le\operatorname{Tr}e^{-\beta\mathscr H_{v,D}},
\qquad \beta>0.
\tag{4}
$$

This uses eigenvalue ordering, not operator monotonicity of the exponential. It is valid before or after a common invariant physical restriction. Its usefulness requires a finite, sufficiently small right side. Nonnegativity of the left-hand operator does not imply nonnegativity of its lower comparator.

## Exact dilation identity for a constant dual

Now take $v\in\mathbb R$ constant. For $a>0$ and $\sigma\in\{-1,1\}$ define the physical unitary

$$
(W_{a,\sigma}f)(y)=a^{9d/2}f(\sigma a y).
\tag{5}
$$

Coordinate inversion and scalar dilation preserve gauge equivariance, all Spin(9) types and fermion parity. The homogeneous forms satisfy, on their common smooth compact physical core,

$$
W_{a,\sigma}^*KW_{a,\sigma}=a^2K,
\quad
W_{a,\sigma}^*VW_{a,\sigma}=a^{-4}V,
\quad
W_{a,\sigma}^*FW_{a,\sigma}=\sigma a^{-1}F.
\tag{6}
$$

For $v\ne-2$, put

$$
c=1+\frac v2,\qquad
a=|c|^{1/3},\qquad \sigma=\operatorname{sgn}c,
\qquad
\gamma(v)=\frac{v^2}{4|c|^{4/3}}.
\tag{7}
$$

The kinetic and Yukawa coefficients after (6) are both $|c|^{2/3}$. The remaining quartic coefficient is determined exactly by

$$
(1+v)-c^2=-\frac{v^2}{4}.
\tag{8}
$$

Consequently,

$$
\boxed{
W_{a,\sigma}^*\mathscr H_vW_{a,\sigma}
=|c|^{2/3}\mathscr H-\gamma(v)V-\frac{v^2}{4\kappa}.
}
\tag{9}
$$

Equation (9) is an exact differential and quadratic-form identity on the physical core. It is also an identity between the corresponding bounded-domain Dirichlet operators after mapping the domain: if $f$ is supported in $D$, then $W_{a,\sigma}f$ is supported in $\sigma a^{-1}D$. It is not a same-domain identity unless that spatial change is included.

For $v\ne0,-2$, $\gamma(v)>0$. The dual therefore weakens the quartic confinement relative to the supersymmetric kinetic/Yukawa cancellation. For the often useful range $v>-1$, the equivalent frozen statement is

$$
(2+v)-2\sqrt{1+v}
=\bigl(\sqrt{1+v}-1\bigr)^2>0
\quad(v\ne0),
\tag{10}
$$

but (9) proves the full physical comparison without substituting frozen frequencies for the Hamiltonian.

## Actual physical instability

The [actual fixed-rank commuting packet](commuting-forest-squeeze-gram.md#actual-fixed-rank-packet-limit) gives normalized smooth compact physical vectors $g_R$ with every pair separated on a fixed regular cone. The honest fast gate, physical density, gauge action, all root-plane interactions and full charge remainder are retained. At each fixed rank,

$$
q_{\mathscr H}[g_R]=O_N(R^{-2}),
\qquad
\langle g_R,Vg_R\rangle=b_NR+o_N(R),
\qquad b_N>0.
\tag{11}
$$

Here the constants include only the fixed-rank canonical-to-native conversion. The second estimate follows from the actual multiplier identity $M_\alpha^2=V_BI$ and equation (21) of that note; the first is its complete physical charge estimate. Their supports lie in annuli $a_NR\le|y|\le A_NR$, so a geometrically separated sequence of radii gives disjoint supports.

For $v\ne0,-2$, inserting (11) into (9) yields

$$
\boxed{
q_{\mathscr H_v}[W_{a,\sigma}g_R]
=-\gamma(v)b_NR+o_N(R)
-\frac{v^2}{4\kappa}\longrightarrow-\infty.
}
\tag{12}
$$

At the exceptional parameter $v=-2$, the comparator is $K-V-1/\kappa$. Choose a nonzero normalized smooth compact physical vector $f$ supported in an annulus. Its potential expectation is strictly positive, because the polynomial $V$ vanishes only on a set of ambient measure zero. Ordinary dilation gives

$$
q_{\mathscr H_{-2}}[W_{a,1}f]
=a^2\langle K\rangle_f-a^{-4}\langle V\rangle_f
-\frac1\kappa\longrightarrow-\infty
\quad(a\downarrow0).
\tag{13}
$$

Thus every nonzero constant dual has an unbounded-below quadratic form on the actual compact physical core. At $v=0$ it is exactly the original nonnegative operator.

No global Friedrichs realization or heat semigroup is postulated for the unstable comparator. Indeed any self-adjoint realization extending this core would have spectrum unbounded below, so $e^{-\beta\mathscr H_v}$ could not be a bounded operator for positive $\beta$. The bounded-domain inequality (4) remains correct. It cannot be extended to a finite global heat reference by ignoring this instability.

For a finite-volume consequence, fix $N$, $v\ne0$, a desired negative depth $A>0$, and an integer $m$. Choose $m$ sufficiently far, disjoint packets in (12), or disjoint dilates in (13). A bounded invariant ball $D$ contains their supports. Cross forms vanish by locality, so their span has

$$
q_{\mathscr H_{v,D}}[u]\le-A\|u\|^2,
\qquad
\dim\operatorname{span}\{u_1,\ldots,u_m\}=m.
\tag{14}
$$

Min--max therefore gives

$$
\boxed{
\lambda_m(\mathscr H_{v,D})\le-A,
\qquad
\operatorname{Tr}e^{-\beta\mathscr H_{v,D}}\ge m e^{\beta A}.
}
\tag{15}
$$

The domain in (15) can depend on $N,v,A,m$. Intersecting the span in (14) with the orthogonal complement of any prescribed rank-$r$ subspace leaves dimension at least $m-r$. Hence a fixed finite-codimension depletion also cannot repair the global or increasing-ball dual reference. This is not a statement that the particular bounded capped native domains used in the source cover contain those packets.

## Negative trial from the accepted zero state

There is a separate quantitative consequence which does not move a trial indefinitely down a valley. Let $\Omega_N$ be a normalized actual zero state from the stipulated secondary input. Uniqueness and Spin(9) singlet structure are not needed here. The accepted [ground-state weighted regularity](ground-spectral-measure.md#weighted-regularity) proves that its ordinary kinetic, quartic and absolute Yukawa expectations are finite. After the exact native unitary conversion, write

$$
K_0=\langle\Omega_N,K\Omega_N\rangle,
\quad V_0=\langle\Omega_N,V\Omega_N\rangle,
\quad F_0=\langle\Omega_N,F\Omega_N\rangle,
\qquad K_0+V_0+F_0=0.
\tag{16}
$$

The function $a^2K_0+a^{-4}V_0+a^{-1}F_0$ is nonnegative and has value zero at $a=1$, because it is the physical energy of $W_{a,1}\Omega_N$. Differentiating these finite scalar coefficients at its minimum gives $2K_0-4V_0-F_0=0$, and hence

$$
K_0=V_0>0,\qquad F_0=-2V_0.
\tag{17}
$$

This is a dilation argument on finite forms, with no unsupported domain assertion for the unbounded dilation generator.

The canonical-to-native scale is

$$
X=s_Ny,\qquad s_N=\sqrt d\,N^{-1/6},
\qquad
\mathscr H=\frac{2}{dN^{1/3}}\,h_N
\quad\text{after unitary coordinate conversion}.
\tag{18}
$$

Applying the [bosonic filling bound](point-bosonic-filling-bound.md), including its full finite-rank correction, to $K+V$ gives

$$
\begin{aligned}
V_0&\ge b_N^{\rm fill}:=\frac{\mathfrak B_N}{dN^{1/3}},\\
\mathfrak B_N
&=\frac{27\pi^{2/3}}{5\,2^{5/3}}
N^{2/3}(N-1)^{5/3}
-\frac{27}{4\pi^{1/3}}N,\\
\lim_{N\to\infty}b_N^{\rm fill}
&=c_B:=\frac{27\pi^{2/3}}{5\,2^{5/3}}>0.
\end{aligned}
\tag{19}
$$

If the displayed finite-rank lower bound is negative at a small rank, the actual strictly positive $V_0$ in (17) is used instead. For every $v\ne0,-2$, equation (9) gives the exact actual trial value and its large-rank consequence:

$$
\boxed{
\begin{aligned}
q_{\mathscr H_v}[W_{a,\sigma}\Omega_N]
&=-\gamma(v)V_0-\frac{v^2}{4\kappa}\\
&\le-\gamma(v)b_N^{\rm fill}-\frac{v^2}{4\kappa},\\
\limsup_{N\to\infty}
q_{\mathscr H_v}[W_{a,\sigma}\Omega_N]
&\le-\gamma(v)c_B
\quad\text{for fixed }v\ne0,-2.
\end{aligned}}
\tag{20}
$$

The last inequality holds for any positive sequence $\kappa_N$, since the omitted constant is nonpositive. The form value in (20) is the finite integral on the common $K,V,|F|$ domain, not a claim that a global semibounded comparator has been constructed.

Smooth compact physical approximation in those ordinary form norms makes (20) a compact Dirichlet trial at each fixed rank, with arbitrarily small error. The first ground-state radial moment pays the absolute Yukawa integral, and the finite kinetic and quartic forms pay the cutoff errors. The containing native radius and cap may depend on rank. In particular, the known ground-state moments do not supply capture in the fixed scalar-well domain or the source cover.

## Bounded variable dual on the scalar well

There is a different bounded-domain limitation after scalarization, including for a variable dual. Use the actual domains $D_N$ and scalar trial $u_N$ of [the scalar-balance well](core-scalar-balance-well.md), with $r^2\approx3$, $U\approx4$ and positive offset $G-2U>1/8$. That theorem supplies an actual pointwise Fock level $0\le B\le\Lambda/d$, independent of any choice of $v$. If $|v(y)|\le V_*<\infty$, then at that same level

$$
V_v+\Psi_v
=-2U+(2+v)B-\frac{v^2}{4\kappa}
\le-2U+\frac{(2+V_*)\Lambda}{d}.
\tag{21}
$$

Here $V_v=2(1+v)U-v^2/(4\kappa)$ and $\Psi_v=(2+v)\Phi$ are respectively the scalar and quadratic-fermion potentials in (3). One term in the complete finite-Fock trace therefore gives the same upper bound for $V_v-\beta^{-1}\log\operatorname{Tr}_{\mathcal F}e^{-\beta\Psi_v}$. With $\mathscr L_{v,\beta,D_N}$ denoting this genuine scalar comparison,

$$
\boxed{
\langle u_N,\mathscr L_{v,\beta,D_N}u_N\rangle
\le-\frac54+o(1)+\frac{(2+V_*)\Lambda}{d},
\qquad \beta>0,\quad\kappa>0.
}
\tag{22}
$$

The error is uniform in the time, penalty and such bounded variable duals. This is a scalar Rayleigh bound on the fixed capped well, not a physical matrix Rayleigh bound there. If a finite real scalar partition covers $D_N$ with total IMS cost $o(1)$, apply (22) before summing the partitioned trials. Even when different branches use different bounded duals, times and penalties, at least one normalized branch still has scalar Rayleigh quotient at most $-5/4+o(1)$.

This applies in particular to the actual two-temperature partition and the [clipped quadratic dual](core-joint-clipped-dual-heat.md), where $|v_i|\le1/2$. Its explicit entropy threshold satisfies, using its own constants $c_1\le3/4$, $r_1=3r_0/4$ and $M_1^{\rm cap}=5M_0/4$,

$$
\boxed{
\frac{\epsilon_*}{\tau}
\le\frac{c_1^2r_1^2}{2592(M_1^{\rm cap})^4}
\le\frac{r_0^2}{20000M_0^4}
\le\frac1{20000r_0^2}.
}
\tag{23}
$$

The last inequality uses the original row cap $M_0\ge r_0$ on a nonempty annulus. Thus on the negative branch above, with $r_0^2$ close to three, the first term $e^{-d\epsilon_*}\operatorname{Tr}e^{-\tau d\mathscr L_{v,D}}$ in the clipped theorem's equation (31) has a positive extensive exponent at least $\tau(5/4-o(1))-\epsilon_*$. Its further bound in terms of the unpenalized scalar heat and the frozen gain is no smaller. The stated combined balance-and-entropy certificate therefore cannot close all branches of this finite cover on the scalar well. This does not bound the true chronological entropy or matrix heat, and no physical source capture in the well is asserted.

## Scope of the obstruction

The exact penalty $\kappa B^2$ retains positivity. Its constant linear dual discards the square in (2), and (9) identifies the resulting loss as a negative quartic coefficient after an honest physical unitary change of scale. This mechanism is different from choosing a favorable Fock level independently at each point in the [instantaneous scalar well](core-scalar-balance-well.md).

For position-dependent $v(y)$, (2)–(4) remain valid on a bounded domain, but (9) is not a pointwise substitution rule. A position-dependent dilation changes the kinetic metric, Jacobian and domain; its derivatives must be paid. Likewise an actual moving quadratic-fermion heat calculation must retain the chosen bounded domain, scalar shift and chronological evolution. A finite frozen free-energy improvement does not remove those requirements.

The entry was read in full. The new inputs are the algebraic square completion and exact homogeneous conjugation; physical packet, zero-state regularity and bosonic filling results are used at their accepted own-unit scopes. No new numerical calculation, external result, other research unit, forum or AGENTS2.md is a premise. No original BFSS negative energy, massive-window exclusion or positive eigenvalue construction is claimed.
