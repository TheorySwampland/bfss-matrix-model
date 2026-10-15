# Finite bulk descent by the actual radius budget

## Result

The actual high-quadratic-radius observation can be iterated on its interacting bulk for only finitely many steps before its spatial support enters the established forbidden core. Its remaining output is an actual observation by low-quadratic-radius bulk factors, finitely many genuine finite-rank kernels, and finitely many free centers. The depth is fixed before the original rank tends to infinity. In particular this construction removes the unrestricted high-radius bulk remainder from the preceding finite-peeled recursion; it does not exclude the low-radius bulk remainder.

The two additional ingredients are the strict bulk-radius support proved in the same-batch [parameter transfer](core-quadratic-parameter-transfer.md), and a global smooth spectral refresh whose spatial spreading is negligible across any fixed collar. The latter is proved below from the actual canonical charge. It applies after zero extension of a native form vector and does not require a self-adjoint Dirichlet charge.

Use the [ordinary coefficient and finite-peeled recursion](core-quadratic-recursive-observation.md), with

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad
a_n=\sqrt{d_n}\,n^{-1/6},\quad
c_n=(d_n n^{1/3})^{-1},\quad m_n=c_n/n.
\tag{1}
$$

Write $h=h_N$ and $m=m_N$. The inherited rank-$q$ Hamiltonian is $L_{q,N}=c_N\mathsf H_q$ in coordinates $X=a_N y$. Thus its kinetic term is $-h^2\Delta_y/2$. All forms and spaces below are physical and retain all Spin$(9)$ types and both parities. A true finite-rank kernel has finite dimension $g_q$; the explicitly allowed threshold input permits $g_q=1$, but uniqueness is not needed for this construction.

For a tuple $y\ne0$, put

$$
x=|y|,\qquad
\rho(y)=\left\|\sum_i(y_i/x)^2\right\|^{1/2}.
\tag{2}
$$

Fix an outer radius $R$, a threshold $a>0$ sufficiently small for the existing quadratic observation, an energy constant $E$, and an error $0<\epsilon<1$. There are finite constants $D,T,R_*,C$, independent of $N$, and an actual linear contraction $\mathcal W_N$ on the native low space $\operatorname{Ran}\mathbf1_{[0,Em]}(L_{N,N}^D(B_R))$ such that

$$
\boxed{
\begin{aligned}
0&\le I-\mathcal W_N^*\mathcal W_N
\le(\epsilon+o(1))I,\\
q_{\rm out}[\mathcal W_N u]&\le Tm\|u\|^2.
\end{aligned}}
\tag{3}
$$

Each output fiber consists of genuine internal kernels of total rank $d\le D$, one ordinary bulk of rank $N-d$, and at most $d$ free nine-dimensional center factors with their full Clifford modules. Its bulk is supported in $x<R_*$ and $\rho(y)<3a$, and all center coordinates lie in fixed bounded cubes. The pointwise output maps have an integrable squared operator-norm bound, uniform in $N$. The output form is the sum of the nonnegative ordinary bulk and free-center forms.

The same construction holds for a linear family $v=Vu$, with $V$ a contraction, supported in $B_R$ and satisfying $q[V u]\le Em\|u\|^2$. In that case the first $I$ in the Gram difference in (3) is replaced by $V^*V$; the error and output form are still bounded relative to the original input norm. Such a family need not be a spectral subspace. The constants can depend on its energy bound, $a,R,\epsilon$. Equation (3), including this extension, is a sixty-third-batch derivation pending independent review. Its only inputs are the specified internal results; no new external source or numerical spectral calculation is used.

In particular take $V=\chi_R\Pi$, where $\Pi$ is the original global mass-window projection and $\chi_R$ is any fixed smooth invariant cutoff supported in $B_R$. Scalar IMS gives the required whole-family form bound, with an additional $O(h^2)=o(m)$ term. The resulting positive Gram comparison is to $\Pi\chi_R^2\Pi$. It covers the actual compact portion of the original global packet without assuming a positive lower bound on that portion.

## Smooth global refresh

Let $S_{q,N}$ be an actual global self-adjoint canonical charge, so $S_{q,N}^2=L_{q,N}$ on the physical space. For a real invariant Lipschitz multiplier $b$,

$$
\|[S_{q,N},b]\|\le\frac h{\sqrt2}\|\nabla b\|_\infty.
\tag{4}
$$

This is the ordinary Clifford principal symbol; the entire potential and fermion multiplication commute with $b$. It is independent of rank and of the spectator Hilbert space. The standard moving-cutoff energy argument can here be applied directly: differentiate $\langle e^{itS}v,b_t e^{itS}v\rangle$, choose a radial cutoff whose boundary moves at speed $h/\sqrt2$, and use the pointwise symbol bound underlying (4). Approximating the cutoff by smooth monotone profiles shows that the derivative cannot transport norm outside that cone. Core approximation gives, for invariant sets at Euclidean distance at least $\delta$,

