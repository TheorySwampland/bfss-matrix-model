# Original Gram observation and rank-reduced capacity

## Result

The accepted ordinary outer canonical coefficient gives a genuine rank-reduced counting observation. Its true peeled-kernel branch has an actual bulk-plus-center Dirichlet target, with no need to recover the old chart gap. The new same-batch ordinary terminal-child comparison also allows the strict exterior to undergo an actual finite rank descent. At its end the finite peeled factor is replaced by genuine child kernels and at most $K$ free centers, while the interacting bulk remains explicit. A separate coarse count in the original rank-$k$ physical factor is retained as an unconditional fallback independent of that terminal comparison.

The new conclusions are an actual kernel target and exact center–bulk spectral convolution, an observed-dimension bound for original independent directions, a spectral dichotomy on those directions, finite-depth preservation of the original Gram through the actual terminal maps, and a bulk trace recursion with its missing observation term left explicit. The final auxiliary capacity is at most a fixed constant times $N^{3K}$ times a genuine lower-rank bulk count. All counts retain the full physical Clifford spaces and both parities.

Write $\ell=N-k$, $1\le k\le K$, and use the accepted parent normalization

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad s_n^2=d_n/n,
\quad a_n=\sqrt{d_n}\,n^{-1/6},\quad
c_n=(d_nn^{1/3})^{-1},\quad m_n=c_n/n.
\tag{1}
$$

Hereafter $h=h_N$, $s=s_N$, $m=m_N$, and $N\ge K+2$, so every large child has rank at least two. Rank-one finite internal factors are interpreted as trivial factors, without evaluating $a_1$ or $c_1$. For every fixed physical rank $q$, the inherited operator $L_{q,N}=L_q^{h,s}$ is unitarily equivalent to $c_N\mathsf H_q$ under the coordinate $X=a_NA$, where $\mathsf H_q$ is the specified original canonical BFSS Hamiltonian. Set

$$
G_q=\mathbf1_{\{0\}}(\mathsf H_q),\qquad
g_q=\dim\operatorname{Ran}G_q,\qquad g_1=1.
\tag{2}
$$

The accepted fixed-child native theorem supplies $g_q<\infty$. Keeping $g_q$ explicit makes the observation independent of a uniqueness input. If one also uses the allowed threshold theorem `thm:main` in the unit's designated input, then $g_q=1$, and its kernel is a Spin$(9)$ singlet of even parity. No proof of that input is reopened here.

## Actual entry and its original Gram

Use the accepted [canonical entry and bounded-label trace](core-quadratic-canonical-cluster.md), at their established interfaces. Let $\Pi_N$ be the original global or full native mass-window projection. Let $R_a$ be the actual scalar observation row and put $A_a=R_a^*R_a$. Its ordinary coefficient map is

$$
(C_a\psi)_\lambda=\xi_\lambda,
\qquad \lambda=(t,g,k),\qquad
0\le C_a^*C_a\le A_a\le I.
\tag{3}
$$

It includes the accepted scalar row, coordinate/density/graph unitary, normalized physical vacuum adjoint, canonical spectral window and safe cutoff. The canonical target at rank $k$ is the actual product

$$
\mathcal H_{k,N}^{\rm phys}\otimes
\mathcal H_{\ell,N}^{\rm phys}\otimes
L^2(\mathbb R_z^9)\otimes F_c,
\qquad \dim F_c=256,
$$
$$
q_s=q_{k,N}+q_{\ell,N}+q_c,
\qquad q_c[f]=\frac{h^2}{2}\|\nabla_zf\|^2,
\qquad q_{k,N},q_{\ell,N},q_c\ge0.
\tag{4}
$$

These physical factors are already established at the outer split. They are not the smaller terminal factors from the new internal cluster geometry. In orthogonal coordinates $(A,B,z)$, every $\xi_\lambda$ has safe compact support in one fixed ball $|A|^2+|B|^2+|z|^2<B_0^2$. Uniformly on $\operatorname{Ran}\Pi_N$, the accepted whole-row bounds imply, for constants at fixed observation parameters,

$$
\begin{aligned}
0&\le\Pi_N(A_a-C_a^*C_a)\Pi_N\le\delta_N\Pi_N,
&\delta_N&\longrightarrow0,\\
q_s[C_a\psi]&\le E_0m\|\psi\|^2,\\
b_{k,N}&:=\int_{\lambda:\,\operatorname{rank}=k}
\|C_\lambda\|_{\rm op}^2\,d\mu(\lambda),
&\sum_{k=1}^Kb_{k,N}&\le B_a.
\end{aligned}
\tag{5}
$$

