# Fixed-rank complete child current

Date: 2026-10-20. Batch: 060. Status: an arbitrary fixed-rank induction for complete-band corrected currents and physical nonthreshold reduced LAP, with its full bounded-energy point-finiteness premise now supplied by the fixed-rank first-moment theorem identified below. The proof retains that premise explicitly to separate the spectral input from the all-rank geometric and local operator construction. Every child continuum, zero mode, inherited threshold state, and center spectator remains present. No threshold-eigenvector generator-domain hypothesis is used. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full on this continuation; the forum is closed and there is no partner unit.

## Result and premise

Let \(H_m\ge0\) denote the full physical BFSS Hamiltonian at rank \(m\), \(\rho_m=\langle X_m\rangle\), and \(G_m\) the self-adjoint generator of the fixed balanced geometric flow from [refinement flow compatibility](su5-refinement-flow-compatibility.md). Fix \(N<\infty\). The additional spectral premise is

$$
\boxed{
\text{For every }2\le m<N\text{ and every }L<\infty,\qquad
\sum_{0<e\le L}\dim\ker(H_m-e)<\infty.
}
\tag{1}
$$

The sum includes all angular labels, all multiplicities, and eigenvalues at inherited cluster thresholds. A count only on compact intervals avoiding those thresholds would not suffice. No bound uniform in \(m\) or in the increasing ceiling \(L\) is assumed.

The [fixed-rank global current and first-moment theorem](fixed-rank-global-current-first-moment.md), equations (2) and (31), now supplies (1) at every finite rank and also supplies finite zero multiplicity directly at the zero endpoint. Consequently the combined result is an actual complete-band current construction and physical nonthreshold reduced LAP at every fixed finite rank. The conditional form of the induction below records exactly where that independently obtained point-finiteness theorem enters.

Under (1), every compact positive rank-\(N\) interval disjoint from its finite cluster threshold set has an actual compact-error Mourre estimate, a localized Dini current, and a physical reduced LAP across its true parent eigenvalues. If (1) is also available at \(m=N\), the construction additionally produces a complete-band rank-\(N\) child current ready for use at rank \(N+1\).

More precisely, fix a finite energy band, together with larger finite supports for the smooth factors. For every rank \(m\) whose full point space is finite on these supports and every prescribed \(\epsilon_m>0\), there is

$$
\begin{gathered}
A_{m,*}=A_{m,0}+d_m,\qquad
A_{m,0}=\overline{F_m(H_m)G_mF_m(H_m)},\qquad
d_m=d_m^*\in\mathcal B,\\
H_m\in C^1(A_{m,*}),\qquad
i[H_m,A_{m,*}]\in\mathcal B,\qquad
i[H_m,A_{m,*}]\ge h_m(H_m)-\epsilon_m
\quad\text{on the admitted band}.
\end{gathered}
\tag{2}
$$

Here \(h_m\) is smooth and nonnegative, fixed independently of \(\epsilon_m\), and vanishes exactly at the inherited threshold and actual point energies specified below. The correction has compact Hamiltonian-energy support. Both \(d_m\) and its Hamiltonian commutator have norm-Hölder orbits under the unfiltered \(G_m\), with some positive exponent. The correction need not be compact.

All conclusions are for each fixed rank and each fixed finite energy range. They neither decide whether positive eigenvalues exist nor provide a bound uniform in a growing energy ceiling.

## Zero space

The zero eigenspace is finite-dimensional without an extra ground-state existence or uniqueness premise. The [all-rank zero-mode moment](zero-mode-moment.md) proves

$$
\ker H_m\subset D(\rho_m^s),\qquad 0<s<5/2.
\tag{3}
$$

The multiplication operator is closed and \(\ker H_m\) is a closed Hilbert subspace. The closed graph theorem therefore makes \(\rho_m^s:\ker H_m\to\mathscr H_m\) bounded. Its unit ball has a uniform spatial tail \(O(R^{-s})\).

