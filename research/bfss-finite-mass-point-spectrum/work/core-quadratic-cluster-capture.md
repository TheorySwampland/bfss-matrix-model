# Cluster capture and physical occupation

There is a new actual spectral exclusion estimate beyond the previously proved uniform native range. An invariant quadratic spectral row can observe high-rank narrow normal tubes directly on the original physical spectral subspace. Nested cutoffs give an exponentially small original Gram even though the individual scalar localization costs exceed the mass scale. The estimate uses the larger physical transverse kinetic gap to pay those costs.

For the dense quadratic scale $k\asymp a^{-2}$, $\delta\asymp a^4$, the resulting bound is $\exp(-cNa^2)$ whenever $a=h^\gamma$ with $1/8<\gamma<1/4$. At the critical scale $a\asymp h^{1/6}$ it is $\exp(-cN^{1/3})$. This is an occupation statement for the actual physical mass spectral projection, rather than a statement about the Gaussian on a commuting fiber. It excludes the specified inner narrow-tube region. It does not supply a native capture theorem for the wider normal region.

A second construction below selects only budget-admissible spectral cluster boundaries and keeps an ordinary fallback with exact scalar Gram. No child is replaced by a kernel. Its full form cost and its unremoved fallback are explicit.

A separate actual energy-minimizing extension removes the need for a small charge-graph slope once an actual complementary gap has been proved. Its contraction has leading form coefficient one in the limit and preserves the original Gram. The target is a closed harmonic energy form; comparison with the canonical sum of ordinary child forms remains open.

This is a batch-68 derivation, pending independent review. The [physical tube identity](core-quadratic-energy-adaptive-return.md) and [ordinary-child descent](core-quadratic-adaptive-descent.md) are accepted inputs at their stated scopes. The new global scalar construction, nested original-spectral estimate, and cluster selection are proved here. The local translated-tube heat estimate is not used as a global physical premise.

## Physical operator and invariant variable

Use the full physical Hamiltonian $H\ge0$ in the normalization with kinetic part $-h^2\Delta/2$, its native closed form $q$, and its actual spectral projection

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\varepsilon=h/s,\qquad \mathfrak m=hN^{-4/3},\qquad
\Pi_E=\mathbf1_{[0,E\mathfrak m]}(H).
\tag{1}
$$

The constant $E$ is fixed. The argument retains the full fermion module, matrix potential and Gauss constraint.

For a nonzero tuple $y$, put

$$
x=|y|_{\rm HS},\qquad
Q(y)=x^{-2}\sum_{i=1}^9y_i^2,\qquad \operatorname{Tr}Q=1.
\tag{2}
$$

Fix a finite threshold interval $I\subset(0,1)$ and any probability measure $d\mu(t)$ on it. All label integrals below use this same measure. Fix integers $1\le k_0\le k_1<N$ and a small number $0<\delta\le1$. Whenever $t$ is off the spectrum, define

$$
P_t=\mathbf1_{(t,\infty)}(Q),\qquad k_t=\operatorname{rank}P_t,\qquad
d_t=\operatorname{dist}(t,\operatorname{spec}Q),
\tag{3}
$$

$$
z_{t,i}=P_ty_i(1-P_t)+(1-P_t)y_iP_t,\qquad
r_t=\left(\sum_i\|z_{t,i}\|_{\rm HS}^2\right)^{1/2}.
\tag{4}
$$

The scalar functions $x,k_t,d_t,r_t$ are invariant under color and spatial rotations; $P_t$ and $z_t$ transform covariantly under color rotation. They are formed from the actual tuple, without a commuting comparison.

Take

$$
R^2=c_0\delta,
\tag{5}
$$

where $c_0>0$ is a sufficiently small fixed constant. On the active set $1/4<x<4$, $d_t>\delta$, define the scalar depth

$$
W_t(y)=\mathbf1_{\{k_0\le k_t\le k_1\}}
\left[
\min\left\{
\frac{d_t}{\delta}-1,
2\left(1-\frac{r_t}{R}\right),
4\left(x-\frac14\right),
4(4-x)
\right\}
\right]_+.
\tag{6}
$$

Set $W_t=0$ everywhere else, including $y=0$ and spectral crossings. In particular,

$$
\begin{aligned}
W_t>0&\ \Longrightarrow\quad
\frac14<x<4,\quad d_t>\delta,\quad
k_0\le k_t\le k_1,\quad r_t<R,\\
W_t\ge1&\ \Longrightarrow\quad
\frac12\le x\le\frac{15}4,\quad d_t\ge2\delta,\quad
k_0\le k_t\le k_1,\quad r_t\le R/2.
\end{aligned}
\tag{7}
$$