The accepted estimates allow $\delta_N=O(h^{1/4})$. Only convergence is needed below. The form estimate in (5) is relative to the original input norm and holds after summing the actual labels. No individual row is assumed to have its own Rayleigh quotient bounded by $E_0m$.

Apply the established [kernel-or-strict-exterior row](core-quadratic-cluster-observation.md) to each ordinary coefficient. Let $K_{k,N}$ be the inherited true peeled-kernel projection. Given a desired fixed error $\epsilon>0$, choose the fixed nested-radius parameter $M$, hence $\sigma=2^{-M}$, before taking $N\to\infty$. With the established exterior multiplier $\beta$, good-curvature cutoff $c_r$, cluster weights $f_\tau$, and $r=\sigma h^{1/6}/(2C_K)$, define

$$
F_K\psi=\left((1+t_{k,N})^{-1}K_{k,N}\xi_\lambda\right)_\lambda,
\qquad
F_E\psi=\left((1+t_{k,N})^{-1}f_\tau c_r\beta\xi_\lambda\right)_{\lambda,\tau},
\tag{6}
$$

where $t_{k,N}\to0$ is the actual kernel-tail normalization. For rank one take $K_{1,N}=I$ and no exterior branch. The number of discrete cluster outcomes is at most $J_K$, independent of $N$; an optional rotation Haar label has total measure one. Every nonzero exterior outcome has at least two geometric leaves, all of rank below $k$.

The row $F=(F_K,F_E)$ is a contraction after $C_a$, and its accepted row-summed inequalities give

$$
\boxed{
\begin{aligned}
0&\le F^*F\le C_a^*C_a\le A_a,\\
0&\le\Pi_N(A_a-F^*F)\Pi_N\le\Delta_N\Pi_N,
&\Delta_N&\le\delta_N+\epsilon+o(1),\\
q_s[F_K\psi]+q_s[F_E\psi]&\le E_1m\|\psi\|^2.
\end{aligned}}
\tag{7}
$$

The finite constant $E_1$ depends on the chosen $\epsilon$, because the critical-radius IMS constant depends on $\sigma$. To obtain (7), use the nested-radius defect $C M^{-1}(m^{-1}q_s[\xi]+\|\xi\|^2)+o(1)\|\xi\|^2$ and sum before invoking (5). The good-curvature discard is $o(1)$ on the same row, while its derivative cost is $o(m)$. The cluster IMS cost is $C_\sigma m\|\xi\|^2$. Thus one finite $M$ gives the prescribed whole-row defect. The kernel/exterior defect and the curvature defect are positive contraction defects, so the displayed original Gram comparison follows without a cross term.

## Actual target of the kernel branch

Fix $B>B_0$ and $R>B_0$. Put

$$
\Omega_q=B_B^{\,9(q^2-1)},\qquad Q_R=(-R,R)^9,
\qquad H_c^D=-\frac{h^2}{2}\Delta_{Q_R}^D.
\tag{8}
$$

Let $L_{q,N}^D(\Omega_q)$ denote the ordinary physical Dirichlet realization with the inherited parameters. All these Dirichlet forms are nonnegative: zero extension into the corresponding global physical form preserves the Gauss condition and the form value. Their fermionic fibers are the full physical ones.

Take any safe coefficient $f=\xi_\lambda$, and put $u=K_{k,N}f$. The projection acts only on the peeled coordinate and commutes strongly with both remaining Hamiltonians, their form square roots and every bulk/center coordinate multiplier. Hence

$$
q_{k,N}[u]=0,\qquad
q_{\ell,N}[u]+q_c[u]\le q_s[f],
\qquad
\operatorname{supp}_{B,z}u\subset\{|B|^2+|z|^2\le B_0^2\}.
\tag{9}
$$

The support assertion is a statement about the remaining variables. There is no support restriction on the peeled kernel coordinate and no need for the old chart gap after projection.

Let $\mathcal K_{k,N}=\operatorname{Ran}K_{k,N}$. Define the actual kernel target Hamiltonian by

$$
H_{K;k,N}=I_{\mathcal K_{k,N}}\otimes
\left(L_{\ell,N}^D(\Omega_\ell)\otimes I
+I\otimes H_c^D\right)\otimes I_{F_c}.
\tag{10}
$$

Its form domain is the product-form completion

$$
\mathcal K_{k,N}\otimes
\left[
L^2\!\left(Q_R;D(q_{\ell,N}^D)\otimes F_c\right)
\cap H_0^1\!\left(Q_R;\mathcal H_\ell^{\rm phys}(\Omega_\ell)\otimes F_c\right)
\right],
\tag{11}
$$

