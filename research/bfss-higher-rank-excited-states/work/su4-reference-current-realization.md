# SU(4) reference current realization

Date: 2026-10-20. Batch: 058. Status: a self-adjoint current for the actual recursive positive reference, its compact Mourre estimate and local Dini current, and an atom-free physical reference inverse near a prescribed positive inherited threshold. All spectral factors in the new construction are functions of the modified Hamiltonians. The original SU(4) threshold resolvent still requires a coupled return analysis. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The forum is closed and there is no partner unit. The input is the actual reference and strict complete product estimate in [inherited threshold reference](su4-inherited-threshold-reference.md), together with its [penalty comparison](su4-inherited-penalty-comparison.md). The new domain, graph insertion, and regularity arguments are detailed in [reference filtered domain](su4-reference-filtered-domain.md), [reference energy insertion](su4-reference-energy-insertion.md), and [reference persistent regularity](su4-reference-persistent-regularity.md).

## Actual reference

Fix a prescribed $\tau>0$. Keep the bounded positive operators constructed in the preceding batch:

$$
\begin{aligned}
V_2&=\gamma\mathbf1_{(0,M]}(H_2)P_{\rm pp}(H_2),
&h_2&=H_2+V_2,\\
V_3&=\sum_bL_{32,b}^*V_2L_{32,b}+t_3W_3,
&h_3&=H_3+V_3,\\
V_4&=\sum_aL_a^*V_aL_a,
&h&=H_4+V_4.
\end{aligned}
\tag{1}
$$

Here $\gamma>M$, the whole positive SU(2) point band is retained, and $W_3\ge0$ has the previously chosen finite smooth columns. The ground projection is not included in $V_2$. The operator $h_3$ has no atom at $\tau$. All energy ceilings and the reference itself are fixed before the finite current-averaging times are chosen.

The model family is

$$
\begin{array}{c|c|c}
a&K_a^{\rm r}&g_a\\ \hline
31&h_3+T_9&G_3+a_9\\
22&h_2^{(1)}+h_2^{(2)}+T_9&G_2^{(1)}+G_2^{(2)}+a_9\\
211&h_2+T_{18}&G_2+a_{18}\\
1111&T_{27}&a_{27}.
\end{array}
\tag{2}
$$

The geometric fields $G_m$ are the actual balanced fields. All cut sections, physical output cutoffs, frame weights, and permutation identifications are unchanged. The complete child spaces occur in (2).

Bounded positivity gives

$$
D(h)=D(H_4),\qquad
\mathcal V:=D((h+1)^{1/2})=D((H_4+1)^{1/2})=D(Q_4)
\tag{3}
$$

with equivalent graph norms. The same statement holds for the children and products. It does not assert that $V_3$ commutes with $H_3$ or any supercharge.

## Reference factor and domain

Choose a broad real $F\in C_c^\infty(\mathbb R)$ equal to one on the parent plateau. Choose each child factor $F_m(h_m)$ equal to one on a still broader admitted nonnegative child-energy interval. The reference filtered-domain companion proves that

$$
A_0=\overline{F(h)G_4F(h)}
\tag{4}
$$

has a self-adjoint realization with

$$
D(\rho)\subset D(A_0),\qquad
A_0\rho^{-1}\in\mathcal B,\qquad
A_0:D(\rho^2)\longrightarrow D(\rho).
\tag{5}
$$

The bar in (4) means the closure of the explicit symmetric operator on the physical compact smooth core, not an unproved product-domain assertion. Write $v_4$ for the balanced vector field defining $G_4$, to distinguish it from the penalty $V_4$. The construction uses the exact identity

$$
\sum_{\alpha=1}^{16}\{Q_\alpha,C_\alpha(v_4)\}
=16G_4+K_{v_4},
\tag{6}
$$

where $K_{v_4}$ is bounded and $|C_\alpha(v_4)|\le C\rho$. For $B_\alpha=Q_\alpha F(h)$ the corresponding symmetric expression is

