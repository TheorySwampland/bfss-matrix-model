# Adaptive quadratic descent

The actual quadratic output contains an absolute bulk-radius constraint that was not used in the previous depth estimate. Restoring that constraint after a genuine smooth refresh makes every consecutive high-quadratic branch lose a fixed fraction of its Hilbert--Schmidt radius. For fixed initial and positive terminal radii, the outer depth is therefore bounded independently of the quadratic threshold. The total removed rank is $O(a^{-2})$, rather than the former product $O(a^{-4})$.

All peeled blocks can remain ordinary interacting children. No internal cluster or kernel reduction is needed for this bulk descent. The output keeps their complete forms, all relative centers, and the exact original Gram comparison. In the already proved native range $a=h^\gamma$, $0<\gamma<2^{-26}$, this gives an actual improved extraction tree. At $a\asymp N^{-1/3}$, the new geometry, dilation, refresh-cap and retained-child counting budgets are compatible, but the complete outer native capture is still unproved. The latter limitation is not replaced by a formal oscillator gap.

These are new batch-66 deductions, pending independent review. The [actual parameter transfer](core-quadratic-parameter-transfer.md), [original scalar cover](core-original-observation-cover.md), and [uniform native map](core-quadratic-uniform-native-return.md) are used at their established scopes. The previous proofs are not re-audited.

## Parameter and actual support

Keep parent parameters throughout unless an exact dilation is explicitly made:

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad
\mathfrak m=hN^{-4/3}\asymp h^{5/3}.
\tag{1}
$$

At an active rank-$q$ node, the quadratic threshold and peeled rank satisfy

$$
t_*=a^2/1296,\qquad t\in[t_*,2t_*],\qquad
1\le k\le K:=\lfloor t_*^{-1}\rfloor,\qquad n=q-k.
\tag{2}
$$

Write the actual slice as $y=A\oplus B+z$, with $Z^2=2\sum_i\|z_i\|_{\rm HS}^2$. The exact spectral support gives

$$
\operatorname{Tr}\!\left(P\sum_i y_i^2\right)
=|A|^2+Z^2/2\ge kt|y|^2,\qquad
|B^\circ|^2\le(1-kt)|y|^2.
\tag{3}
$$

Here $B_i^\circ=B_i-n^{-1}\operatorname{Tr}(B_i)I_n$. Centering loses a nonnegative squared norm; that norm enters the retained trace-metric normalized relative center.

For a high input supported in $|y|\le R$, the actual ordinary output, including its canonical spectral filter and invariant support-restoration factors, satisfies

$$
|B^\circ|\le R\sqrt{1-kt/2},\qquad
\beta(B):=\left\|\sum_i B_i^2\right\|_{\rm op}^{1/2}
\le R\sqrt t.
\tag{4}
$$

These are support statements for the output $\chi f(S/\sigma)J^*\mathcal U\psi$, not for an uncut spectral projection. The new argument changes the organization of this existing output; it does not replace its full native source or return by a frozen inverse.

## Rank-sensitive radial descent

Even the first inequality in (4) improves the removed-rank budget. It is important to keep its actual $k$. If the rank changes from $q$ to $n=q-k$, the natural-coordinate dilation $X=\alpha_{q,n}Y$ is

$$
\alpha_{q,n}^2=
\frac{n^2-1}{q^2-1}\left(\frac qn\right)^{1/3},
\qquad
c_{q,n}^2=
\frac{n^2-1}{q^2-1}\left(\frac nq\right)^{1/3}.
\tag{5}
$$

For $n\ge q/2\ge2$,

$$
\log\alpha_{q,n}^{-1}
=\int_n^q\left(\frac{x}{x^2-1}-\frac1{6x}\right)dx
\le\frac76\log(q/n)\le\frac{3k}{q}.
\tag{6}
$$

Thus one-stage inflation is $O(k/q)$ and one-stage shrink is at least $ckt_*$. Their comparison needs $qt_*$ large; the factor $k$ cancels. Comparing the total accumulated inflation with the smallest single-step shrink was unnecessarily restrictive.

For an explicit induction let $d$ be the already removed rank and use the support certificate

$$
R(d)=R_0e^{-t_*d/8}.
\tag{7}
$$