with finite integrated bulk form and center gradient. The actual $u$ belongs to (11). Indeed, (9) gives its finite global product form. On a bounded bulk domain the polynomial fermionic potential is bounded at each fixed $N$, so the bulk form plus a finite norm multiple controls the ordinary bulk gradient. The center form directly controls the center gradient. Its compact remaining support is strictly inside (8), which gives the Dirichlet trace by Sobolev approximation. Equivalently, expand in the finite orthonormal kernel basis; each coefficient belongs to the ordinary physical $H_0^1$ product domain. Therefore

$$
\boxed{K_{k,N}f\in D(q_{K;k,N}),\qquad
q_{K;k,N}[K_{k,N}f]=q_s[K_{k,N}f]\le q_s[f].}
\tag{12}
$$

No additional scalar cutoff or IMS cost is introduced. This is a target for counting; it need not be lifted back through the old observation chart.

## Center spectrum and exact bulk reduction

The scalar cube-center eigenvalues and count are

$$
e_n=\frac{\pi^2h^2}{8R^2}|n|^2,
\quad n\in\mathbb N^9,\quad \mathbb N=\{1,2,\ldots\},
\qquad N_c(E)=\#\{n:e_n\le E\}.
\tag{13}
$$

The sixteen real center Clifford generators supply exactly $\dim F_c=256$. This factor is not included in either the bulk count or $g_k$. For $\omega_9=32\pi^4/945$, the disjoint cubes $\prod_i[n_i-1,n_i]$ lie in the positive orthant of the ball of radius $\sqrt{8R^2E/(\pi^2h^2)}$. Thus the direct bound

$$
N_c(E)\le C_9R^9(E/h^2)^{9/2},
\qquad C_9=\omega_9(\sqrt2/\pi)^9
\tag{14}
$$

holds without a Weyl remainder. A rotation-invariant center-ball target has no larger count than the containing cube, so the same upper capacity applies if rotational sectors are subsequently used.

Write $\lambda_{\ell,j}^{(N)}$ for the nonnegative inherited bulk Dirichlet eigenvalues, with multiplicity, and

$$
n_{\ell,N}(E;B)=\operatorname{Tr}\mathbf1_{[0,E]}
(L_{\ell,N}^D(\Omega_\ell)),
\qquad n_{\ell,N}(E;B)=0\quad(E<0).
\tag{15}
$$

The kernel target rank is the exact convolution

$$
\boxed{
\begin{aligned}
\mathcal C_{K;k,N}(E)
&:=\operatorname{rank}\mathbf1_{[0,E]}(H_{K;k,N})\\
&=256g_k\sum_{n\in\mathbb N^9}n_{\ell,N}(E-e_n;B)\\
&=256g_k\sum_jN_c(E-\lambda_{\ell,j}^{(N)})\\
&\le256g_k C_9R^9h^{-9}
\sum_j(E-\lambda_{\ell,j}^{(N)})_+^{9/2}.
\end{aligned}}
\tag{16}
$$

The sums are finite. In particular the center consumes part of the spectral energy; it is not a free multiplicity with no spatial count.

For the large child, define the own-normalized native count

$$
\mathcal N_\ell(U;B_\ell)
=\operatorname{Tr}\mathbf1_{[0,Um_\ell]}
\bigl(L_\ell^{\rm own,D}(B_{B_\ell})\bigr),
\qquad \mathcal N_\ell(U;B_\ell)=0\ (U<0).
\tag{17}
$$

The exact dilation is

$$
B_\ell=\frac{a_N}{a_\ell}B,
\qquad L_{\ell,N}^D(B_B)
\simeq\frac{c_N}{c_\ell}L_\ell^{\rm own,D}(B_{B_\ell}),
\qquad n_{\ell,N}(Tm;B)=\mathcal N_\ell(T\ell/N;B_\ell).
\tag{18}
$$

Both the domain dilation and the energy multiplier matter. For fixed $k$, $a_N/a_\ell=1+5k/(6N)+O_K(N^{-2})$, whereas $c_N/c_\ell=1-7k/(3N)+O_K(N^{-2})$. Equation (18) is exact and does not replace the native bulk count by its global spectrum.

In particular, with $\alpha_N(R)=\pi^2N^{4/3}/(8R^2d_N)$,

$$
\mathcal C_{K;k,N}(Tm)
=256g_k\sum_{n\in\mathbb N^9}
\mathcal N_\ell\!\left(\frac\ell N[T-\alpha_N(R)|n|^2];
\frac{a_N}{a_\ell}B\right).
\tag{19}
$$