The fixed annular numbers are only a convenient normalization. Any fixed compact annulus bounded away from zero gives the same argument with its constants retained.

## Global derivative and boundary control

On the active annulus, differentiation of (2) gives
$\|dQ[y](v)\|_{\rm HS}\le C\|v\|_{\rm HS}$. Ordered eigenvalues, and hence $d_t$, have the same weak Lipschitz bound. On a gap stratum, the spectral projector derivative in an eigenbasis is supported between the two spectral groups:

$$
\|dP_t[y](v)\|_{\rm HS}
\le \frac{C}{\delta}\|dQ[y](v)\|_{\rm HS}
\le \frac{C}{\delta}\|v\|_{\rm HS}.
\tag{8}
$$

This is the Hilbert--Schmidt Sylvester estimate; eigenvalue multiplicities inside either group cause no singularity.

Differentiate (4), keeping every derivative of $P_t$. Matrix multiplication on the fixed radius annulus gives

$$
\|dz_t[y](v)\|_{\rm HS}
\le \|v\|_{\rm HS}+C x\|dP_t[y](v)\|_{\rm HS},\qquad
|\nabla r_t|\le C\delta^{-1}.
\tag{9}
$$

The norm function has this weak bound also at $r_t=0$. Equations (5), (8), and (9) imply

$$
\boxed{\qquad |\nabla W_t|\le C\delta^{-3/2}\quad\text{almost everywhere.}\qquad}
\tag{10}
$$

There is no hidden derivative of the rank indicator in (6). A rank change occurs only at $d_t=0$, while $W_t$ vanishes on the whole neighborhood $d_t\le\delta$. The positive depth tends continuously to zero at the gap, normal-radius and annular boundary because the corresponding member of the minimum tends to zero. Thus extension by zero is globally Lipschitz. One may verify this along a line by integrating (10) over its active open intervals and using zero boundary values. The estimate is uniform in $t$ and does not count eigenvectors, charts, or labels.

## Actual physical gap on the support

Fix a nonempty active rank stratum. In a local color frame determined by $P_t$, write $y=b+z$ with $b$ block diagonal and $z=z_t$. Since $P_t$ commutes with $\sum_i y_i^2$, the actual slice relation is

$$
L_bz=\sum_i\{b_i,z_i\}=0.
\tag{11}
$$

The high and low spectra of $\sum_i y_i^2$ are separated by at least $2\delta x^2\ge\delta/8$. Their difference from the corresponding background block squares is quadratic in $z$ and has operator norm at most $C r_t^2$. By (5), after reducing $c_0$ once,

$$
\mathcal A_0=L_bV_b\ \text{is invertible},\qquad
\|\mathcal A_0^{-1}\|\le C/\delta,\qquad
\|\mathcal A_0^{-1}R_zZ_z\|\le C R^2/\delta\ll1.
\tag{12}
$$

In particular $L_b$ is surjective, and its normal kernel has real dimension
$d_\perp=16k_t(N-k_t)$.

For clarity, the exact coarea density and its radial divergence are

$$
j(b,z)=\frac{|\det_{\mathbb R}(\mathcal A_0+R_zZ_z)|}
{\sqrt{\det_{\mathbb R}(L_bL_b^*)}},\qquad
\operatorname{div}_{dy}(z\partial_z)
=d_\perp+2\operatorname{Tr}_{\mathbb R}
[(\mathcal A_0+R_zZ_z)^{-1}R_zZ_z]\ge d_\perp/2.
\tag{13}
$$

The radial vector field is globally $X_t(y)=z_t(y)$ on the buffered stratum: the derivative of $Q$ in this direction is block diagonal, so $dP_t[X_t]=0$. It has ambient length $|z|$. Integration by parts in the original Cartesian spinor frame therefore gives
$q_{\rm kin}[v]\ge h^2d_\perp^2\|v\|^2/(32R^2)$ for physical Dirichlet vectors on this support. This statement includes the moving-frame connection if another frame is used.

The quartic potential is nonnegative, and on $x<4$ the full Yukawa operator is bounded below by a fixed constant $-V_0$, independently of $N$. Indeed its one-particle Hilbert--Schmidt norm is at most $C\sqrt N x$, its dimension is $O(N^2)$, and its fermionic quantization has norm at most $C\lambda N^{3/2}x\le Cx$, where $\lambda=hs$. Consequently every physical vector supported in $\{W_t>0\}$ obeys

$$
\boxed{\qquad
q[v]\ge g\|v\|^2,\qquad
g=\frac{h^2[16k_0(N-k_1)]^2}{32R^2}-V_0.
\qquad}
\tag{14}
$$

