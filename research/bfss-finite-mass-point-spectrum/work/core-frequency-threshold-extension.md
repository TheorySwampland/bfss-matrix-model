# Native threshold count and spectral limit

For every fixed rank $q\ge2$ and every fixed $L<\infty$, the actual full-Gauss Dirichlet count satisfies

$$
\boxed{\qquad
\sup_{R\ge R_0}
\operatorname{Tr}1_{[0,L/R^2]}\!\left(H_q^D(B_R)\right)<\infty
\quad\text{for each }R_0>0.
\qquad}
\tag{1}
$$

Here $H_q$ is the canonical operator of [#70](../input/70-bfss-finite-mass-point-spectrum.md), with kinetic term $-\Delta/2$, and the ball uses its orthonormal trace metric. All Gauss-physical states, both fermion parities, and every rotation type are included. The result removes the $L<49/8$ restriction from the preceding [native count theorem](core-frequency-native-count.md). Its constants and onset remain fixed-rank quantities.

More precisely, an eventual upper bound is the finite count of a specified comparison space: one actual global kernel component and one free-center Dirichlet component for every proper unordered partition. Actual corrected test lifts also give a matching lower count away from its thresholds and convergence of every fixed scaled Dirichlet eigenvalue, as in (26)--(29). The upper proof applies the accepted full and polarized profile exhaustion to actual orthonormal native low vectors, then uses the center-charge liminf on their whole span. It applies at bounded nonzero scaled charge energy.

This is a sixty-first-batch application of the accepted September 24, 2026 threshold manuscript at source commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, under the authority specified in [the input register](../input/README.md). The precise inputs are the corrected lifts in [section 5](../input/openai/threshold-bound-state/sections/05-lifts.tex), `prop:test-lifts`, and the proper profiles, collision removal, charge liminf, and full exhaustion in [section 6](../input/openai/threshold-bound-state/sections/06-profiles.tex), `prop:profile-compactness`, `lem:collision-removal`, `prop:profile-liminf`, and `prof:full-exhaustion`. Their accepted proofs are not reopened here. The needed new native-domain and counting interfaces are proved below.

## Actual dilation and native domain

Fix one real unit charge spinor throughout. Write

$$
Q=Q_{\rm kin}+Q_{\rm pot},\qquad Q^2=H_q,
\qquad
D_\tau=Q_{\rm kin}+\tau Q_{\rm pot},\qquad \tau>0.
\tag{2}
$$

The potential part is quadratic in the original matrices. Put $D=9(q^2-1)$ and use the unitary dilation

$$
(\mathcal U_Ru)(x)=R^{D/2}u(Rx),\qquad \tau=R^3.
\tag{3}
$$

Then the exact charge identity is

$$
D_{R^3}\mathcal U_Ru=R\mathcal U_RQu.
\tag{4}
$$

Let $\iota_R$ be zero extension from the physical ball to the global physical space. The actual native form is the closure of the compactly supported physical charge form in $B_R$, so

$$
q_q^D[u]=\|Q\iota_Ru\|^2,
\qquad \iota_Ru\in D(Q).
\tag{5}
$$

At each fixed radius, the potential is bounded and this form domain is the physical part of $H_0^1(B_R;F_q)$. Thus its resolvent is compact. No assertion that a charge preserves the Dirichlet operator domain is used.

For

$$
\mathcal E_R(L)=
\operatorname{Ran}1_{[0,L/R^2]}\!\left(H_q^D(B_R)\right),
\qquad
v=\mathcal U_R\iota_Ru,
\tag{6}
$$

one has exactly

$$
\operatorname{supp}v\subset\overline{B_1},\qquad
\|v\|=\|u\|,
\qquad
\|D_{R^3}v\|^2\le L\|v\|^2.
\tag{7}
$$

These statements hold for the entire native spectral subspace. In particular, every fixed finite linear combination has the same charge bound with its own norm on the right.

The scaled vectors in (7) have bounded charge graph norm, rather than a charge output tending to zero. This is sufficient for the accepted profile results. Their local graph hypothesis follows from the scalar symbol identity

$$
[D_\tau,a]=-i\sigma(\nabla a),\qquad
\|\sigma(\nabla a)\|_{\rm op}=|\nabla a|/\sqrt2,
\tag{8}
$$

which is independent of $\tau$. Hence every fixed smooth compactly supported invariant multiplier preserves a uniformly bounded graph norm. The squared norm measures are tight because all vectors are supported in the same unit ball. This supplies exactly the tightness required by full exhaustion; it is tightness in the scaled coordinate, not an assumption of canonical position tightness as $R\to\infty$.

## Finite comparison space

Set $\mathcal K_n=\ker H_n$, $g_n=\dim\mathcal K_n$, and $\mathcal K_1=\mathbb C$, $g_1=1$. The preceding actual [fixed-rank argument](core-frequency-native-count.md#exact-threshold-count) gives $g_n<\infty$ for each fixed $n\ge2$. No value of $g_n$ is inserted in the present proof.

For a proper unordered partition $C=(n_1,\ldots,n_k)$ of $q$, let

$$
\begin{aligned}
\mathcal Z_C
&=\left\{(c_1,\ldots,c_k)\in(\mathbb R^9)^k:
\sum_\alpha n_\alpha c_\alpha=0\right\},\\
|c|^2&=\sum_\alpha n_\alpha|c_\alpha|^2,
\qquad d_C=9(k-1),\\
\mathcal V_C
&=\mathcal F_C\,\widehat\otimes\,
\widehat\bigotimes_{\alpha=1}^k\mathcal K_{n_\alpha}.
\end{aligned}
\tag{9}
$$

The center Clifford module $\mathcal F_C$ and graded equal-block permutations are exactly those of the accepted profile space. In particular

$$
v_C:=\dim\mathcal V_C
=2^{8(k-1)}\prod_\alpha g_{n_\alpha}<\infty.
\tag{10}
$$

The center measure is the flat measure in the displayed orthonormal trace metric, with the source's fixed normalization for permutations of equal-sized blocks. There is no additional orbit-volume factor.

Let $B_1^C=\{c\in\mathcal Z_C:|c|<1\}$. On the equal-block permutation-equivariant subspace of $L^2(B_1^C;\mathcal V_C)$, define the free-center Dirichlet form

$$
\mathfrak q_C[F]=\frac12\|\nabla_cF\|^2,
\qquad
D(\mathfrak q_C)=H_0^1(B_1^C;\mathcal V_C)^{\rm perm}.
\tag{11}
$$

Denote its operator by $T_C^D$ and its finite count by $n_C(L)=\operatorname{Tr}1_{[0,L]}(T_C^D)$. The comparison space and form are

$$
\begin{aligned}
\mathscr K_q&=\mathcal K_q\oplus\bigoplus_{C\text{ proper}}
L^2(B_1^C;\mathcal V_C)^{\rm perm},\\
\mathfrak t_q[F_0,(F_C)_C]&=\sum_{C\text{ proper}}\mathfrak q_C[F_C],\\
\mathcal N_q(L)&=g_q+\sum_{C\text{ proper}}n_C(L)<\infty.
\end{aligned}
\tag{12}
$$

The sum has finitely many terms at fixed $q$, and the first component has the zero form. This defines a comparison count, not an assumed spectral identification.

## Native support gives the center boundary condition

Take any sequence $R_j\to\infty$ and a bounded family $v_j$ as in (7). The accepted proper profile theorem extracts $F_C$ with test overlaps and the limiting norm measure on each stratum. Full exhaustion additionally extracts $F_0\in\mathcal K_q$ and gives

$$
\lim_j\|v_j\|^2=\|F_0\|^2+
\sum_{C\text{ proper}}\|F_C\|^2.
\tag{13}
$$

The theorem permits simultaneous extraction for a finite list, preserving all polarized inner products. It applies to bounded gauge-invariant charge graph sequences; neither a point-eigenvector hypothesis nor vanishing $D_{R_j^3}v_j$ is required.

Because the actual vectors are supported in $\overline{B_1}$, every limiting norm measure is supported there. The ambient trace radius on the block-scalar stratum is exactly the center radius in (9). Thus each $F_C$ vanishes almost everywhere for $|c|>1$.

The accepted charge liminf and collision-removal statements give the full Euclidean center graph derivative:

$$
\sum_C\|D_u^C(0)F_C\|^2
\le\liminf_j\|D_{R_j^3}v_j\|^2,
\qquad
\|D_u^C(0)F_C\|^2=\frac12\|\nabla_cF_C\|^2.
\tag{14}
$$

Collision removal is essential here: it extends the graph derivative across all center coincidences and imposes no additional collision boundary. Equation (14) puts $F_C$ in $H^1(\mathcal Z_C;\mathcal V_C)$. Combining this with its zero value outside $\overline{B_1^C}$ gives

$$
F_C|_{B_1^C}\in H_0^1(B_1^C;\mathcal V_C)^{\rm perm}.
\tag{15}
$$

For a direct approximation proof, $F_C(c/a)$ with $a<1$ has support in $\overline{B_a^C}$ and tends to $F_C$ in the full $H^1$ norm as $a\uparrow1$. Mollify inside the remaining distance to the boundary and average over the finite equal-block permutation group. This gives compactly supported smooth equivariant approximants in $B_1^C$ and proves (15). The actual native support and full-space graph derivative therefore supply the Dirichlet center boundary together.

## Polarized min--max count

The eventual quantitative statement is

$$
\boxed{\qquad
\operatorname{Tr}1_{[0,L/R^2]}\!\left(H_q^D(B_R)\right)
\le\mathcal N_q(L)
\quad\text{for all sufficiently large }R.
\qquad}
\tag{16}
$$

Suppose instead that a sequence $R_j\to\infty$ has at least
$M:=\mathcal N_q(L)+1$ orthonormal low vectors $u_{1,j},\ldots,u_{M,j}$.
Their dilated zero extensions $v_{a,j}$ are orthonormal and satisfy, for every $z\in\mathbb C^M$,

$$
\left\|D_{R_j^3}\sum_a z_av_{a,j}\right\|^2
\le L\sum_a|z_a|^2.
\tag{17}
$$

Extract the profiles of this fixed finite family simultaneously. Polarized full exhaustion gives

$$
\langle F_0^a,F_0^b\rangle+
\sum_C\langle F_C^a,F_C^b\rangle=\delta_{ab}.
\tag{18}
$$

Thus $\mathbf F^a:=(F_0^a,(F_C^a)_C)$ is an orthonormal family in the comparison Hilbert space (12). The profiles of each fixed linear combination are the same linear combinations of these profiles, as follows from their test overlaps and the full-collapse extraction. The whole-span energy bound can be seen directly by duality. For any fixed finite family of proper tests $g_C$, the accepted corrected charge outputs and (17) give

$$
\left|\sum_C\left\langle
\sum_a z_aF_C^a,D_u^C(0)g_C\right\rangle\right|
\le\sqrt L\,|z|\left(\sum_C\|g_C\|^2\right)^{1/2}.
$$

Riesz representation on the direct-sum profile space, followed by collision removal, therefore yields

$$
\mathfrak t_q\!\left[\sum_a z_a\mathbf F^a\right]
\le L\sum_a|z_a|^2
=L\left\|\sum_a z_a\mathbf F^a\right\|^2.
\tag{19}
$$

The fixed test family is arbitrary, and the same extracted profiles occur for every coefficient vector $z$. Thus (19) bounds the quadratic form on the entire span; it is stronger than separate energy bounds on its basis vectors.

Every component has the actual inherited permutation constraint and the native center domain (15). Min--max for the compact-resolvent comparison form (12) then bounds the dimension of this span by $\mathcal N_q(L)$, contradicting $M=\mathcal N_q(L)+1$. This proves (16), including a closed spectral window at $L$.

To obtain (1), the remaining bounded range $R_0\le R\le R_*$ is controlled by native domain monotonicity:

$$
n_q^D(L/R^2,B_R)
\le n_q^D(L/R_0^2,B_{R_*})<\infty.
\tag{20}
$$

Here $R_*$ is any radius beyond the onset in (16). Zero extension between the actual Dirichlet form domains proves the monotonicity. No charge-invariant Dirichlet boundary condition is introduced.

## Actual recovery of a finite comparison space

Let $T_q=0_{\mathcal K_q}\oplus\bigoplus_C T_C^D$ be the operator of (12). The reverse variational construction uses its finite-dimensional subspaces, together with actual corrected lifts.

First, the source test space with center support compactly inside $B_1^C$ and away from collisions is form dense in (11). To see this, approximate by a compactly supported smooth equivariant center function in the ball. For such a function, multiplying by a smooth cutoff $\rho_\varepsilon$ away from the finitely many collision subspaces gives

$$
\|\nabla\rho_\varepsilon\|_{L^2(K)}^2\le C_K\varepsilon^7,
\tag{21}
$$

because those subspaces have codimension nine. The cutoff error tends to zero in $H^1$; finite permutation averaging preserves the approximation. Since each coefficient fiber is finite dimensional, its values are finite algebraic tensors of actual child kernel vectors. Thus these are exactly the permitted tests $\mathcal T_C$.

Fix any finite test family. All its nonzero proper center supports lie in a common compact annulus $a\le|c|\le b<1$ with $a>0$. Choose a smooth $\eta_0$ equal to one near zero and supported in $r<a/3$, and a smooth $\eta_1$ supported in $a/2<r<1$ and equal to one near every proper center support. For an actual global kernel vector $z\in\mathcal K_q$, put

$$
(U_\tau z)(x)=\tau^{D/6}z(\tau^{1/3}x),
\qquad D_\tau U_\tau z=0.
\tag{22}
$$

The actual $L^2$ tail of $z$ gives
$\|\eta_0U_\tau z-U_\tau z\|\to0$ and
$\|D_\tau(\eta_0U_\tau z)\|
=\|[D_\tau,\eta_0]U_\tau z\|\to0$.
No radius moment is needed.

For each proper test $f_C$, take the accepted corrected lift $I_{\tau,C}f_C$. Its leading identification concentrates on its stated compact center support. Thus multiplication by $\eta_1$ loses $o(1)$ in norm. The scalar commutator is bounded independently of $\tau$ and supported away from that center support, so the actual graph-output convergence also survives:

$$
\begin{aligned}
\eta_1 I_{\tau,C}f_C-\mathcal J_{\tau,C}f_C&\longrightarrow0,\\
D_\tau(\eta_1 I_{\tau,C}f_C)
-\mathcal J_{\tau,C}D_u^C(0)f_C&\longrightarrow0
\end{aligned}
\tag{23}
$$

in norm. The center derivative of a compact smooth test has support in the same compact set. Each cutoff column lies in the actual minimal Dirichlet form domain of $B_1$ by local ellipticity and compact interior support.

For a vector $w=(z,(f_C)_C)$ in this fixed finite comparison space, define its actual trial column by

$$
W_\tau w=\eta_0U_\tau z+
\sum_C\eta_1 I_{\tau,C}f_C.
\tag{24}
$$

The full-collapse and proper columns have disjoint spatial support in this construction. Distinct proper partitions have the accepted asymptotic input and charge-output orthogonality. Consequently, for every pair in the fixed finite space,

$$
\begin{aligned}
\langle W_\tau w,W_\tau w'\rangle&\longrightarrow\langle w,w'\rangle,\\
\langle D_\tau W_\tau w,D_\tau W_\tau w'\rangle
&\longrightarrow\mathfrak t_q[w,w'].
\end{aligned}
\tag{25}
$$

These are finite Gram-matrix limits; no convergence uniform over an infinite-dimensional test ball is used. Form density from (21) permits approximation of any fixed finite comparison eigenspace before choosing the lifts.

For $L>0$, write $\mathcal N_q(L-)=\operatorname{Tr}1_{[0,L)}(T_q)$. Its finite eigenspace has a strict form margin below $L$. Approximate it by tests closely enough to retain that margin, use (25), and apply actual native min--max on $B_1$. Dilation back by (3)--(4), together with (16), gives

$$
\boxed{\qquad
\mathcal N_q(L-)
\le n_q^D(L/R^2,B_R)\le\mathcal N_q(L)
\quad\text{for all sufficiently large }R.
\qquad}
\tag{26}
$$

In particular, if $L>0$ is not a comparison eigenvalue, then

$$
\boxed{\qquad
n_q^D(L/R^2,B_R)=\mathcal N_q(L)
\quad\text{for all sufficiently large }R.
\qquad}
\tag{27}
$$

List the comparison eigenvalues with multiplicity as

$$
0\le\nu_{q,1}\le\nu_{q,2}\le\cdots,
\qquad \{\nu_{q,j}\}_{j\ge1}=\sigma(T_q)
\quad\text{with multiplicity}.
\tag{28}
$$

Every fixed scaled native eigenvalue converges:

$$
\boxed{\qquad
R^2\lambda_{q,j}^D(R)\longrightarrow\nu_{q,j}
\quad\text{for each fixed }j.
\qquad}
\tag{29}
$$

For the upper limit, recover the first $j$ comparison modes with form error arbitrarily small using (21)--(25). For the lower limit, apply (16) at any $L<\nu_{q,j}$ and let $L\uparrow\nu_{q,j}$. When $\nu_{q,j}=0$, nonnegativity supplies the lower bound. This proves a native variational spectral limit through actual vectors and actual domains. At a comparison eigenvalue the closed-window count is still only bracketed by (26).

## Explicit center ceiling

Dropping the finite permutation constraint can only increase each comparison count. Let $n_d^{\rm ball}(L)$ be the scalar count of $-\Delta/2$ on the unit $d$-ball. Then

$$
\mathcal N_q(L)
\le g_q+\sum_{C\text{ proper}}v_C\,
n_{d_C}^{\rm ball}(L).
\tag{30}
$$

These scalar counts are elementary finite quantities. The Fourier-density argument used in [the preceding native count](core-frequency-native-count.md#finite-ball-phase-space-ceiling), now with kinetic coefficient $1/2$ and unit radius, gives

$$
n_d^{\rm ball}(L)
\le\frac{\omega_d^2}{(2\pi)^d}
\left[2\left(1+\frac2d\right)L\right]^{d/2},
\qquad \omega_d=\frac{\pi^{d/2}}{\Gamma(d/2+1)}.
\tag{31}
$$

Thus (30)--(31) give a finite explicit upper expression in the actual kernel multiplicities and fixed center dimensions. At fixed $q$, its positive-energy part grows at most as $O_q(1+L^{9(q-1)/2})$. The onset in $R$ is qualitative because the accepted profile convergence has no rate here. No uniform estimate in unbounded $q$ follows from these formulas.

## Larger kernel-only window

There is a further consequence below the first possible free-center Dirichlet mode. Define

$$
\beta_9:=\lambda_1\!\left(-\tfrac12\Delta_{B_1\subset\mathbb R^9}^D\right)
=\frac{j_{7/2,1}^2}{2},
\tag{32}
$$

where $j_{\nu,1}$ is the first positive zero of $J_\nu$. The radial Dirichlet equation gives this formula. After the radial density change, its centrifugal coefficient is $(d-1)(d-3)/(8r^2)$, which increases with $d\ge9$. Every proper center dimension is at least nine, and angular excitations only add a nonnegative centrifugal term. Therefore $T_C^D\ge\beta_9$ on every nonzero center fiber. In particular,

$$
\mathcal N_q(L)=g_q\qquad(0<L<\beta_9).
\tag{33}
$$

The elementary radial interval comparison also shows
$\beta_9\ge6+\pi^2/2>49/8$.
Combining (16) with the already established actual zero-mode cutoff lower bound gives

$$
\boxed{\qquad
n_q^D(L/R^2,B_R)=g_q
\quad\text{eventually},\qquad 0<L<\beta_9.
\qquad}
\tag{34}
$$

The same finite-dimensional zero-mode cutoff argument from the preceding batch then gives norm convergence of the zero-extended native projector to the actual global kernel projector throughout this larger interval. Also

$$
\liminf_{R\to\infty}R^2\lambda_{q,g_q+1}^D(R)\ge\beta_9.
\tag{35}
$$

For larger fixed $L$, the finite comparison count controls the actual count by (26) and gives the eventual exact value whenever $L$ is not a comparison eigenvalue.

## Critical cluster interface

Suppose an actual child factor of fixed rank $q$ has already been identified with the canonical native operator on a domain contained in $B_{R_N}$, with $R_N\to\infty$, and its genuine energy budget satisfies

$$
E_NR_N^2\le L_*<\infty.
\tag{36}
$$

Then native domain monotonicity and (16) give the actual count bound

$$
n_q^D(E_N,\text{child domain})
\le\mathcal N_q(L)
\quad\text{eventually for every fixed }L>L_*.
\tag{37}
$$

For finitely many child ranks $q\le K$, one can take the maximum of their onsets and a finite sum of their bounds. The right side remains independent of the parent rank.

In the critical scaling of [the preceding child interface](core-frequency-native-count.md#critical-child-scale),

$$
R_N=C_{\rm rad}\delta\sqrt N(1-N^{-2})^{1/3},\qquad
E_N\le\frac{\Lambda+C_{\rm IMS}\delta^{-2}+o(1)}N,
\tag{38}
$$

so $E_NR_N^2$ is bounded by
$C_{\rm rad}^2(\Lambda\delta^2+C_{\rm IMS}+o(1))$.
For fixed geometry and fixed $\delta>0$, this is a finite constant and (37) applies. The requirement that this constant be less than $49/8$ has therefore been removed from the counting step.

The actual child identification, its native boundary, and its positive energy budget remain hypotheses of this interface. The present proof does not supply a missing internal tensor-factor map. It also gives no positive point atom: its conclusion concerns the finite count of a shrinking window in expanding Dirichlet balls.

## Sixty-second-batch continuation

The sixty-second-batch [center multiplicity calculation](core-native-center-multiplicity.md) specializes this comparison under the accepted unique even kernel input. It gives all angular parity counts and the first two positive levels, including the fixed-rank limit of the native 256th level. It supplies no onset uniform in growing rank.