The negative-threshold convention in (17) is part of this formula. Using

$$
(m/h^2)^{9/2}=d_N^{9/2}N^{-6}\le N^3
\tag{20}
$$

gives the coarse but explicit genuine rank reduction

$$
\boxed{
\mathcal C_{K;k,N}(Tm)
\le256g_k C_9R^9T^{9/2}N^3
\mathcal N_{N-k}\!\left(T\frac{N-k}{N};
\frac{a_N}{a_{N-k}}B\right).}
\tag{21}
$$

Thus the entire peeled physical factor is replaced by its true finite kernel multiplier. Adopting the allowed uniqueness input sets that multiplier to one.

## An unconditional target for the strict exterior

Every component $f_\tau c_r\beta\xi_\lambda$ in (6) is still an ordinary physical coefficient in (4), with the original safe compact support. Without making any terminal-child identification, it therefore belongs to the full product Dirichlet form for

$$
H_{E;k,N}=L_{k,N}^D(\Omega_k)+L_{\ell,N}^D(\Omega_\ell)+H_c^D,
\tag{22}
$$

including the full tensor Clifford space. No new cutoff is needed. Its actual spectral count obeys

$$
\begin{aligned}
\mathcal C_{E;k,N}(E)
&:=\operatorname{rank}\mathbf1_{[0,E]}(H_{E;k,N})\\
&\le256\,n_{k,N}(E;B)\,n_{\ell,N}(E;B)\,N_c(E).
\end{aligned}
\tag{23}
$$

This follows because all three operators are nonnegative: an eigenvalue of their sum at most $E$ uses an eigenvalue at most $E$ from each factor. The exact triple convolution can be used in place of the product upper bound.

The fixed-rank first factor in (23) admits an elementary polynomial bound uniform in $N$. Put $D_k=9(k^2-1)$. In the original canonical coordinate it is the physical operator on $B_{a_NB}^{D_k}$, with energy $E/c_N$. The quartic bosonic potential is nonnegative, and the finite-dimensional fermionic potential satisfies $\|V_F(X)\|\le C_k|X|$. Hence on this ball,

$$
\mathsf H_k^D\ge-\frac12\Delta^D-C_k a_NB.
\tag{24}
$$

Min–max, inclusion in a cube and the scalar Dirichlet lattice count give

$$
n_{k,N}(Tm;B)
\le C_{k,B}\left[1+a_NB\sqrt{T/N+C_k a_NB}\right]^{D_k}
\le C_{K,B,T}N^{5D_k/4}.
\tag{25}
$$

The constant includes the complete rank-$k$ Clifford dimension. Restricting to the ordinary physical Gauss subspace can only decrease this count. For $k=1$, use $n_{1,N}=1$. This estimate is deliberately coarse: it applies at the actual outer safe radius, whose canonical image is $O(N^{5/6})$, so the accepted fixed-$ER^2$ theorem cannot be substituted at that radius.

Combining (14), (18), (20) and (25) proves

$$
\boxed{
\mathcal C_{E;k,N}(Tm)
\le C_{K,B,R,T}N^{3+45(k^2-1)/4}
\mathcal N_{N-k}\!\left(T\frac{N-k}{N};
\frac{a_N}{a_{N-k}}B\right).}
\tag{26}
$$

This is an unconditional smaller-than-parent rank count. It leaves a genuine rank-$k$ physical factor at a polynomial cost; it does not assert a physical rank descent from $k$ to each geometric leaf.

## Count of original independent directions

Let $P_K(T)$ and $P_E(T)$ be the actual native spectral projections of (10) and (22) below $Tm$, separately in each fiber. Form the bounded projected original analysis

$$
\mathcal B_{N,T}\psi=
\bigl(P_K(T)F_K\psi,\ P_E(T)F_E\psi\bigr).
\tag{27}
$$

By the spectral theorem and the summed energy bound in (7),

$$
\|F\psi\|^2-\|\mathcal B_{N,T}\psi\|^2
\le\frac{q_s[F_K\psi]+q_s[F_E\psi]}{Tm}
\le\frac{E_1}{T}\|\psi\|^2.
\tag{28}
$$

There is no factor two in (28), because the two form contributions are summed before applying (7). Consequently

$$
\boxed{
0\le\Pi_N(A_a-\mathcal B_{N,T}^*\mathcal B_{N,T})\Pi_N
\le(\Delta_N+E_1/T)\Pi_N.}
\tag{29}
$$

Every added fiber map in (6) is a contraction. The actual bounded-label trace estimate from (5), with the finite cluster-label factor retained, gives

