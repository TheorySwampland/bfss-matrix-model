# Binary Sylvester locality

Date: 2026-10-14. Batch: 036. Status: a new actual-output Sylvester locality argument and a finite construction with an integrable fifth-order physical defect. The derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. The exact child, covariant section, fixed outgoing cone and moving-box form estimates are those of [binary Hamiltonian intertwining](binary-hamiltonian-intertwining.md), [binary dynamical graph](binary-dynamical-graph.md) and [binary effective propagation](binary-effective-propagation.md). No coefficient certificate was rerun.

Batch 037 continuation: the [prepared higher-pair interface](prepared-higher-pair-interface.md) supplies the finite-source regular-to-binary match through third order and combines this Cook theorem with the local nonzero coefficient. Its normalized absolutely continuous detector observes the specified corrected local preparation at order $h^3$; the earlier complete contact history and stationary injectivity remain open.

## Result

Let $K_h=A_h+p_y^2/2$, where $A_h$ is the exact SU(2) child Hamiltonian, and let $f_h$ be a normalized outgoing coefficient in the captured class of the preceding binary construction, with its required uniform position and filtered-energy moments and fixed smooth child-energy and outer-momentum margins. Joint child, outer and Clifford correlations are allowed. All energy windows below are fixed before choosing a sufficiently large starting radius and outgoing speed. Put $R_t=1+t$; factors depending on the fixed speed are included in constants.

There are four actual physical reconstructions $J_0,J_1,J_2,J_3$, three bounded retained source maps $r_0,r_1,r_2$, and captured coefficients

$$
u_0(t)=e^{-itK_h/h}f_h,\qquad
u_{i+1}(t)=-\frac ih\int_0^t e^{-i(t-s)K_h/h}r_i(s)u_i(s)\,ds,
\quad 0\le i\le2,
\tag{1}
$$

such that $\|u_i(t)\|\le Ch^i$, $\|r_i(t)\|\le Ch^2R_t^{-2}$, and

$$
v_h(t)=\sum_{i=0}^3J_i(t)u_i(t)\in D(\mathbb H_h),
\qquad
\|(\mathbb H_h-ih\partial_t)v_h(t)\|
\le Ch^5R_t^{-3/2}.
\tag{2}
$$

In particular the full-space Cook comparison is $O(h^4)$. The source maps in (1) include the range cutoffs described below; their discarded tails enter the physical defect. Each source uses a successively wider fixed retained energy window; a single narrow right filter is not reapplied to all sources.

The convergent integrals in (1) define an adjusted channel coefficient $a_{{\rm out},h}=f_h+O(h)$. For the existing isometric binary wave operator $W_h$,

$$
W_ha_{{\rm out},h}=J_0(0)f_h+O(h^4).
\tag{3}
$$

