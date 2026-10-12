# Shared child assembly

## Result

Two actual rank-four steps can be completed with the current inputs. Every fixed finite positive $SU(3)$ child point sector in a $3+1$ channel of an actual $SU(4)$ eigenstate has a first center moment, uniformly for the parent energy in a fixed bounded interval, including equality with a child eigenvalue. This uses only child norm moments $2<p<5/2$ and the physical derivative regularity from [Rank-three point decay](rank-three-point-decay.md). The complete $3+1$ scalar synthesis and its coupling from $2+2$ rows remain present. No Schwartz premise for a rank-three point vector is used.

The genuine persistent-child face left in [Shared child current, equation (49)](shared-child-current.md#positive-form-with-its-remaining-face) can also be matched to the fully broken physical representation. The comparison includes the full root scalar column, its compatibility defect in the charge graph, actual phases, the compressed diagonal, and reslice principal corrections. The persistent $SU(2)$ child is opened only on this face, where its radius is a fixed fraction of the exterior radius. A common rank-four Graf function is exactly independent of its coordinate there. Complete face currents then cancel after comparison of coefficients extracted from the same physical state.

The assembled identity retains the entire deep coarse-channel source pairing. In particular, the required reduced continuous $SU(3)$ estimate in the deep $3+1$ region is not an input presently available here. A full physical $SU(4)$ first moment remains open. The current cancellation is for compatible actual coefficients and a specified scalar partition; it is not an operator identification between arbitrary interacting child spaces. This is a new twenty-first-batch derivation, pending independent review. The local scalar and compatibility calculation was developed with the frame-free-connection subagent.

## Point row with finite moment

Let

$$
D=M+D_c,\qquad D^2=h-\tfrac12\Delta_c,\qquad h=M^2\ge0,
\qquad (D-q)u=f
\tag{1}
$$

on the ordinary product-charge domain. Write $\rho=\langle c\rangle$ and $\Omega=(1+|Y|^2+|c|^2)^{1/2}$. Let $P$ be a finite child point projection, invariant under the child charge and parity, and suppose

$$
A_p=\|\langle Y\rangle^pP\|<\infty,\qquad
\|\Omega f\|+\|\mathbf1_{|Y|<a\rho}\rho^{5/2}f\|<\infty.
\tag{2}
$$

The internal charge is bounded on the finite point range; both its signs are retained. The elementary adjoint-row estimate is

$$
\|P\mathbf1_{|Y|\ge a_0\rho}\|
\le C_{a_0,p}A_p\rho^{-p}.
\tag{3}
$$

Splitting $Pf$ into near and far parts gives

$$
\boxed{
\|\mathbf1_{\rho>R}\rho^{5/2}Pf\|
\le\|\mathbf1_{|Y|<a\rho}\rho^{5/2}f\|
+CA_pR^{3/2-p}\|\Omega f\|,\qquad p\ge3/2.
}
\tag{4}
$$

Here the far power is $\rho^{5/2}\rho^{-p}\rho^{-1}$, with the last factor supplied by the global source norm.

For a local child germ choose $\kappa_\rho(Y)=\kappa(|Y|/(a\rho))$, with a buffer inside (2), and put

$$
u_P=P\kappa_\rho u,\qquad
f_P=P\kappa_\rho f+P[D,\kappa_\rho]u.
\tag{5}
$$

Its projected equation is exact: $(D_P-q)u_P=f_P$. The commutator includes both the physical child derivative and the moving-center derivative. Their bounded Clifford symbols have size $C/\rho$ and are supported on $|Y|\asymp\rho$. Applying the adjoint to the finite point basis gives

$$
\|P[D,\kappa_\rho]\|\le CA_p\rho^{-p-1},\qquad
\|\mathbf1_{\rho>R}\rho^{5/2}P[D,\kappa_\rho]u\|
\le CA_pR^{3/2-p}\|u\|.
\tag{6}
$$

No derivative of the point basis is needed for (6). Its tail norm controls the variable bounded Clifford multiplier after taking the adjoint. The endpoint $p=3/2$ suffices for finiteness; $p>3/2$ gives an exterior-small coefficient.

There is a useful graph comparison as well. For $e=P(1-\kappa_\rho)u$,

$$
D_Pe=qe+P(1-\kappa_\rho)f-P[D,\kappa_\rho]u.
\tag{7}
$$

The source term with $f$ costs $\rho^{1/2-p}(\rho f)$ at graph weight $3/2$. The other terms follow from (3) and (6). Bounded weights, charge closure, and the canonical sum of squares therefore prove

$$
\|\rho^{3/2}e\|+\|\rho^{3/2}M_Pe\|
+\|\rho^{3/2}\nabla_ce\|
\le C_{p,q,P}\bigl(\|u\|+\|\Omega f\|\bigr),\qquad p\ge3/2.
\tag{8}
$$

For more than six center coordinates, [Uniform division through an internal threshold](threshold-uniform-charge.md#result) applies to the complete source in (5), and gives

$$
\|\rho^{1/2}u_P\|
\le C_d(1+|q|)\|\rho^{5/2}f_P\|.
\tag{9}
$$

This is uniform through the finite child thresholds. It is conditional on the complete source hypothesis (2). The next argument establishes the actual projected source for a positive rank-three child without assuming a strong unprojected source throughout the deep $3+1$ tube.

## Actual positive rank-three point channel

Fix a finite positive $SU(3)$ child point projection $P_\nu$, or a finite sum of such projections, and let $J_\nu$ denote its insertion. For a fixed $2<p<5/2$, the twentieth-batch theorem gives

$$
\|\langle x\rangle^pP_\nu\|<\infty,\qquad
\|\langle x\rangle^{p-1/2}\nabla_xP_\nu\|<\infty,\qquad
\|\langle x\rangle^pQ_{3,\alpha}P_\nu\|<\infty.
\tag{10}
$$

The raw derivative weight is $p-1/2$, not $p$. In particular $\||x|^2P_\nu\|$ and $\|\nabla_xP_\nu\|$ are finite. Denote their Hilbert--Schmidt versions on an orthonormal finite point basis by $A_{2,\nu}$ and $K_\nu$, and denote the dimension by $m_\nu$.

Collect the actual root labels of type $3+1$ into $\eta_{31}$ after the fixed ordered-block identifications. Their canonical spaces are copies of

$$
\mathcal H_3\widehat\otimes L^2(\mathbb R^9_c;\mathcal F_c),
\qquad D_{31,\alpha}=Q_{3,\alpha}+\Pi_3D_{c,\alpha}.
\tag{11}
$$

Do not combine these with the $2+2$ canonical charge. On a sufficiently small $3+1$ tube $|x|<a\rho$, every active physical root cut preserves that cluster: an internal cut has an axial gap smaller than the forbidden spectral-cut collar. The complete physical scalar column in the same-type label space is thus a unit vector there. Extend it smoothly as a real unit column $V_{31}$ on (11), retaining its full internal dependence. Its charge commutator has the usual $C/\Omega$ bound. Put

$$
T_{31,\alpha}=\operatorname{diag}(D_{31,\alpha}),\quad
L_{31,\alpha}=T_{31,\alpha}V_{31}-V_{31}D_{31,\alpha},\quad
C_{31,\alpha}=L_{31,\alpha}V_{31}^*+V_{31}L_{31,\alpha}^*.
\tag{12}
$$

The exact scalar identity is

$$
V_{31}^*(T_{31,\alpha}-C_{31,\alpha})
=D_{31,\alpha}V_{31}^*.
\tag{13}
$$

For $u_{31}=V_{31}^*\eta_{31}$, the actual synthesized source is

$$
\begin{aligned}
(D_{31,\alpha}-q\Gamma_\alpha)u_{31}&=f_{31,\alpha},\\
f_{31,\alpha}=V_{31}^*\bigl[
s_{31,\alpha}+K_{31,0,\alpha}\eta_0
+K_{31,22,\alpha}\eta_{22}
&+(K_{31,31,\alpha}-C_{31,\alpha}
-\widetilde W_{31,\alpha})\eta_{31}\bigr].
\end{aligned}
\tag{14}
$$

Ordered permutations and same-type root labels remain inside the $31,31$ row. The intrinsic source has weight $5/2$, the core row has bounded-radius output, and the complete critical row gives $\|\Omega f_{31,\alpha}\|<\infty$. On the enlarged small $3+1$ tube the $31,22$ output vanishes by support separation. Away from that tube it is retained and estimated by the global critical bound and the point tail. Equation (14) is not a physical block-diagonalization.

The quadratic comparison uses an all-rank commuting cancellation. On every commuting child tuple, the actual common fast section is the phased product of the individual cross-root vacua, and the positive axial half-density carries that same section between axes. This is the actual phase identity in [Forest ground overlap](forest-ground-overlap.md#common-commuting-vacuum). The diagonal, including Berry and cubic terms, vanishes in every ambient slow direction at such a tuple, by [Block line row](block-line-row.md#commuting-cancellation) and the actual common-line transfer in [Common fast band](common-fast-band.md#common-diagonal).

Each individual spatial/color coordinate line through the collapsed child $x=0$ consists of commuting tuples. Those lines span the full rank-three child coordinate space. Hence the actual cross-axis frozen discrepancy $\mathcal D_{fe}$ and the actual diagonal have zero first child jet there. Scaled Riesz-projection and prescribed-section derivatives on the fixed gap collar give

$$
\mathcal D_{fe}(0,c)=D_x\mathcal D_{fe}(0,c)=0,\qquad
W(0,c)=D_xW(0,c)=0,
\tag{15}
$$

$$
\|\mathcal D_{fe}(x,c)\|_f\le C|x|^2/\rho^2,\qquad
\|W(x,c)\|\le C|x|^2/\rho^3,\qquad |x|<a\rho.
\tag{16}
$$

The first estimate includes fixed oscillator moments and the derivatives needed in the connection kernel. The common-band gap is uniform after $a$ is chosen small. This proof neither diagonalizes a noncommuting rank-three tuple nor asserts the stronger unprojected bound $\delta_x/\rho^3$ for it. The rank-two Pauli curvature refinement is not used.

Inserting the actual kernels into $K_{31,31}-C_{31}$ supplies one inverse radius beyond the frozen discrepancy. The retained-coordinate displacement is $O(|t|^2/\rho)$, with Gaussian mean scale $\rho^{-2}$, so the connection also retains a principal correction $\rho^{-3}\nabla_{x,c}$. In the point row, move its internal derivative onto the actual child basis and use $K_\nu$. Center derivatives remain on the analyzed coefficient and use its ordinary canonical graph. The quadratic amplitude uses $A_{2,\nu}$. Normalization, nonlinear slice, and Gaussian-polynomial terms have the established $\rho^{-5/2}$ scale. Thus the near exterior row obeys

$$
\begin{aligned}
&\|\mathbf1_{\rho>R}\rho^{5/2}J_\nu^*V_{31}^*
(K_{31,31}-C_{31})\xi\|\\
&\quad\le C\bigl[\sqrt{m_\nu}
+R^{-1/2}(A_{2,\nu}+K_\nu+\sqrt{m_\nu})\bigr]
\bigl(\|\xi\|+\|\nabla_c\xi\|\bigr),\\
&\|\mathbf1_{\rho>R}\rho^{5/2}J_\nu^*V_{31}^*W\xi\|
\le CR^{-1/2}A_{2,\nu}\|\xi\|.
\end{aligned}
\tag{17}
$$

The full internal-dependent scalar derivative is removed by comparison with $C_{31}$ in (13); it is not assumed zero away from the collapsed child. This is the actual gauge-kernel quadratic point-row proof with a rank-three child of finite second moment.

For the complementary piece use (3) with $p>2$ and the complete global critical row, including $K_{31,22}$. It costs only $R^{3/2-p}$ as in (4). The intrinsic and core sources are already controlled. Therefore

$$
\boxed{\|\rho^{5/2}J_\nu^*f_{31,\alpha}\|
\le C_{\nu,E,R_0}\|\Psi\|.}
\tag{18}
$$

This is a projected complete-source estimate, with no unprojected strong-source assertion in the deep continuous region. Projection commutes with the canonical charge, so nine-dimensional uniform threshold division gives

$$
\boxed{
\|\rho^{1/2}J_\nu^*u_{31}\|
\le C_{\nu,E,R_0}\|\Psi\|,\qquad 0<\varepsilon\le E.
}
\tag{19}
$$

There is no singular factor at $\varepsilon=\nu$. Bounded half-weight multipliers in the exact projected equation also give its half-weight canonical graph. Both child charge signs and the right physical charge involution remain in this application.

The actual unsynthesized point coefficient has the same conclusion. The Gram kernel has the same quadratic amplitude one order before the connection insertion, and controls $\rho^{3/2}J_{\nu,\oplus}^*(1-V_{31}V_{31}^*)\eta_{31}$. At the collapsed block gauge invariance gives $D_xV_{31}(0,c)=0$, so replacing the scalar factor in this row by $V_{31}(0,c)$ costs $|x|^2/\rho^2$, paid by $A_{2,\nu}$. Weighted physical synthesis uses the finite child half-moment. Hence

$$
\|\rho^{1/2}J_{\nu,\oplus}^*\eta_{31}\|
+\|\langle r\rangle^{1/2}
F_{31}^*P_\nu^\oplus F_{31}\Psi\|
\le C_{\nu,E,R_0}\|\Psi\|.
\tag{20}
$$

The last map is a bounded positive extraction/synthesis map, not an orthogonal spectral projection of $H_4$. Constants depend on the chosen finite positive child space and the norms in (10). No uniformity in unbounded child energies or rank is claimed.

## Complete scalar compatibility on a shared collar

Fix a persistent pair $A$ and the buffered $2+1+1$ collar of [Shared child current](shared-child-current.md#shared-physical-collar), with the full physical $SU(2)$ tuple $Y$, center coordinate $Z\in\mathbb R^{18}$, $\rho=|Z|$, $|Y|<a_0\rho$, and terminal center separations above $\kappa\rho$, where $a_0\ll\kappa$.

For each coarse type $i$, construct the same-type full scalar column $V_i$ on its own product as in (12). It agrees with the actual complete scalar column on the enlarged coarse plateau where every active root cut preserves that partition. Define

$$
u_i=V_i^*\eta_i,\qquad P_i=V_iV_i^*,\qquad z_i=(1-P_i)\eta_i,
\tag{21}
$$

$$
\begin{aligned}
T_i\eta_i&=q\eta_i+b_i+C_i\eta_i,\\
b_i&=s_i+K_{i0}\eta_0+K_{i,\mathrm{other}}\eta_{\mathrm{other}}
+(K_{ii}-W_i-C_i)\eta_i,\\
T_i z_i&=qz_i+(1-P_i)b_i+V_iL_i^*z_i.
\end{aligned}
\tag{22}
$$

Other-type and core output vanish on the smaller exterior coarse plateau by support separation. They remain in the exact equation and its global one-power estimate. The last line retains the varying scalar range.

A local unprojected strong row is available on the shared hard tube without a general rank-three curvature refinement. In the coarse $3+1$ child chart write

$$
x_3=\operatorname{diag}(Y+p,b)+t,\qquad t_e=0,\qquad
|t|\le h,\qquad |p-b|\ge\kappa\rho .
\tag{23}
$$

At $t=0$, edge factorization and the actual phase comparison give the root discrepancy $C\delta_Y/\rho^2$ and diagonal $C\delta_Y/\rho^3$. Scaled root-band derivatives retain the unaveraged linear terms:

$$
\|\mathcal D_{\rm root}\|_f
\le C(\delta_Y/\rho^2+|t|/\rho),\qquad
\|W_{\rm root}\|\le C(\delta_Y/\rho^3+|t|/\rho^2).
\tag{24}
$$

The off-block part of $[x_{3,e},x_{3,j}]$ is exactly $K_et_j$, where $K_e=Y_e+(p_e-b_e)I_2$ has inverse norm at most $C/(\kappa\rho)$. The diagonal block retains $[Y,Y]$ up to quadratic fast terms. Thus

$$
\delta_{x_3}^2\ge c_\kappa\rho^2|t|^2,\qquad
\delta_Y\le C(\delta_{x_3}+|t|^2).
\tag{25}
$$

The connection insertion in (24) now costs exactly the physical $\rho^{-1/2}\delta_{x_3}$ norm after the desired $\rho^{5/2}$ weight. The principal reslice remainder $\rho^{-3}\nabla_{x_3,c}$ costs the physical derivative norm with weight $-1/2$. The opened nonpersistent $SU(2)$ of a $2+2$ chart has the same one-edge calculation.

Complete source and Gram kernels on the enlarged hard tube consequently give

$$
\|\rho^{5/2}\xi_+b_i\|+\|\rho^{3/2}\xi_+z_i\|
\le C\|\Psi\|.
\tag{26}
$$

Use bounded weights in the last equation of (22). A slow collar commutator costs $O(\rho^{-1})$; a hard-child fast cutoff costs $O(1)$ on its buffered shell, paid by the known $\rho^{3/2}z_i$ norm. Charge closure and the canonical sum of squares prove

$$
\|\rho^{3/2}\xi z_i\|
+\|\rho^{3/2}\xi M_i^\oplus z_i\|
+\|\rho^{3/2}\xi\nabla_cz_i\|
\le C\|\Psi\|.
\tag{27}
$$

This actual defect graph estimate does not differentiate the physical Gram operator.

The scalar second-jet comparison also holds at noncommuting $Y$. The residual torus stabilizing $\operatorname{diag}(Y+pI_2,b,c)$ is

$$
\{\operatorname{diag}(e^{i\alpha}I_2,e^{i\beta},e^{i\gamma}):
2\alpha+\beta+\gamma=0\}.
\tag{28}
$$

It has no fixed vector on any interblock Hom space. Hence the first fast derivative of every gauge-invariant full physical scalar is zero there. The complete Hilbert-valued scalar column obeys

$$
|a(Y,Z,t)-a(Y,Z,0)|_{\mathscr L}\le C|t|^2/\rho^2,\qquad
|D_{Y,Z}(a(Y,Z,t)-a(Y,Z,0))|_{\mathscr L}
\le C|t|^2/\rho^3.
\tag{29}
$$

The fast derivative has size $C|t|/\rho^2$ and is retained when taking a charge. For the normalized child analysis $T_e$, its extraction defect $K_e=T_eV_i-V_i^\sigma T_e$ thus has Gaussian norm $O(\rho^{-3})$ and a $\rho^{3/2}$ canonical shared graph on ordinary coarse form inputs. The graph estimate uses the weighted physical derivative and curvature bounds, not an ordinary raw $Y$ derivative.

Let $n$ be the actual shared germ glued from the native trees as in [Shared child current, equation (45)](shared-child-current.md#positive-form-with-its-remaining-face). The exact scalar matching identity is

$$
T_eu_i-n=(V_i^\sigma)^*
\bigl(T_e\eta_i-V_i^\sigma n-T_ez_i-K_eu_i\bigr).
\tag{30}
$$

Its first difference uses the actual cross-tree comparison, including native phase and principal reslice corrections. Equations (27)--(29), scalar Parseval, and its derivative budget give

$$
\|\rho^{3/2}(T_eu_i-n)\|
+\|\rho^{3/2}Q_2(T_eu_i-n)\|
+\|\rho^{3/2}\nabla_Z(T_eu_i-n)\|
\le C\|\Psi\|.
\tag{31}
$$

The same result holds with all physical scalar child factors included. Each application is on one coarse type; no $3+1$/$2+2$ child-space identification or physical Gram inverse occurs.

## Fully broken rank-four germ

On a regular four-center cone, choose a finite axial cover with all six signed pair gaps at least $c\rho$. Diagonalize that component, retain the exact fermionic gauge action, and flatten

$$
j_e(b)=\prod_{1\le a<b\le4}|(b^a-b^b)_e|^2,\qquad
\sum_ab^a=0.
\tag{32}
$$

The simultaneous line is the product of the six actual pair vacua at their individual root differences. Its frozen charge is their graded sum, annihilates the line, and has normal Hamiltonian gap $c\rho$.

The extra charge calculation of [Three-center channel](three-center-channel.md#simultaneous-normal-line) is rank independent for this fixed finite root set. The normal quadratic bracket, normal derivative, pure-fast cubic term, and slow derivative coefficient have odd fast fermion parity. The Cartan quadratic bracket has zero expectation because every root-plane spatial covariance is symmetric. The remaining mixed cubic contraction reduces pairwise to the trace of a skew Cartan action, which is zero. Distinct-root terms retain zero Gaussian or fermion expectation. The real normalized pair phase has zero Berry covector. Consequently the actual simultaneous lift has

$$
J_4^*Q_{4,\alpha}J_4=D_{C_4,\alpha},\qquad
D_{C_4,\alpha}^2=-\tfrac12\Delta_b,\qquad b\in\mathbb R^{27}.
\tag{33}
$$

Compact radial fast normalization preserves these cancellations. The normal derivative's divergence is the trace of a skew adjoint color action and vanishes, so its Gaussian row has the same bound as its column. With all finite charge components understood,

$$
\begin{aligned}
\|(1-P_4)Q_4J_4v\|
&\le C(\|\rho^{-1}v\|+\|\rho^{-3/2}\nabla_bv\|),\\
\|J_4^*Q_4w\|
&\le C(\|\rho^{-1}w\|+\|\rho^{-3/2}\nabla_bw\|),
\qquad P_4w=0.
\end{aligned}
\tag{34}
$$

All six gaps are fixed positive fractions of $\rho$. The original-eigenstate compact-complement and fast-tail tests therefore give normal discard weight $3/2$ and complete projected source weight $5/2$. After gluing actual axial germs by their common-input comparison, the local coefficient satisfies

$$
(D_{C_4}-q)v=s_4,\qquad
\|v\|_{H^1}+\|\rho^{5/2}s_4\|\le C\|\Psi\|.
\tag{35}
$$

This equation is on a larger regular cone before inserting a genuine cluster cutoff. Its hard normal graph has weight $1$ and its separate fast-tail graph has weight $1/2$.

At zero descendant fast coordinate a nested fully broken section is the same six-root product. Its ancestor section has first parameter derivative $O(\rho^{-1})$, so dependence on the descendant fast variable costs $O(\rho^{-3/2})$ in Gaussian norm. Retained-coordinate displacement is $O(|t|^2/\rho)$ and is paid by the physical derivative norm with weight $-1/2$. Subtracting the actual local canonical equations upgrades this comparison:

$$
\|\rho^{3/2}(v_T-v)\|
+\|\rho^{3/2}\nabla_b(v_T-v)\|
\le C\|\Psi\|.
\tag{36}
$$

This is an actual fully broken comparison on a regular collar, not a statement about unrelated free solutions.

## Common Graf collar

Use the full rank-four construction of [Partition Graf geometry](partition-graf-geometry.md). Its successive advantages and smoothing width can be chosen with

$$
0<\eta\ll e_3\ll e_2\ll1,\qquad
w_2=1+e_2+e_3,\quad w_3=1+e_3,\quad w_4=1,
\tag{37}
$$

and ratios smaller than the stated chain-proof bounds. Choose the coarse scale small enough for the root support separation above. Fix the shared terminal separation $\kappa$ below that coarse scale, keep the source collar $a_0\ll\kappa$, and then choose $\sqrt{e_3}\ll a_0$.

For a persistent pair $A$, write the full commuting coordinate as $(y,Z)$, with $y$ its rank-two Cartan coordinate. On $|y|^2\le c e_3\rho^2$ and external gaps above $\kappa\rho$, the fully broken branch loses to $A|B|C$: its possible $O(|y|^2/\rho^2)$ gain is below $e_3-2\eta$. Another three-block branch loses at least $c\kappa^2\rho^2$ of squared projected radius unless it retains the same pair. A binary partition splitting $A$ has a fixed angle from that three-block center subspace and is excluded by small $e_2$. Every potentially active branch on a buffered smaller region therefore coarsens $A|B|C$.

Exact local flatness gives

$$
F_4(y,Z)=F_A(Z)
\quad\text{throughout that buffered persistent-pair plateau}.
\tag{38}
$$

The restriction $F_A$ is a convex homogeneous cubic on the mass-weighted $2+1+1$ center space. It keeps the actual coarse branch coefficients, rather than replacing them by those of an independently chosen three-center function. On a binary coarse plateau it is exactly an ancestor-center function.

Choose a persistent-child profile $\lambda_A$ whose derivative lies strictly inside (38), where $|Y|\asymp a_f\rho$ with $a_f\asymp\sqrt{e_3}$ sufficiently small. Its physical version uses the full $SU(2)$ radius; its commuting restriction uses $|y|$. After opening that child, the current collar is a fixed regular four-center cone. Apply one common truncation

$$
F_{4,R}=\Phi_R(F_4),\qquad
\Phi_R'(z)=(1+z^{1/3}/R)^{-2},\qquad
A_R=\tfrac12(\nabla F_{4,R}\cdot p+p\cdot\nabla F_{4,R}).
\tag{39}
$$

It preserves (38), all coarse plateaux, and the nonnegative Hessian. On the persistent face $A_R$ is exactly the shared center generator $A_R^Z$ with zero $y$ component. Extend it independently of the full physical $Y$ in the shared product, so $[H_2,A_R^Z]=0$ exactly there.

## Persistent child face

Let the actual shared germ have its complete local source

$$
(Q_2+\Pi_2D_Z-q)n_A=s_A,\qquad \rho^{5/2}s_A\in L^2.
\tag{40}
$$

On the enlarged face collar open the persistent child by its normalized actual pair lift $S_2(y)$. This single child map, in its native phase, satisfies

$$
S_2^*S_2=1,\qquad S_2^*Q_2S_2=D_y,\qquad [S_2,p_Z]=0.
\tag{41}
$$

Apply the forced child multiplier to the localized equation (40). Auxiliary collar commutators retain one global total-radius source power and lie outside the smaller current support. With the scalar chart factors included, it gives

$$
a_en_A=S_2v_{A,e}+w_{A,e}+t_{A,e},
\tag{42}
$$

$$
\begin{gathered}
\rho^{3/2}w_{A,e},\quad \rho Q_2w_{A,e},\quad
\rho\nabla_Zw_{A,e}\in L^2,\\
\rho^{3/2}t_{A,e},\quad \rho^{1/2}Q_2t_{A,e},\quad
\rho^{1/2}\nabla_Zt_{A,e}\in L^2.
\end{gathered}
\tag{43}
$$

These norms are bounded by the actual physical form norm. The retained lift and its current columns have Gaussian decay on the separate tail.

The coefficient $v_{A,e}$ is an actual further extraction of the native shared germs. Equation (36), the scalar second jet (29), and the actual gluing formula imply

$$
\|\rho^{3/2}(v_{A,e}-a_e^Cv)\|
+\|\rho^{3/2}\nabla_{y,Z}(v_{A,e}-a_e^Cv)\|
\le C\|\Psi\|.
\tag{44}
$$

Let $\mathcal J^A_{\lambda,R}[n_A]$ be the complete shared current in [Shared child current, equation (28)](shared-child-current.md#shared-canonical-current), including its child charge and moving-center lower terms. Let $\mathcal J^4_{\lambda,R}[v]$ be the free current of the same field on (38). Their cutoffs have

$$
\|\lambda_A^pS_2-S_2\lambda_A^f\|_f\le C\rho^{-3},
\qquad
\|i[Q_2,\lambda_A^p]S_2-S_2i[D_y,\lambda_A^f]\|_f
\le C\rho^{-5/2}.
\tag{45}
$$

The second is a Clifford-symbol estimate; it retains the term linear in the fast coordinate and the orbit-radial cancellation. Combining it with $A_R^Z$ produces current-column error

$$
O(\rho^{-1/2})\nabla_Z+O(\rho^{-3/2}).
\tag{46}
$$

The leading normal pairing vanishes by $S_2^*(Q_2S_2-S_2D_y)=0$. Remaining pure-lift terms use (46) and the ordinary free graph. Lift/normal, normal/normal, and tail/tail terms use the distinct graph weights (43); lift/tail terms use Gaussian separation. Equation (44) then changes the coefficient to the common actual free germ. Therefore

$$
\boxed{
|\mathcal J^A_{\lambda_A,R}[n_A]
-\mathcal J^4_{\lambda_A,R}[v]|
\le C\|\Psi\|^2,
}
\tag{47}
$$

uniformly in $R$. This supplies the missing genuine $|Y|\asymp a_f\rho$ face comparison. Neither side is separately declared finite from ordinary graph norms.

On a coarse plateau the native child lift is independent of the ancestor center, but has compressed charge $M_0+W$ and normal column $\mathcal R=M_iS-S(M_0+W)$. Its current comparison keeps

$$
2\operatorname{Re}\langle Wv,C_fv\rangle,\qquad
S^*\mathcal R=0.
\tag{48}
$$

The first term is bounded by the actual $W=O(\delta_Y/\rho^3+\rho^{-4})$, the weighted physical curvature norm, and the ordinary center graph. The full scalar defect graph (31) completes the comparison with actual $u_i$. This also holds for a full moving physical scalar cutoff: (29) and its fast derivative give the same scalar and Clifford mismatch orders as (45).

The full joint lift is never commuted through $A_R^Z$. It instead has

$$
p_{Z_j}S_T=S_T(p_{Z_j}+\mathcal B_j)-i\mathcal N_j,
\qquad \mathcal N_j=O(\rho^{-1}),
\tag{49}
$$

so $a_R\mathcal N_j$ can have size $\rho$. Its Berry and normal columns remain in the actual local equations and coefficient comparison. Only a single native child map has the exact center commutation used above. A resliced shared charge likewise keeps its $O(\rho^{-3})$ principal correction, paid by the physical derivative weight $-1/2$.

## Moving scalar sum

The full physical scalar chart factors can depend on both child and center variables. For a real quadratic partition $\sum_ea_e^2=1$ with $\sum_e|da_e|^2\le C\rho^{-2}$, linear derivative cross terms cancel, but quadratic terms in a first-derivative current remain.

For the center part this remainder is exactly

$$
2\int\vartheta\sum_e
(a_R\cdot\nabla_Za_e)(\nabla_Z\vartheta\cdot\nabla_Za_e)|n|^2.
\tag{50}
$$

The child part contains the corresponding products of $[Q_2,a_e]$, $[A_R,a_e]$, and $i[Q_2,\vartheta]$. The bounds $|a_R|\le C\rho^2$, $|d\vartheta|\le C/\rho$, and the squared derivative budget give $C\int\rho^{-1}|n|^2$. The lower scalar terms sum exactly. Thus the appropriate full-scalar assertion is

$$
\left|\sum_e\mathcal J_{\vartheta,R}[a_en]
-\mathcal J_{\vartheta,R}[n]\right|
\le C\int\rho^{-1}|n|^2.
\tag{51}
$$

For native child factors independent of the active center these terms vanish, recovering the earlier exact sum. In the full assembly use (51), not an exact current identity for arbitrary moving factors. Its squared budgets also bound the finite errors in coefficient-weighted positive forms and sum the continuous root labels without a cardinality factor.

## Assembly and remaining coarse term

Choose a buffered scalar cover from the nested geometry. Use actual $u_i$ on a narrow binary coarse cone, actual $n_A$ outside its deep interior where one close pair is unresolved, and actual $v$ on the fully regular part. Every coarse transition is on its ancestor-center plateau, with physical child radius a fixed fraction of the ancestor radius. A rank-three child there is either in a shared collar or a fully regular child collar. A $2+2$ transition has at least one child radius of that size and is refined similarly. All child angular factors and their actual gates are retained.

Two different persistent-pair shared collars cannot overlap outside the coarse cones when both pair radii are at most $a_0\rho$ and terminal gaps exceed $\kappa\rho$, with $a_0\ll\kappa$. Two disjoint small pairs lie instead in the $2+2$ coarse region, while two overlapping small pairs lie in a $3+1$ coarse region. The active-chain property gives the same organization for commuting restrictions. Changing the persistent pair therefore passes through its actual coarse product or the common fully broken region.

Take smooth quadratic cutoffs subordinate to this cover. Locally on a shared face their restrictions are $\lambda_A$ and its complement; locally on a coarse face they are the coarse profile and the shared/free complement. Their full physical versions differ from the restrictions by (29). For one common germ and the same field on its locally flat product,

$$
\sum_j\vartheta_jA_R\vartheta_j=A_R,\qquad
\sum_j\mathcal J_{\vartheta_j,R}[n]=0.
\tag{52}
$$

Apply this only after the actual current changes (31), (36), (47), and (48). Moving chart factors contribute (51); fixed inner boundaries have bounded-radius form cost. Every persistent-child interface current then cancels up to $C\|\Psi\|^2$, including its charge part and moving-center lower terms. There is no identification of arbitrary child-space operators in this step.

The coarse interior remains. Let $\mathcal E_{i,R}$ be its nonnegative center Hessian form and keep its exact complete source pairing

$$
\mathcal S_{i,R}=
2\operatorname{Im}\left\langle
\bigl(2q\theta_iA_R^{c_i}\theta_i+
[D_i,\theta_iA_R^{c_i}\theta_i]\bigr)u_i,f_i
\right\rangle.
\tag{53}
$$

Here $f_i$ is (14) or (22), with every other-type row and geometric correction. It is finite for each fixed $R$ on the ordinary product-charge graph. The global one-power source does not provide a uniform bound in $R$ for (53).

Let $\mathcal E_{{\rm out},R}$ be the sum of the shared and fully broken positive forms. Their local complete sources have weight $5/2$. The matrix inequality $a_R\otimes a_R\le C\rho^3D^2F_{4,R}$ bounds their source pairings by $C\|\Psi\|\mathcal E_{{\rm out},R}^{1/2}+C\|\Psi\|^2$. Add all exact charge-source identities before estimating the currents; the pairing of a source with its self-adjoint observable image cancels as real. No source derivative is taken. Equations (47), (51), and (52) give

$$
\boxed{
\mathcal E_{{\rm out},R}+\sum_i\mathcal E_{i,R}
\le C\|\Psi\|\mathcal E_{{\rm out},R}^{1/2}
+C\|\Psi\|^2+\sum_i|\mathcal S_{i,R}|.
}
\tag{54}
$$

There is no persistent-pair face term left in (54). This is the actual scalar/Gram assembly result, with constants at fixed rank four, fixed collars, and a fixed bounded parent-energy interval. It is not yet a uniform bound on the whole positive form.

The finite positive $SU(3)$ point portions have (19)--(20), and their moving cutoffs have (6)--(8), so they require no Schwartz premise at the coarse interface. The deep reduced continuous $SU(3)$ portion still lacks a proved strong unprojected source and a proved smoothing family of the required strength. Rank-three point decay does not supply that family. A full first-moment proof must also complete the spectral treatment of retained deep $2+2$ product thresholds; it is not inferred from (52).

Thus (18)--(20) give an actual fixed positive rank-three point-child propagation theorem, and (47), (54) close the shared-face representation and scalar-current assembly. Further control of the displayed coarse source and continuous propagation is required before taking the radial limit to conclude a full $SU(4)$ moment. No rank-uniform or finite-mass accumulation conclusion follows here.