Refresh the current bulk and restore its radial support to $R(d)+2\delta_d$, where $0<\delta_d\le t_*R(d)/64$. This is the existing actual smooth radial refresh, with its real tail and cutoff costs retained. If $qt_*\ge48$, (4) and (6) give

$$
\begin{aligned}
\log\frac{R_{\rm next}}{R(d)}
&\le\frac{3k}{q}-\frac{kt_*}{4}
 +\log\left(1+\frac{2\delta_d}{R(d)}\right)\\
&\le\frac{kt_*}{16}-\frac{kt_*}{4}+\frac{t_*}{32}
\le-\frac{kt_*}{8}.
\end{aligned}
\tag{8}
$$

Hence the actual next coefficient has radius at most $R(d+k)$. Stop when this certificate reaches the fixed positive radius $r_*$. The last split overshoots by at most $K$, so

$$
D_{\rm rem}\le
\frac{8\log_+(R_0/r_*)+1}{t_*}+1.
\tag{9}
$$

The conditions are self-consistent under $Nt_*\ge C(1+\log_+(R_0/r_*))$. Stopping by the existing discrete rank label adds no configuration-space derivative. This is a deterministic support result for each surviving branch.

The parameter conversions telescope exactly:

$$
\alpha_{N,q}\alpha_{q,n}=\alpha_{N,n},\qquad
c_{N,q}c_{q,n}=c_{N,n},\qquad
c_{N,n}^2\frac{\mathfrak m_n}{\mathfrak m_N}=\frac Nn.
\tag{10}
$$

One may instead retain parent coordinates until the end. Existing child and center forms always keep their exact inherited coefficients.

## Absolute quadratic cap

The second inequality in (4) gives a stronger mechanism. With $\bar B_i=n^{-1}\operatorname{Tr}(B_i)$,

$$
|\bar B|^2\le \frac1n\operatorname{Tr}\sum_iB_i^2
\le\beta(B)^2,
\qquad
\beta(B^\circ)\le\beta(B)+|\bar B|
\le\frac{aR}{9\sqrt2}.
\tag{11}
$$

This bound includes the actual retained relative center; no old center is silently set to zero. If a natural-coordinate dilation is made immediately, $qt_*\ge48$ and $k\le t_*^{-1}$ give $\alpha_{q,n}^{-1}\le e^{1/16}$. Therefore both choices of coordinates have the convenient buffered bound

$$
\beta(B_{\rm active})\le aR/10.
\tag{12}
$$

The actual next high scalar mask is $H_a(X)=\sin\theta(\rho(X)/a)$, where $\rho(X)=\beta(X)/|X|$ and $\theta=0$ on $(-\infty,1]$. Thus $H_a\ne0$ implies $\rho>a$. To combine this fact with (12), the cap must survive the real refresh.

## Actual refresh with a cap

Let $S$ be the global ordinary physical charge of the current bulk, acting trivially on the already retained ordinary child and center factors. Its square is the complete bulk Hamiltonian. For an invariant scalar multiplier $b$,

$$
\|[S,b]\|\le Ch\|\nabla b\|_\infty.
\tag{13}
$$

The ordinary principal symbol has this bound independently of rank and spectator dimension. The full potential and fermion multiplication commute with $b$. The accepted finite-propagation argument therefore applies to any two invariant sets at positive Euclidean distance, not only to radial sets.

Choose a fixed even $\varphi\in C_c^\infty(\mathbb R)$, with $0\le\varphi\le1$, equal to one on $[-1,1]$ and supported in $(-\sqrt2,\sqrt2)$, and put

$$
F_T=\varphi(S/\sqrt{T\mathfrak m}),\qquad
z_T=\frac{h}{aR\sqrt{T\mathfrak m}}.
\tag{14}
$$

It has actual bulk spectral range in $[0,2T\mathfrak m]$. For an incoming coefficient $v$ supported in (12), choose an invariant cosine cutoff $\zeta=\cos\vartheta(\beta/(aR))$, equal to one for $\beta\le aR/8$ and zero for $\beta\ge aR/4$. Its complementary sine is denoted by $\widehat\zeta$. The map $X\mapsto\beta(X)$ is one-Lipschitz in the Hilbert--Schmidt metric. Hence the transition and discarded regions are at distance at least $aR/40$ from the original support.

Fourier inversion and finite propagation give, for every fixed integer $M\ge1$,

$$
\|\mathbf1_{\{\beta\ge aR/8\}}F_Tv\|
\le C_Mz_T^M\|v\|.
\tag{15}
$$