On a fixed ball, the equation \(H_m\psi=0\), or the charge IMS identity and the bounded local Yukawa multiplier, gives uniform local \(H^1\) bounds for this unit ball. Local Rellich compactness and the uniform tail make its inclusion into \(\mathscr H_m\) compact. A Hilbert space whose unit ball is compact is finite-dimensional. This argument also applies when the kernel is zero. Together with (1), it supplies the complete finite point projection needed by the time average.

## Threshold recursion

Write \(\mathcal P_m\) for the actual positive point energies in the finite range under consideration, and set \(\mathcal E_m=\{0\}\cup\mathcal P_m\), with \(\mathcal E_1=\{0\}\). Nonnegative summands imply that only point energies below the chosen total-energy ceiling can contribute. Define

$$
\begin{aligned}
\Theta_n
&=\bigcup_{\substack{a=(n_1,\ldots,n_k)\\
                     k\ge2,\ \sum_jn_j=n}}
  \left(\mathcal E_{n_1}+\cdots+\mathcal E_{n_k}\right),\\
Z_n&=\Theta_n\cup\mathcal P_n,\qquad Z_1=\{0\}.
\end{aligned}
\tag{4}
$$

Choose the finite point lists to contain every spectral support used at the given rank in this finite construction. Form the sums before optionally discarding irrelevant high-energy values; the resulting sets remain finite under the stated point-finiteness input. Keeping those extra roots in the scalar profiles causes no difficulty. The complete singleton partition puts zero in \(\Theta_n\), independently of any ground-state existence assertion.

The zero set produced by complete child speeds is exactly the same recursive cluster set:

$$
\boxed{
\bigcup_{a\text{ proper}}
\left(Z_{n_1}+\cdots+Z_{n_k}\right)=\Theta_n.
}
\tag{5}
$$

Indeed, an element of \(Z_{n_j}\) is either an actual rank-\(n_j\) point energy, zero, or a sum over a proper refinement of that child. Replace the latter by its refinement and continue. Every replacement strictly decreases child rank, so this finite process terminates at actual point energies and singleton zero leaves. The top partition remains proper. Conversely, every summand from \(\mathcal E_m\) belongs to \(Z_m\). This proves both inclusions, with no assumption that a continuous child energy away from its point spectrum is absent.

Equation (5) also agrees with the refined real cluster-set description in [fixed-rank physical wedge](fixed-rank-physical-wedge.md). The present proof uses the explicit finite set and does not need an analytic continuation at one of its points.

## Scalar speed

The scalar profiles can be chosen with quadratic zeros at every stage. Repeated inherited roots must be removed before forming the products. Suppose the child profiles satisfy, on the required compact bands,

$$
h_m(e)\ge c_m\,\operatorname{dist}(e,Z_m)^2,\qquad
h_m(e)=0\iff e\in Z_m.
\tag{6}
$$

Singletons contribute no internal energy or current. For a proper channel \(a\), its nonnegative principal current is bounded below by

$$
S_a(\boldsymbol\lambda,t)
=\sum_{j:n_j\ge2}h_{n_j}(\lambda_j)+2t,\qquad
\sum_j\lambda_j+t=e,\qquad \lambda_j,t\ge0.
\tag{7}
$$

On the compact spectral simplex, choose a nearest \(z_j\in Z_{n_j}\) for each nonsingleton child. Then

$$
\begin{aligned}
\operatorname{dist}\left(e,\sum_jZ_{n_j}\right)
&\le t+\sum_j|\lambda_j-z_j|,\\
S_a(\boldsymbol\lambda,t)
&\ge c_a\,
\operatorname{dist}\left(e,\sum_jZ_{n_j}\right)^2
\ge c_a\,\operatorname{dist}(e,\Theta_n)^2.
\end{aligned}
\tag{8}
$$