$$
\mathbf1_B e^{itS_{q,N}}\mathbf1_A=0
\quad\text{if}\quad |t|<\sqrt2\delta/h.
\tag{5}
$$

Only nested invariant radius sets are needed. The global canonical charge and its accepted graph closure are used throughout; no statement about a charge on a Dirichlet operator domain is made.

Choose a fixed even $\varphi\in C_c^\infty(\mathbb R)$ with $0\le\varphi\le1$, $\varphi=1$ on $[-1,1]$ and support in $(-\sqrt2,\sqrt2)$. For a fixed $T_0>0$, define

$$
F_{T_0}=\varphi\!\left(S_{q,N}/\sqrt{T_0m}\right).
\tag{6}
$$

It is an even function of the charge, hence a function of the physical Hamiltonian. It preserves parity and spatial covariance, is a contraction in both norm and form, and has spectral range in $[0,2T_0m]$. If a zero-extended form vector $v$ has support in $B_r$, Fourier inversion and (5) give, for every fixed integer $M>0$,

$$
\boxed{
\|\mathbf1_{x\ge r+\delta}F_{T_0}v\|
\le C_M\left(\frac h{\delta\sqrt{T_0m}}\right)^M\|v\|.
}
\tag{7}
$$

Indeed only Fourier times $|t|\ge\sqrt{2T_0m}\delta/h$ contribute, and the Fourier transform of $\varphi$ has integrable tails of arbitrary polynomial order. Here

$$
\frac h{\sqrt m}=\frac{N^{2/3}}{\sqrt{N^2-1}}
\asymp N^{-1/3}.
\tag{8}
$$

The constants in (7) have no dimension factor. The proof also works on a direct integral and on tensors with arbitrary existing kernel and center spectators.

The refresh has the positive norm defect

$$
0\le\|v\|^2-\|F_{T_0}v\|^2
\le\frac{q_{q,N}[v]}{T_0m},
\qquad q_{q,N}[F_{T_0}v]\le q_{q,N}[v].
\tag{9}
$$

All spectator forms decrease as well because their operators commute strongly with this bulk spectral multiplier. Thus the threshold $T_0$ can be chosen from the current whole-row energy to make the refresh defect arbitrarily small. It is chosen before $N\to\infty$.

For reference, a smooth radial cutoff $\eta=1$ on $B_{r+\delta}$ and zero outside $B_{r+2\delta}$ restores compact support. With $\eta=\cos\theta$ and its complementary sine, scalar IMS and positivity give

$$
q_{q,N}[\eta F_{T_0}v]
\le q_{q,N}[v]+C h^2\delta^{-2}\|v\|^2,
\tag{10}
$$

and its extra norm defect is bounded by the square of (7). The error in (10) is $o(m)$ for fixed $\delta$. In the actual iteration below, this cutoff is included in the annular observation on the still spectral vector $F_{T_0}v$, so the established outer comparison is applied to a genuine global low-window input.

## Strict geometric loss

On an active quadratic threshold $t\in[a^2/1296,a^2/648]$, let $P$ have rank $k\ge1$ and $Q=1-P$. In the actual orthogonal slice write $y=A\oplus B+z$, and put $Z^2=2\sum_i\|z_i\|^2$. The exact identities are

$$
\begin{aligned}
\operatorname{Tr}\!\left(P\sum_i y_i^2\right)
&=|A|^2+Z^2/2\ge kt|y|^2,\\
|y|^2&=|A|^2+|B|^2+Z^2.
\end{aligned}
\tag{11}
$$

If $B^\circ$ is the traceless bulk tuple, positivity therefore gives

$$
\boxed{\quad |B^\circ|^2\le |B|^2\le(1-kt)|y|^2.\quad}
\tag{12}
$$

There is no off-block error in this inequality. The actual normal-coordinate integration and vacuum adjoint hold the slow tuple fixed. Thus the prefiltered coefficient of an input supported in $|y|\le r$ has exactly the support $|B^\circ|\le r\sqrt{1-kt}$.

As established in [the same-batch support transfer](core-quadratic-parameter-transfer.md), the safe outer cutoff can also equal one on this support and vanish outside

$$
|B^\circ|<r\sqrt{1-kt/2}.
\tag{13}
$$