Only Fourier times of size at least $c/z_T$ can connect the two sets, and the Fourier transform of $\varphi$ has integrable tails of arbitrary polynomial order. This proof also applies to Hilbert-space-valued coefficients and direct integrals.

Write $Q=q_{\rm total}[v]$ and $U=\|v\|^2$, including all ordinary spectators. Since $F_T$ is a contraction in the bulk form and commutes with every spectator form,

$$
0\le U-\|F_Tv\|^2\le\frac{Q}{T\mathfrak m},
\qquad q_{\rm total}[F_Tv]\le Q.
\tag{16}
$$

The exact cosine/sine IMS identity pays derivatives only on the transition where (15) applies. Both resulting complete physical forms are nonnegative. Dropping the sine branch therefore gives

$$
\boxed{
\begin{aligned}
0\le U-\|\zeta F_Tv\|^2
&\le \frac{Q}{T\mathfrak m}+C_Mz_T^{2M}U,\\
q_{\rm total}[\zeta F_Tv]
&\le Q+C_M\frac{h^2}{a^2R^2}z_T^{2M}U.
\end{aligned}}
\tag{17}
$$

The coefficient of $Q$ is exactly one. A global bound $h^2/(a^2R^2)$ without its transition occupation would miss the new mass margin.

The cap is included in the scalar observation on the genuine spectral vector $F_Tv$. Thus the force theorem is invoked on that vector with its actual window $2T\mathfrak m$. Neither $\zeta F_Tv$ nor a later observed coefficient is assumed to remain spectral. In subsequent native estimates the input energy is its actual form from (17), not $T\mathfrak m$ times its norm.

For the stopped low branch, one may additionally restore a fixed enlarged radial ball by a cosine/sine cutoff with a fixed positive collar. Its finite-propagation tail and paid IMS term are smaller than (17). This keeps all stopped low coefficients in a fixed safe ball.

At $a\asymp h^{1/6}\asymp N^{-1/3}$ and fixed $R$,

$$
z_T=O(T^{-1/2}),\qquad
\frac{h^2}{a^2R^2\mathfrak m}=O(1).
\tag{18}
$$

Thus $T\to\infty$ makes both the extra Gram defect and the mass-relative cap cost vanish on a mass-order row. For example $T=h^{-\epsilon}$ with any sufficiently small fixed $\epsilon>0$ also keeps $T\mathfrak m=o(h)$ and within the previous force theorem's small-energy range. This is a critical-scale result for the actual refresh-cap operation only.

## Fixed depth of consecutive high branches

The next high input has the exact support implication

$$
\zeta(X)H_a(X)\ne0
\quad\Longrightarrow\quad
|X|=\frac{\beta(X)}{\rho(X)}<R/4.
\tag{19}
$$

After applying the ordinary outer map to this high packet, (4) holds with its new actual high-input radius. Repeating the same cap construction therefore gives consecutive high radii $R_j=4^{-j}R_0$. A harmless fixed enlargement can be used for smooth annular buffers without changing the conclusion that the contraction factor is independent of $a$.

With a fixed positive terminal radius $r_*$, the number of outer maps and their rank loss obey

$$
L\le J_*:=2+\left\lceil
\frac{\log_+(R_0/r_*)}{\log4}\right\rceil,
\qquad
D_{\rm rem}=\sum_{j=1}^{L}k_j\le J_*K=O(a^{-2}).
\tag{20}
$$

The extra fixed integer allows the initial and terminal buffers. The local dilation requirement is self-consistent if $Na^2$ is large relative to $J_*$. At $a\asymp N^{-1/3}$, $D_{\rm rem}=O(N^{2/3})=o(N)$ and the total final dilation has inflation $1+O(N^{-1/3})$. The old comparison $D_{\rm rem}/N=o(a^2)$ is not needed: one may use the local comparison (6), or postpone the exact dilation until the fixed strict terminal margin.

At the terminal radius, geometry alone permits retaining the remaining bulk as an ordinary factor. If a forbidden-core estimate is separately available there, its actual form gap can pay that terminal Gram loss. The present radius argument does not infer a forbidden-core gap from geometry.

## Ordinary child architecture and original Gram