The first estimate and Cauchy--Schwarz prove the second, using \(t^2\le Lt\) on the fixed total band and retaining the finite sum sets before any deletion of their high-energy values. If those irrelevant values are deleted later, their positive distance from the compact working band only changes the comparison constant. There are finitely many proper partitions. Consequently a sufficiently small positive constant \(c_n\) makes

$$
g_n(e)=c_n\prod_{\tau\in\Theta_n}(e-\tau)^2
\tag{9}
$$

a common lower bound for every \(S_a\) on that band. The roots in (9) are distinct, and a smooth compact profile factor may be inserted outside a larger plateau. On the working plateau \(g_n\ge c'_n\operatorname{dist}(e,\Theta_n)^2\).

After the point-removing time average below, choose

$$
\boxed{
h_n(e)=g_n(e)
\prod_{p\in\mathcal P_n\setminus\Theta_n}
\frac{(e-p)^2}{1+(e-p)^2}.
}
\tag{10}
$$

Only new point roots appear in this product. A point energy already in \(\Theta_n\) is already a zero of \(g_n\) and requires no extra factor. Thus every root of \(h_n\) is still quadratic; on the compact working band it satisfies (6) with \(m=n\). If \(P_n\) contains the complete point space on the averaging support and \(q_n=1-P_n\), functional calculus gives \(h_n(H_n)\le g_n(H_n)q_n\) on that band.

At rank two, the sole proper model is the free nine-dimensional center. Its current is \(2T\), so \(g_2(e)=c_2e^2\le2e\) on the chosen finite band starts the same construction. Existing lower-rank currents may also be used after decreasing their scalar lower profiles. No fixed current is changed merely by replacing its lower scalar function with a smaller one.

The profiles and their positive minima away from the finite zero sets are chosen before the averaging errors and averaging times. This order prevents an error-dependent threshold gap.

## Actual comparison at fixed rank

The geometric and local operator inputs are already stated for arbitrary fixed proper partitions, rather than inferred by replacing the numeral five. They are the [fixed-rank vacuum reduction](fixed-rank-vacuum-reduction.md), [fixed-rank complementary comparison](fixed-rank-complement-schur.md), and [true-flow and Gaussian generator theorem](su5-refinement-flow-compatibility.md). On a channel \(a=(n_1,\ldots,n_k)\), put

$$
K_a=\sum_jH_{n_j}+T_C,\qquad
g_a=\sum_jG_{n_j}+a_C,\qquad
\mathcal V_a=D((K_a+1)^{1/2}).
\tag{11}
$$

Every child is its complete physical operator. The actual cut Gaussian embedding \(I_a\), including exact density and its original physical output cutoff, satisfies

$$
\begin{gathered}
I_a:\mathcal V_a\longrightarrow\mathcal Q_n,\qquad
G_nI_a-I_ag_a\in\mathcal B(\mathcal V_a,\mathscr H_n),\\
H_n\in C^2(G_n),\qquad K_a\in C^2(g_a).
\end{gathered}
\tag{12}
$$

The charge estimate underlying (12) is on the complete ungauged joint graph before physical restriction, so adding further children or center spectators does not replace an orbital Gauss generator by finite spin.

Here is the arbitrary-vector compression step needed at the new parent rank. On a fixed channel annulus, the cited local forms give the complementary gap \(q_Q[w]\ge cR\|w\|^2\), the mixed Hamiltonian form bound \(CR^{-1}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_a}\), and bounded extraction on the two form graphs. For \(u=(H_n+1)^{-1}\xi\), testing its localized complementary weak equation by \(R(1-J_aJ_a^*)\chi_{a,R}u\) gives

$$
\sum_{a,R}\left(
\|J_a^*\chi_{a,R}u\|_{\mathcal V_a}^2
+R\|(1-J_aJ_a^*)\chi_{a,R}u\|_{\mathcal V_Q}^2
+R^2\|(1-J_aJ_a^*)\chi_{a,R}u\|^2
\right)\le C_n\|\xi\|^2.
\tag{13}
$$