Its new derivative cost is $C/(kt r)$, bounded by $C_a/r_0$ on an annulus $x\ge r_0$. The full charge comparison therefore pays only an additional fixed-parameter multiple of $h$ in norm, below the original mass charge scale $\sqrt m$. The prior norm-capture argument still applies because the new cutoff is one on the prefiltered coefficient. The ordinary canonical spectral filter does not have to preserve spatial support.

Set

$$
t_*=a^2/1296,\qquad
\gamma=\sqrt{1-t_*/2}<1.
\tag{14}
$$

Every high-radius outer output from a parent ball $B_r$ is consequently supported in the bulk ball $B_{\gamma r}$. The finite-peeled recursion acts in the peeled coordinate, leaves this bulk support unchanged, and ends in genuine finite kernels. Its new center support is bounded, as are all pre-existing center supports.

## Inherited forbidden core

Choose fixed $0<r_0<r_1<\rho_{\rm bal}$, where the [balanced barrier](core-balanced-barrier.md) gives

$$
\rho_{\rm bal}^3=81/(16\sqrt2).
\tag{15}
$$

That theorem states both an order-one native Dirichlet gap inside $B_{r_1}$ and exponential observation suppression of a smaller ball on any fixed mass-window global projection.

For $q=N-d$ with $d$ bounded, the exact coordinate and form conversion is

$$
y_q=\frac{a_N}{a_q}y,\qquad
L_{q,N}=\frac{c_N}{c_q}L_{q,q},\qquad
\frac{T_0m_N}{(c_N/c_q)m_q}=T_0\frac qN.
\tag{16}
$$

Both dilation and form prefactor tend to one uniformly for bounded $d$. Choosing a strict margin in (15) therefore gives a constant $g>0$ such that, for all the finitely many ranks occurring below and all sufficiently large $N$,

$$
L_{q,N}^D(B_{r_1})\ge gI,
\qquad
\|\mathbf1_{x\le r_0}\mathbf1_{[0,2T_0m]}(L_{q,N})\|
\le C e^{-c q^2}.
\tag{17}
$$

The constants may depend on the largest fixed refresh threshold in the finite tree. This is permitted. No barrier uniformity for a rank loss comparable with $N$ is used.

## Actual finite tree

Work in the inherited parent coordinates throughout the tree. Choose $\delta>0$ so small that

$$
\gamma(r+2\delta)\le\gamma' r
\quad\text{for every }r\ge r_1,
\qquad \gamma<\gamma'<1.
\tag{18}
$$