Do not refine a peeled block internally in this construction. Each actual outer map already gives one complete rank-$k_j$ ordinary child, the surviving bulk, and one normalized relative center. Subsequent bulk refreshes and observations act trivially on old factors. The canonical filter at a new outer step acts on its two new blocks and new center; old factors remain spectators. Its full slow form contains the new child's Hamiltonian, so that child has not been removed by a projection.

A terminal output therefore has the genuine form

$$
H_{\rm out}
=H_{\rm bulk}^{\rm ord}
 +\sum_{j=1}^{L}H_{k_j}^{\rm ord}
 +H_{\rm center},\qquad
\#\{\text{peeled children}\}\le J_*,
\quad \#\{\text{centers}\}\le J_*.
\tag{21}
$$

All factors retain the original physical Gauss constraints, Clifford modules and inherited parameters. Entangled coefficients are allowed. An internal cluster decomposition remains possible, but is not an operation in this improved tree and creates no label or energy cost here.

For each node let $V_\nu$ be its composed incoming row and let $\Delta_\nu\ge0$ be the actual one-node Gram defect, including refresh, cap, scalar localization and native contraction. The exact telescope is

$$
V_{\rm root}^*V_{\rm root}
 -\int_{\rm terminal}V_\ell^*V_\ell
=\sum_{\nu\ {\rm internal}}V_\nu^*\Delta_\nu V_\nu.
\tag{22}
$$

The sum includes the original continuous label integrals. Positivity and Fubini justify this identity without assigning a dimension to a continuous label space. Stopping according to an existing rank or radius schedule is an operation on labels and adds no multiplier derivative.

On the proved range $a=h^\gamma$, $0<\gamma<2^{-26}$, use the established complete outer native comparison and its actual scalar costs at each of the at most $J_*$ stages. Choose refresh thresholds so that the sum of (17)'s losses tends to zero. The existing error estimates are summable with these smaller budgets and give

$$
Q_{\rm out}\le(1+o(1))Q_{\rm in}
 +o(\mathfrak m)U_{\rm in},\qquad
0\le A_{\rm in}-Z^*Z=o(1)
\tag{23}
$$

on a bounded-mass-energy input row, with the last inequality understood on its original normalized input space. Here $A_{\rm in}$ is the actual initial observation Gram, not a newly assumed identity. The high/low scalar row is complete up to its established force-tail defect. A positive observation lower bound, when needed for counting, must still be supplied by the original observation.

At a single outer stage the threshold integral and normalized selected-spinor row have bounded integrated coefficient square; splitting the target by $k\le K$ costs at most $K$. All remaining actual output operations are contractions. Therefore

$$
\mathcal B_N\le(CK)^{J_*},\qquad
\log\mathcal B_N\le J_*\log(CK).
\tag{24}
$$

There is no $2^K$ internal split-pattern factor because no internal scalar row is applied.

## Fixed joint support with vanishing loss

Keep all coordinates in inherited parent normalization for this step. The joint radius includes every retained ordinary child coordinate, the active bulk and all normalized centers. Before a normal contraction it satisfies the exact Pythagorean inequality $r_{\rm slow}\le r_{\rm full}$. A normalized fiber contraction therefore sends a vector supported in $r_{\rm full}\le R$ to one supported in $r_{\rm slow}\le R$, with operator norm at most one. The exact coarea and Spin unitaries, invariant scalar rows and cutoffs have the same support-preservation property.

Only the actual smooth filters move this support. There are at most $2J_*$ such layers, with stopped branches padded by the identity. Their profiles have uniform fixed Fourier constants and their propagation lengths are bounded by

$$
\ell_N=C\left(\frac{h}{\sqrt{T_{\min}\mathfrak m}}+\sqrt h\right).
\tag{25}
$$

The dimension-free joint-radius propagation estimate applies even when a charge moves only a subset of the coordinates; its symbol is tested against a gradient of length at most one. Assign a fixed total collar $\delta>0$ equally among these finitely many filter layers. At each layer split the incoming vector into its part inside the previously enlarged ball and its tail. Propagate the former by finite speed and bound the latter by contraction. The support-preserving rows between filters do not add an error. This gives, for every fixed $M$,

$$
\left\|\mathbf1_{\{r>R_0+\delta/2\}}Z u\right\|
\le C_{M,J_*}\left(\frac{\ell_N}{\delta}\right)^M\|u\|.
\tag{26}
$$