The localization commutator is \(O(R^{-1/2})\) in these graphs. A slow cutoff contributes its \(R^{-1}\) derivative; a fixed fast-cutoff transition lies in the separately coercive collar and uses its parent \(R^{-1}\) Hilbert-norm gain together with the complement's \(R^{-1/2}\) gain. The same coercive test controls the nonchannel part of the finite cover. These are precisely the estimates in [resolvent current compression](su4-resolvent-current-compression.md), now using the all-partition local inputs; the number of partitions only changes the fixed constant.

On the low-potential collar, the actual retained form defect is small on a real deformation interval and bounded holomorphic on a fixed disk. The two-constants estimate followed by Cauchy's formula makes its current derivative \(O(R^{-\gamma_n})\) for some \(\gamma_n>0\). The mixed and complementary current terms have exterior norm tails \(O(R^{-1/2})\) and \(O(R^{-1})\) by (13). Finite-radius truncation is compact by local elliptic regularity and the cut Gaussian kernels. Thus, with \(L_a=I_a^*\) in the corresponding global notation,

$$
\begin{aligned}
F(H_n)i[H_n,G_n]F(H_n)
&\equiv\sum_a(L_aF(H_n))^*i[K_a,g_a]L_aF(H_n),\\
\sum_a(L_aF(H_n))^*L_aF(H_n)&\equiv F(H_n)^2,\\
f(K_a)L_aF(H_n)-L_af(H_n)F(H_n)&\in\mathcal K,
\end{aligned}
\qquad\pmod{\mathcal K}.
\tag{14}
$$

The smooth energy insertion follows from the same real form-resolvent equation. The corresponding energy-filtered Hamiltonian defect is compact:

$$
T_a=F(H_n)I_af_a(K_a),\qquad
E_a=H_nT_a-T_aK_a\in\mathcal K.
\tag{15}
$$

Both products in (15) are bounded. To obtain its exterior tail, test the actual weak Hamiltonian defect between the two displayed smooth factors; the retained, mixed, and cutoff estimates just used all tend to zero. Its finite-radius part is compact by the same local regularity.

These comparisons are made with the real Hamiltonian and its separate low-potential and coercive pieces. They do not assert a whole-cone product identity for the nonzero globally distorted Hamiltonian. The earlier [whole-cone obstruction](global-product-schur-obstruction.md) is therefore unchanged.

## Finite energy order

Keep the narrow incoming model band and the wider factor in (15) distinct. A child correction constructed on the former has fixed compact child-energy endpoints, say

$$
d_m=\mathbf1_{[0,M_m]}(H_m)d_m\mathbf1_{[0,M_m]}(H_m).
\tag{16}
$$

If \(R_L=\mathbf1_{[0,L]}(K_a)\), \(d_a=\sum_jd_{n_j}^{(j)}\), and \(M_*=\max_jM_{n_j}\), nonnegativity of every untouched energy gives

$$
d_aR_L=\mathbf1_{[0,L+M_*]}(K_a)d_aR_L.
\tag{17}
$$

The same support statement holds for \([K_a,d_a]\). Choose \(f_a=1\) on this finite reachable band. Positivity is required on the original incoming band, where the child geometric factors equal one; it is not required throughout the wider support of \(f_a\). The latter is an endpoint in the bounded lift, not a new child positivity request.

One first chooses the finite spectral supports on the finite rank tree, then constructs the corrections and finally chooses their averaging times. Hamiltonian time conjugation does not enlarge (16), so there is no time-dependent support or recursive energy-ceiling loop. Identical children use identical choices.

## Bounded lift and regularity

Assume complete child corrections \(d_m\) have been constructed for every proper rank. Set

$$
D_{n,\mathrm{pre}}=\sum_aT_ad_aT_a^*,\qquad
A_{n,\mathrm{pre}}=A_{n,0}+D_{n,\mathrm{pre}}.
\tag{18}
$$

This is a bounded self-adjoint change of the fixed filtered geometric generator. The exact bounded identity