Start with $R_0=R$ and $R_j=(\gamma')^jR$. If $R\le r_1$, the native gap already makes the low space zero for large $N$. Otherwise let $J$ be the first integer with $R_J<r_1$. Both $J$ and the maximal peeled rank $K=K_a$ are fixed. The total lost rank is at most

$$
D=JK.
\tag{19}
$$

At a live node of depth $j$, its coefficient $v$ has an ordinary bulk of rank $N-d$, $d\le jK$, supported in $B_{R_j}$. Its other factors are genuine finite kernels and free centers with bounded support. Use the following actual operations.

* Apply the global bulk refresh $F_{T_j}$ after zero extension. Choose the fixed $T_j$ large enough that the whole layer's defect in (9) is at most a prescribed $\epsilon_j$ times the original input norm squared.
* On this actual global spectral input choose an annular cutoff $\chi_j$ equal to one between $r_0$ and $R_j+\delta$, with support below $R_j+2\delta$ and above a smaller forbidden radius. The loss inside is exponentially small by (17); the loss outside is superpolynomially small by (7).
* Apply the complementary scalar row $G_a\chi_j$ and the actual high-radius row from [the original positive cover](core-original-observation-cover.md). Stop the low branch. Its bulk satisfies $\rho\le2a$ and retains compact support. On the high branch use the actual ordinary coefficient map with the additional cutoff (13), followed by the established finite-peeled recursion to genuine kernels.

The high branch has bulk radius at most $\gamma(R_j+2\delta)\le R_{j+1}$ by (18). All operations on the peeled factors preserve that bulk support. The current bulk maps act trivially on old center coordinates and old kernel factors. Consequently they commute with old center derivatives, whose form is nonincreasing under each contractive row; the same fact applies to an entangled coefficient by the tensor product form. The stopped low branch lies strictly inside the larger open cone $\rho<3a$; its existing radial cutoff makes it a vector in the corresponding physical Dirichlet form domain by compact-core approximation. No separate boundary condition is added to the original model.

The scalar low/high row is contractive. The ordinary coefficient map is contractive before compression, and the finite-peeled row is made contractive by its established normalization. Hence every loss is a positive Gram defect. The exact tree telescope, also recorded in [the bulk observation ledger](core-quadratic-bulk-observation.md), adds the pulled-back positive defects; it does not add unsquared norm errors or assume independent rows.

Let $E_jm$ bound the total output form at depth $j$ relative to the original input norm. Equation (9), scalar IMS, and the actual canonical comparisons give a finite $E_{j+1}$ once $E_j,T_j$ and the fixed terminal parameters have been chosen. The scalar cost is $C_{a,\delta}h^2=o(m)$. The terminal critical-radius cost is a fixed multiple of $m$, and remains in $E_{j+1}$. Choose the finite terminal parameters after $E_j$, just as in the preceding finite-peeled recursion. For example assign each layer's refresh and terminal losses at most $\epsilon/(4J)$ each. All these choices precede the limit $N\to\infty$.

After $J$ layers, every still live high branch has its bulk supported in $B_{R_J}\subset B_{r_1}$. Its bulk form is one nonnegative summand of its total form. Equation (17) gives the whole-row estimate

$$
\sum_{\rm live}\|v\|^2
\le g^{-1}\sum_{\rm live}q_{\rm bulk}[v]
\le g^{-1}E_Jm\|u\|^2=o(1)\|u\|^2.
\tag{20}
$$

Discard these live leaves. Summing all stopped low branches defines $\mathcal W_N$ and proves (3), after an arbitrarily small adjustment of the error allocation. The proof works for a whole form-bounded family because every threshold is selected from its summed energy bound. It never assigns a separate bounded Rayleigh quotient to every fiber.

The original fixed-parameter pointwise coefficient bounds have finite integrated square. Refresh and scalar cutoffs have norm at most one. There are finitely many layers and boundedly many finite-peeled outcomes. Fubini and composition of the existing pointwise bounds therefore give a finite integrated operator-norm bound for the entire terminal row. No finite-dimensional interpretation of a continuous label space is used.

## Diffuse bulk capacity

For $q\ge2$ define the open invariant domain

$$
\Omega_q(B,b)=\{y:0<|y|<B,\ \rho(y)<b\},
\qquad
\mathfrak D_q(T;B,b)
=\operatorname{Tr}\mathbf1_{[0,Tm_q]}
\bigl(L_{q,q}^D(\Omega_q(B,b))\bigr).
\tag{21}
$$

The domain may be disconnected and its vertex need not be smooth. Its form is defined by closure of the physical compact core in the open set; boundedness gives compact resolvent by the ordinary fixed-rank local form estimate. The actual terminal coefficients have radial support away from the vertex, so their domain membership does not depend on a convention there. Enlarging $B,b$ slightly if necessary gives strict support margins.

Project the output in (3) to a fixed enlarged mass window $T_1m$. The lost positive Gram is at most $T/T_1$. Choose $T_1$ after $T$ so that this is smaller than $(1-\epsilon)/2$. Each terminal fiber contains at most $d$ free centers, whose complete Clifford dimension is at most $256^d$. On any one of their fixed cubes, elementary Dirichlet separation gives

$$
\#\{\text{center levels}\le T_1m\}
\le C\left(1+\frac{\sqrt{T_1m}}h\right)^9
\le C_{T_1}N^3.
\tag{22}
$$

The internal kernel dimensions and the finite number of tree patterns are fixed constants. The trace bound for the actual label maps and (16) consequently give

$$
\boxed{
\operatorname{Tr}\mathbf1_{[0,Em_N]}(L_{N,N}^D(B_R))
\le C\sum_{d=0}^{D}N^{3d}
\mathfrak D_{N-d}\!\left(
T_1\frac{N-d}{N};
\frac{a_N}{a_{N-d}}R_*,3a\right)
}
\tag{23}
$$

for sufficiently large $N$. A term corresponding to no actual terminal pattern can be omitted. The bound follows by taking the trace of the terminal Gram lower bound on the original finite native space, then using the integrated pointwise operator-norm bound against the finite target projection. The exact center–bulk convolution can be retained instead of the upper bound (22), and the [same-batch coupled trace](core-quadratic-bulk-observation.md) can retain additional actual bulk masks.

Equation (23) replaces the earlier unobserved large-block term by a genuine low-quadratic-radius Dirichlet capacity. It is an actual compact-core reduction for every fixed $a>0$. It does not bound that capacity, justify exchanging $a\downarrow0$ with $N\to\infty$, or establish a count below 256. The polynomial center factors are retained. No spatial capture of a global exact positive eigenstate, no exact point atom at increasing rank, and no massive-window exclusion follow without an additional dynamical estimate on the remaining low-radius bulk or on global escape.

## Sixty-fourth-batch continuation

The sixty-fourth-batch continuation proves a genuine gap near the minimum quadratic radius and an actual positive variance observation on a fixed balanced cap. It does not yet bound the remaining low-domain capacity. See the [new derivation](core-quadratic-minimal-cone.md).