No global gauge section is being inserted here. The normal radial field and density identity are unchanged by residual block gauges and normal-frame changes. The rank strata are disjoint open components of the active set. Their Dirichlet closures satisfy (14) with the same lower bound and no chart-count factor. All gap and annular boundary layers are already present in (6). This also proves the hypothesis needed when applying (14) to a scalar-cut original physical vector.

## Nested actual row

Choose a fixed smooth nondecreasing function $b:\mathbb R\to[0,1]$ with $b=0$ on $(-\infty,0]$ and $b=1$ on $[1,\infty)$. For an integer $\ell\ge2$ and $j=0,\ldots,\ell-1$, define

$$
f_{j,t}(y)=b\bigl(\ell W_t(y)-(\ell-1-j)\bigr),\qquad
A_j(y)=\int_I f_{j,t}(y)^2\,d\mu(t).
\tag{15}
$$

Then $0\le A_j\le1$, every output is supported in the actual tube of (14), and $f_{0,t}=1$ on $\{W_t\ge1\}$. For $j<\ell-1$, the next cutoff equals one on the support of the current cutoff and on its derivative support. Thus the complete derivative column has the pointwise bound

$$
D_j(y):=\int_I|\nabla f_{j,t}(y)|^2\,d\mu(t)
\le C\ell^2\delta^{-3}A_{j+1}(y).
\tag{16}
$$

There is no number-of-thresholds factor. The same fixed rank band and the same gap-zero plateau are used at every layer.

For each $j$ this can also be made an exact scalar square row:

$$
\left(\sqrt{1-A_j},\ (f_{j,t})_{t\in I}\right),\qquad
(1-A_j)+\int_I f_{j,t}^2\,d\mu=1.
\tag{17}
$$

Equation (17) records the original Gram only. The exclusion proof uses the cut row (15) directly and does not require differentiating the square root where $A_j=1$. In particular, no unproved small IMS cost for (17) is assumed.

## Original spectral contraction

Put

$$
\alpha_j=\|A_j^{1/2}\Pi_E\|^2.
\tag{18}
$$

For $u\in\operatorname{Ran}\Pi_E$, the exact physical Caccioppoli identity is

$$
\int_I q[f_{j,t}u]\,d\mu(t)
=\operatorname{Re}\int_I\langle f_{j,t}u,f_{j,t}Hu\rangle\,d\mu(t)
+\frac{h^2}{2}\int D_j|u|^2.
\tag{19}
$$

It follows first on the physical compact core and then by closed-form approximation for these bounded invariant Lipschitz multipliers. Since $H\Pi_E=\Pi_EH$ and $\|H\Pi_E\|\le E\mathfrak m$, the complete first term is at most

$$
\|A_j^{1/2}\Pi_Eu\|\,
\|A_j^{1/2}\Pi_EH\Pi_Eu\|
\le E\mathfrak m\,\alpha_j\|u\|^2.
\tag{20}
$$

This is a bound on the full original spectral row. It does not impose a Rayleigh bound on individual observed packets.

Combine (14), (16), and (19)--(20), and take the supremum over unit vectors in the original spectral subspace. For $j<\ell-1$,

$$
(g-E\mathfrak m)\alpha_j
\le C h^2\ell^2\delta^{-3}\alpha_{j+1}.
\tag{21}
$$

Assume $G:=g-E\mathfrak m>0$. If
$\Gamma:=\sqrt{G\delta^3/h^2}$ is larger than a fixed constant, choose
$\ell=\lfloor c\Gamma\rfloor\ge2$, with $c$ small enough that the ratio in (21) is at most $1/2$. Since $\alpha_{\ell-1}\le1$, iteration proves

$$
\boxed{\qquad
\Pi_E A_0\Pi_E
\le C\exp\left[-c\sqrt{\frac{(g-E\mathfrak m)\delta^3}{h^2}}\right]\Pi_E .
\qquad}
\tag{22}
$$

This is the original input Gram of an actual invariant observation. The high scalar derivative cost is paid at every step by the physical transverse gap. No mass-order scalar partition, frozen inverse, occupation premise, or local translated heat trace enters the proof.

A label-free consequence is useful. For $0<v\le1$, define the actual measurable region

$$
\mathcal B_v=
\left\{y:\ \mu\{t\in I:W_t(y)\ge1\}\ge v\right\}.
\tag{23}
$$

Because $A_0\ge v\,\mathbf1_{\mathcal B_v}$ pointwise, (22) implies

$$
\boxed{\qquad
\Pi_E\mathbf1_{\mathcal B_v}\Pi_E
\le \frac C v
\exp\left[-c\sqrt{\frac{(g-E\mathfrak m)\delta^3}{h^2}}\right]\Pi_E .
\qquad}
\tag{24}
$$

No derivative of the indicator in (24) is taken. It is a consequence of the smooth observation Gram.