$$
i[H_n,T_ad_aT_a^*]
=T_ai[K_a,d_a]T_a^*
+i(E_ad_aT_a^*-T_ad_aE_a^*)
\tag{19}
$$

has a compact second term by (15). The model commutator is bounded because each child correction has fixed compact child-energy support and commutes with every untouched factor.

Equations (7)--(9), (14), and (19) imply, for a smooth \(\eta=1\) on the required parent child band and supported within the broad geometric plateau,

$$
B_\eta:=\eta(H_n)i[H_n,A_{n,\mathrm{pre}}]\eta(H_n)
\ge\eta(H_n)^2g_n(H_n)+K_\eta-\delta\,\eta(H_n)^2,
\qquad K_\eta=K_\eta^*\in\mathcal K.
\tag{20}
$$

The finite sum of child errors can be made smaller than any prescribed \(\delta>0\). Neither \(g_n\) nor its zero set depends on this choice.

The self-adjointness of \(A_{n,0}\), its bounded first current, and its physical weight comparison follow from the rank-independent sixteen-supercharge identity in [complete current domain](su4-complete-current-domain.md). Its Clifford trace cancellation and Nelson comparison need only \(V_n=X+O(1)\), \(DV_n=O(1)\), and the physical charge calculus, all included in the fixed all-rank flow construction. In particular,

$$
\langle A_{n,\mathrm{pre}}\rangle^r\rho_n^{-r}\in\mathcal B,
\qquad 0\le r\le1.
\tag{21}
$$

For regularity, (12) and the explicit model factors imply

$$
T_aD(g_a)\subset D(G_n),\qquad
G_nT_a-T_ag_a\in\mathcal B.
\tag{22}
$$

The three terms are \([G_n,F(H_n)]I_af_a\), the form-graph defect in (12) followed by \(f_a\), and \(F(H_n)I_a[g_a,f_a(K_a)]\). They are bounded by the charge graph and \(C^2\) spectral calculus. The same assertion holds for \(H_nT_a\), using the compact smooth factor \(\lambda F(\lambda)\).

Duhamel's formula on these actual generator domains gives

$$
\|e^{itG_n}T_a-T_ae^{itg_a}\|
+\|e^{itG_n}H_nT_a-H_nT_ae^{itg_a}\|
\le C_a|t|.
\tag{23}
$$

The tensor sum \(d_a\) has a Hölder orbit under \(g_a\) with exponent equal to the minimum of the finitely many child exponents. Insert (23) at the endpoints of \(T_ad_aT_a^*\) and of

$$
i\left((H_nT_a)d_aT_a^*-T_ad_a(H_nT_a)^*\right).
\tag{24}
$$

Both therefore have the same positive Hölder exponent under \(G_n\). Expression (24) is the actual added Hamiltonian current. It is not necessary to deduce its regularity from compactness of \(E_a\).

This step retains all \(9(k-1)\) center coordinates. It also does not require expanding \(d_m\) into its entire lower-rank tree: its already proved complete-operator Hölder estimate is the induction datum. If a tree is expanded, bounded generator defects compose by the finite identity
\[
G_0T_1\cdots T_\ell-T_1\cdots T_\ell G_\ell
=\sum_{j=1}^{\ell}T_1\cdots T_{j-1}
(G_{j-1}T_j-T_jG_j)T_{j+1}\cdots T_\ell.
\]
Thus finite depth adds constants, not a new unbounded spectator term. The localized base current is Lipschitz under \(G_n\) by \(H_n\in C^2(G_n)\), so \(B_\eta\) in (20) is Hölder as well.

## Complete-band average

Assume the full point collection at rank \(n\) is finite on \(\operatorname{supp}\eta\), as provided by (1) when \(n<N\), or by its additional rank-\(N\) instance when constructing the next child current. Let \(P_n\) be its complete projection, including zero, and \(q_n=1-P_n\). Define