This induction takes place in the actual direct-integral Hilbert norm. It has no factor equal to the number of rank labels or tree patterns.

Let $\chi_{\rm joint}$ be a cosine cutoff equal to one on $r\le R_0+\delta/2$ and zero for $r\ge R_0+\delta$, and put $Y=\chi_{\rm joint}Z$. Its complement is paid by the full nonnegative physical form. Equations (25)–(26) and exact IMS give

$$
\begin{aligned}
0\le Z^*Z-Y^*Y
&\le C_{M,J_*}(\ell_N/\delta)^{2M}I,\\
q_{\rm total}[Yu]
&\le q_{\rm total}[Zu]
 +C_{M,J_*}h^2\delta^{-2}(\ell_N/\delta)^{2M}\|u\|^2,\\
\operatorname{supp}(Y_\lambda u)
&\subset\{r\le R_0+\delta\}.
\end{aligned}
\tag{27}
$$

With $T_{\min}$ bounded below, $\ell_N\to0$. Thus the final fixed ball costs $o(1)$ in the original Gram and $o(\mathfrak m)$ in form. The statement also applies to the critical-scale refresh-cap geometry, whenever the actual native output maps exist there. In contrast to a moment-only Markov estimate, no fixed fraction of the original norm has to be spent to obtain this fixed joint ball. Existing bulk masks survive the scalar cutoff.

## Retained child capacity

The existing [joint native child enclosure](core-low-capacity-dynamics.md), equations (33a)–(33e), applies directly to (21) after the actual joint-radius restoration. With $r_j=k_j$,

$$
d_{\rm p}:=\sum_j(k_j^2-1)\le KD_{\rm rem}\le J_*K^2,
\qquad
V_{\rm p}\le C\lambda R K\sqrt{D_{\rm rem}}.
\tag{28}
$$

The grouped ordinary child operator on its actual joint ball retains every child form and its full Clifford space. The previously proved scalar-heat comparison then yields

$$
\log\max\{1,\nu_{\rm p}(E)\}
\le C KD_{\rm rem}
\left[1+\log\left(1+\frac{R^2(E+V_{\rm p})}{h^2}\right)\right].
\tag{29}
$$

For bounded $E,R$ and polynomial parameter growth this is $O(a^{-4}|\log h|)$. In particular its geometric critical-scale budget is

$$
a\asymp N^{-1/3}
\quad\Longrightarrow\quad
\log\max\{1,\nu_{\rm p}(E)\}
=O(N^{4/3}\log N)=o(N^2).
\tag{30}
$$

The at most $J_*$ center factors and (24)'s labels also have subleading logarithmic cost. A kernel gap or kernel multiplicity estimate is unnecessary for this enclosure. Formula (30) remains conditional on an actual extraction map at that threshold; the complete map is presently available only on the smaller proved native range. The interacting live-bulk capacity and the original Gram denominator remain separate requirements.

## A rank-adaptive scalar threshold

There is a separate actual scalar interface that keeps the rank of a particular split in its geometric denominator. It is not needed to prove the preceding fixed-depth result and is not silently substituted into the accepted native theorem.

For a tuple with $Q(Y)=\sum_iY_i^2$ and $\operatorname{Tr}Q\le R^2$, fix $u>0$ and a physical threshold interval $I=[u,2u]$. Let $q_1\ge\cdots\ge q_N$ be the ordered eigenvalues of $Q$, and set

$$
K_Q=\min\{N,\lceil2R^2/u\rceil\},\qquad
\mathsf H_{K_Q}=\sum_{j=1}^{K_Q}j^{-1},\qquad
\delta_j=\frac{\eta u}{j\mathsf H_{K_Q}},
\tag{31}
$$

where $\eta>0$ is a fixed sufficiently small numerical constant. Eigenvalues with $j>K_Q$ lie below $u/2$. Choose an even smooth gate $0\le\chi\le1$, zero on $[-1,1]$ and one outside $(-2,2)$, and define with the fixed measure $dt$

$$
w_t(Y)=\prod_{j=1}^{K_Q}\chi((t-q_j(Y))/\delta_j),\quad
Z(Y)^2=\frac1u\int_Iw_t(Y)^2\,dt,\quad
f_t(Y)=\frac{w_t(Y)}{\sqrt u\,Z(Y)}.
\tag{32}
$$