## Dense cluster scale

Take a rank band $k_0\asymp k_1\asymp a^{-2}$ with $k_1=o(N)$, a threshold interval of length comparable to $a^2$, and

$$
\delta=c_\delta a^4,\qquad R^2=c_0\delta.
\tag{25}
$$

Then

$$
g\ge c h a^{-8}-V_0,\qquad
\sqrt{\frac{(g-E\mathfrak m)\delta^3}{h^2}}\asymp Na^2
\tag{26}
$$

whenever the positive first term in $g$ dominates $V_0$. For $a=h^\gamma$ this holds eventually when

$$
\frac18<\gamma<\frac14.
\tag{27}
$$

The upper endpoint ensures both $k_1=o(N)$ and $Na^2\to\infty$. Hence (22)--(24) give $\exp(-cNa^2)$ in this range. In particular,

$$
a\asymp h^{1/6}\asymp N^{-1/3}
\quad\Longrightarrow\quad
\Pi_E A_0\Pi_E\le C e^{-cN^{1/3}}\Pi_E.
\tag{28}
$$

The observation has nonempty geometric content. For the actual dense collinear tuple with an even $M\asymp a^{-2}$,

$$
x_j=d_M\left(j-\frac{M+1}{2}\right),\qquad
d_M=\sqrt{\frac{12}{M(M^2-1)}},
\tag{29}
$$

and $N-M$ extra zero colors, the tuple has radius one and $r_t=0$ for every quadratic cut. In the original interval $I=[a^2/1296,2a^2/1296]$, the high rank is comparable to $M$ and consecutive quadratic levels have distance comparable to $a^4$. Choose $c_\delta$ small. Excluding the intervals of radius $2\delta$ around these levels leaves a fixed positive fraction of $I$, uniformly in $N$. With normalized Lebesgue label measure and a fixed rank band covering these cuts, the tuple belongs to $\mathcal B_v$ for a fixed $v>0$. Buffered nearby tuples satisfying the actual conditions in (7) also belong to the observed region. Equation (24) bounds their physical spectral occupation; it makes no assumption that the commuting tuple itself represents a quantum state.

For comparison, separated high-rank quadratic clusters can have $\delta\asymp a^2$. At $a\asymp h^{1/6}$ and $k_0\asymp k_1\asymp a^{-2}$, taking the fixed coefficient in $R^2=c_0\delta$ sufficiently small makes $g-E\mathfrak m$ positive. Then the exponent in (22) is comparable to $N$. This is again an actual narrow-tube exclusion, not a statement about the wider normal region.

## Boundary of the occupation result

The retained complement consists of actual configurations with insufficient buffered threshold measure, ranks outside the chosen band, a different radius, or a normal coordinate larger than the tested tube. None of those parts is removed by (22). In particular, the argument does not prove that a physical mass vector is captured by a fast vacuum or by a collection of ordinary small children at the critical scale.

For a general subspace with only a quadratic-form ceiling, the spectral step (20) is unavailable. A single exact scalar partition with an amplitude bounded away from one still gives the weaker bound $(E\mathfrak m+C h^2\delta^{-3})/g$ on its observed Gram. The exponential conclusion uses the actual original spectral projection and its operator relation with $H$.

Finally, a small original norm in (24) does not by itself make deletion of a sharply localized output a leading-one mass-form operation. The theorem is an actual occupation estimate. A capture algorithm must still account for the form of the retained complementary row, or use this estimate inside a construction whose full form budget has independently been paid.

## Cluster-preserving scalar selection

There is also a constructive scalar alternative to insisting on a fixed worst-case gap. Work on a fixed physical annulus and a quadratic-radius shell

$$
\omega=y/|y|,\qquad Q=\sum_i\omega_i^2,\qquad
a\le\rho:=\|Q\|^{1/2}\le C_\rho a.
\tag{30}
$$

The shell itself can be produced by a smooth angle partition in $\rho/a$, with the low and high complementary outputs retained as ordinary vectors. Its total squared derivative is $O(a^{-2})$ on the fixed annulus. Thus (30) need not be an unproved occupation premise. The formulas below compose with these already paid masks; their annular and shell complements remain in the larger original row.

Choose $I=[c_1a^2,c_2a^2]$, $0<c_1<c_2<1$, and a real label profile $\xi$ with $\int_I\xi^2dt=1$ and $\|\xi\|_\infty\le C/a$. For each possible rank, prescribe an admissibility bit $\beta_k\in\{0,1\}$ and a width $0<\delta_k\le c a^2$ when $\beta_k=1$. These depend only on fixed scalar budgets, not on $y$. Let