$$
\begin{aligned}
\overline B_{\eta,T}
&=\frac1T\int_0^T e^{itH_n}B_\eta e^{-itH_n}\,dt,\\
d_{n,T}
&=\int_0^T\left(1-\frac tT\right)e^{itH_n}B_\eta e^{-itH_n}\,dt,\\
i[H_n,d_{n,T}]&=\overline B_{\eta,T}-B_\eta.
\end{aligned}
\tag{25}
$$

This is the full-current average of [complete SU(4) child current](su5-complete-child-current.md#full-current-average-without-point-domain-compression), now applied to the actual rank-\(n\) preliminary current. Its bounded energy endpoints make (25) a bounded identity, and \(\|d_{n,T}\|\le T\|B_\eta\|/2\).

For clarity, the spectral mechanism needed by the induction is

$$
\begin{gathered}
\|q_n\overline K_{\eta,T}q_n\|\longrightarrow0,\qquad
\|P_n\overline B_{\eta,T}q_n\|\longrightarrow0,\qquad
\|P_n\overline B_{\eta,T}P_n\|\longrightarrow0,\\
\overline B_{\eta,T}
\ge \eta(H_n)^2g_n(H_n)q_n-\delta-o_T(1).
\end{gathered}
\tag{26}
$$

The first assertion follows by finite-rank approximation of the compact \(K_\eta\) and dominated convergence for the product of nonatomic spectral measures. The mixed block follows because \(T^{-1}\int_0^T e^{it(H_n-\lambda)}q_n\,dt\) converges strongly to zero on the finite-dimensional range of \(q_nB_\eta P_\lambda\). Distinct atomic blocks have the same vanishing scalar averaging factor. The same-eigenvalue block is zero by the abstract \(C^1\) virial identity \(P_\lambda B_\eta P_\lambda=0\). This last identity does not require \(\operatorname{Ran}P_\lambda\subset D(G_n)\) or \(D(A_{n,\mathrm{pre}})\).

Choose \(\delta\) and then a finite \(T\) to make the last error smaller than \(\epsilon_n\), and set

$$
d_n=D_{n,\mathrm{pre}}+d_{n,T},\qquad
A_{n,*}=A_{n,0}+d_n.
\tag{27}
$$

On the \(\eta=1\) band, (26) and (10) give (2). No expression \(q_nA_{n,\mathrm{pre}}q_n\) is formed, and \(A_{n,*}P_n=0\) is not asserted.

The new correction remains Hölder under \(G_n\). A slightly larger smooth factor \(\eta_1=1\) on the energy support of \(B_\eta\) makes \(e^{itH_n}\eta_1(H_n)\in C^1(G_n)\), with a finite uniform bound for \(0\le t\le T\), by the geometric \(C^2\) theorem. Applying the product rule inside the finite integral (25) preserves the Hölder exponent of \(B_\eta\). Its Hamiltonian commutator has the same property by (25). No regularity of \(P_n\) is used to prove this operator regularity.

The base rank-two product, the lift (18), the complete average (25), and the scalar step (10) therefore prove the induction. At every stage the only new spectral premise is finiteness of that child's entire bounded-energy point collection.

## Nonthreshold LAP

At the final rank \(N\), assume (1) for its proper children and take
\[
I\Subset J\Subset U\Subset(0,\infty),\qquad
\overline U\cap\Theta_N=\varnothing.
\]
The compact spectral-simplex minimum of (7), over \(e\in\overline U\) and all proper partitions, is positive. Choose all finite child errors smaller than this minimum. The preliminary parent current \(A_N=A_{N,\mathrm{pre}}\) then satisfies

$$
f(H_N)i[H_N,A_N]f(H_N)\ge c_Uf(H_N)^2+K_f,
\qquad c_U>0,\quad K_f=K_f^*\in\mathcal K.
\tag{28}
$$

Equal-size children use identical corrections, so the sums and inequalities restrict to the actual finite exchange subspace. No child angular or continuous spectral sector is omitted.

The direct transfer above gives a Hölder orbit under \(G_N\) of the localized current. On a slightly larger spectral plateau, the identity
\[
A_{N,0}\chi(H_N)-\chi(H_N)G_N
=F_N(H_N)[G_N,\chi(H_N)]
\]
has a bounded right side. It transfers the local orbit modulus to \(A_{N,0}\); the bounded correction transfers it further to \(A_N\). Thus the actual localized Dini condition required by [local Mourre criterion](local-mourre-dini-criterion.md) holds. No claim \(H_N\in C^2(A_N)\) is needed.

The virial identity and (28) imply finite total parent point multiplicity on \(J\), even without assuming the rank-\(N\) instance of (1). To obtain the needed generator domain for these nonthreshold parent atoms, smooth the bounded \(D_{N,\mathrm{pre}}\) along the unfiltered \(G_N\)-flow and restore the fixed broad energy endpoints:

$$
D_{N,\varepsilon}
=F_N(H_N)\left[
\int\varphi(t)e^{i\varepsilon tG_N}
D_{N,\mathrm{pre}}e^{-i\varepsilon tG_N}\,dt
\right]F_N(H_N).
\tag{29}
$$

This is exactly the auxiliary argument of [nonthreshold point removal](su4-nonthreshold-point-removal.md), with no rank-dependent step. The middle factor converges in norm to \(D_{N,\mathrm{pre}}\). Inside the plateau, its Hamiltonian current differs by at most \(2M\) times that norm error. A fixed sufficiently small \(\varepsilon>0\) preserves the strict constant in (28). Moreover \(D_{N,\varepsilon}\in C^2(G_N)\), so \(H_N\in C^2(G_N+D_{N,\varepsilon})\). The cited \(k=1\) eigenstate regularity theorem yields

$$
\operatorname{Ran}\Pi_N\subset D(G_N)\subset D(A_N),
\tag{30}
$$

where \(\Pi_N\) is the complete point projection on \(J\). This conclusion concerns the nonthreshold parent interval only. It was never assumed for the threshold child states in (26).

The operator \((1-\Pi_N)A_N(1-\Pi_N)\) is consequently a bounded finite-rank perturbation of \(A_N\) on its domain. Its reduced current retains the localized Dini modulus. On shrinking reduced spectral neighborhoods the compact error in (28) is absorbed, and a finite cover of \(I\) gives the strict estimates. The local criterion and the physical comparison (21) prove, for every \(s>1/2\),

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\left\|
\rho_N^{-s}(1-\Pi_N)(H_N-\lambda-i\mu)^{-1}
(1-\Pi_N)\rho_N^{-s}
\right\|<\infty.
}
\tag{31}
$$