$$
\frac1{16}\sum_\alpha
\left(B_\alpha^*C_\alpha(v_4)F(h)+F(h)C_\alpha(v_4)B_\alpha\right)
-\frac1{16}F(h)K_{v_4}F(h).
\tag{7}
$$

The adjoint in (7) is necessary: $B_\alpha$ is bounded by $h\ge Q_\alpha^2$, but need not be self-adjoint. Neither $[Q_\alpha,F(h)]=0$ nor $Q_\alpha\in C^1(A_0)$ is used.

The actual cut kernels have bounded fixed iterated scalar commutators with $\rho$. The free centers remain diagonal in those kernels; finite internal columns have the required moments. The form-resolvent spatial calculus therefore gives bounded first and second scalar commutators of $F(h)$ and $Q_\alpha F(h)$. Nelson comparison with $\rho^2$ proves (4)--(5). It also gives preservation of every prescribed finite spatial moment by smooth compact functions of $h$, including the corresponding maps from weighted form duals. The same proof applies at ranks two and three, where the column expansion omits one or both outer embeddings; it supplies the corresponding reference filtered child realizations used below.

The balanced geometric flow preserves $\mathcal V$. The original Hamiltonian current is bounded $\mathcal V\to\mathcal V^*$, and the differentiated actual penalty kernels give the same bound for $i[V_4,G_4]$. Consequently $h$ has form $C^1(G_4)$ regularity. In particular

$$
[G_4,F(h)]\in\mathcal B(\mathcal H,\mathcal V),
\qquad
h\in C^1(A_0),\qquad
B_0:=i[h,A_0]=F(h)i[h,G_4]F(h)\in\mathcal B.
\tag{8}
$$

For the second assertion, use the $G_4$ core inside $D(A_0)$ and the exact resolvent identity
$[R_h(z),A_0]=F(h)[R_h(z),G_4]F(h)$.
The middle commutator is the bounded extension of the form-resolvent expression. This supplies the needed core argument without introducing a fictitious supersymmetry for $h$.

## Form-norm energy insertion

Let $L_a$ be an actual cut extraction, $S_a^2=K_a$ its old complete product Hamiltonian, and

$$
\mathcal F_a=S_aL_a-L_aQ_4,\qquad
\mathcal G_a=V_aL_a-L_aV_4.
\tag{9}
$$

The previous comparison gives $r_a\mathcal F_a:\mathcal V\to\mathscr H_a$ bounded and the exterior estimate
$\|\mathbf1_{r_a>R}\mathcal G_a\|_{\mathcal V\to\mathscr H_a}\le CR^{-3/2}$.
The actual form identity is

$$
(K_a^{\rm r}-z)L_a-L_a(h-z)
=S_a\mathcal F_a+\mathcal F_aQ_4+\mathcal G_a.
\tag{10}
$$

It remains valid when $[S_a,V_a]\ne0$. With $R_a(z)=(K_a^{\rm r}-z)^{-1}$, positivity gives bounded maps

$$
(K_a^{\rm r}+1)^{1/2}R_a(z),\qquad
(K_a^{\rm r}+1)^{1/2}R_a(z)S_a.
\tag{11}
$$

For the second map, factor the final $S_a$ through $(K_a^{\rm r}+1)^{1/2}$ using the form inequality $S_a^2\le K_a^{\rm r}$. Its norm has only a polynomial nonreal-parameter loss. On the physical side $Q_4R_h(z)$ takes values in $D(Q_4)$ because $H_4R_h(z)=hR_h(z)-V_4R_h(z)$ is bounded.

Thus the resolvent version of (10) lands in the model form graph, not merely in its Hilbert space. Moving the outer radius through its model resolvent factors preserves that graph bound, because the penalty commutes with the exterior coordinate and (11) controls the resulting charge sandwiches. Almost analytic calculus gives an $O(R^{-1})$ outer graph tail for the shifted insertion. After truncating that radius at $R$, the original extraction has internal radius at most $CR$. The bounded graph-valued internal-radius commutator of $f(K_a^{\rm r})$ controls its nonlocal leakage; an additional internal cutoff at radius $R^2$ costs $O(R^{-1})$. On the resulting fixed full model ball, the two insertion terms have local $H^2$ bounds from $f(K_a^{\rm r}):\mathscr H_a\to D(K_a)$ and $\eta(h):\mathcal H\to D(H_4)$. Local $H^2\to H^1$ Rellich compactness gives, for smooth compact $\eta$ and $f=1$ near its support,