$$
\operatorname{Tr}(\mathcal B_{N,T}^*\mathcal B_{N,T})
\le\mathfrak C_K(N,T)+\mathfrak C_E(N,T),
$$
$$
\mathfrak C_K(N,T)=\sum_{k=1}^K b_{k,N}\mathcal C_{K;k,N}(Tm),
\qquad
\mathfrak C_E(N,T)=J_K\sum_{k=2}^K b_{k,N}\mathcal C_{E;k,N}(Tm).
\tag{30}
$$

For example, in one fiber $\|P_KD_KC_\lambda\|_{\rm HS}^2\le\operatorname{rank}(P_K)\|C_\lambda\|^2$, where $D_K$ is the contractive kernel factor. Sum over an original orthonormal basis and use Tonelli. The exterior proof has one copy per retained finite cluster label. A pointwise square partition is not substituted for a sum of operator norms. This proves that (27) is Hilbert–Schmidt without treating the continuous-label direct integral as a finite-dimensional space.

Let $V\subset\operatorname{Ran}\Pi_N$ be any closed original subspace with

$$
\langle\psi,A_a\psi\rangle\ge\eta\|\psi\|^2
\qquad(\psi\in V),\qquad \eta>\Delta_N+E_1/T.
\tag{31}
$$

Then (29) bounds the squared norm of (27) below by $\eta-\Delta_N-E_1/T$ on $V$. Taking an orthonormal basis of $V$ and applying (30) yields the actual original-space theorem

$$
\boxed{
\dim V\le
\frac{\mathfrak C_K(N,T)+\mathfrak C_E(N,T)}
{\eta-\Delta_N-E_1/T}.}
\tag{32}
$$

This argument also proves finiteness when $V$, or the original mass window, was not assumed finite-dimensional. In particular it applies to the spectral subspace of $\Pi_NA_a\Pi_N$ above $\eta$. Fix $\epsilon<\eta/4$, then choose $T$ so that $E_1/T<\eta/4$, and only then take $N$ large. Equations (21), (26), and (32) give

$$
\boxed{
\dim V\le C_{a,K,B,R,T,\eta}
\sum_{k=1}^K
N^{3+45(k^2-1)/4}
\mathcal N_{N-k}\!\left(T\frac{N-k}{N};
\frac{a_N}{a_{N-k}}B\right).}
\tag{33}
$$

Thus the observation of original independent directions reduces to actual lower-rank native bulk counts, with fully explicit auxiliary polynomial cost. No terminal internal physical factorization is used in (32) or (33). The theorem retains the original observation lower bound (31); it does not prove coverage of the entire original spectral space.

## A dichotomy on the original subspace

There is a sharper way to separate directions captured by the genuine kernel from those that must enter the strict exterior. Compress the positive operator $F_K^*F_K$ to $V$ and call the resulting bounded operator $S_V$. For any $0<\tau<\eta-\Delta_N$, use its genuine original-space spectral split

$$
V_+=\operatorname{Ran}\mathbf1_{[\tau,\infty)}(S_V),
\qquad V_-=\operatorname{Ran}\mathbf1_{[0,\tau)}(S_V).
\tag{34}
$$

On $V_+$, $\|F_K\psi\|^2\ge\tau\|\psi\|^2$. On $V_-$, (7) and (31) give

$$
\|F_E\psi\|^2
\ge(\eta-\Delta_N-\tau)\|\psi\|^2.
\tag{35}
$$

Separate kernel and exterior spectral truncation and the same trace argument show, whenever the denominators are positive,

$$
\boxed{
\dim V_+\le\frac{\mathfrak C_K(N,T)}{\tau-E_1/T},
\qquad
\dim V_-\le\frac{\mathfrak C_E(N,T)}
{\eta-\Delta_N-\tau-E_1/T}.}
\tag{36}
$$

The first capacity carries only $g_kN^3$ times the bulk count. The second is positively observed by actual coefficients with strictly smaller geometric leaves. The decomposition is on the original independent directions, not an assumption that different continuous labels produce independent vectors. The finite-depth ordinary terminal construction below supplies a stronger count for the exterior and preserves this original-space dichotomy.

## Actual finite-depth rank descent

Use the new same-batch [ordinary terminal charge theorem](core-quadratic-terminal-charge.md), including its actual equivariant section, ordinary Gauss/minimal-domain statement, critical-radius form transfer, pointwise label bound and per-layer extension. Its role here is substantive: the strict geometric split in (6) is now followed by an actual coefficient map to ordinary physical terminal children. The theorem keeps the Gaussian phase, Slater connection, graph, density and full Gauss means; it does not infer this ordinary operator from the complementary inverse alone.

