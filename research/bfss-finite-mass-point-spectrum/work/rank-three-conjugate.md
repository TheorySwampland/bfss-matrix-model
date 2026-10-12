# Rank-three conjugate operator

The twenty-first batch completes the next step for a repaired observable: [physical positivity](rank-three-positive-commutator.md), [commutator regularity](rank-three-commutator.md), and [reduced limiting absorption](rank-three-lap.md). The repair inserts a compact center filter and separates broad construction support from narrow test support; regularity is not asserted for the unmodified candidate below. The original graph and self-adjointness results remain inputs to that construction.

## Status

This twentieth-batch derivation concerns the actual physical $SU(3)$ Hamiltonian on a compact positive energy interval avoiding the positive $SU(2)$ point thresholds. It advances the conjugate-operator route of [Rank-three continuum](rank-three-continuum.md), using the accepted degree-two [Graf geometry](partition-graf-geometry.md). The physical rank-three limiting-absorption principle is not yet concluded here. In particular, regularity of the nonconstant principal commutator must be established separately from decay of its remainder.

The new proved inputs recorded below are operator statements on ordinary energy-filtered physical vectors: a half-weight charge graph for the physical and scalar compatibility defects; weighted graph matching of actual nested and direct Cartan germs; one-weight functional-calculus comparison with the actual canonical child product; and a Nelson self-adjointness construction for the proposed patched observable. None is inferred by substituting a spectral vector into an eigenstate estimate. Constants are at fixed rank and fixed positive energy windows. The derivation is not an independent review of the accepted frame estimates.

## Weighted physical graph

Write $Q=Q_3$, $H=Q^2$, $\rho=\langle r\rangle$, and

$$
\mathcal H_s=\{u:\rho^su\in L^2\},\qquad
\mathcal X_s=\{u:u,Qu\in\mathcal H_s\},\qquad
\Phi=\phi(H),\quad \phi\in C_c^\infty((0,\infty)).
\tag{1}
$$

Use the actual complete analysis $\mathcal T$, synthesis $\mathcal S=\mathcal T^*$, and corrected coefficient charge $\widehat D$. The coefficient radius is denoted $B$. The complete defects are

$$
E=\widehat D\mathcal T-\mathcal TQ,
\qquad W=1-\mathcal S\mathcal T.
\tag{2}
$$