$$
Z_a=(1-f(K_a^{\rm r}))L_a\eta(h):
\mathcal H\longrightarrow\mathcal V_a^{\rm r}
\quad\hbox{compact},
\qquad
\|Z_a-Z_{a,R}\|_{\mathcal H\to\mathcal V_a^{\rm r}}
\le CR^{-\epsilon}.
\tag{12}
$$

Here one may take $\epsilon=1$ for this insertion, and the compact truncations have polynomial local graph bounds. The later current-comparison errors can have smaller positive powers. In propagating an exterior estimate through a model resolvent, scalar commutators of that resolvent are used; the finite-column penalty has all required such commutators. The nonlocal spectral factor is never asserted to preserve the original cone.

Equation (12) is the strength needed to insert energy factors in a current $B_a:\mathcal V_a^{\rm r}\to(\mathcal V_a^{\rm r})^*$. For $X_a=L_a\eta(h)$ the difference between $X_a^*B_aX_a$ and $(fX_a)^*B_a(fX_a)$ is

$$
Z_a^*B_aX_a+X_a^*B_aZ_a-Z_a^*B_aZ_a.
\tag{13}
$$

Each term is compact and has the corresponding power approximation. Bare Hilbert-space compactness would not justify (13).

The reference factors now have the exact compatibility that was missing for old Hamiltonian factors:

$$
F_3(h_3)f(h_3+T_9)=f(h_3+T_9)
\tag{14}
$$

when $F_3=1$ on the nonnegative child energies allowed by $\operatorname{supp}f$. The analogous identities hold in $22$ and $211$. They follow from commuting child and center spectral resolutions and nonnegativity. No identity involving $F_3(H_3)f(h_3+T_9)$ is used.

## Bounded correction and compression

At rank two keep the corrected operator $a_2$ of the inherited-reference construction, which annihilates the included point band and hence commutes with $V_2$. Its expression relative to the new base requires a bounded finite-rank adjustment. If $d_2^{\rm old}$ denotes the old correction, set

$$
d_2=d_2^{\rm old}
+F_2(H_2)G_2F_2(H_2)-F_2(h_2)G_2F_2(h_2).
\tag{15a}
$$

The difference $F_2(h_2)-F_2(H_2)$ is supported on the finite Schwartz range of $V_2$. Expanding the two sandwiches shows that their difference is bounded finite rank with the required moments and geometric approximants. Its reference energy support lies in a fixed enlarged band, since $\gamma$ is fixed. Thus $F_2(h_2)G_2F_2(h_2)+d_2=a_2$ exactly. At rank three construct

$$
d_3=F_3(h_3)\sum_bL_{32,b}^*d_2L_{32,b}F_3(h_3)+c_3,
\tag{15}
$$

where $c_3$ is the finite-time triangular correction of the actual compact current remainder. Its time evolution is generated by $h_3$. The full compact-current averaging lemma from the previous batch, including its point-block limit, gives the required complete lower bound without compressing the generator by auxiliary child eigenprojections. The compact source and all factors in (15) have the power approximants used in the regularity companion.

Put $d_a=d_3$ in $31$, $d_a=d_2^{(1)}+d_2^{(2)}$ in $22$, $d_a=d_2$ in $211$, and zero in the regular channel. Define

$$
D=F(h)\sum_aL_a^*d_aL_aF(h),\qquad
A=A_0+D.
\tag{16}
$$

This is a bounded self-adjoint change on $D(A_0)$. Since both $hF(h)$ and $F(h)h$ are bounded, $B_D=i[h,D]$ is bounded. Hence

