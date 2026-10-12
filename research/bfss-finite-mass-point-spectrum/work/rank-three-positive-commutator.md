# Rank-three positive commutator

## Result

This twenty-first-batch derivation proves the positivity part of the actual physical $SU(3)$ Mourre construction. It uses the ordinary spectral-vector graph estimates and the self-adjoint observable of [Rank-three conjugate operator](rank-three-conjugate.md), the accepted degree-two [Graf geometry](partition-graf-geometry.md#convex-truncation), and the strict fixed-child commutator of [Rank-three continuum](rank-three-continuum.md#fixed-child-conjugate-operator). These inputs are not independently reviewed here.

Write $h=H_2$ and define the positive child point threshold set by

$$
\mathcal T_2=\sigma_{\mathrm{pp}}(h)\cap(0,\infty).
\tag{1}
$$

Its intersection with every compact positive interval is finite, with finite total multiplicity, by the accepted rank-two theorem. A zero child mode is part of the low-child sector below; it is not an excluded positive threshold. For each compact interval $I\Subset(0,\infty)\setminus\mathcal T_2$, the actual patched observable $A$ can be chosen so that its bounded first-commutator form $C_A=i[H_3,A]$ satisfies

$$
\boxed{\quad E_I(H_3)C_AE_I(H_3)
\ \ge\ c_I E_I(H_3)+E_I(H_3)K_IE_I(H_3),
\qquad c_I>0,\quad K_I=K_I^*\text{ compact}.\quad}
\tag{2}
$$

After removing the true finite parent point space in a larger compact positive interval, every energy in $I$ has a smaller interval on which the reduced commutator is strictly positive. The construction of the self-adjoint reduced observable uses the already proved actual parent point moment. This does not exclude a parent eigenvalue or prove a strict estimate on the whole original interval merely by taking a finite cover. Regularity of the principal commutator, and hence the separate $C^{1,1}$ requirement for a limiting-absorption theorem, is investigated in [Rank-three commutator](rank-three-commutator.md), not inferred here from compactness. In particular, the original physical outer filter in the center generator can create child-energy-dependent center velocities. The final section proves the same positivity result for the center-momentum-cutoff repair being investigated there, using separate broad construction and narrow test filters.

All constants are at fixed rank, fixed energy window and fixed conic geometry. No bound uniform in rank or at a child threshold is asserted.

## Actual coefficient and cutoff

Put $Q=Q_3$, $H=Q^2$, $\rho=\langle r\rangle$, and choose a real physical filter $\Phi=\phi(H)$, with $\phi=1$ on a neighborhood of $I$. Choose a real $\psi\in C_c^\infty((0,\infty))$ equal to one near $\operatorname{supp}\phi$, and numbers $0<a<b$ such that

$$
\operatorname{supp}\psi\subset[a,b]
\Subset(0,\infty)\setminus\mathcal T_2.
\tag{3}
$$

There is room for both choices because $I$ is compact and the positive child point set is locally finite. For a disconnected compact set the argument is applied to its finitely many component neighborhoods; the assertion above is stated for an interval.

For each close-pair grouping use the actual scalar-collapsed extraction $U_i=\mathsf V_i^*\mathcal T_{f,i}$ and the canonical product charge

$$
D_i=Q_2+\Pi_2D_{c_i},\qquad
D_i^2=h+K_{c_i},\qquad K_{c_i}=-\tfrac12\Delta_{c_i}.
\tag{4}
$$

Here $\Pi_2$ is child fermion parity, not a spectral projection. The direct regular Cartan extraction is $T_C$, with free Hamiltonian $K_C=D_C^2=-\tfrac12\Delta_C$. Auxiliary chart gates and smooth zero extensions are retained. None of these maps is replaced by a unitary identification of the physical Hilbert space with a product space.

Let $g=F^{2/3}$ be the degree-two Graf function, smoothly continued through a fixed bounded region. Its exterior Hessian is nonnegative, controls the center directions in each pair cone, and controls every direction outside a slightly larger internally degenerate cone. Its fourth derivatives are $O(\rho^{-2})$. The near/free current partition is the accepted one: the genuine physical near cutoff $\theta_i^p$ and its free counterpart $\theta_i^f$ lie inside the exact internally flat plateau, and

$$
(\theta_i^f)^2+\chi^2=1
\tag{5}
$$

on the relevant single-pair collar. Distinct sufficiently narrow pair cones are disjoint at large radius.

Take an additional genuine near cutoff $\zeta_i$ equal to one on every internally degenerate Graf region, with its derivative supported strictly inside a full-Hessian regular collar. For the fixed geometry of [Coupled channel propagation](coupled-channel-propagation.md#center-kinetic-and-neck-mass), one may take $\zeta_i=1$ for $r_x/(\delta\langle c_i\rangle)\le1/2$ and $\zeta_i=0$ for that ratio at least $1$, after enlarging the available regular collars. The internally flat current partition is much narrower. Choose a regular cutoff $\tau$ equal to zero inside ratio $1/4$ and equal to one outside ratio $1/2$ in every pair cone. The support of $\tau$ has full Graf Hessian, and the regions where $\zeta_i=1$ and $\tau=1$ overlap. Core modifications are included in compact remainders.

Fix the strict physical child observable

$$
A_2=A_{2,d}+B,
\qquad A_{2,d}=F_2J_2a_bT_2F_2,
\qquad a_b=\tfrac12(b\cdot p_b+p_b\cdot b),
\tag{6}
$$

where $F_2=f(h)(1-P_{2,*})$, $P_{2,*}$ is the true finite child point projection in a larger fixed positive window, and $B$ is the fixed bounded escape correction. Both pieces are even under child fermion parity. The accepted construction gives a bounded self-adjoint commutator $C_2=i[h,A_2]$ and the strict child estimate specified below. The escape correction has $Q_2B$ and $BQ_2$ bounded. These are fixed-filter properties, not spatial moment estimates for $B$.

The observable used here is exactly

$$
A=\Phi\left[
\sum_i U_i^*\theta_i^p A_{c_i}\theta_i^pU_i
+T_C^*\chi A_g\chi T_C
+\epsilon\sum_iU_i^*\zeta_i A_2\zeta_iU_i
\right]\Phi.
\tag{7}
$$

The center vector field in $A_{c_i}$ is the restriction of $\nabla g$ on the internally flat plateau; $A_g$ is the corresponding free Cartan generator. Equation (7), with its physical outer filter, is the self-adjoint operator of [Rank-three conjugate operator, (19)--(22)](rank-three-conjugate.md#patched-self-adjoint-observable). The small fixed number $\epsilon>0$ will be chosen after the collar-current bound.

## Compact form comparison

All assertions of compactness below are on the physical input space after the displayed outer energy filters. Three ordinary graph facts from the preceding construction are used repeatedly:

$$
\begin{aligned}
W\Phi &:L^2_s\longrightarrow\mathcal X_{s+1/2},\\
\xi Z_i\Phi &:L^2_s\longrightarrow\mathcal X^{\mathrm{prod}}_{s+1/2},\\
\xi(T_n-T_C)\Phi &:L^2_s\longrightarrow H^1_{s+3/2},
\end{aligned}
\qquad s=0,-\delta_0,\quad 0<\delta_0\le\tfrac12.
\tag{8}
$$

The first is the full physical reconstruction defect, the second the actual scalar compatibility defect, and the third the actual common-cutoff nested/direct comparison. The graph contains both the child charge and center derivative. All-form intrinsic charge rows and the actual scalar and Gaussian second-jet errors are retained. In particular, the assertions in (8) apply to ordinary filtered vectors, not only to eigenvectors.

A bounded graph pairing in which one factor has the half-weight gain of (8) is compact. Indeed its exterior operator norm tends to zero by the weighted estimates at $s=0,-\delta_0$, including both orientations of the pairing; its bounded-radius part is compact by local ellipticity of the physical charge and local compactness of its energy-filtered graph. The same argument applies to a decaying coefficient multiplying two ordinary graph factors. Smooth spatial truncation followed by the elliptic estimate for $Q^2\Phi$ gives the required local compactness also when a first graph component occurs. The full one-sided operator estimate in [Rank-three conjugate operator, (29)--(32)](rank-three-conjugate.md#degree-two-current-matching) explicitly includes mixed bounded-radius/exterior blocks. A tail bound for only a diagonal quadratic form is not substituted for that estimate.

The actual product-energy comparison is

$$
\begin{aligned}
(1-\psi(h+K_{c_i}))\zeta_iU_i\Phi
&:\ L^2\longrightarrow\mathcal X^{\mathrm{prod}},\\
(1-\psi(K_C))\tau T_C\Phi
&:\ L^2\longrightarrow H^1,
\end{aligned}
\quad\text{compact}.
\tag{9}
$$

For the first line, the genuine extraction has row $E_i=D_iU_i-U_iQ$ of weight one, and the cutoff adds the retained row $[D_i,\zeta_i]U_i$. The Duhamel comparison and its charge graph identity give (9), exactly as in [Rank-three conjugate operator, (13)--(18)](rank-three-conjugate.md#actual-product-energy-filter). The second line uses the same argument for the direct regular charge and $[D_C,\tau]T_C$. An enlarged collar handles nonlocal filter leakage: on a radius-$R$ annulus the separated supports are a distance at least $cR$ apart, so finite propagation and the Schwartz Fourier tail give arbitrary inverse powers of $R$. No spectral filter is presumed to preserve a cone.

## Physical capture

For $u_i=U_i\Phi v$ and $v_C=T_C\Phi v$, define the actual capture map

$$
Zv=\bigl((\zeta_i u_i)_i,\tau v_C\bigr).
\tag{10}
$$

There exist a bounded synthesis map $L$ and a compact physical remainder $R$ such that

$$
\Phi=LZ+R.
\tag{11}
$$

Here is the reconstruction behind (11). Insert a smooth physical scalar partition with near support where the enlarged $\zeta_i$ is one and regular support where the enlarged $\tau$ is one; use the overlap just described. In each near piece insert the actual complete analysis/synthesis identity $1=\mathcal S\mathcal T+W$, and then the exact coefficient decomposition
$\mathcal T_{f,i}=\mathsf V_iU_i+Z_i$. Synthesis of the first term is bounded, using only the scalar identity $\mathsf V_i^*\mathsf V_i=1$. The complete physical discard and scalar defect are compact by (8). On each complementary regular piece use the actual direct Gaussian analysis and synthesis; its ordinary filtered normal discard has the accepted half-weight bound. Reexpressing a root regular piece as the direct germ adds the nested/direct graph difference in (8).

Physical ratio cutoffs and their commuting restrictions are not identical. Their difference on the retained fast line is the Gaussian second-jet error; the normal Clifford term and the fast tail remain in their respective ordinary graph remainders. Those terms have a positive radial gain. Auxiliary partition and chart commutators cost $O(\rho^{-1})$ and are compact at fixed energy. Finally the bounded-radius piece is compact by physical local ellipticity. This accounts for the complete reconstruction discard, scalar compatibility defect, direct normal discard, nested/direct difference, cutoff second jet, fast tail, auxiliary gate term, and core piece. The bounded map $L$ consists of the actual localized synthesis columns. It requires no inverse Gram operator and no identity $\mathcal T^*\mathcal T=1$.

Taking norms in (11) yields the operator-form inequality

$$
\boxed{\quad
\Phi^2\le C_{\mathrm{cap}}Z^*Z+K_{\mathrm{cap}},
\qquad C_{\mathrm{cap}}=2\|L\|^2,
\quad K_{\mathrm{cap}}=2R^*R\text{ compact}.
\quad}
\tag{12}
$$

A harmless increase makes $C_{\mathrm{cap}}>0$. Thus the capture is for actual physical spectral vectors, including all physical and scalar remainders.

## Graf kinetic form

The near center and free Cartan commutators in (7) have the retained principal form

$$
\mathcal G[v]=
\sum_i\int (\theta_i^p)^2
\langle\nabla_{c_i}u_i,\nabla^2_{c_i}g\,\nabla_{c_i}u_i\rangle
+\int\chi^2\langle\nabla_Cv_C,\nabla_C^2g\,\nabla_Cv_C\rangle.
\tag{13}
$$

It is a bounded nonnegative form on the physical filtered input, apart from an optional compact core modification. The scalar $-\Delta^2g/4$ term is compact. In the free representation, the complete differential cutoff currents cancel exactly by (5). The actual comparison of these currents has the half-weight graph factorization of (8), so it is compact. In particular the leading degree-two neck current is used in its exact cancellation; it is not falsely declared decaying before the comparison.

Choose a smooth buffer $\beta_i$ for the support of $d\zeta_i$, with support still in a full-Hessian region. Express the actual nested free child/center coefficient as $v_i(b,c_i)$ there, using the common enlarged collar. Define

$$
\begin{aligned}
\mathcal P[v]&=
\sum_i\langle\zeta_i u_i,K_{c_i}\zeta_i u_i\rangle
+\langle\tau v_C,K_C\tau v_C\rangle,\\
\mathcal N[v]&=
\sum_i\int\beta_i^2\bigl(|\nabla_bv_i|^2+|\nabla_{c_i}v_i|^2\bigr).
\end{aligned}
\tag{14}
$$

There are $\gamma>0$ and a compact self-adjoint $K_G$ such that

$$
\mathcal G\ \ge\ \gamma(\mathcal P+\mathcal N)+K_G.
\tag{15}
$$

In the narrow near plateau, the center Hessian controls $\nabla_{c_i}u_i$. In the remainder of the enlarged near region, the scalar Parseval identity and actual nested/direct graph comparison transfer that center derivative to the free coefficient. The same cone still has positive center Hessian even where its full Hessian degenerates. Equation (5) leaves no gap between these two contributions. Outside that degenerate cone the full Hessian controls all derivatives, including the entire support of $\beta_i$ and $\tau$. Cutoff derivatives in $\nabla(\zeta_i u_i)$ and $\nabla(\tau v_C)$ have coefficient $O(\rho^{-1})$ and produce compact terms. Every comparison of differentiated actual coefficients uses the ordinary half-weight graph in (8). This is the degree-two, filtered-vector version of the geometric center/neck argument; it does not use an eigenstate equation.

## Additional child cutoff current

The child term in (7) contributes $\epsilon\sum_i\langle\zeta_i u_i,C_2\zeta_i u_i\rangle$ plus its genuine cutoff current. The latter is not absent, because $\zeta_i$ depends on both the child radius and the center radius. We prove

$$
\boxed{\quad
|\mathcal J_{\zeta,d}[v]|
\le C_\zeta\mathcal N[v]+\langle v,K_\zeta v\rangle,
\qquad K_\zeta\ge0\text{ compact},
\quad}
\tag{16}
$$

for the dilation part of the child observable. The fixed bounded escape part of its cutoff current is compact.

### Free dilation calculation

Work first in one enlarged regular product collar, with $K_b=-\Delta_b/2$, $F_0=f(K_b)$, $m(\xi)=f(|\xi|^2/2)^2$, and $z=(b,c)$. After the actual-to-free comparison below, the relevant filtered dilation is

$$
F_0a_bF_0=\operatorname{Op}^{\mathrm W}\bigl(m(\xi)b\cdot\xi\bigr).
\tag{17}
$$

This identity is exact: the symbol is linear in $b$, and the two first-order terms from left and right multiplication by $f$ cancel. Its kernel in $b,b'$ is $(b+b')\cdot k(b-b')/2$, with $k$ Schwartz. In the kernel of $\zeta F_0a_bF_0\zeta$, put $B=(b+b')/2$ and $s=b-b'$. The exact symmetric product has expansion

$$
\zeta(B+s/2,c)\zeta(B-s/2,c)
=\zeta(B,c)^2+O\bigl(|s|^2\langle z\rangle^{-2}\bigr).
\tag{18}
$$

The first derivative cancels. On comparable-radius pieces, differentiation gives the corresponding symbol bounds; on noncomparable pieces the Schwartz kernel gives arbitrary decay. Thus

$$
\zeta F_0a_bF_0\zeta
=\operatorname{Op}^{\mathrm W}\bigl(\zeta^2m\,b\cdot\xi\bigr)+R_1,
\qquad
\partial_z^\alpha R_1=O_{\mathrm{sym}}(\langle z\rangle^{-1-|\alpha|}),
\tag{19}
$$

with rapid decay in $\xi$. The Hamiltonian $K_b+K_c$ has a quadratic constant-coefficient symbol, so its Weyl commutator with any symbol is exactly its first Poisson bracket. Consequently $i[K_b+K_c,R_1]$ has coefficient order $\langle z\rangle^{-2}(1+|\eta|)$, where $\eta$ is center momentum. It is compact after the product-energy localization (9). This step avoids multiplying a merely $O(\rho^{-1})$ filter commutator by an unbounded dilation and calling the result small.

Subtracting the retained term $\zeta i[K_b,F_0a_bF_0]\zeta$ leaves, up to the same compact class, the Weyl symbol

$$
j_\zeta(z,\xi,\eta)
=2\zeta m(\xi)(b\cdot\xi)
\bigl(\nabla_b\zeta\cdot\xi+\nabla_c\zeta\cdot\eta\bigr).
\tag{20}
$$

For $\zeta=\zeta_0(s)$, $s=|b|/(\delta\langle c\rangle)$, this is explicitly

$$
j_\zeta
=2\zeta\zeta_0'(s)s\,m(\xi)
\left[\xi_r^2-\delta s\,\xi_r\nabla_c\langle c\rangle\cdot\eta\right],
\qquad \xi_r=\widehat b\cdot\xi.
\tag{21}
$$

Both terms are bounded in absolute quadratic-form value by the full kinetic form on a slightly enlarged neck, modulo a compact term. One way to make this estimate directly is to place derivatives on the two arguments of the Schwartz kernel representing the factor $m$, apply Cauchy--Schwarz to the $\xi_r\eta$ term, and insert the buffer $\beta_i$ on both sides. Commuting a buffer or a derivative through a coefficient costs $O(\rho^{-1})$; the separated-collar remainder is rapidly decaying. The boundedness of $m$ then gives

$$
|q_{\operatorname{Op}^{\mathrm W}(j_\zeta)}[w]|
\le C_\zeta\int\beta_i^2
\bigl(|\nabla_bw|^2+|\nabla_cw|^2\bigr)
+q_{K_i}[w]
\tag{22}
$$

after the fixed product filter, with a compact positive remainder when pulled back to the physical input. This is a quadratic derivative estimate, not a bound by an unweighted neck mass with an order-one coefficient.

### Actual-to-free comparison

Apply (9) first, so that the input has a bounded ordinary product graph modulo a compact graph error. For the actual rank-two extraction on the collar, retain

$$
\Delta_F=T_2F_2-F_0T_2,
\qquad
D_b\Delta_F
=\Delta_FQ_2+E_2F_2-F_0E_2,
\tag{23}
$$

including the finite Schwartz point subtraction in $F_2$. The accepted actual charge row gives $\Delta_F$ and its free charge graph a $3/2$ weight. The physical child discard $W_2F_2$ has its half-weight child charge graph. Center derivatives commute with these fixed child maps. The finite point subtraction has arbitrarily strong child spatial decay, hence arbitrary center decay on this linear collar. Nonlocal filter tails use separated collars before any spatial restriction.

In a cutoff current, $a_b$ occurs paired with a derivative of $\zeta$. Keep $\rho^{-1}a_b$ as a bounded first-derivative graph map and $\rho i[D_i,\zeta]$ as a bounded coefficient. Alternatively, an unbalanced $a_b\Delta_F$ loses only one radial power and retains a half-weight gain. The scalar cutoff difference between $r_x$ and $|b|$ and the fast-normal Clifford symbol discrepancy are exactly those of [Rank-three conjugate operator, (26)--(28)](rank-three-conjugate.md#degree-two-current-matching); they have stronger gains. Finally use the common-cutoff nested/direct graph identity (8).

Expanding the two current arguments therefore makes every actual/free difference a bounded graph pairing with one matched graph vector and one defect gaining at least a half weight. Both weighted shifts in (8) apply. These differences are compact by the criterion preceding (9). This proves (16) for the actual dilation term, including its center cutoff derivative. No assumption that $F_2$ preserves the near cone is used.

### Fixed bounded escape correction

Let $D=D_i$, $d_\zeta=i[D,\zeta]$, and use evenness of $B$ to identify its uncut product commutator with $i[h,B]$. The exact cutoff-current form is

$$
\begin{aligned}
q_{i[D^2,\zeta B\zeta]-\zeta i[D^2,B]\zeta}[u]
={}&2\operatorname{Re}\langle d_\zeta u,DB\zeta u\rangle\\
&+2\operatorname{Re}\langle d_\zeta Du,B\zeta u\rangle.
\end{aligned}
\tag{24}
$$

The identity follows by expanding the charge commutator on a smooth product core, with the inner product conjugate linear in its first argument. Its useful structure is that the left factors contain $d_\zeta$ and the right factors contain only $B$, $Q_2B$, and a center derivative. Since $B$ commutes with center differentiation, those right factors are bounded by the ordinary product graph. The coefficient $d_\zeta$ is $O(\rho^{-1})$ on the total-radius neck. After (9), both $d_\zeta u$ and $d_\zeta Du$ are compact maps on the physical input. Thus (24) is compact. Neither a spatial moment for $B$ nor an estimate for $[B,\zeta]$ is needed.

The actual extraction defects against $\zeta B\zeta$ are compact as well: the bounded graph property of $B$ handles the charge pairing, and the intrinsic row has positive radial gain on the support of $\zeta$. For $A_{2,d}$ that row loses one power against the dilation and still has a half-weight gain. These are part of the same compact comparison class, rather than extra unaccounted product-to-physical errors.

## Principal positive form

Combining the exact near/free current cancellation, actual row comparisons, and the additional child cutoff calculation gives

$$
C_A
=\mathcal G
+\epsilon\sum_i(\zeta_iU_i\Phi)^*C_2(\zeta_iU_i\Phi)
+\epsilon\mathcal J_{\zeta,d}+K_0,
\qquad K_0=K_0^*\text{ compact}.
\tag{25}
$$

This is an equality of bounded forms, initially obtained on the common physical core and then extended through the ordinary graph estimates. The bounded escape current is already included in $K_0$. The scalar fourth derivative of $g$, core term, all physical charge rows, fast and scalar defects, and filter and auxiliary-collar errors are also included there with the compactness just proved. The physical outer filter commutes with $H$, so it creates no additional first-commutator term.

Choose $\epsilon$ so small that $\epsilon C_\zeta\le\gamma/2$. Equations (15)--(16) imply, for some compact self-adjoint $K_1$,

$$
C_A\ge
\gamma\sum_i\langle\zeta_i u_i,K_{c_i}\zeta_i u_i\rangle
+\gamma\langle\tau v_C,K_C\tau v_C\rangle
+\epsilon\sum_i\langle\zeta_i u_i,C_2\zeta_i u_i\rangle
+K_1.
\tag{26}
$$

The unused nonnegative half of the neck kinetic form is discarded only after the cutoff current is absorbed. Its coefficient may be very small; no quantitative rank control is claimed.

## Child spectral division

Let $\eta=a/4$ and choose $U>b$. Construct $A_2$ for the fixed target child interval $[\eta,U]$, with the finite point projection $P_{2,*}$ on a slightly larger positive interval. Define

$$
P_m=E_{[\eta,U]}(h)(1-P_{2,*}),
\qquad P_b=1-P_m.
\tag{27}
$$

The accepted strict child estimate supplies

$$
P_mC_2P_m\ge c_2P_m,\qquad c_2>0,
\qquad M=\|C_2\|<\infty.
\tag{28}
$$

No commutation of $C_2$ with $P_m$ is required. Expanding a vector into its two orthogonal components and using Young's inequality gives the global bounded-operator inequality

$$
C_2\ge\frac{c_2}{2}P_m-C_bP_b,
\qquad C_b=M+\frac{2M^2}{c_2}.
\tag{29}
$$

On the spectral support of $\psi(h+K_c)$, child energies above $U$ are absent. The bad sector there consists only of child energies below $\eta$, including zero, and the finitely many positive child point eigenspaces in $[\eta,U]$. Define

$$
d_*=
\min\left\{a-\eta,
\operatorname{dist}\bigl(\operatorname{supp}\psi,
\mathcal T_2\cap[\eta,U]\bigr)\right\}>0,
\tag{30}
$$

with the second quantity omitted if the finite set is empty. The joint spectral theorem for $h$ and $K_c$ gives

$$
K_c\ge d_*P_b
\quad\text{on the range of }\psi(h+K_c).
\tag{31}
$$

For a low child energy, $K_c\ge a-\eta$. For a retained child eigenvalue $\lambda$, a nonzero product component has total energy $E=\lambda+K_c\in\operatorname{supp}\psi$. Hence either it is absent because $\lambda>E$, or $K_c=E-\lambda\ge d_*$. This is where avoiding the positive child point thresholds is used; proximity of continuous child energy to the total energy is handled by (28), not by a center-energy gap.

Decrease the already chosen $\epsilon>0$ further so that

$$
\epsilon C_b\le\frac{\gamma d_*}{2},
\qquad
c_{\mathrm{near}}=
\min\left\{\frac{\epsilon c_2}{2},\frac{\gamma d_*}{2}\right\}>0.
\tag{32}
$$

Equations (29)--(31) yield the strict canonical product estimate

$$
\gamma\langle w,K_cw\rangle
+\epsilon\langle w,C_2w\rangle
\ge c_{\mathrm{near}}\|w\|^2,
\qquad w\in\operatorname{Ran}\psi(h+K_c).
\tag{33}
$$

For the actual vector $\zeta_i u_i$, equation (9) makes its difference from $\psi(h+K_{c_i})\zeta_i u_i$ compact in the product graph. The center form in (33) is continuous in that graph and $C_2$ is bounded. Therefore (33) transfers to the actual near vector modulo a compact form. Likewise the second line of (9) and $K_C\ge a$ on the support of $\psi(K_C)$ give

$$
\gamma\langle\tau v_C,K_C\tau v_C\rangle
\ge\gamma a\|\tau v_C\|^2
+q_{K_f}[v],
\qquad K_f=K_f^*\text{ compact}.
\tag{34}
$$

Thus (26), (33), and (34) imply

$$
C_A\ge c_0Z^*Z+K_2,
\qquad
c_0=\min\{c_{\mathrm{near}},\gamma a\}>0,
\quad K_2=K_2^*\text{ compact}.
\tag{35}
$$

Using the actual capture inequality (12) finally gives

$$
C_A\ge\frac{c_0}{C_{\mathrm{cap}}}\Phi^2+K_3,
\qquad K_3=K_3^*\text{ compact}.
\tag{36}
$$

Since $\Phi=1$ on $E_I(H)$, this proves (2).

## Actual parent point removal

Choose a compact positive buffer containing a neighborhood of $I$, and let $P$ be the true finite parent point projection in that buffer. The accepted [Rank-three point decay](rank-three-point-decay.md) gives $P:L^2\to D(\rho)$; in fact the available moments are stronger than needed here. The actual self-adjoint $A$ obeys $\|Au\|\le C\|\rho u\|$ on that domain. Consequently $AP$ and the extension of $PA$ are bounded finite-rank operators. With $\Pi=1-P$,

$$
A_{\mathrm{red}}=\Pi A\Pi
=A-PA-AP+PAP
\tag{37}
$$

is self-adjoint on $D(A)$ and reduces $\Pi L^2$, exactly as in [Rank-three conjugate operator, (33)](rank-three-conjugate.md#actual-point-removal). Because $P$ commutes with $H$, its first commutator on the reduced physical space is exactly $\Pi C_A\Pi$. Compressing (2) therefore yields

$$
\Pi E_I C_AE_I\Pi
\ge c_I\Pi E_I+\Pi E_IK_IE_I\Pi.
\tag{38}
$$

For each $\lambda\in I$, there is no remaining atom at $\lambda$ on $\Pi L^2$, whether or not $\lambda$ was an eigenvalue before removal. Hence

$$
\Pi E_{(\lambda-t,\lambda+t)}(H)\longrightarrow0
\quad\text{strongly as }t\downarrow0.
\tag{39}
$$

Compactness of $K_I$ implies that its two-sided compression by these projections tends to zero in operator norm. Applying the slightly enlarged version of (2) at an endpoint of $I$ if needed, choose $t_\lambda>0$ with that norm at most $c_I/2$. Then

$$
\boxed{\quad
E_{J_\lambda}(H|_{\Pi L^2})\,
i[H|_{\Pi L^2},A_{\mathrm{red}}|_{\Pi L^2}]\,
E_{J_\lambda}(H|_{\Pi L^2})
\ge\frac{c_I}{2}E_{J_\lambda}(H|_{\Pi L^2}),
\quad J_\lambda=(\lambda-t_\lambda,\lambda+t_\lambda).
\quad}
\tag{40}
$$

A finite subcover of the compact interval gives finitely many such local estimates, with a common positive numerical lower constant after taking their minimum. It does not by itself remove the cross-energy terms needed for a strict estimate on the union as one spectral projection. This local strict form is the positivity input for local reduced Mourre theory; the required commutator regularity must still be supplied independently for the chosen observable.

The argument has used no rank-three limiting-absorption or sojourn estimate to construct the escape correction: that correction belongs to the fixed rank-two problem. The parent input remains the actual physical filtered space throughout.

## Center-momentum-cutoff repair

The regularity construction changes (7) by putting a compact center-momentum filter around the added child observable. This section proves that the positivity conclusion survives that change. It is essential to distinguish the construction filter from the test filter.

Let $\Phi_1=\phi_1(H)$ be the narrow filter used above: $\phi_1=1$ near $I$, and $\operatorname{supp}\phi_1$ lies inside the neighborhood on which the nonthreshold $\psi$ of (3) is one. Choose a real $\kappa\in C_c^\infty(\mathbb R)$ equal to one on $[0,b+\varepsilon_b]$, with $\varepsilon_b>0$. The fixed child observable $A_2$ has a compact positive spectral band on both sides, from its dilation and escape filters. Choose a broad real $\phi_0\in C_c^\infty((0,\infty))$ equal to one on a neighborhood of the sum of this child band and the nonnegative part of $\operatorname{supp}\kappa$, and also equal to one near $\operatorname{supp}\phi_1$. Thus

$$
\Phi_0=\phi_0(H),\qquad \Phi_0\Phi_1=\Phi_1.
\tag{41}
$$

The broad support is allowed to cross positive child point thresholds. Only $\Phi_1$ and the auxiliary product comparison filter $\psi$ are required to avoid those thresholds. The repaired physical observable is

$$
A_\kappa=\Phi_0\left[
\sum_iU_i^*\theta_i^pA_{c_i}\theta_i^pU_i
+T_C^*\chi A_g\chi T_C
+\epsilon\sum_iU_i^*\zeta_i\kappa(K_{c_i})A_2
\kappa(K_{c_i})\zeta_iU_i
\right]\Phi_0.
\tag{42}
$$

This is the exact repaired candidate. The smooth center filter is bounded in the ordinary and position-weighted product graphs and has bounded first and second position commutators. It commutes with the fixed child maps and $A_2$. Consequently the Nelson position-domain proof used for (7) applies also to (42); the bounded escape addition remains bounded. In particular, the actual finite-point removal in (37) is available for $A_\kappa$.

Since each $\Phi_j$ commutes with $H$, testing the first commutator of (42) on $\Phi_1v$ drops both outer $\Phi_0$ factors exactly. Every coefficient in (8)--(15) is now formed with the narrow physical input $\Phi_1v$. In particular, all capture and product-energy comparisons still use the original nonthreshold $\psi$. The retained child term is

$$
\epsilon\sum_i
\left\langle\kappa(K_{c_i})\zeta_iU_i\Phi_1v,
C_2\kappa(K_{c_i})\zeta_iU_i\Phi_1v\right\rangle.
\tag{43}
$$

Because $h\ge0$ and $\operatorname{supp}\psi\subset[a,b]$, the joint spectral theorem gives $\kappa(K_c)\psi(h+K_c)=\psi(h+K_c)$. Equation (9) therefore makes

$$
(\kappa(K_{c_i})-1)\zeta_iU_i\Phi_1
\quad\text{compact into the ordinary product graph}.
\tag{44}
$$

As $C_2$ is bounded, (43) differs from the retained child term in (25), with $\Phi$ replaced by $\Phi_1$, by a compact form. This suffices for the same spectral division (27)--(35); no unbounded $A_2$ is applied to the compact difference in (44).

The new genuine cutoff current is bounded by the same neck kinetic form. In the free regular collar, (17) is replaced by the exact symbol $\kappa(|\eta|^2/2)^2m(\xi)b\cdot\xi$. Its kernel is Schwartz in both momentum variables. The symmetric endpoint expansion (18) now takes place in the full variable $z=(b,c)$, again cancelling the first derivative. The leading current is exactly

$$
j_{\zeta,\kappa}(z,\xi,\eta)
=\kappa(|\eta|^2/2)^2j_\zeta(z,\xi,\eta).
\tag{45}
$$

Derivatives of $\kappa$ in the lower symbol terms are bounded and do not change the radial gain. The quadratic Hamiltonian commutator gives the same compact remainder as in (19)--(22). Actual-to-free transport uses (23) and the existing graph defects; insertion of the fixed center filter preserves their gains. For the bounded escape part, replace $B$ in (24) by $\kappa B\kappa$: it remains bounded, commutes with center differentiation, and has the required bounded child charge products. Thus its cutoff current is compact as before.

After a possible decrease of $\epsilon$, absorption (26), spectral division (33)--(34), and actual capture (12) consequently give

$$
\boxed{
E_I(H)i[H,A_\kappa]E_I(H)
\ge c_{I,\kappa}E_I(H)+E_I(H)K_{I,\kappa}E_I(H),
\quad c_{I,\kappa}>0,\quad K_{I,\kappa}\text{ compact}.
}
\tag{46}
$$

The actual point removal and local shrinking argument (37)--(40) apply verbatim. This section proves positivity for the repaired candidate; it leaves its principal commutator regularity to the separate construction.