For any fixed $\sigma>0$, set $r=\sigma h^{1/6}$ and let $O_{q,r}$ denote its internal analysis on an ordinary active child of rank $q\le K$, with all other factors as spectators. It consists of the scalar curvature/cluster row, path-refined selected-spinor row, paid normal cutoff, exact internal coordinate unitary and contraction by the actual normalized equivariant column. The source theorem's equation (36) gives the following reusable consequences on a row of total squared norm at most $U$ and total form at most $EmU$:

$$
\begin{aligned}
0&\le O_{q,r}^*O_{q,r}\le I,\\
\|f\|^2-\|O_{q,r}f\|^2&\le C_{K,\sigma,E}h^{1/3}U,\\
q_{\rm ord}[O_{q,r}f]&\le C_{K,\sigma,E}mU.
\end{aligned}
\tag{37a}
$$

The inequalities concern the entire input row, not a normalized single fiber. The source theorem gives the sharper charge comparison $\|Sf\|\le(1+o(1))\|D\psi\|+C_K(h/r)\|\psi\|$. A fixed Young parameter gives a factor $2+o(1)$ in its squared form, plus $C_\sigma m$ times the input norm. The projection loss is controlled by $g^{-2}q_D+\tau^2\|\psi\|^2$, with $g^2=hsr$ and $\tau^2=(h/s)/r^5$; at the critical scale these are $O_{\sigma,E}(h^{3/4}+h^{5/12})U$. The paid normal cutoff has the larger $O_{\sigma,E}(h^{1/3})U$ loss. All of these vanish at fixed $\sigma,E$.

The row has ordinary physical children and all their free centers in its actual native domain. It preserves the projections of compact support onto the slow variables. The bulk and existing center coordinates are unchanged. The new internal centers are projections of the existing compact active-child support; contraction along the fast normal fiber cannot enlarge those slow projections. This is enough to place the resulting coefficients, by zero extension, in ordinary product form domains. No additional spectral filter is used between the descent stages.

The new selected label has pointwise operator norm bounded by $C_K$, normalized Haar measure, and finite discrete multiplicity. All remaining factors are contractions. Thus each internal step multiplies the integrated squared operator-norm bound by a fixed constant depending on $K$, not on $N$. The statement is valid for arbitrary spectator Hilbert spaces. In particular a previously stopped kernel factor may be noncompact in its own internal coordinate without changing the active child's construction.

Start with $Z_0=C_a$. On each active ordinary factor use the normalized row $(K_{q,N}f,O_{q,r}\beta f)/(1+t_{q,N})$, choosing the kernel radius and the internal cluster radius with the relation in (6). The scalar cluster row occurs once, inside $O_{q,r}$. The one-leaf support bound and the vanishing of $\beta$ imply that every nonzero exterior output is a strict ordinary physical split. Keep every stopped kernel branch as it is. The resulting layer is a contraction $T_j$, and set $Z_j=T_jZ_{j-1}$. The exact positive identity is

$$
A_a-Z_L^*Z_L
=(A_a-C_a^*C_a)
+\sum_{j=1}^L Z_{j-1}^*(I-T_j^*T_j)Z_{j-1}.
\tag{37}
$$

If a layer processes several active children, apply their rows successively, leaving other factors as spectators. There are at most $K$ of them on any branch. All estimates are summed over the actual branch family. If the preceding total form is $E_{j-1}mU$, the kernel observation gives a defect at most $C M_j^{-1}(E_{j-1}+1)U+o(1)U$. The finite scalar/ordinary terminal operations add only $o(1)U$, by (37a), and give a new finite mass-form constant. Thus

$$
\begin{aligned}
q[Z_j\psi]&\le E_jm\|\psi\|^2,
& E_j&<\infty,\\
\|Z_{j-1}\psi\|^2-\|Z_j\psi\|^2
&\le\frac{C}{M_j}(E_{j-1}+1)\|\psi\|^2
+o(1)\|\psi\|^2.
\end{aligned}
\tag{38}
$$

The energy constants can be defined recursively by the actual critical-radius bounds; for example the ordinary transfer has the form $E_j\le 2E_{j-1}+C_{K,\sigma_j}+o(1)$ after the scalar costs are included in $C_{K,\sigma_j}$. Their size is immaterial for a finite-depth assertion, but their dependence on earlier choices is retained. Choose each finite $M_j$, hence its fixed $\sigma_j$, after the previous energy constant is known, so that $C(E_{j-1}+1)/M_j\le\epsilon_j$. Equations (37)–(38) prove