The union of the bad threshold intervals has length at most $4\sum_j\delta_j=4\eta u$. Thus $\eta\le1/16$ gives

$$
3/4\le Z^2\le1,\qquad
\int_I f_t^2\,dt=1.
\tag{33}
$$

This is an exact gauge-invariant scalar square row. It does not normalize by the norm of an observed state.

On an active nontrivial rank-$k$ projection $P_t=\mathbf1_{(t,\infty)}(Q)$, both adjacent eigenvalues avoid their own buffers. Therefore

$$
\Delta_t:=q_k-q_{k+1}
\ge\frac{cu}{(k+1)\mathsf H_{K_Q}}.
\tag{34}
$$

If an adjacent index lies beyond $K_Q$, the gap from $u/2$ is stronger. Rank-zero and rank-$N$ pieces can be retained as identity or terminal branches. No eigenvector inside a degenerate spectral side is selected.

To bound the true Cartesian derivative, write $c_j=\partial w_t/\partial q_j$ at a differentiability point and let $C$ be diagonal with entries $c_j$ in a $Q$ eigenbasis. The adjoint of $DQ$ is $(Y_iC+CY_i)_i$, followed by the orthogonal traceless projection. Hence

$$
\|(DQ)^*C\|_{\rm HS}^2
\le4\operatorname{Tr}(QC^2)
=4\sum_jq_j|c_j|^2.
\tag{35}
$$

This positive square avoids a cross-term factor $K_Q$. On the derivative support, $|t-q_j|\le2\delta_j$ and $q_j\le3u$. Integration in $t$, followed by exact differentiation of the normalization, gives

$$
\begin{aligned}
\int_I|\nabla w_t|^2\,dt
&\le Cu\sum_j\delta_j^{-1}
\le C K_Q^2\mathsf H_{K_Q},\\
\int_I|\nabla f_t|^2\,dt
&=\frac{\int_I|\nabla w_t|^2dt}{uZ^2}
 -\frac{|\nabla Z|^2}{Z^2}
\le\frac{C K_Q^2\mathsf H_{K_Q}}u.
\end{aligned}
\tag{36}
$$

Ordered eigenvalues are locally Lipschitz; at a crossing the same quadratic bound is obtained by diagonalizing the directional perturbation inside the degenerate subspace. Almost-everywhere differentiation gives the stated weak-gradient estimate. Rank-changing threshold crossings have an open zero neighborhood in $f_t$. Crossings inside one spectral side do not change its full projector. These facts make the row valid for the closed physical first-order form, with exact scalar IMS cost $Ch^2K_Q^2\mathsf H_{K_Q}/u$.

For a scale relative to the actual radius $r=|Y|$ on a fixed positive annulus, apply this construction to $Y/r$ with $u_0\asymp a^2$. Use a fixed dimensionless label $\theta\in[u_0,2u_0]$ and physical threshold $t(Y,\theta)=r^2\theta$. The label measure is $d\theta$, not the state-dependent measure $dt$. Since $D(Y/r)$ has norm at most $r^{-1}$,

$$
\int|\nabla_Yf_\theta|^2\,d\theta
\le\frac{CK_Q^2\mathsf H_{K_Q}}{a^2r^2},
\qquad
\Delta_t\ge\frac{ca^2r^2}{(k+1)\mathsf H_{K_Q}}.
\tag{37}
$$

Take $u_0=a^2/1296$ to use the original threshold band, or keep the displayed fixed constants explicitly.

## Actual compressed geometry of the new row

Let $A_i=P_tY_iP_t$, $B_i=(1-P_t)Y_i(1-P_t)$ and let $e_i$ be the full off-block part. The identities

$$
\sum_iA_i^2=P_tQP_t-\sum_iP_tY_i(1-P_t)Y_iP_t,\quad
\sum_iB_i^2=(1-P_t)Q(1-P_t)-\sum_i(1-P_t)Y_iP_tY_i(1-P_t)
\tag{38}
$$

show that, if $|e|^2\le\Delta_t/2$, the actual compressed blocks satisfy

$$
\mathcal T=S_A\otimes I-I\otimes S_B\ge\Delta_t I/2,
\qquad S_B\le2uI.
\tag{39}
$$

An explicit sufficient curvature condition follows from $[Q,Y_i]=\sum_j(Y_j[Y_j,Y_i]+[Y_j,Y_i]Y_j)$. For $\Delta_{\rm comm}^2=\sum_{i,j}\|[Y_i,Y_j]\|_{\rm HS}^2$,