Both reduced boundary values are norm continuous through the actual parent atoms in \(I\). This is a physical full-Hamiltonian LAP with its genuine eigenvalue poles subtracted.

For each finite ceiling, the remaining exceptional positive threshold set is finite under (1). Applying this conclusion on a countable interval cover and then increasing the ceiling shows that any singular-continuous spectral measure would be supported on a countable set. Such a measure is zero. Hence the same conditional theorem excludes positive singular-continuous spectrum at the final fixed rank.

## Scope

The full fixed-rank induction closes with the complete bounded-energy positive point-finiteness supplied by the companion first-moment theorem. The actual flow, extraction, compact Hamiltonian defect, noncompact bounded correction, and Dini transfer introduce no additional finite-depth obstruction. Zero-space finiteness follows either from that theorem's direct zero endpoint or from the accepted all-rank zero-mode moment as shown above.

Without the next rank's full point-finiteness input, the proof still gives its nonthreshold reduced LAP from its proper children, but cannot average its complete point collection for use at the following rank. Possible accumulation or infinite multiplicity at its own threshold set is the precise missing condition in that case.

The theorem does not give a threshold LAP, growing-energy bounds, asymptotic completeness, or existence or absence of positive BFSS eigenvalues. The original positive-point-spectrum question remains unresolved.