Normalize the two sides separately. Since $\|J_0(0)f_h\|=1+O(h)$ and their norms differ by $O(h^4)$, the same error holds between the normalized vectors. The normalized left side lies in the physical absolutely continuous subspace by the reducing-channel argument in [effective propagation](binary-effective-propagation.md#channel-wave-operator).

This proves a higher-order **binary prepared-state comparison**. It does not yet match $J_0(0)f_h$ to the regular higher-pair detector with its required $h^3+O(h^{7/2})$ overlap. The finite interface, its later resonances and its complete-state background pairing remain separate from (3).

## Form input

In a fixed moving box use the transported splitting and write

$$
H(t)=\begin{pmatrix}K+E&C^*\\C&D\end{pmatrix},
\qquad D\ge cR,
\qquad N_t=H(t)+c_*\ge1.
\tag{4}
$$

Here $K$ is the actual Dirichlet child-plus-fluctuation operator on that box. The local and full $K_h$ realizations will be compared only on captured interiors. The established block estimates imply uniform form equivalence of $N_t$ and $(K+1)\oplus D$: complete the mixed form square, using $\|D^{-1/2}C(K+1)^{-1/2}\|=O(h/R)$, and absorb the $O(h^2/R^2)$ retained perturbation. No shift of size $R$ is needed for this form equivalence.

The finite external-parameter derivative extension needed here is

$$
\begin{aligned}
\|(K+1)^{-1/2}E^{(j)}(K+1)^{-1/2}\|&\le C_jh^2R^{-2-j},\\
\|D^{-1/2}C^{(j)}(K+1)^{-1/2}\|&\le C_jhR^{-1-j},\\
\|N_t^{-1/2}H^{(j)}N_t^{-1/2}\|&\le C_jR^{-j},\qquad j\ge1.
\end{aligned}
\tag{5}
$$

Only finitely many derivatives, through order four, are used below. Here is why the existing first- and second-derivative argument extends to these orders. Differentiate the contracted covariant residual, rather than the frozen oscillator, projection and transport separately. Its coefficients which vanish for commuting child tuples vanish for every external center. Each external derivative therefore retains the same child-commutator factor supplied by the rank-one-minors argument. The other coefficients are finite fast-section contractions and acquire one factor $R^{-1}$ per external derivative. The section has every prescribed finite collection of parameter derivatives and oscillator moments, as established in [covariant fast moment](covariant-fast-moment.md). The frame commutator differentiates a fiberwise kernel; its slow commutator contributes $h\partial_{B,y}G$, and its fast derivatives are controlled by those same moments. The child quartic multiplier is never differentiated in an external direction. Repeating this finite product rule proves (5), including the complementary form derivative, without commuting $p_B$ through $A_h$.

The physical kinetic estimate remains

$$
\|p_{\rm phys}w\|^2+\|h^{-1}V_4^{1/2}w\|^2
\le C\langle w,(H+c+CR)w\rangle
\le CR\|N_t^{1/2}w\|^2.
\tag{6}
$$

The $R^{1/2}$ loss in passing from the form graph to the kinetic graph is retained throughout.

## Fixed contour

Suppose $S=SE_K$ is bounded, its right energies lie below a fixed $a$, and its actual output spectral support lies above $b>a$. Choose a smooth clamp $f$ with $f(\lambda)\ge d>a$ and $f(\lambda)=\lambda$ on that output support. On the spectrum of $H$,

$$
\widetilde H=f(H)=H+B(H),\qquad B\in C_c^\infty,
\tag{7}
$$

where the compact extension below the uniform lower spectral bound is immaterial. Thus $D(\widetilde H)=D(H)$ and the form norms of $\widetilde H$ and $N_t$ are uniformly equivalent.

Let $\Gamma$ be a fixed positively oriented contour surrounding the right energy interval and separated from $[d,\infty)$. Take $\rho\in C_c^\infty$, equal to one on the right support of $S$, with its support inside $\Gamma$. The actual Sylvester solution is

$$
\boxed{
\mathcal L^{-1}_{H,K}S
=\frac1{2\pi i}\int_\Gamma
(\widetilde H-z)^{-1}S\,\rho(K)(z-K)^{-1}\,dz.}
\tag{8}
$$

The scalar residue is $(\lambda-\mu)^{-1}$, so $HY-YK=S$ on the stated output support. The contour resolvents map into $D(H)$ and have uniformly bounded $H$ graph. Hence

$$
\|Y\|+\|HY\|\le C\|S\|,\qquad \operatorname{Ran}Y\subset D(H).
\tag{9}
$$

Equivalently, for $S=q(H)E$ with $q=1-\chi$ vanishing on a neighborhood of the right energy window, the left factor in (8) is $q(H)(H-z)^{-1}$ understood as its smooth spectral multiplier. Its apparent pole at a low real $z$ is removed by $q$. Formula (8), using the clamp, gives an ordinary uniformly bounded resolvent realization of that multiplier.

This replaces the logarithmically truncated semigroup proposal in [the higher-pair extension](higher-pair-asymptotic-observation.md#locality-route). Its spectral separation is fixed. No $cR$ gap is substituted for the actual-output margin, and no functional-calculus parameter grows with $h^{-1}$.

Differentiating (8) in common forms is legitimate. More directly, differentiate $\widetilde HY-YK=S$ into the common form dual. Equation (5) and the separated contour inverse give, whenever $\|S^{(j)}\|\le C_j\varepsilon R^{-j}$,

$$
\|Y^{(j)}\|+\|N_t^{1/2}Y^{(j)}\|
\le C_j\varepsilon R^{-j}.
\tag{10}
$$

For $j\ge1$ this is a form-domain estimate. An $HY^{(j)}$ Hilbert-space estimate is not used. Difference quotients of the form resolvents justify the derivative induction before taking limits.

## Base locality

Let $a$ be a scalar base multiplier varying over distance $R$. It commutes with the fiberwise projection and Kato transport. Put $\epsilon_R=h/\sqrt R$. The exact second-order kinetic expression and (6) give

$$
\|[H^{(j)},a]N_t^{-1/2}\|\le C_j\epsilon_RR^{-j},
\qquad
\|[a,[H^{(j)},a]]\|\le C_j\epsilon_R^2R^{-j}.
\tag{11}
$$

For $j=0$ the first bound includes the harmless zeroth-order commutator term. Higher base commutators of the differential expression vanish after the second one. The fast integral kernels are fiberwise in this base and commute with $a$. No child potential derivative enters (11).

Iterating the resolvent commutator identity, and using (5) for time derivatives, proves for a fixed smooth compact spectral function $b$ and every prescribed $m,j$,

$$
\|\operatorname{ad}_a^m\partial_t^j b(H)\|
+\|N_t^{1/2}\operatorname{ad}_a^m\partial_t^j b(H)\|
\le C_{m,j}\epsilon_R^mR^{-j}.
\tag{12}
$$

To obtain (12), first work at nonreal spectral parameter. Each commutator contributes either one factor in the first bound of (11), between weighted resolvents, or a second commutator with two such powers. A time derivative inserts one common-form factor from (5). The remaining resolvent bounds have only a finite power of $|\operatorname{Im}z|^{-1}$. An almost-analytic extension of sufficiently high finite order then proves (12), including its form graph. This argument also applies to the exact Dirichlet $K$ and its smooth compact filters.

Now apply (12) to the compact multiplier $B(H)$ in (7). The commutators and form derivatives of $\widetilde H=H+B(H)$ obey the same estimates needed in the resolvent identity. Since $\Gamma$ stays a fixed distance from its spectrum, (12) consequently holds for $(\widetilde H-z)^{-1}$, uniformly on $\Gamma$. This is the extra step needed for the noncompact high-output multiplier in (8); locality of a compact filter alone would not establish it.

For an operator from the retained space to the physical space use the mixed commutator $a_{\rm phys}T-Ta_K$. The inclusion $I$ has zero such commutator. Products, form-resolvent products, time derivatives and (8) preserve these bounds. For $q=1-\ell$, the identity has zero higher commutators; its zeroth-order form graph is taken only after the left clamped resolvent, not for $q$ alone. If $a=0$ on an input support and $a=1$ on a separated output support, sandwiching the $m$-fold commutator equals sandwiching the original operator. Thus these estimates imply arbitrary-order separated-base-support decay. Finite powers of $R$ from multiplication on the form domain and from (6) are absorbed by increasing $m$; since $\epsilon_R^{2m}=h^{2m}R^{-m}$, one can prescribe both a power of $h$ and an integrable inverse power of $R$.

In particular, for the original source $S=ihq(H)\dot F_0$ and for every correction source constructed below, the Sylvester output on captured inputs has

$$
\|\eta_{\rm out}Y^{(j)}\eta_{\rm in}\|
+\|p_{\rm phys}\eta_{\rm out}Y^{(j)}\eta_{\rm in}\|
\le C_{N,j}h^NR^{-N}
\tag{13}
$$

for any prescribed $N$, between fixed separated base collars. The constants may depend on the finite number of derivatives and collars. Small global source orders are estimated separately; (13) is an absolute locality bound, not an assertion that every commutator preserves an additional prefactor $h^2$.

## Fast locality

Make the fast estimates in the physical moving frame, with generator $\mathfrak H$ in (25). The Kato transport and its required derivatives preserve the fast collar classes: its fiberwise generator has arbitrary-order tails in both fast variables, and its evolution has uniformly bounded form graph on a dyadic interval. Thus the estimates transfer back to $H$ in (4).

The actual fast exterior $|Y_{\rm fast}|\ge\delta R$ has scalar barrier $c_\delta R^4/h^2$, modulo the nonnegative child quartic form. The fermion lower bound is $-CR$, and the boosted negative multiplier is absorbed as in the original binary estimate. The finite-rank transport kernel and its required derivatives have tails of arbitrary prescribed order in either fast variable. In the following argument write $H$ for this physical realization; functional calculus and (8) transform covariantly.

A useful stronger observation is that **every bounded-energy output** has arbitrarily small remote fast collar in operator norm. Let $E_\Lambda$ be a spectral projection of $H$ onto a fixed bounded energy interval. For nested exterior fast cutoffs $\eta_m$, the localized energy identity, followed by the operator norm, gives

$$
\|\eta_mE_\Lambda\|
\le C\frac{h^2}{R^3}\|\eta_{m-1}E_\Lambda\|
+\text{an arbitrary-order fast-kernel tail}.
\tag{14}
$$

Indeed $\|\eta_mHE_\Lambda\|\le C_\Lambda\|\eta_mE_\Lambda\|$, since $HE_\Lambda=E_\Lambda HE_\Lambda$. The bounded spectral term is absorbed in the barrier, while the IMS term is $O(h^2/R^2)\|\eta_{m-1}E_\Lambda\|^2$. Their square-root ratio is $h^2/R^3$. The same energy identity controls the localized kinetic graph. Iterating a fixed sufficiently large number of nested cutoffs proves the assertion for every compact spectral multiplier, including $B(H)$.

For $w=(\widetilde H-z)^{-1}g$, use the actual equation

$$
(H-z)w=g-B(H)w.
\tag{15}
$$

The second source in (15) has the arbitrary-order fast tail just proved, even before any locality of $w$ is known. If $g$ has a small fast collar, the same nested energy estimate therefore proves it for $w$, with its local kinetic graph. All $z\in\Gamma$ lie in a fixed bounded set; the global norm and form graph of $w$ are already controlled by the clamped resolvent. This avoids any appeal to a harmonic complementary resolvent on arbitrary high occupation.

The argument also holds for localized form-dual sources. In an exterior test their small dual tail pairs with the localized form norm and is absorbed by Cauchy–Schwarz; when the source is supported inside the preceding cutoff, that pairing is zero. An external derivative of the actual operator is local in the fast variable apart from the rapidly localized transport kernel. It maps a vector with a small localized form graph to a form-dual source with a small exterior tail. Thus differentiating (15), or the compact-filter resolvent formula, preserves the same fast conclusion at each of the finitely many derivative orders. This proves the fast counterpart of (13) for $Y$, its derivatives, and the correction sources below. No $H\dot Y$ norm bound is inserted into this argument.

## Defect reduction

Choose a finite nested sequence of smooth retained windows and output windows. Write

$$
F_i(t)=\chi_i(H(t))I\phi_i(K),\qquad 0\le i\le3.
\tag{16}
$$

For each $i<3$, take a low-output cutoff $\ell_i(H)$ which equals one on the support of $\chi_i$ and on a neighborhood of the whole right support of $\phi_i$. Its complement $q_i=1-\ell_i$ has a fixed positive energy margin above that right support. Choose a retained cutoff $\psi_{i+1}$ equal to one near the support of $\ell_i$, with its support inside the plateau of $\phi_{i+1}$, and choose $\chi_{i+1}=1$ near both of those supports. All these windows lie below $cR$ after increasing the fixed starting radius.

For a bounded right-filtered defect $E$ define

$$
\begin{aligned}
Y_i(E)&=-\mathcal L^{-1}_{H,K}\bigl(q_i(H)E\bigr),\\
r_i(E)&=\psi_{i+1}(K)I^*\ell_i(H)E,\\
E_i^+(E)&=T_iE-ih\partial_tY_i(E),\\
T_i&=\ell_i(H)-F_{i+1}\psi_{i+1}(K)I^*\ell_i(H).
\end{aligned}
\tag{17}
$$

These are actual operators. In particular $Y_i(E)$ takes values in $D(H)$ by (9). The source has its left support in the plateau of the next reconstruction, rather than merely in its transition region.

The small factor in the low-output error is

$$
\|\partial_t^jT_i\|\le C_jhR^{-1-j}.
\tag{18}
$$

One can use the low-energy leakage and retained energy-margin estimates of the earlier graph note. Alternatively, at the reference $H_0=K\oplus D$, the expression defining $T_i$ is exactly zero: $\ell_i(D)=0$ and both retained cutoffs equal one on the relevant spectral support. The actual form perturbation is $O(h/R)$ and its $j$-th external derivative is $O(hR^{-1-j})$. The same differentiated compact-filter resolvent comparison therefore proves (18). It also gives its form graph when needed.

Let $\mathcal R(J)=HJ-JK-ih\dot J$. Equations (8) and (17) give the exact identity

$$
E+\mathcal R(Y_i(E))=F_{i+1}r_i(E)+E_i^+(E).
\tag{19}
$$

If $\|E^{(j)}\|\le C_jh^mR^{-p-j}$, then (9), (10) and (18) imply

$$
\begin{aligned}
\|Y_i(E)\|+\|HY_i(E)\|+\|r_i(E)\|&\le Ch^mR^{-p},\\
\|\partial_t^jE_i^+(E)\|&\le C_jh^{m+1}R^{-p-1-j}.
\end{aligned}
\tag{20}
$$

All finite sources used here have the derivative regularity required in (20). The expression for $E_i^+$, rather than differentiation of an unbounded $HY$, proves this induction. The base and fast locality classes above are closed under every operation in (17).

## Finite construction

The starting defect has the actual bounds

$$
E_{i,2}:=\mathcal R(F_i),\qquad
\|E_{i,2}^{(j)}\|\le C_jh^2R^{-2-j}.
\tag{21}
$$

For its static part this follows by pairing the mixed form with the low-output leakage; both factors have size $h/R$. Its dynamic part uses $\|F_i^{(j+1)}\|\le C_jhR^{-2-j}$, obtained from (5) by comparison with $H_0$. These are the differentiated versions of the actual filtered defect, not a slow-symbol expansion of the child.

Apply (17) as follows:

$$
\begin{array}{lll}
E_{i,2}\mapsto(Y_{i,2},r_{i,2},E_{i,3}),& i=0,1,2,\\
E_{i,3}\mapsto(Y_{i,3},r_{i,3},E_{i,4}),& i=0,1,\\
E_{0,4}-Y_{1,2}r_{0,2}\mapsto(Y_{0,4},r_{0,4},E_{0,5}).
\end{array}
\tag{22}
$$

The last subtraction is essential. The second-order source must ultimately be reconstructed through the corrected $J_1$, and $Y_{1,2}r_{0,2}$ is a fourth-order term. Omitting it would leave an $O(h^4)$ generator error on $u_0$, hence an $O(h^3)$ Cook error.

Define

$$
\begin{aligned}
J_0&=F_0+Y_{0,2}+Y_{0,3}+Y_{0,4},
&r_0&=r_{0,2}+r_{0,3}+r_{0,4},\\
J_1&=F_1+Y_{1,2}+Y_{1,3},
&r_1&=r_{1,2}+r_{1,3},\\
J_2&=F_2+Y_{2,2},
&r_2&=r_{2,2},\\
J_3&=F_3.
\end{aligned}
\tag{23}
$$

Every $J_i$ is uniformly bounded on its retained window and maps it into $D(H)$. Equations (19) and (22) give

$$
\begin{aligned}
\mathcal R(J_i)&=J_{i+1}r_i+\mathcal E_i,
&\|\mathcal E_i\|&\le Ch^{5-i}R^{-2},\quad i=0,1,2,\\
\|\mathcal R(J_3)\|&\le Ch^2R^{-2}.
\end{aligned}
\tag{24}
$$

For the first line with $i=0$, (22) first gives $F_1r_0+Y_{1,2}r_{0,2}+E_{0,5}$. Replacing the first two terms by $J_1r_0$ costs $Y_{1,2}(r_{0,3}+r_{0,4})+Y_{1,3}r_0=O(h^5R^{-2})$. For $i=1$ the replacement of $F_2$ by $J_2$ costs $O(h^4R^{-2})$, which is the allowed remainder. The $i=2$ identity already has target $J_3=F_3$. This checks the source matching explicitly.

Only three reduction steps and finitely many windows occur. No convergence of an infinite superadiabatic expansion, no child kinetic commutator hierarchy, and no inverse retained crossing gap are required.

## Physical localization

In physical moving-box variables all leading maps use the same generator

$$
\mathfrak H(t)=H^v(t)-ihG_t,
\qquad
V_tF_i=\chi_i(\mathfrak H(t))I_t\phi_i(K).
\tag{25}
$$

For a derivative in a fixed Kato frame, the physical expression is the covariant derivative $\nabla_t=\partial_t-G_t$. Thus every occurrence of $\dot F_i$, $\dot Y$ and the Sylvester source in (17) has an intrinsic expression in terms of the same $\mathfrak H$, $I_t$ and $\nabla_t$, independently of the starting time of the frame transport.

Two overlapping Dirichlet boxes have the same differential expression on their common interior. The geometric resolvent identity inserts a commutator supported in the intervening collar. Equations (11)–(13), applied with more nested cutoffs, make this difference arbitrary-order small on captured inputs, including the local kinetic graph. For the clamped resolvent, the additional difference $B(H_j)-B(H_k)$ has the same property by compact-filter functional calculus; its resolvent identity therefore has no new nonlocal term of fixed size. The fast comparison uses (14)–(15) and the fast-kernel tails. Parameter derivatives insert only the factors already estimated in (5). Consequently neighboring realizations of every map and source in (22) agree on the common captured interior to $O(h^NR^{-N})$, for any prescribed $N$.

After multiplying by the physical output cutoff and extending by zero, every reconstructed vector lies in the full operator domain. Its cutoff source obeys

$$
\|[H^v,\eta]w-ih\dot\eta w\|
\le C\frac hR\|p_{\rm phys}w\|_{\rm collar}
+C\frac{h^2} {R^2}\|w\|_{\rm collar}
+\text{a fast-kernel tail}.
\tag{26}
$$

The arbitrary-order collar estimates make (26) smaller than $h^5R^{-2}$. This is precisely where the former $O(h^2)$ Cook floor is removed: the leading $Y_{0,2}u_0$ now uses its actual collar graph, rather than its global $O(h^2R^{-3/2})$ kinetic bound.

Choose the usual bounded-overlap dyadic time partition, with $|\dot\theta_j|\le C/R_j$. In $h\sum_j\dot\theta_jJ_{i,j}u_i$, subtract one common-interior realization using $\sum_j\dot\theta_j=0$. The neighboring-box estimate makes the resulting source arbitrary-order small. Gluing $r_i$ produces only the same type of difference between $J_{i+1,j}$ and $J_{i+1,k}$ on their localized source ranges. Thus (24) survives actual output localization and time gluing on the captured families.

## Forward source

The source-range step must also be repeated; the norm bound on $r_i$ alone would not suffice. The formulas (17) and (22) consist of the exact filters, clamped resolvents, external derivatives and fiber maps just treated. Their base locality sends a captured child-position support into a slightly larger one at each source time. They also have the external phase-space locality used in [effective propagation](binary-effective-propagation.md#source-range): commuting with a smooth cutoff of $(y-(T_0+t)p_y)/R_t$ translates the external coordinate by $O(h)$ and shifts its momentum by $O(h/R_t)$. Only external coefficient derivatives occur. Resolvent identities and (5) give every prescribed power of $h$ across separated outer position/momentum collars. The right and left smooth $K$ filters supply the fixed energy graphs.

Use slightly larger child-energy and outer-momentum cutoffs on each source, with their product-energy rectangle inside the next reconstruction plateau. The resulting source has a finite decomposition of the same form as in the first-insertion argument,

$$
r_i(s)u_i(s)=\chi_{A,i}(A_h)\theta_{i,s}(B)
\sum_\alpha b_{i,\alpha}(p_y)q_{i,\alpha,s}(y)g_{i,\alpha}(s)
+\varepsilon_{i,\rm cut}(s),
\tag{27}
$$

where the supports lie in fixed inner outgoing collars and

$$
\sum_\alpha\|g_{i,\alpha}(s)\|\le Ch^{i+2}R_s^{-2},
\qquad
\|\varepsilon_{i,\rm cut}(s)\|\le Ch^{i+5}R_s^{-3/2}.
\tag{28}
$$

For example, the outer tail is bounded both by $Ch^{i+2}R_s^{-2}$ and by $C_Nh^{i+N}$. Their geometric-mean interpolation with weights $3/4$ and $1/4$, taking $N=14$, gives the second estimate. The base and exact-child filter tails are already stronger. Enlarge the plateau before inserting the cutoffs; a smooth filter is not treated as a projection. Use the displayed cutoff part of (27) as the source in (1), continuing to denote its bounded source map by $r_i$. Keep $\varepsilon_{i,\rm cut}$ as a physical defect. Thus the forward capture is applied to explicitly captured births, rather than to a small uncontrolled source remainder.

Only three successive source families are needed. Choose their child radii $b_i$, outer widths $d_i$ and final collars successively, with fixed strict margins, and then choose the outer speed large enough for the largest child ceiling. For $0\le s\le t$, the available child distance is

$$
b_{i+1}R_t-b_iR_s-V_i(t-s)
=(b_{i+1}-b_i)R_s+(b_{i+1}-V_i)(t-s)\ge\delta_iR_t,
\tag{29}
$$

with $V_i>2c_Q\sqrt{\Lambda_i}$. The free outer support has the analogous positive-margin identity. The exact child supercharge wave estimate and free nonstationary phase therefore propagate every source in (27) into the next captured family, uniformly for its whole future. This argument remains valid through child collapse.

Induction in (1) now gives $\|u_i\|=O(h^i)$, fixed child energy and outer momentum windows, and arbitrary-order collar tails for $u_i$, $A_hu_i$ and $p_y^2u_i$. Local child IMS gives the required kinetic collar graph; its global bound is allowed to grow like $h^i\sqrt{R_t}$. No uniform inequality $p_B^2\le CA_h$ is assumed. This completes the source capture needed in the preceding physical localization argument.

## Cook comparison

Use (1), (23) and (24). The three retained sources cancel exactly, leaving

$$
(\mathbb H_h-ih\partial_t)v_h
=\mathcal E_0u_0+\mathcal E_1u_1+\mathcal E_2u_2
+\mathcal R(J_3)u_3
+\text{the source-cutoff and arbitrary-order collar errors}.
\tag{30}
$$

Each displayed term is $O(h^5R_t^{-2})$. Equation (28) supplies the weaker integrable decay $O(h^5R_t^{-3/2})$ for the source-cutoff changes, proving (2).

For $i=0,1,2$ the coefficient integral

$$
a_{i+1,h}=-\frac ih\int_0^\infty
e^{isK_h/h}r_i(s)u_i(s)\,ds
\tag{31}
$$

converges with norm $O(h^{i+1})$, and its tail is $O(h^{i+1}R_t^{-1})$. Set $a_{{\rm out},h}=f_h+a_{1,h}+a_{2,h}+a_{3,h}$. All its summands lie in a fixed reducing child-energy/outer-momentum channel space. Every $J_i$ tends on its captured coefficient to the same leading vacuum embedding: the extra $Y$ terms are $O(h^2R_t^{-2})$ or smaller, and the filtered leading correction tends to zero by the established binary estimate. Hence $v_h(t)$ tends to the corresponding comparison wave. Integrating (2), divided by $h$, proves (3) with the already constructed wave operator.

The construction uses only actual operator-domain maps and common-form differentiation. The contour locality, its fast-barrier extension and the fourth-order source-matching subtraction in (22) are the additional ingredients beyond three formal insertions. The resulting $O(h^4)$ binary comparison is sufficiently accurate to preserve an independently matched $h^3+O(h^{7/2})$ interface overlap. This note supplies that asymptotic comparison, not the still separate interface overlap or a BFSS positive-point-spectrum exclusion.

## Batch 038 continuation

The [fifth-order comparison](binary-fifth-order-comparison.md) extends this actual construction by one reconstruction level and one captured source. Its explicit fifth-degree source subtraction gives generator defect $O(h^6(1+t)^{-3/2})$, Cook error $O(h^5)$ and a matching local physical range estimate with fourth-order endpoint dressing. It does not supply a new contact passage coefficient by itself.