$$
\boxed{
0\le\Pi_N(A_a-Z_L^*Z_L)\Pi_N
\le\bigl(\delta_N+\sum_{j=1}^L\epsilon_j+o(1)\bigr)\Pi_N,
\qquad q[Z_L\psi]\le E_Lm\|\psi\|^2.}
\tag{39}
$$

No branch is normalized by its own possibly small norm. The form and defect estimates use the original input norm after summing the rows. The actual internal maps therefore preserve the positive original Gram rather than merely carrying one chosen vector through a sequence of estimates.

A strict split partitions a finite rank into at least two smaller positive ranks. Along any ancestry there are at most $K-1$ strict splits. In a fully resolved branch, the total number of split nodes is at most $K-1$, and there are at most $K$ terminal kernel nodes. Thus a finite number of layers depending only on $K$ suffices. Rank-one leaves are already trivial internal kernels. Every parameter is fixed at its finite stage before $N\to\infty$; no rate of kernel-tail convergence is used. The accumulated $o(1)$ losses still vanish.

After each ordinary split, all still-active coordinates and all center/bulk coordinates have compact support in their projected enclosing domains. A later true kernel projection acts only in its own child coordinate and preserves support in the remaining variables, exactly as in (9). Induction therefore proves the actual terminal target. For a branch with $J\le k\le K$ peeled children it is

$$
\left(\bigotimes_{j=1}^J\ker\mathsf H_{q_j}\right)
\otimes\mathcal H_\ell^{\rm phys}(B_B)
\otimes L^2(Q_{R_*}^{\,J})\otimes F_c^{\otimes J},
\qquad \sum_jq_j=k.
\tag{40}
$$

Here $R_*$ is one fixed enclosing center radius depending only on the initial safe support and $K$. The bulk enclosure $B$ is unchanged. All center transformations are the fixed trace-metric orthogonal relative-center transformations at their split, so the finite number of new projections admits such a fixed $R_*$. There are exactly $J$ independent nine-dimensional centers: the old peeled/bulk center and $J-1$ internal relative centers. The target carries the ordinary nonnegative sum of their free forms and the inherited bulk form. Each peeled kernel has zero internal form.

The genuine target rank below $Tm$ is at most

$$
256^J\Bigl(\prod_jg_{q_j}\Bigr)
[C_9R_*^9T^{9/2}N^3]^J
\mathcal N_\ell(T\ell/N;(a_N/a_\ell)B).
\tag{41}
$$

The exact count is the corresponding $9J$-dimensional center–bulk convolution; (41) is its product upper bound. The allowed uniqueness input sets $\prod_jg_{q_j}=1$. No quotient by leaf permutations is needed for this upper bound.

There are only finitely many rank trees and discrete chart outcomes at depth bounded by $K$. The normalized continuous label measures and pointwise operator bounds multiply to a finite constant, so the actual final analysis has

$$
\sum_{\text{terminal branch}}\int\|Z_{L,\lambda}\|_{\rm op}^2\,d\mu(\lambda)
\le B_{a,K,\epsilon,E_0},
\qquad \epsilon=\sum_j\epsilon_j.
\tag{41a}
$$

This follows inductively from $\|D_\omega C_\lambda\|\le\|D_\omega\|\|C_\lambda\|$, the finite label bounds at one step, and (5). Its proof does not require sampling labels or differentiating them. The complete original observation theorem (29)–(32) now applies to $Z_L$ and the actual spectral projections of (40), with $\Delta_N$ replaced by $\delta_N+\epsilon+o(1)$ and $E_1$ by $E_L$. In particular, for every original subspace satisfying (31), choose $\epsilon<\eta/4$, then fixed $T>4E_L/\eta$, and take $N$ large. This proves the stronger actual finite-depth bound

$$
\boxed{
\dim V\le C_{a,K,\epsilon,E_0,B,R_*,T,\eta}
\sum_{k=1}^K N^{3k}
\mathcal N_{N-k}\!\left(T\frac{N-k}{N};
\frac{a_N}{a_{N-k}}B\right).}
\tag{41b}
$$

All coefficients in the final projected analysis are actual bounded maps of the original vector. Formula (41b) therefore counts original independent directions. It improves the auxiliary exponent in (33) while leaving the genuine increasing-rank bulk count explicit. It supplies no uniform bulk bound and no original observation lower bound beyond (31).

## A genuine bulk recursion with its missing term

The unconditional bound can itself be applied to a native bulk spectral projection, without supposing that the bulk is already observed. This gives a useful precise remainder. Let