$$
\kappa=\left(\sum_{i<j}\|[\omega_i,\omega_j]\|_{\rm HS}^2\right)^{1/2},
\qquad \kappa_k=c_*\delta_k^2/a^2.
\tag{31}
$$

With a smooth gap cutoff $\eta$ equal to zero below one and one above two, and a smooth curvature cutoff $\psi$ equal to one below one and zero above two, define

$$
F_t=\xi(t)\beta_{k_t}\,
\eta(d_t/\delta_{k_t})\,\psi(\kappa/\kappa_{k_t}),\qquad
S=\int_I F_t^2dt.
\tag{32}
$$

Set $F_t=0$ for inadmissible ranks. The same zero-gap plateau argument as above makes this a globally weakly Lipschitz scalar on the shell. No derivative of the rank bit or of the chosen width occurs.

The eigenvalue derivative improves on a uniform matrix bound here. Since the eigenvalues of $Q=T_\omega^*T_\omega$ are squared singular values,

$$
|\nabla_y\lambda_j(Q)|\le 2\sqrt{\lambda_j(Q)}/|y|,
\qquad
|\nabla_y\kappa|\le C\rho/|y|.
\tag{33}
$$

On a gap transition the relevant eigenvalue is $O(a^2)$. Therefore, for $\delta_*=\min_{\beta_k=1}\delta_k$,

$$
D_F:=\int_I|\nabla F_t|^2dt
\le C\int_I\xi^2\beta_{k_t}
\left(\frac{a^2}{\delta_{k_t}^2}
+\frac{a^2}{\kappa_{k_t}^2}\right)dt
\le C a^6\delta_*^{-4}.
\tag{34}
$$

If an existing actual row has already supplied and paid the same curvature cutoff, the new gap derivative alone costs $Ca^2\delta_*^{-2}$. That qualification does not discard the curvature derivative from a fresh row.

Fix $0<\sigma<1/4$ and choose a smooth angle $\vartheta$ which equals zero below one and $\pi/2$ above two. Define

$$
g_t=\sin\vartheta(S/\sigma)\,\frac{F_t}{\sqrt S},\qquad
g_0=\cos\vartheta(S/\sigma),
\tag{35}
$$

with $g_t=0$ where $S=0$. The division is harmless because the numerator vanishes identically for $S\le\sigma$. Direct differentiation gives

$$
g_0^2+\int_Ig_t^2dt=1,\qquad
|\nabla g_0|^2+\int_I|\nabla g_t|^2dt
\le C\sigma^{-1}D_F.
\tag{36}
$$

For the derivative identity, use
$\int|\nabla(F_t/\sqrt S)|^2dt=D_F/S-|\nabla S|^2/(4S^2)$ and
$|\nabla S|^2\le4SD_F$. The angle derivative is supported in $\sigma<S<2\sigma$.

The complete physical scalar row has exact original Gram and exact form bookkeeping:

$$
\begin{aligned}
\|g_0u\|^2+\int_I\|g_tu\|^2dt&=\|u\|^2,\\
q[g_0u]+\int_Iq[g_tu]dt
&=q[u]+\frac{h^2}{2}
\int\left(|\nabla g_0|^2+\int_I|\nabla g_t|^2dt\right)|u|^2.
\end{aligned}
\tag{37}
$$

Every matrix and fermion potential is retained.

## Actual accepted cluster support

On an active output, split the actual normalized tuple as
$\omega_i=A_i\oplus B_i+z_i$ using $P_t$. The commutator identity
$[Q,\omega_i]=\sum_j\{\omega_j,[\omega_j,\omega_i]\}$ and the actual quadratic gap give

$$
\sum_i\|[Q,\omega_i]\|_{\rm HS}^2\le C a^2\kappa^2,\qquad
|z|\le C a\kappa/\delta_{k_t}
\le Cc_*\delta_{k_t}/a.
\tag{38}
$$

The first bound follows by Cauchy--Schwarz and the column operator norm $\rho$; the second is the rectangular Sylvester estimate. No eigenvector derivative is used in this support calculation.

Subtracting the quadratic $z^2$ contribution from the actual high block square shows that the background quadratic gap is at least $c\delta_{k_t}$ when $c_*$ is small. The low block square is bounded above by the actual low square. Since $\|L_b\|\le Ca$,

$$
\|\mathcal A_0^{-1}\|\le C/\delta_{k_t},\qquad
\|H_b\|\le Ca/\delta_{k_t},\qquad
\|T_z\|\le Cc_*.
\tag{39}
$$

Also $\|\mathcal A_0^{-1}R_zZ_z\|\le Cc_*^2$. Thus the scalar row provides the actual small-chart support. It does not provide fast occupation or a complete native return estimate.