The accepted all-form estimates in [Common frame connection](common-frame-connection.md#all-form-analysis-estimate), including the curvature bound for the retained diagonal, give

$$
E:\mathcal X_s\longrightarrow L^2_{s+3/2}(B),
\qquad W:\mathcal X_s\longrightarrow\mathcal H_{s+1/2},
\qquad E^*: \mathcal X_s^{\rm coeff}\longrightarrow\mathcal H_{s+1}.
\tag{3}
$$

Here the coefficient graph uses the actual canonical block form, equivalently the boundedly corrected graph. The adjoint assertion is the actual synthesis column, not a formal gain inferred by adjunction from the first row: on an annulus of radius $R$ its mass coefficient is $O(R^{-1})$ and its canonical graph coefficient is $O(R^{-3/2})$. It includes the common fast curvature and the compressed geometric connection.

The shifted estimates hold at least for every fixed $|s|\le1$, which is sufficient below. To obtain them, insert a smooth physical dyadic partition into each all-form estimate and sum with weight $2^{js}$. The actual fixed fast gates make input and output radii comparable. The commutator $[Q,\chi_j]$ costs $O(2^{-j})$ by the bounded physical Clifford symbol. Gaussian leakage between nonadjacent annuli has arbitrary inverse powers. Thus weight insertion neither differentiates a Gram kernel nor changes the decay gains in (3).

Smooth compact functions of $Q$, including $\Phi$, $Q\Phi$ and $Q^2\Phi$, preserve these fixed position weights. This follows from finite propagation and the Schwartz Fourier representation; the physical potential is a Hermitian multiplication operator and does not enlarge propagation speed. The exact identity

$$
QW=WQ+E^*\mathcal T-\mathcal S E
\tag{4}
$$

therefore proves

$$
\boxed{\qquad W\Phi:\mathcal H_s\longrightarrow\mathcal X_{s+1/2}.
\qquad}
\tag{5}
$$

Indeed $WQ\Phi$ uses (3) with $Q\Phi$ in the physical graph; $E^*\mathcal T\Phi$ has the stronger one-weight column bound; and $\mathcal S E\Phi$ has the $3/2$ row bound and weighted synthesis. The term $WQ\Phi$ uses boundedness of $Q^2\Phi$. The identity is first taken on the physical core and then extended by closedness. No isometry assumption on $\mathcal T$ or $\mathcal T^*$ is made.

## Scalar compatibility graph

Fix one close-pair grouping. Let $\mathsf V$ be its complete scalar label column, $P=\mathsf V\mathsf V^*$, and $\mathscr D=\operatorname{diag}(D_i)$ with

$$
D_i=Q_2+\Pi_2D_c,
\qquad D_i^2=H_2-\tfrac12\Delta_c.
\tag{6}
$$

Write $L=\mathscr D\mathsf V-\mathsf VD_i$ and $C=L\mathsf V^*+\mathsf VL^*$, so $\mathsf V^*L=0$. For the actual root coefficient $\eta=\mathcal T_fu$, define

$$
Z u=(1-P)\mathcal T_fu,
\qquad U_i u=\mathsf V^*\mathcal T_fu.
\tag{7}
$$

The all-form coefficient identity, with the core row and exact diagonal retained, is

$$
\mathscr D\eta=\mathcal T_fQu+b[u]+C\eta.
\tag{8}
$$

On a fixed smaller same-cluster tube the actual intrinsic row $b$ has weight $3/2$ on $\mathcal X_s$; the unprojected connection and diagonal comparison in [Quadratic two-core comparison, (30f)--(30g)](two-core-second-jet.md#unprojected-near-tube-row) is stronger. The all-form reconstruction and the actual scalar Gram comparison give $Z:\mathcal X_s\to L^2_{s+1/2}$ there. Repeating the exact scalar algebra, now without an eigenstate equation, gives

$$
\boxed{\quad
\mathscr D Z u=ZQu+(1-P)b[u]+\mathsf V L^*Zu.
\quad}
\tag{9}
$$

Choose a cutoff $\xi$ whose support lies in the smaller tube and a larger $\xi_+$ equal to one near its support. Both have derivative $O(\rho^{-1})$, where on this tube $\rho$ is comparable to the center radius. Apply (9) to $u=\Phi v$. The first term uses the half-weight norm estimate for $ZQ\Phi$, the second uses the stronger row estimate, and the final term uses $L=O(\rho^{-1})$. Keeping $[\mathscr D,\xi]$ and passing through bounded radial truncations gives

$$
\boxed{
\xi Z\Phi:\mathcal H_s\longrightarrow
\left\{z:\rho^{s+1/2}z,
\rho^{s+1/2}Q_2^{\oplus}z,
\rho^{s+1/2}\nabla_cz\in L^2\right\}.
}
\tag{10}
$$

The separated charge and center derivative follow from the exact canonical product sum of squares. This proves an ordinary spectral-vector graph statement, rather than postulating an operator graph estimate for an unrestricted Gram defect. It uses only the two weighted shifts $s=0$ and $s=-\delta$, $0<\delta\le1/2$, in the applications below.

## Actual regular germ

On a common enlarged regular Cartan collar, let $T_n$ and $T_d$ denote the actual nested and direct physical Gaussian extractions, expressed in the accepted common coordinates and phase. Use one common cutoff $\xi$ inside that collar. Their actual Gaussian amplitude difference is $O(\rho^{-3/2})$ and the root-mean-square slow-coordinate displacement is $O(\rho^{-2})$. Pair the displacement with the physical estimate
$\|\rho^{s-1/2}\nabla\Phi v\|\le C\|v\|_s$.
The amplitude and displacement bounds then give

$$
\xi(T_n-T_d)\Phi:\mathcal H_s\longrightarrow L^2_{s+3/2}.
\tag{11}
$$

Both ungated germs have an all-form intrinsic charge row with weight $3/2$. For the nested germ this follows directly from its actual complementary gap and ordinary charge extraction: the normal part has a half-weight norm and unweighted slow gradient, while its row has static coefficient $O(\rho^{-1})$ and derivative coefficient $O(\rho^{-3/2})$. At the fixed sufficiently large chart radius, the extraction inequality absorbs the small normal feedback. Thus this statement holds for ordinary form vectors, without the improved eigenstate complement multiplier.

If $E_n=DT_n-T_nQ$ and $E_d=DT_d-T_dQ$, the graph identity is

$$
\begin{aligned}
D\xi(T_n-T_d)\Phi
={}&\xi(T_n-T_d)Q\Phi
+\xi(E_n-E_d)\Phi\\
&+[D,\xi](T_n-T_d)\Phi.
\end{aligned}
\tag{12}
$$

Each term has the weight in (11). Hence (11) holds in the full free $H^1$ graph. The last term is the difference of the actual cutoff sources; neither separate cutoff source has been relabeled as an intrinsic $3/2$ remainder. Equations (10)--(12), the scalar second-jet comparison, and the exact scalar Parseval identity yield a half-weight free graph for the actual near/direct coefficient compatibility on a linear neck. These are the graph inputs for a degree-two current, whose principal neck coefficient is $O(1)$.

## Actual product energy filter

There is a global one-weight charge row for the actual $U_i$ of (7):

$$
E_i=D_iU_i-U_iQ,
\qquad E_i:\mathcal X_s\longrightarrow L^2_{s+1}(B).
\tag{13}
$$

To see it, retain the exact expression

$$
E_i=\mathsf V^*\left[
E_f+(K_{ff}-C-\widetilde W_f)\mathcal T_f
+K_{f0}\mathcal T_0\right].
\tag{14}
$$

The first row has the stronger $3/2$ weight. The remaining exterior correction has $B(K_{ff}-C-\widetilde W_f)$ bounded globally: for $K$ this follows from its actual compressed scalar connection and the fixed-gate radius identity, for $C$ from homogeneity, and for the diagonal from its collared coefficient estimate. The core row has compact radial output. Different cluster groupings outside the near tube do not spoil the total radial weight. Thus (13) does not promote the near-tube improvement to a false global estimate.

Let $h(q)=\psi(q^2)$ for $\psi\in C_c^\infty(\mathbb R)$, and define

$$
\Delta_h=h(D_i)U_i-U_i h(Q).
\tag{15}
$$

The Duhamel intertwining formula and (13) give

$$
\|\langle B\rangle\Delta_h\Phi\|
\le C_\phi\int |\widehat h(t)|\,|t|(1+|t|)\,dt<\infty.
\tag{16}
$$

Indeed $e^{isQ}\Phi$ has uniformly bounded physical charge graph and
$\|\langle B\rangle e^{itD_i}\langle B\rangle^{-1}\|\le1+C|t|$.
The exact graph identity is

$$
D_i\Delta_h\Phi
=\Delta_hQ\Phi+h(D_i)E_i\Phi-E_i h(Q)\Phi.
\tag{17}
$$

The same estimate controls its one-weight graph. Local physical elliptic compactness, together with the actual radial locality of extraction and these weighted tails, makes $\Delta_h\Phi$ compact into the product charge graph with every weight $0\le\delta<1$. In particular, if $\psi=1$ near $\operatorname{supp}\phi$,

$$
\boxed{\quad
(1-\psi(D_i^2))U_i\Phi
=-\Delta_h\Phi
\text{ is compact into the product graph with weight }\delta<1.
\quad}
\tag{18}
$$

This is a functional-calculus comparison for the actual physical extraction, not a statement about an independent canonical product.

A genuine tube cutoff retains its own one-weight row:
$D_i(\xi U_i)-\xi U_iQ=\xi E_i+[D_i,\xi]U_i$.
The latter term is not discarded. Nonlocal spectral-filter leakage is handled with an enlarged conic cutoff $\xi_+$: on an annulus $B\asymp R$, the two separated supports are at distance at least $cR$, so finite propagation and the Schwartz tail of $\widehat h$ make
$\xi h(D_i)(1-\xi_+)$, and its charge graph, smaller than any chosen inverse power of $R$. This justifies the enlarged collars used in localized spectral comparisons without an assumption about a weighted continuous projection.

## Patched self-adjoint observable

Let $g$ be the accepted degree-two Graf function. In a close-pair plateau its gradient has only center components. Let $A_c$ be that center generator, and $A_g$ the free Cartan generator. Choose the same complementary near/far cutoffs as in the accepted current construction. Let $A_{2,d}$ be the energy-filtered child dilation of [Rank-three continuum, (39)](rank-three-continuum.md#fixed-child-conjugate-operator), and let $A_{2,\mathrm{esc}}$ be its fixed bounded escape correction. Choose an additional near cutoff $\zeta_i$ equal to one wherever the Graf Hessian is internally degenerate, with its derivative supported in a regular full-Hessian collar. The proposed physical observable is

$$
\begin{aligned}
A^{(0)}=\Phi\bigg[
&\sum_i U_i^*\theta_i^p A_c\theta_i^p U_i
 +T_C^*\chi A_g\chi T_C\\
&+\epsilon\sum_iU_i^*\zeta_i A_{2,d}\zeta_iU_i
\bigg]\Phi,
\end{aligned}
\tag{19}
$$

where $T_C$ is the actual regular Cartan extraction, with its auxiliary gates and smooth zero extension. The fixed child escape terms form a bounded symmetric perturbation of (19). The outer filter is physical; no canonical energy filter is substituted for it in this definition.

Here is the self-adjointness proof independent of the still-pending strict estimate. Collect the actual extractions into $T$ and the symmetric coefficient observables into $B_0$, so $A^{(0)}=a^*B_0a$ with $a=T\Phi$. Put $N=\rho^2$ and let $M$ be the direct sum of the squared total coefficient radii. Actual gated fast moments give

$$
S=MT-TN\in\mathcal B,
\qquad Ma-aN=S\Phi+T[N,\Phi].
\tag{20}
$$

The first and second scalar position commutators of $\Phi$ therefore imply
$\|(Ma-aN)u\|+\|M^{1/2}au\|\le C\|\rho u\|$.
The actual charge graph extraction controls the center derivatives and the free Cartan derivatives. The child dilation has its established position bound. Consequently

$$
\|B_0au\|\le C\|\rho u\|.
\tag{21}
$$

The coefficient commutator form satisfies
$|q_{[B_0,M]}(v)|\le C\|M^{1/2}v\|^2$.
For a real cutoff $\beta$ commuting with $M$, the exact form identity is
$q_{[\beta B\beta,M]}(v)=q_{[B,M]}(\beta v)$; it needs no commutator of a nonlocal child dilation with $\beta$. The center/free pieces use the linear growth of the vector field and its bounded first derivatives; the child piece uses its already established Nelson bound. The physical commutator against $N$ is this coefficient form plus the two pairings of $B_0au$ with $(Ma-aN)u$. Hence

$$
|q_{[A^{(0)},N]}(u)|\le C\|\rho u\|^2,
\qquad \|A^{(0)}u\|\le C\|Nu\|.
\tag{22}
$$

Nelson's criterion proves essential self-adjointness on the physical $D(N)$ multiplication core. Its closure contains $D(\rho)$ and is $\rho$-bounded there. Adding the fixed bounded child escape pieces preserves self-adjointness. This proof uses neither $T^*T=1$ nor $TT^*=1$.

## Degree-two current matching

The graph estimates above give a full one-sided position moment for the actual current-comparison remainder, including mixed inner and outer spatial blocks. The leading neck current is retained in the principal Graf form. This section concerns the difference between its physical, nested and direct representations, not a decay estimate for that leading current itself.

Write $\varrho=\langle c\rangle$ on a fixed linear neck, where $r_x\asymp\varrho$ and the total coefficient radius and physical radius are comparable to $\varrho$. Let $M=Q_2$, let $\theta=\theta(r_x/(\delta\varrho))$ be the genuine tube cutoff, and put

$$
A_c=\tfrac12(a(c)\cdot p_c+p_c\cdot a(c)),\qquad
B_p=i[M,\theta],\qquad
C_p=i[M,\theta A_c\theta]
=B_pA_c\theta+\theta A_cB_p.
\tag{23}
$$

The degree-two field obeys $|\partial_c^ka|\le C_k\varrho^{1-k}$, while derivatives of the cutoff of order $k$ are $O(\varrho^{-k})$. The bounded physical Clifford symbol gives $B_p=O(\varrho^{-1})$ and $\partial_cB_p=O(\varrho^{-2})$. Consequently

$$
\|C_pu\|\le C\bigl(\|\nabla_cu\|+\|\varrho^{-1}u\|\bigr),
\qquad
q_{i[M^2,\theta A_c\theta]}[u]
=2\operatorname{Re}\langle Mu,C_pu\rangle.
\tag{24}
$$

The second expression is an ordinary product-graph pairing. It does not require $MA_cu$ or a mixed second derivative of $u$. It follows first on smooth compact vectors and extends by the displayed bound.

For the center kinetic term, the exact identity $\theta A_c\theta=A_{\theta^2a}$ gives the additional cutoff current after subtracting the retained $\theta^2$ bulk term:

$$
\begin{aligned}
\mathcal J_c[u]={}&2\operatorname{Re}\int
\theta(a\cdot\nabla_cu)^*(\nabla_c\theta\cdot\nabla_cu)\\
&-\tfrac14\int
\bigl[\Delta_c\operatorname{div}_c(\theta^2a)
-\theta^2\Delta_c\operatorname{div}_ca\bigr]|u|^2.
\end{aligned}
\tag{25}
$$

Its derivative coefficient is $O(1)$ and its scalar coefficient is $O(\varrho^{-2})$. Thus (24)--(25) are finite bounded-coefficient pairings of the graph variables $(Mu,\nabla_cu,\varrho^{-1}u)$. Center integration by parts is performed before taking the ordinary graph closure. In particular, the degree-two construction needs only a half-weight gain in a comparison graph.

To compare the actual child radial symbol with its free symbol, use an actual normalized local child lift $S$, with $S^*S=1$, in its regular axial germ. This local normalization is not a normalization of the global physical forest. Put $b=|b_{\rm child}|$, $L=\delta\varrho$, and use the exact identity $r_x^2=b^2+|t|^2$. If $B_f=i[D_b,\theta(b/L)]$, the symbol difference has its scalar and fast-normal parts explicitly retained:

$$
\begin{aligned}
B_pS-SB_f={}&
\left[\frac{b\theta'(r_x/L)}{Lr_x}
-\frac{\theta'(b/L)}{L}\right]S c_s(\widehat b)\\
&+\frac{\theta'(r_x/L)}{Lr_x}c_f(t)S.
\end{aligned}
\tag{26}
$$

Here $c_s,c_f$ are the actual slow and fast Clifford symbols. On $b\asymp L$, Gaussian integration bounds the scalar part by $CL^{-4}$ and the fast-normal part by $CL^{-5/2}$. The latter is estimated on the complete fast fermion space. The scalar cutoff difference $\theta(r_x/L)S-S\theta(b/L)$ has norm $CL^{-3}$. A center derivative gives one further inverse power of $\varrho$ in these estimates. Inserting them into (23), with $C_f$ defined by the free counterpart of that equation, gives

$$
\|(C_pS-SC_f)v\|
\le C_\delta\bigl(
\|\varrho^{-3/2}\nabla_cv\|
+\|\varrho^{-5/2}v\|\bigr).
\tag{27}
$$

The normal charge column $MS-SD_b$ has the bound
$C(\varrho^{-1}|v|+\varrho^{-3/2}|\nabla_bv|)$.
Any retained compressed correction in the nested germ has the stronger orders already used in (12). The center-current comparison in (25) uses the same scalar cutoff difference. Thus the lift and symbol errors have more than the required half-weight graph gain; no normal Clifford contribution is dropped.

The remaining comparison vectors are the actual physical discard in (5), the scalar compatibility defect in (10), and the nested/direct graph difference in (11)--(12). Their estimates hold at both shifts $s=0$ and $s=-\delta$. A fixed smooth child filter also preserves the estimates needed on the neck. More explicitly, for the actual rank-two maps $T_2,J_2,E_2,W_2$ and $G=\gamma(Q_2)$, the established bound for $W_2G$ supplies its half-weight child charge graph. On the neck this is a half-weight center graph. Center differentiation commutes with the fixed child maps.

For this last localization use nested collars $\xi,\xi_+$ and split the filtered input into $\xi_+$ and $1-\xi_+$. In the second part the child supports are separated by $c\varrho$. Finite propagation and the Schwartz Fourier tail give arbitrary inverse powers of $\varrho$, also with $Q_2G$ inserted. Differentiating a collar in $c$ costs $O(\varrho^{-1})$. Actual Gaussian extraction has the same radial locality. This handles the nonlocal child filter on the full input space, rather than assuming that it preserves a conic support.

When the physical child filter is replaced by its free representative, retain

$$
\begin{aligned}
\Delta_\gamma&=T_2\gamma(Q_2)-\gamma(D_b)T_2,\\
D_b\Delta_\gamma
&=\Delta_\gamma Q_2+E_2\gamma(Q_2)-\gamma(D_b)E_2.
\end{aligned}
\tag{28}
$$

The resolvent identity
$(D_b-z)^{-1}T_2-T_2(Q_2-z)^{-1}=-(D_b-z)^{-1}E_2(Q_2-z)^{-1}$,
the actual $3/2$ row for $E_2$, and smooth almost-analytic functional calculus give $\Delta_\gamma:L^2_s\to L^2_{s+3/2}$. Weighted resolvents have only polynomial losses in $|\operatorname{Im}z|^{-1}$, which the almost-analytic extension absorbs. Equation (28) then gives the same gain in the free graph for child graph inputs. The ancillary center derivative commutes with these maps. If the fixed child filter subtracts finitely many actual positive point spaces, their established Schwartz rows give arbitrary center decay on the neck. No unrestricted continuous spectral projection is assumed to preserve weights.

After the actual local identifications and the exact scalar Parseval cancellation, (24)--(28) therefore express the matching remainder as a finite sum of bounded graph pairings of the form

$$
K_{\rm match}
=\sum_\ell\left(
A_\ell^*C_\ell B_\ell
+B_\ell^*C_\ell^*A_\ell
+B_\ell^*D_\ell B_\ell\right)+K_{\rm better},
\tag{29}
$$

where $C_\ell,D_\ell$ are bounded coefficient matrices preserving the radial weights. The maps include the actual extraction, the outer physical filter $\Phi$, and any fixed child filter. With $\mathcal K_s$ the relevant direct sum of weighted graph-component spaces, their bounds are

$$
A_\ell:\mathcal H_s\longrightarrow\mathcal K_s,
\qquad B_\ell:\mathcal H_s\longrightarrow\mathcal K_{s+1/2},
\qquad s=0,-\delta,\quad 0<\delta\le\tfrac12.
\tag{30}
$$

The symbol, column and common-cutoff errors in $K_{\rm better}$ have the same factorization with at least this gain. Core-supported terms are covered by weighted boundedness of the outer filters. Formula (29) follows simply by expanding the two current arguments into a matched graph vector and its graph defect; the actual leading current remains unaltered. The use of a common smaller collar in (12) retains the cancellation of the auxiliary angular sources.

Weighted duality at $s=-\delta$ now gives

$$
A_\ell^*:\mathcal K_\delta\longrightarrow\mathcal H_\delta,
\qquad
B_\ell^*:\mathcal K_{\delta-1/2}\longrightarrow\mathcal H_\delta.
\tag{31}
$$

For $\delta\le1/2$, the inclusions $\mathcal K_{1/2}\subset\mathcal K_\delta$ and $\mathcal K_0\subset\mathcal K_{\delta-1/2}$ bound both orientations of every cross term in (29). The quadratic defect term has more room. Consequently

$$
\boxed{\qquad
\rho^\delta K_{\rm match}\in\mathcal B(\mathcal H_0),
\qquad 0<\delta\le\tfrac12.
\qquad}
\tag{32}
$$

This proves the full one-sided operator moment. It includes, for example, the block from a fixed physical ball to its exterior: both the input and adjoint estimates in (30)--(31) apply before any spatial restriction. A far-to-far quadratic-form bound alone would not imply (32). The result accounts for the actual near/direct current comparison, while leaving the nondecaying principal Graf current in the principal commutator.

## Actual point removal

There is also a domain consequence of the independently recorded [Rank-three point decay](rank-three-point-decay.md). Let $P_{\rm pt}$ be the true finite point projection in a compact positive energy interval and $\Pi=1-P_{\rm pt}$. That result gives $P_{\rm pt}:L^2\to D(\rho)$. The self-adjoint observable $A$ obtained from (19)--(22), including its fixed bounded escape correction, contains $D(\rho)$ in its domain and obeys $\|Au\|\le C\|\rho u\|$ there. Hence $AP_{\rm pt}$ is bounded and finite rank, while $P_{\rm pt}A$ on $D(A)$ extends to $(AP_{\rm pt})^*$. In particular $\Pi$ preserves $D(A)$ and

$$
\boxed{
A_{\rm red}:=\Pi A\Pi
=A-P_{\rm pt}A-AP_{\rm pt}+P_{\rm pt}AP_{\rm pt}
\quad\text{on }D(A)
}
\tag{33}
$$

is a bounded finite-rank symmetric perturbation of $A$, and therefore self-adjoint on $D(A)$. It vanishes on $P_{\rm pt}L^2$; that subspace and its orthogonal complement reduce $A_{\rm red}$. Its restriction to $\Pi L^2$, with domain $\Pi D(A)$, is consequently self-adjoint. This closes the domain issue for removing the actual finite point space. It does not supply a strict commutator estimate.

## Remaining commutator step

The next task is to prove the strict localized estimate and regularity of the complete principal commutator of (19). The intended positivity combines the near center kinetic term, the full free kinetic term outside the internal Graf plateau, and a sufficiently small multiple of the strict fixed-child commutator. Avoiding the child point thresholds is used in this spectral division. Equation (18) supplies the actual product-energy localization needed for that division.

The full one-sided half-weight comparison remainder in (32) can support the same fractional-conjugation argument as in the rank-two construction. However, decay of a remainder does not automatically put a nonconstant principal kinetic commutator in $C^\delta(A)$. That principal regularity and the strict localized estimate remain open here. The actual current comparison and finite point-removal domain statements above do not settle either requirement. No physical rank-three LAP is asserted.