$$
h\in C^1(A),\qquad
B=i[h,A]=B_0+B_D\in\mathcal B,\qquad
\langle A\rangle^q\rho^{-q}\in\mathcal B\quad(0\le q\le1).
\tag{17}
$$

The cut lifts preserve a fixed additional spatial weight. If $r_C=\langle C\rangle$ is the top chart's unchanged exterior-center radius, the original cutoffs imply $\rho\asymp r_C$ in both physical slots. Thus $\rho I_ar_C^{-1}$ and $r_CI_a^*\rho^{-1}$ are bounded. Since the full child operator $d_a$ commutes with $r_C$,

$$
\rho I_ad_aI_a^*\rho^{-1}
=(\rho I_ar_C^{-1})d_a(r_CI_a^*\rho^{-1})\in\mathcal B.
\tag{17a}
$$

The parent endpoint factors preserve this weight. This proof uses no moment of the compact child correction and leaves the physical output cutoff after its nonlocal child operator. Consequently the extra estimate in (5) also holds with $A$ in place of $A_0$.

For completeness, the new penalty part in the bounded-correction compression follows from an exact weak identity. Since $I_a=L_a^*$ and $\mathcal G_a=V_aL_a-L_aV_4$,

$$
[V_4,I_ad_aI_a^*]
=I_a[V_a,d_a]I_a^*
-\mathcal G_a^*d_aI_a^*
+I_ad_a\mathcal G_a.
\tag{18}
$$

After the parent factors the last two terms have decaying exterior norms. The old charge-square part is treated by the original arbitrary-vector correction identity. Compact reference child-energy support gives bounded $Q_{\rm ch}d_a$ and $d_aQ_{\rm ch}$ in the child slots, because $h_m\ge H_m$; it does not require the reference child to commute with its charge. The spectator charge commutes with these even child corrections. The full $S_ad_a$ is bounded from $\mathcal V_a^{\rm r}$ to $\mathscr H_a$, and therefore bounded after $L_aF(h)$ or a smooth total-model energy factor. No unfiltered Hilbert-space bound for the spectator derivative is asserted. Applying (12) to its form terms gives the full shifted comparison.

The geometric part uses the original complementary form-graph tail on $F(h)$: write $F(h)=(H_4+1)^{-1}(H_4+1)F(h)$, whose last factor is bounded. Add the first potential-current comparison from the previous batch. The signed squared partition and refinement matching are kept before taking norms. On the narrower reference plateau one obtains

$$
\begin{aligned}
\eta(h)B\eta(h)
&=\sum_a X_{a,f}^*\,i[K_a^{\rm r},a_a]\,X_{a,f}+K_\eta,\\
\sum_aX_{a,f}^*X_{a,f}
&=\eta(h)^2+K_{\eta,0},
\qquad
X_{a,f}=f(K_a^{\rm r})L_a\eta(h),
\end{aligned}
\tag{19}
$$

where both remainders are compact with a positive power tail. Here $a_a$ is the complete product current built from the reference child currents and free-center dilations. Formula (14) removes its broad child filters inside the displayed product form. It does not require their removal as unbounded global operators.

The actual product estimate of the preceding batch supplies $c_J>0$ on a sufficiently small interval $J\ni\tau$:

$$
f(K_a^{\rm r})i[K_a^{\rm r},a_a]f(K_a^{\rm r})
\ge c_Jf(K_a^{\rm r})^2.
\tag{20}
$$

In $31$, the entire continuous child has speed at least $2\inf J$ up to the chosen averaging error. Every admitted point child of $h_3$ has a strictly positive outer-energy gap, because $\tau$ is not an $h_3$ atom. In $22$ and $211$ the shifted positive point levels lie above the admitted band, and the ground energy is zero. Therefore (19)--(20) give the actual compact Mourre estimate

$$
\boxed{\eta(h)B\eta(h)\ge c_J\eta(h)^2+K_J,\qquad K_J=K_J^*\in\mathcal K.}
\tag{21}
$$

## Persistent current regularity