$$
|e|\le\frac{2R\Delta_{\rm comm}}{\Delta_t},
\qquad
\Delta_{\rm comm}\le c\Delta_t^{3/2}/R
\quad\Longrightarrow\quad |e|^2\le\Delta_t/2.
\tag{40}
$$

These are statements about the actual tuple and projection. They do not replace a subsequent chart or native buffer check.

On the rectangular space use the actual rows $Lz=\sum_i(A_iz_i+z_iB_i)$ and $V\xi=i(A_i\xi-\xi B_i)_i$, with the harmless factor $i$ in $LV=\mathcal T$ suppressed, and put $H=L^*\mathcal T^{-1}$. The column inequality gives $LL^*,V^*V\le2\mathcal T+8uI$. Consequently

$$
\begin{aligned}
\|H\|
&\le C(\Delta_t^{-1/2}+\sqrt u\,\Delta_t^{-1})
\le\frac{C(k+1)\mathsf H_{K_Q}}{\sqrt u},\\
\|I-V\mathcal T^{-1}L\|
&\le C(1+u/\Delta_t)\le C(k+1)\mathsf H_{K_Q}.
\end{aligned}
\tag{41}
$$

Both constraint rows have least singular value at least $c\Delta_t/\sqrt{\Delta_t+u}$, hence at least $c\sqrt u/((k+1)\mathsf H_{K_Q})$. The $\Delta_t^{-1/2}$ term is retained for actual gaps larger than $u$. In the radius-scaled row the bound for $H$ is $C(k+1)\mathsf H_{K_Q}/(ar)$.

This improves the available geometry on small-rank branches. To improve a full native theorem one must still propagate these parameters through its actual symbol, phase, Gauss, Spin, coarea, derivative source, minimal inverse and ordinary return. No such propagation is inferred merely from (41). At the worst rank $K_Q\asymp a^{-2}$, its scalar cost is

$$
Ch^2a^{-6}\log(1/a).
\tag{42}
$$

At $a\asymp N^{-1/3}$ this is $O(N^{-2}\log N)$, larger than $\mathfrak m\asymp N^{-10/3}$. Thus the new rank-adaptive row is a complete actual scalar interface, but it does not by itself solve critical mass capture.

## Dense commuting obstruction

The remaining poor single-step geometry is not solely an artifact of taking independent worst bounds. Let $M<N$ be even and define

$$
d_M=\sqrt{\frac{12}{M(M^2-1)}},\qquad
x_j=d_M\left(j-\frac{M+1}{2}\right),\qquad
Y_1=\operatorname{diag}(x_1,\ldots,x_M,0,\ldots,0),\quad
Y_2=\cdots=Y_9=0.
\tag{43}
$$

This tuple is traceless, commuting and has Hilbert--Schmidt radius one. With $a_M=M^{-1/2}$,

$$
\max_j|x_j|^2=\frac{3(M-1)}{M(M+1)}\le\frac3M,\qquad
d_M\asymp a_M^3,\qquad \rho(Y)\asymp\sqrt3\,a_M.
\tag{44}
$$

In particular it lies in the actual high-mask region for threshold $a=a_M$ once $M$ is large. A nonempty proper high-$Q$ cut selects both signs of each selected absolute value. Across its boundary there are consecutive absolute values whose difference is $d_M$. If all nonzero points are selected against the zero block, the least distance is $d_M/2$. Thus every such split, even with a threshold chosen outside the original band, has a root distance at most $Ca_M^3$.

For a threshold with $\sqrt t$ between two fixed positive multiples of $a_M$ below $\sqrt3a_M$, the adjacent quadratic gap is

$$
(r+d_M)^2-r^2\asymp a_M^4.
\tag{45}
$$

Both constraint degeneracies occur in this same tuple. A same-sign adjacent high/low pair has $|V|=d_M$, $|L|\asymp a_M$ and $|H|=1/d_M\asymp a_M^{-3}$. An opposite-sign pair with adjacent absolute values has $|L|=d_M$, $|V|\asymp a_M$ and $|H|\asymp a_M^{-1}$. These are different rectangular directions; the example does not claim to saturate the general oblique-projection norm.

Moreover any selected colors that capture a fixed quadratic trace fraction $\vartheta>0$ must satisfy