$$
\Pi_n=\mathbf1_{[0,Um_n]}(L_n^{\rm own,D}(B_b)),
\qquad \nu_n=\operatorname{Tr}\Pi_n=\mathcal N_n(U;b),
\tag{42}
$$

and apply the same accepted actual outer observation at rank $n$, with its actual contraction $A_{a,n}$. Here we use the accepted full native Dirichlet-window version of the Gram and energy interface, not an inference that zero extension of a Dirichlet spectral vector belongs to the global spectral window. Apply this step only for sufficiently large $n$ with $n-p\ge2$; the finitely many terminal small ranks are base cases and do not use $a_1,c_1$. Define the nonnegative missed-observation trace

$$
\mathfrak D_n(U;b,a)
=\operatorname{Tr}\bigl(\Pi_n(I-A_{a,n})\Pi_n\bigr),
\qquad 0\le\mathfrak D_n\le\nu_n.
\tag{43}
$$

Use the actual finite-depth analysis (39)–(41b), the one-stage kernel/exterior analysis, or the already sufficient ordinary outer coefficient with its full product Dirichlet target. For a finite output threshold $T_n$, let $\mathfrak C_n(T_n)$ denote the resulting bounded-analysis trace capacity, and let $\varepsilon_n$ be its original Gram truncation error. In the kernel/exterior construction,

$$
\varepsilon_n=\Delta_n+E_{1,n}/T_n,
\qquad
\mathfrak C_n(T_n)=\mathfrak C_K(n,T_n)+\mathfrak C_E(n,T_n),
\tag{44}
$$

For the finite-depth construction, replace $\Delta_n,E_{1,n}$ by $\delta_n+\epsilon+o(1),E_{L,n}$ and use its terminal capacity. Each summand of $\mathfrak C_n$ is bounded explicitly by (21), (26), or (41), with a genuine bulk rank $n-p<n$, own-energy parameter $T_n(n-p)/n$, and radius $(a_n/a_{n-p})B$. The appropriate accepted observation radius and fixed support enclosure are retained at that stage.

Take the trace of the actual comparison (29) on the finite-dimensional native window (42). Since $\operatorname{Tr}\Pi_n A_{a,n}\Pi_n=\nu_n-\mathfrak D_n$, this proves the unconditional rank-decreasing inequality

$$
\boxed{(1-\varepsilon_n)\mathcal N_n(U;b)
\le\mathfrak C_n(T_n)+\mathfrak D_n(U;b,a).}
\tag{45}
$$

For example, if a separately proved bulk observation estimate gives $\mathfrak D_n\le\rho_n\mathcal N_n(U;b)$ with $\rho_n+\varepsilon_n<1$, then

$$
\mathcal N_n(U;b)\le
\frac{\mathfrak C_n(T_n)}{1-\varepsilon_n-\rho_n}.
\tag{46}
$$

Equation (45), rather than (46) without its hypothesis, is the result proved here. The coefficient may miss bulk directions, and finite fiber capacity does not control their trace. Repeated use must retain each exact radius inflation and energy parameter; no uniform-in-rank coverage or globally uniform recursion constant is asserted.

The remaining ingredients have separate roles. Bulk observation would control the explicit trace defect (43). Original radial or point-spectrum coverage would provide (31) for the original space of interest. The actual finite-depth terminal factorization has now reduced the finite peeled cost to (41); it does not remove either observation requirement. The kernel target domain, exact center energy budget, bounded-label trace and preservation of original independent directions are already established above.

## Provenance

The own-unit `ENTRY.md` was read in full at the start of this batch. Accepted batch-61 kernel/exterior observation, canonical product entry and bounded-label trace were used at their stated interfaces; their old proofs were not independently re-audited. The allowed threshold uniqueness input is recorded only as the optional specialization of (2). One existing helper supplied the full new kernel-target domain and center–bulk calculation, which was read and incorporated. The new same-batch ordinary terminal-charge source and its full new connection derivation were read before applying their equivariant-domain, support, row-norm and critical-energy interfaces. The new work is the actual target-domain identification, exact count and scaling, unconditional exterior fallback, original-space Gram count and dichotomy, actual finite-depth rank descent with its positive-defect identity and terminal capacity, and native bulk missed-trace recursion. No external source, numerical research computation, other research unit, partner-local or partner-linked derivation, excluded batch material, index, forum or git operation was used.

## Bulk continuation

The [bulk observation ledger](core-quadratic-bulk-observation.md) now controls native missed observation by a low-domain count, with an actual global refresh before high analysis. The [finite radius descent](core-bulk-radius-descent.md) observes the compact original packet through finitely many bulk steps. Both retain the low-quadratic-radius capacity rather than proving it small.