Mark a consecutive quadratic eigenvalue boundary unavailable when its rank is inadmissible or its gap is at most $2\delta_k$. Merge consecutive levels across unavailable boundaries. Any active threshold in (32) respects every resulting cluster. This is a support description of the smooth row, not an additional nonsmooth multiplier.

After an accepted cut, keep its entire high block and its entire low block as ordinary interacting children, together with the relative center. Keep $g_0u$ as the original ordinary rank-$N$ physical vector. If a subsequent actual native row $\mathcal J_t$ is available, composition has

$$
\mathcal J_{\rm all}u=(g_0u,(\mathcal J_tg_tu)_t),\qquad
I-\mathcal J_{\rm all}^*\mathcal J_{\rm all}
=\int_I M_{g_t}(I-\mathcal J_t^*\mathcal J_t)M_{g_t}\,dt.
\tag{40}
$$

The input energy for these rows is the actual quantity (37), not a separate spectral ceiling for each output.

The fallback has an explicit certificate. Since $g_0$ is supported in $S\le2\sigma$,

$$
\int_I\xi(t)^2
\mathbf1_{\{\beta_{k_t}=0\}\,\cup\,
\{d_t<2\delta_{k_t}\}\,\cup\,
\{\kappa>\kappa_{k_t}\}}\,dt
\ge1-2\sigma
\quad\text{on }\operatorname{supp}g_0.
\tag{41}
$$

For a common width $\delta$, admissible ranks throughout $I$, and $\kappa\le\kappa_\delta$, this forces at least $c a^2/\delta$ eigenvalues in $I+[-2\delta,2\delta]$. Each eigenvalue can cover at most a $4\delta$ threshold interval, and $\xi^2\le C/a^2$. This is a support statement, not a bound on the quantum occupation of the fallback. A merged cluster can attach to a zero eigenspace of large multiplicity, so its rank cannot be bounded by counting positive eigenvalues alone.

## A positive separated-cluster model

When $\delta_k\asymp a^2$, the full scalar cost in (34)--(37) is

$$
O_\sigma(h^2a^{-2})=o(\mathfrak m)\qquad
\text{for }a=h^\gamma,\quad \gamma<1/6.
\tag{42}
$$

This includes the curvature gate and the shell localization. The assertion concerns the scalar step.

For an actual positive vacuum-capture example, take $M=a^{-2}$ even, with $M/2$ collinear diagonal entries $+a$, $M/2$ entries $-a$, and $N-M$ zeros. The radius is one, the trace is zero, and the quadratic spectrum has the two clusters $a^2$ and $0$. A threshold interval strictly between them has $S=1$ for a sufficiently small fixed $\delta/a^2$, so the fallback vanishes at this configuration. The high rank-$M$ cluster is retained intact.

Every cross-root frequency of the actual modified selected oscillator equals $a$. Its $16M(N-M)$ real normal coordinates have variance $\varepsilon/(2a)$. A cutoff in the actual chart ball $|z|<c a$, equal to one on half that ball, captures this vacuum and every fixed-degree bank with vanishing tail when

$$
\frac{\varepsilon M(N-M)}{a^3}\longrightarrow0.
\tag{43}
$$

Indeed a Gaussian exponential moment bounds the tail by
$\exp[-c a^3/\varepsilon+C M(N-M)]$, with fixed-degree polynomial moments contributing only polynomial factors. With $M=a^{-2}$ and $M=o(N)$, (43) is $\varepsilon N a^{-5}\to0$, or

$$
\gamma<3/20.
\tag{44}
$$

This positive calculation concerns the actual selected vacuum on the displayed commuting class. It is not a full source/return theorem for noncommuting inputs.

More generally, if a candidate rank-$k$ actual modified covariance bound $Ca/\delta_k$ has been proved, the natural prescribed normal-radius budget is

$$
\frac{\varepsilon k(N-k)a^3}{\delta_k^3}\ll1.
\tag{45}
$$

It compares the entire normal dimension with the chart radius $c\delta_k/a$. It can be used to choose $\beta_k,\delta_k$ before the row is formed. The covariance hypothesis and the complete source/return estimates remain additional inputs; (45) does not prove them.

## Actual energy-minimizing extension

The following native construction uses the complete charge, rather than a normalized frozen correction. Let $D$ be the actual closed charge on a physical native chart, with $q[\psi]=\|D\psi\|^2$, its original boundary and all Gauss terms. Let $J:\mathcal H_s\to\mathcal H$ be the original vacuum isometry retaining the entire ordinary slow module, $P=JJ^*$, and $Q=I-P$. Fix the original minimal complementary domain $\mathcal V\subset\operatorname{Dom}D\cap Q\mathcal H$. Assume

$$
A=D|_{\mathcal V}\ \text{is closed},\qquad
\|Av\|\ge\gamma\|v\|\quad(v\in\mathcal V).
\tag{46}
$$