The regularity companion proves the actual local Dini estimate

$$
\boxed{
\int_0^1
\|e^{itA}\eta(h)B\eta(h)e^{-itA}-\eta(h)B\eta(h)\|
\frac{dt}{t}<\infty.
}
\tag{22}
$$

Its new input is the potential current, not a presumed global $C^2$ theorem for $V_4$. At the leaf,
$p_2=i[V_2,G_2]$ is finite rank with the needed smooth moments. After reference child factors,
$i[V_3,G_3]$ is its actual cut lift plus a compact power-tailed remainder, including $i[t_3W_3,G_3]$. This gives approximants to the complete filtered child potential current with norm error $CL^{-\epsilon}$ and $G_3$ commutator bound $CL^p$. Applying the graph-preserving cut-lift estimate at rank four keeps the outer center unrestricted. The $22$ sum keeps both complete child spaces and respects their graded exchange.

The same construction applies to $D$ and to its distinct Hamiltonian current

$$
B_D=i\sum_a\left[
(hF(h))I_ad_aI_a^*F(h)
-F(h)I_ad_aI_a^*(hF(h))
\right].
\tag{23}
$$

The persistent part of (15) is lifted twice with neither center truncated. Its one-step geometric defect is bounded from the complete product form graph to the physical Hilbert space, exactly as in the [double-spectator proof](su4-double-spectator-regularity.md); bounded positive penalties leave those graphs equivalent. For each of the localized potential current, $D$, and $B_D$, the approximants give

$$
\|e^{itG_4}Ce^{-itG_4}-C\|
\le C\bigl(L^{-\epsilon}+|t|L^p\bigr).
\tag{24}
$$

Optimization yields a positive Hölder modulus. The original geometric Hamiltonian current has a Lipschitz orbit after the new reference factors by the original form second-commutator estimate and the form $C^1$ calculus in (8). This proves Dini regularity under $G_4$ for the complete localized current.

Finally, for $\chi$ equal to one near $\operatorname{supp}\eta$ and supported inside $\{F=1\}$, the exact identity on the geometric core is

$$
A_0\chi(h)-\chi(h)G_4=F(h)[G_4,\chi(h)].
\tag{25}
$$

The bounded right side and the domain inclusion give
$\|e^{itA_0}\chi(h)-\chi(h)e^{itG_4}\|\le C|t|$.
Use this at both ends of the localized current. The bounded perturbation $D$ changes the two unitary groups in norm by at most $|t|\|D\|$. These two steps prove (22). Neither a single first commutator bound nor compactness of an internal child operator is used as a replacement for (24).

## Atom-free physical inverse

The compact Mourre estimate makes $\mathcal E=\ker(h-\tau)$ finite dimensional. Choose compact smooth physical probes $u_j$ separating $\mathcal E$, a real compact smooth $\eta_0$ equal to one near $\tau$ with support strictly inside the current plateau, and set

$$
\phi_j=\eta_0(h)u_j,\qquad
W_4=\sum_j|\phi_j\rangle\langle\phi_j|\ge0.
\tag{26}
$$

If $\mathcal E=0$, take $W_4=0$. Otherwise $\mathcal E\cap\ker W_4=\{0\}$. The spatial calculus and (5), (16) give $\phi_j\in D(A^2)$ and all prescribed finite spatial moments. Thus $W_4\in C^2(A)$ and its first current is finite rank and Lipschitz.

There are at most $\operatorname{rank}W_4$ real parameters $t$ for which $h+tW_4$ still has an atom at $\tau$. Indeed eigenvectors for distinct bad parameters have nonzero mutually orthogonal images under $W_4^{1/2}$, by self-adjointness and
$(t-s)\langle W_4^{1/2}\psi_s,W_4^{1/2}\psi_t\rangle=0$.
Choose a positive parameter outside this finite set, arbitrarily small if desired, and define

$$
H_{4,\rm r}=h+t_4W_4\ge H_4.
\tag{27}
$$

This is an existence construction of a bounded positive actual operator on $D(H_4)$. It requires no moment or generator-domain statement for an auxiliary parent eigenvector.