$$
\sum_{\rm selected}x_j^2\ge\vartheta
\quad\Longrightarrow\quad k\ge\vartheta M/3.
\tag{46}
$$

The bound is valid for arbitrary selected colors, so a fixed-fraction one-step capture can require rank $k\asymp a^{-2}$ together with a root gap only $a^3$. Choosing $M\asymp N^{2/3}$ realizes this geometry at the critical threshold, with $d_M\asymp N^{-1}$. Bounded trace, fixed radius, zero commutator and zero classical quartic force therefore do not improve these deterministic scales.

This is not a physical low-energy counterexample. No normalized mass-order state concentrated near this tuple has been constructed. An additional quantum density estimate may still exclude its substantial occupation.

## Narrow tube and the missing occupation estimate

There is a precise distinction between a frozen vacuum and a physical chart state. For one real transverse coordinate of a commuting pair with distance $d>0$, set

$$
p=-ih\partial_z,\qquad
\mathcal N_d=\frac{p^2+s^2d^2z^2}{2hsd}-\frac12,\qquad
\varepsilon=h/s.
\tag{47}
$$

For a normalized Hilbert-space-valued state with $w^2=\langle z^2\rangle$, integration by parts and Cauchy--Schwarz give $\langle p^2\rangle w^2\ge h^2/4$. Thus

$$
\langle\mathcal N_d\rangle
\ge\frac{\varepsilon}{8dw^2}-\frac12.
\tag{48}
$$

For a state actually supported in $|z|\le cd$, this yields $\langle\mathcal N_d\rangle\ge\varepsilon/(8c^2d^3)-1/2$. The coordinate is a genuine transverse normal coordinate of the collinear tuple: its first spatial component is eliminated by the Coulomb condition, while any of the other eight directions supplies this inequality. No retained within-child orbit is divided out.

At the critical dense configuration,

$$
\varepsilon\asymp N^{-5/2},\qquad d\asymp N^{-1},
\qquad \varepsilon/d^3\asymp N^{1/2}.
\tag{49}
$$

Consequently a state inside a uniformly narrow $d$-sized chart tube cannot have bounded occupation in that nearest-pair coordinate. Conversely, a pointwise frozen supersymmetric vacuum has zero excitation but does not give a physical mass-order packet after the moving slow directions and full source are included.

To convert (48) into original mass capture would require a useful upper bound on the actual full-input occupation after all scalar localization has been paid. The existing native theorem supplies its occupation control only under its own tube, source and parameter smallness conditions, which do not include (49). The positive frozen oscillator cannot replace the complete physical energy there.

The already proved center-number pruning in [joint radius dynamics](core-low-capacity-dynamics.md), equations (17)–(20), controls independent free centers. It does not bound the rank of one unresolved ordinary child. It remains compatible with the present architecture but is not a new result of this batch.

## Scope and provenance

The new completed results are the rank-sensitive actual radial ledger, the paid absolute-quadratic refresh cap, fixed-depth consecutive-high descent with every peeled child retained, vanishing-loss final joint support, the improved child/label capacity budgets, and the separate rank-adaptive scalar row with its true compressed geometry. The explicit dense commuting family proves a geometric limitation, and the tube inequality identifies a missing physical occupation estimate.

The full extraction theorem remains on the already proved native range $a=h^\gamma$, $0<\gamma<2^{-26}$. The new critical-scale conclusions concern geometry, the actual refresh-cap operation and the conditional target-capacity budget. They do not establish a full native map, a positive point-spectrum atom, a finite BFSS point count, or an answer to the finite-mass accumulation problem.

The exact own-unit ENTRY was read in full. Only two existing helpers were reused. Their complete new derivations were read; the accepted sources were consulted only for the displayed interfaces. Only this new repository note and new temporary derivations were written. No other research unit, partner-local or partner-linked source, excluded material, external retrieval, numerical research computation, old-file or index edit, git action or forum action was used.

## Sixty-seventh-batch continuation

The [sixty-seventh-batch energy-adaptive analysis](core-quadratic-energy-adaptive-return.md) proves a true normal-dimensional physical tube bound, a statewise complete finite-pair metric lower bound, and necessary scales for actual graph capture. These constrain the present critical-scale architecture; they do not enlarge the native sufficient range or supply an actual mass-image exclusion.