This is an actual gap hypothesis. For example, the existing actual closed compression $C=QD|_{\mathcal V}$ with the same gap implies (46), including closedness of $A$. A frozen oscillator gap does not establish (46).

The range of $A$ is closed. Its Moore--Penrose inverse uses this fixed domain and satisfies $\|A^\dagger\|\le\gamma^{-1}$ and $DA^\dagger=\Pi_A$, where $\Pi_A$ is the actual range projection. For $\psi\in\operatorname{Dom}D$, put

$$
e=A^\dagger D\psi,\qquad
u=L\psi:=\psi-e.
\tag{47}
$$

Then $e\in\mathcal V$, both vectors remain in the original domain, and

$$
De=\Pi_AD\psi,\qquad Du=(I-\Pi_A)D\psi,\qquad
q[\psi]=q[u]+q[e],\qquad
\|e\|^2\le\gamma^{-2}q[e],\qquad J^*u=J^*\psi.
\tag{48}
$$

For every $v\in\mathcal V$, $q(u,v)=0$. Thus $u$ minimizes the complete physical charge norm over $\psi+\mathcal V$, preserving the entire slow coefficient before the subsequent filter. Without a separate domain equality, this is minimization over the original admissible complementary variations, not over a larger chosen domain.

The map $L$ is bounded in the original graph norm, since
$\|L\psi\|\le\|\psi\|+\gamma^{-1}\|D\psi\|$ and
$\|DL\psi\|\le\|D\psi\|$. It is idempotent, with graph-closed range

$$
\mathcal W=L\operatorname{Dom}D
=\{u\in\operatorname{Dom}D:Du\perp\operatorname{Ran}A\}.
\tag{49}
$$

Define

$$
\mathcal G=\overline{\mathcal W}^{\,\mathcal H},\qquad
\operatorname{Dom}q_{\mathcal G}=\mathcal W,\qquad
q_{\mathcal G}[u]=\|Du\|^2.
\tag{50}
$$

This is a densely defined closed nonnegative form on $\mathcal G$. Its form domain is explicitly $\mathcal W$; no unproved equality with $\operatorname{Dom}D\cap\mathcal G$ is used. If $\mathcal D_0$ is the original graph core, then $L\mathcal D_0$ is a form core for (50), because $L$ is graph-continuous. Its elements remain in the native domain, although they need not be compact coordinate functions.

Let $H_{\mathcal G}$ be the associated nonnegative self-adjoint operator. For a real $0\le f\le1$ equal to one on $[0,1/2]$ and zero on $[1,\infty)$, define the actual contraction

$$
I_t=f(H_{\mathcal G}/t)P_{\mathcal G},\qquad t>0.
\tag{51}
$$

Its range lies in $\mathcal W$. For every original domain vector,

$$
\boxed{\begin{aligned}
q_{\mathcal G}[I_t\psi]&\le(1+t/\gamma^2)q[\psi],\\
0\le\|\psi\|^2-\|I_t\psi\|^2
&\le(4/t)q[u]+(3/\gamma^2)q[e]\\
&\le(4/t+3/\gamma^2)q[\psi].
\end{aligned}}
\tag{52}
$$

For the first inequality, write $P_{\mathcal G}\psi=u+P_{\mathcal G}e$, use
$\|H_{\mathcal G}^{1/2}f(H_{\mathcal G}/t)\|\le\sqrt t$, and then

$$
q_{\mathcal G}[I_t\psi]^{1/2}
\le q[u]^{1/2}+\sqrt t\,\|e\|
\le(1+t/\gamma^2)^{1/2}(q[u]+q[e])^{1/2}.
\tag{53}
$$

For the Gram bound, set $S_t=(1-f(H_{\mathcal G}/t)^2)^{1/2}$. The scalar filter inequality gives $\|S_tu\|^2\le2q[u]/t$. Orthogonal decomposition relative to $\mathcal G$, followed by
$\|S_t(u+P_{\mathcal G}e)\|^2\le2\|S_tu\|^2+2\|e\|^2$, gives (52).

This result composes with an actual physical row $\mathcal R_\alpha$ without changing its original Gram weights. When the operator fields are measurable, the composed row $\mathcal I_\alpha=I_{t_\alpha,\alpha}\mathcal R_\alpha$ satisfies

$$
\begin{aligned}
0\le \mathcal R^*\mathcal R-\mathcal I^*\mathcal I,\qquad
\langle v,(\mathcal R^*\mathcal R-\mathcal I^*\mathcal I)v\rangle
&\le\int(4/t_\alpha+3/\gamma_\alpha^2)
q_\alpha[\mathcal R_\alpha v]\,d\alpha,\\
\int q_{\mathcal G_\alpha}[\mathcal I_\alpha v]\,d\alpha
&\le\int(1+t_\alpha/\gamma_\alpha^2)
q_\alpha[\mathcal R_\alpha v]\,d\alpha.
\end{aligned}
\tag{54}
$$