The range of $W_4$ lies in a fixed spectral subspace of $h$ strictly inside the established Dini plateau. That subspace reduces both $h$ and (27); outside it the operators agree. Consequently a sufficiently narrow factor $f(H_{4,\rm r})$ satisfies $\eta(h)f(H_{4,\rm r})=f(H_{4,\rm r})$ for a suitable plateau factor. Compact Mourre and the local Dini current therefore pass to (27). Since its atom at $\tau$ is absent, shrinking the interval about $\tau$ absorbs the compact remainder and gives a strict estimate.

Apply the [local Dini Mourre criterion](local-mourre-dini-criterion.md) and the physical weight comparison (17). There is an interval $J_{\rm r}\ni\tau$ such that, for every compact $I\Subset J_{\rm r}$ and every $s>1/2$,

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\|\rho^{-s}(H_{4,\rm r}-\lambda-i\mu)^{-1}\rho^{-s}\|<\infty.
}
\tag{28}
$$

The weighted inverse extends in operator norm continuously from each half-plane to the corresponding closed strip. For the weight conversion first take $1/2<q\le\min(s,1)$ and use $\langle A\rangle^q\rho^{-q}$; extra physical weights are bounded multipliers.

The same spatial form calculus upgrades (28) to the norm-continuous maps

$$
R_{\rm r}^{\pm}(\lambda):
\mathcal Y_s\longrightarrow\mathcal D_{-s},
\qquad
\mathcal D_a=\{u:\rho^au\in D(Q_4)\},\quad
\mathcal Y_a=(\mathcal D_{-a})^*,
\quad s>1/2.
\tag{29}
$$

Choose a smooth real $\chi$ equal to one on a neighborhood of $I$ and split the resolvent as $\chi(H_{4,\rm r})R(z)\chi(H_{4,\rm r})+(1-\chi(H_{4,\rm r})^2)R(z)$. The two endpoint maps are $\chi(H_{4,\rm r}):\mathcal Y_s\to L_s^2$ and $\chi(H_{4,\rm r}):L_{-s}^2\to\mathcal D_{-s}$, by the spatial form-resolvent calculus. They upgrade the first term using (28). The off-energy multiplier has the usual form-dual-to-form bound and is norm continuous uniformly in this strip; its weighted versions follow from the same scalar commutator calculus. No charge is presumed to commute with the new Hamiltonian.

## Consequence and remaining return

The hypotheses of the [radiation-free source division](radiation-free-source-division.md) proof now hold for $K=H_{4,\rm r}$: the reference is atom-free at $\tau$, has (29), has a compact Mourre estimate and local Dini current, and satisfies $A:D(\rho^2)\to D(\rho)$ together with the weighted source functional calculus. Its rank-one argument is rank independent. Hence

$$
F_{\rm src}\in\mathcal Y_a,\quad a\ge2,\qquad
\operatorname{Im}\langle F_{\rm src},R_{\rm r}^+(\tau)F_{\rm src}\rangle=0
\quad\Longrightarrow\quad
R_{\rm r}^+(\tau)F_{\rm src}
=R_{\rm r}^-(\tau)F_{\rm src}\in D(Q_4).
\tag{30}
$$

This is source-specific square integrability; it does not assert a uniform source-to-unweighted-form bound or an energy derivative of the boundary inverse.

Equations (28)--(30) close the regular-reference input isolated in the previous batch. They do not identify the return operator for the full recursive penalty (1) with the simpler binary-opening return. The inherited $211$ component and the $22$ edge still produce coupled source coordinates. The exact reconstruction must retain their Gram terms and the finite columns from both $W_3$ and $W_4$, establish the weighted Fredholm return on those complete coordinate spaces, identify its kernel with the true physical parent eigenspace, and then prove the reduced inverse near that kernel. In particular, (28) is a statement about the specified positive reference (27), not the original $H_4$ at its cluster threshold. No exclusion of an original positive parent eigenvalue is concluded here.