All integrands use the true row energy, including previously paid localization terms. If it is bounded by $E\mathfrak m\|v\|^2$ and $\gamma_\alpha\ge\gamma$, choosing $t=\gamma\sqrt{\mathfrak m}$ gives energy factor $1+\sqrt{\mathfrak m}/\gamma$ and additional Gram defect at most
$E(4\sqrt{\mathfrak m}/\gamma+3\mathfrak m/\gamma^2)I$. Thus only $\mathfrak m/\gamma^2\to0$ is required here; the charge-graph slope need not be small.

## Actual inverse and target boundary

The native inverse and its cokernel can be displayed explicitly. Suppose

$$
C=QD|_{\mathcal V},\qquad K=C^\dagger,\qquad
\mathcal R_C=\operatorname{Ran}C,\qquad
\Pi_C=P_{\mathcal R_C},\qquad
Z=J^*DK|_{\mathcal R_C}.
\tag{55}
$$

The operator $Z$ is bounded at each fixed parameter value by the closed graph theorem; no uniform bound is assumed. The actual range of $A$ is the graph
$\{JZr+r:r\in\mathcal R_C\}$. Consequently

$$
\boxed{\qquad
A^\dagger=
K(I_{\mathcal R_C}+Z^*Z)^{-1}(\Pi_CQ+Z^*J^*).
\qquad}
\tag{56}
$$

Indeed the graph map $T_Zr=JZr+r$ satisfies $T_Z^*T_Z=I+Z^*Z$, and its orthogonal projection is
$T_Z(I+Z^*Z)^{-1}(\Pi_CQ+Z^*J^*)$. Multiplication by $K$ gives (56) and $A^\dagger Av=v$. The original range projection, complementary domain, boundary, and complete source and return inside $D$ are retained.

Normalizing a charge graph alone would not give (52). For the exact finite-dimensional charge

$$
D_L=\begin{pmatrix}L^2+1&L\\L&1\end{pmatrix},\qquad
P=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
U_C=\frac{(1,-L)^{\mathsf T}}{\sqrt{1+L^2}},
\tag{57}
$$

the actual complementary compression is $C=1$ and $K=1$. The normalized graph has
$q[U_C]=(1+L^2)^{-1}$. The lowest eigenvalue of $D_L$ is asymptotic to $L^{-2}$, so its normalized eigenvector $v_-$ has $q[v_-]\asymp L^{-4}$, while
$1-|\langle U_C,v_-\rangle|^2=O(L^{-6})$. Projection onto this almost parallel charge graph amplifies the energy to order $L^{-2}$. Minimizing the complete charge norm in (47) is therefore a different operation from norm-normalizing $[I;-KB]$.

The target in (50) is an actual harmonic energy form. It has not been identified with the canonical sum of ordinary child Hamiltonians. The equality $J^*L\psi=J^*\psi$ preserves ordinary coefficient variables during extension, but does not establish that $\mathcal G$ is a graph over the whole ordinary slow space, nor compare its metric and form with that tensor product. A further ordinary-form or capacity theorem is required. No actual complementary gap in a new critical geometric region is proved by this abstract construction.

## Completed result and remaining task

The new unconditional physical result is the original spectral Gram suppression (22)--(28), with explicit invariant cutoff, rank-switch buffer, normal-coordinate derivative and coarea hypotheses. It gives exponentially small actual occupation of the specified critical high-rank narrow tubes. It leaves every wider normal and threshold-complementary region intact.

The cluster row (32)--(41) gives exact scalar Gram, actual small-chart support, and an ordinary fallback. Its separated-cluster model supplies a positive vacuum capture range (44), but a complete native source/return theorem at that range and occupation control of the fallback remain open.

Under its actual complementary-gap hypothesis, (46)--(56) gives a nonperturbative native contraction into a closed harmonic form with leading-one energy and original Gram. The missing ordinary-child form comparison is independent of that contraction. All ordinary children and full Clifford components have been retained throughout; no kernel reduction or local heat bound has been substituted for the remaining physical interface.

## Forward interface

The sixty-ninth batch extends actual critical normal exclusion from the narrow regime to every radius o(a), through an exact averaged Cartesian divergence. It also gives an actual curvature-Gram observation and an exact native harmonic quotient retaining the deficiency metric; mass-order curvature capture and ordinary normalized-return control remain. See the [new derivation](core-quadratic-wide-normal-capture.md).
