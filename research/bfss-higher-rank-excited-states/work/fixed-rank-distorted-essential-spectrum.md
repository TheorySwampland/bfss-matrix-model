# Fixed-rank distorted essential spectrum

Date: 2026-10-16. Batch: 046. Status: a global Fredholm theorem and Fredholm-essential spectral identification for the actual fixed-rank balanced deformation. The unit [entry](../ENTRY.md) was read in full. The new deduction awaits independent review. All channel models retain their complete proper-child spectra and form domains; no discrete internal-energy window is selected.

## Result

Fix $N\ge2$ and the single global coordinate family $\Phi_s^{(N)}$ constructed in [fixed-rank balanced deformation induction](fixed-rank-balanced-deformation-induction.md). Let $H_N(i\theta)$ be its actual physical sectorial realization on the original cancelling form domain $\mathcal Q_N$. Choose a sufficiently small fixed angle common to the finitely many relevant child and channel estimates, and put $a=e^{-2i\theta}$.

For every proper partition $\mathcal P=(n_1,\ldots,n_k)$, $k\ge2$, let

$$
K_{\mathcal P}(i\theta)
=\sum_{a=1}^kH_{n_a}^{\rm phys}(i\theta)+aT_{C,\mathcal P}
\tag{1}
$$

be the operator associated with the full channel form. The Hilbert space is the graded tensor product of the physical child spaces, the complete center Clifford module, and $L^2(\mathbb R^{9(k-1)})$, restricted by the finite equal-block exchange action. The center kinetic metric is the trace-metric Jacobi metric. A rank-one child contributes the scalar zero operator. Define

$$
\Sigma_{N,\theta}
=\bigcup_{\mathcal P\ {\rm proper}}\sigma(K_{\mathcal P}(i\theta)).
\tag{2}
$$

Then

$$
\boxed{
\sigma_{\mathrm{ess,F}}(H_N(i\theta))=\Sigma_{N,\theta}.
}
\tag{3}
$$

For $z\notin\Sigma_{N,\theta}$, $H_N(i\theta)-z$ is Fredholm of index zero. Its resolvent is meromorphic on that complement, with finite-rank principal parts. The channel-spectrum theorem gives the explicit equivalent set

$$
\boxed{
\Sigma_{N,\theta}
=\bigcup_{\mathcal P\ {\rm proper}}
\left(\sum_{a=1}^k\sigma(H_{n_a}^{\rm phys}(i\theta))
+e^{-2i\theta}[0,\infty)\right).
}
\tag{4}
$$

The finite spectral sums in (4) are closed. They include every proper-child continuum, nonreal spectral point, and threshold accumulation permitted by the actual child operators. No replacement by a set of discrete child eigenvalues is made.

Every preserved ordinary-type or other reducing symmetry sector has the Fredholm upper inclusion and index-zero conclusion off the same set (2). Equality with (2) in a specified sector requires its own channel-admission argument and is not asserted. The final corollary identifies positive physical eigenvalues with simple real distorted poles away from (2), with multiplicity divisible by $256$ on the complete physical space. It does not exclude such eigenvalues.

## Actual input

The global family has the common physical form $q_{N,s}$ and bounded actual differential charges on $\mathcal Q_N$. For a sufficiently large scalar shift $c_N$,

$$
\operatorname{Re}q_{N,i\theta}[u]+c_N\|u\|^2
\ge c\|u\|_{\mathcal Q_N}^2,
\qquad
|q_{N,i\theta}[u,v]|
\le C\|u\|_{\mathcal Q_N}\|v\|_{\mathcal Q_N}.
\tag{5}
$$

The same estimates hold at $-\theta$, with the same real form domain, and the actual form-adjoint identity is $q_{N,i\theta}^*=q_{N,-i\theta}$.

The [fixed-partition complement and Schur theorem](fixed-rank-complement-schur.md) supplies, for every separated partition tube, a fixed real covariant fast projection $P=JJ^*$ that preserves the actual form domain. Its true-normal reference retains all child forms and the complete coarse orbit momentum before imposing Gauss invariance. On $Q=1-P$ the actual complex form has an energy-antidual inverse $R_Q$ with uniform norm, and a Hilbert-space inverse of order $R^{-1}$. This assertion holds throughout the narrow relative cone.

On a padded low-potential **slow base** tube, the actual global form has the fixed-projection blocks

$$
PP=k_{\mathcal P,\theta}-z+E_R,
\qquad QP=M_R,
\qquad PQ=N_R,
\qquad
\|E_R\|+\|M_R\|+\|N_R\|\le C R^{-\beta},
\tag{6}
$$

between the full retained and complementary form spaces, for some fixed $\beta>0$. Its exact Schur remainder is $V_R=E_R-N_RR_QM_R$. Both mixed directions are retained separately at complex parameter. The fixed [vacuum-domain theorem](fixed-rank-vacuum-reduction.md) identifies the retained coefficient with exactly the physical channel in (1), including graded exchange and no extra fast-line character.

The distinction in (6) is essential. The [rank-five obstruction](global-product-schur-obstruction.md) rules out the corresponding vanishing retained-block estimate for the global map on the entire relative cone. The construction below uses (6) only on low-potential pieces and uses a separate actual inverse on every coercive piece.

## Full channel inverse and spectral geometry

The channel is realized by the sum of the actual child forms and the free center form on their intersection domain $\mathcal V_{\mathcal P}$. This is a closed sectorial form after a fixed shift. The finite exchange projection commutes with it, so restriction is a reducing sectorial realization.

The [full channel resolvent theorem](fixed-partition-channel-resolvent.md) proves that every $z\notin\sigma(K_{\mathcal P}(i\theta))$ has a locally uniform inverse

$$
(K_{\mathcal P}(i\theta)-z)^{-1}:
\mathcal V_{\mathcal P}^*\longrightarrow\mathcal V_{\mathcal P}.
\tag{7}
$$

This conclusion uses the actual Hilbert resolvent, not an estimate by inverse spectral distance. Explicitly, let $G_c$ be a coercive shifted form inverse and let $i_{\mathcal P}:\mathcal V_{\mathcal P}\hookrightarrow\mathscr H_{\mathcal P}$ be the form-to-Hilbert inclusion. Then

$$
G_z=G_c+(z+c)(K_{\mathcal P}(i\theta)-z)^{-1}i_{\mathcal P}G_c,
\tag{8}
$$

The energy estimate makes the Hilbert resolvent bounded into the form domain, so (8) is well defined and solves the full form equation. No nonselfadjoint square-root-domain identification is used.

The [fixed-rank channel spectrum](fixed-rank-channel-spectrum.md) proves (4). Its primary argument first groups the complete internal tensor sum as $A_{\mathcal P}$. Fourier transformation in the center variables gives the fibers $A_{\mathcal P}+at$, $t\ge0$. Compact $t$ intervals use the full resolvent; large $t$ uses coercivity. Consequently

$$
\sigma(K_{\mathcal P}(i\theta))
=\sigma(A_{\mathcal P})+a[0,\infty).
\tag{9}
$$

A generic sphere patch in center Fourier space has disjoint translates under the finite exchange group. Averaging a vector over these translates embeds a reducing copy of the complete internal sum into the exchange-fixed angular space. Thus exchange does not remove any point of (9). The explicit child Minkowski sum uses the holomorphic-semigroup tensor-sum theorem with the actual form realization identified; it is not a generic assertion about arbitrary nonnormal sums.

Only shifted numerical-sector bounds are needed. Each child form is coercive after a scalar shift, so all relevant spectra have a common finite lower bound on their real parts. The narrow shifted sectors also imply closedness of the finite child spectral sums: a convergent sum bounds the real and imaginary parts of every summand after those shifts. Thus (2) is a finite union of closed sets, and

$$
\Sigma_{N,\theta}+a[0,\infty)=\Sigma_{N,\theta},
\qquad
\Sigma_{N,\theta}\subset\{\operatorname{Re}z\ge-C_N'\}.
\tag{10}
$$

If $z\notin\Sigma_{N,\theta}$, the path $z-ta$, $t\ge0$, remains outside it and eventually enters a common left half-plane. The complement is therefore path connected. No unproved unshifted physical spectral wedge is used in this argument.

## Analysis partition and coercive piece

Keep the global coordinate map fixed. Modify only the partition used to analyze its form. The [simultaneous cluster support construction](simultaneous-cluster-support.md) and the [fixed-rank cover](fixed-rank-cluster-cover.md) supply finitely many true-normal channel charts, fixed external widths, and a coercive complement.

Choose channel cutoff supports inside the smaller low-potential region, with their **slow-base projections** compactly contained in the padded base domains of (6). Multiply the channel cutoffs by a smooth low-potential gate. Its transition is assigned to the coercive part, rather than continuing to use the channel product model there. Normalize the resulting finite family to a squared invariant partition

$$
\chi_{\rm int}^2+\chi_{\rm c}^2+
\sum_{\mathcal P,\ell}\chi_{\mathcal P,\ell}^2=1.
\tag{11}
$$

The index $\ell$ records the finite shape pieces. Each low-potential channel cutoff has a padded slow multiplier $\alpha$ equal to one on the entire slow projection of its support. The padding includes the fixed fast fiber and the normal comparison segments. A cutoff defined solely by a sharp ambient potential condition would not supply this property and would generally fail to commute with $P$.

Normalized shape and relative-size cutoffs have gradients $O(\rho^{-1})$. The fixed-fast and potential-gate derivatives are bounded, and their support is coercive: $V_N\ge c\rho^2$. For example, on $V_N(b)\asymp\rho^2$ with fixed external width, the exact curvature expansion preserves this bound after increasing the radius. There the separate bosonic form controls the kinetic energy and the $\rho^2$-weighted norm. The actual global common-form estimate then gives a coercive form inverse for bounded $z$, once the exterior radius is large.

The physical cutoff commutator estimate is

$$
\|[H_N(i\theta),\chi]\|_{
\mathcal Q_N\to\mathcal Q_N^*}
\le C R^{-1/2}
\tag{12}
$$

on noncompact transitions beyond radius $R$. Its bounded-gradient coercive part is $O(R^{-1})$. The proof is the actual differential-form calculation in [fixed-rank cutoff parametrix](fixed-rank-cutoff-parametrix.md), using the weighted kinetic bound from the fixed-rank cover. Bounded-interface commutators are compact between the form spaces by local $H^1$ control and Rellich. No decaying principal coefficient is declared compact on its own.

## Exterior blocks before the Schur elimination

The annular estimates (6) must be assembled before forming the nonlocal Schur remainder. A smooth dyadic partition in the slow center radius commutes with $P$. Apply its differential-form IMS identities to $E_R$ and separately to both mixed blocks $M_R,N_R$. The localization derivative errors are $O(R^{-2})$, and the sums of localized retained and complementary energy norms are uniformly bounded.

This produces exterior blocks $E,M,N$ on one padded exterior base with

$$
\|E\|+\|M\|+\|N\|\le C R^{-\beta'}
\tag{13}
$$

for some $\beta'>0$. Use the single exterior complementary inverse, already available from the fixed-$Q$ coercivity theorem, and only then form

$$
V=E-NR_QM.
\tag{14}
$$

The nonlocal expression (14) is never commuted through a dyadic or slow cutoff. This order gives the needed exterior form estimate directly from the local differential forms.

## Nested cutoff reconstruction

Fix $z\notin\Sigma_{N,\theta}$. Let $\mathcal W_D$ be the retained form domain on one padded low-potential exterior base, and let $\mathcal V_{\mathcal P}$ be its full unrestricted channel form domain. Multiplication by the slow cutoff defines a bounded map $\alpha:\mathcal V_{\mathcal P}\to\mathcal W_D$. Extend the local Schur error to the full channel by

$$
W=\alpha^*V\alpha.
\tag{15}
$$

The norm in (13) makes this extension small. The full inverse (7) and a Neumann series give an inverse for $K_{\mathcal P}(i\theta)-z+W$ on its full form spaces. This does not assert an inverse of the Dirichlet base model.

For a local source $(h_P,h_Q)$, solve

$$
\begin{aligned}
f&=(K_{\mathcal P}(i\theta)-z+W)^{-1}
\alpha^*(h_P-NR_Qh_Q),\\
f_{\rm loc}&=\alpha f,\\
w&=R_Q(h_Q-Mf_{\rm loc}),
\qquad u=Jf_{\rm loc}+w.
\end{aligned}
\tag{16}
$$

The complementary equation is exact throughout its local form domain. If a retained test vector is supported where $\alpha=1$, the full model equation in (16) gives exactly its local Schur equation. This uses locality of the differential model $K_{\mathcal P}$ and the identity $W=\alpha^*V\alpha$; it does not commute $V$ through $\alpha$. Hence $u$ solves the actual weak equation against every test vector supported where the final channel cutoff is nonzero.

Equation (16) gives a uniformly bounded local solution map from localized global form-antidual sources into the local actual form space. The inverse constants may depend on the fixed $z$ and are locally uniform off the closed channel set. No spectral-distance bound for a nonnormal child is required.

## Global regularizer

Use (16) on every channel piece, the actual exterior coercive inverse on $\chi_{\rm c}$, and a fixed sufficiently negative interior Dirichlet inverse on $\chi_{\rm int}$. Apply these maps to the corresponding localized source, multiply the resulting vectors by the same final cutoffs, and sum.

For the form map $\mathbb H_\theta(z):\mathcal Q_N\to\mathcal Q_N^*$ the resulting bounded operator $G_{\rm raw}$ satisfies

$$
\mathbb H_\theta(z)G_{\rm raw}
=I+E_R+C_R,
\qquad \|E_R\|\longrightarrow0,
\qquad C_R\text{ compact}.
\tag{17}
$$

The channel equation is exact on each final cutoff support by (16); the remaining exterior terms are precisely the commutators in (12). The bounded interior inverse and its commutators are compact remainders. Increasing $R$ makes $I+E_R$ invertible and yields a right regularizer modulo compact maps. Apply the same construction at $-\theta,\bar z$ and take its form adjoint to obtain a left regularizer. Thus $\mathbb H_\theta(z)$ is Fredholm.

The passage to the actual associated operator is explicit. Let $i:\mathcal Q_N\hookrightarrow\mathscr H_N$, $j=i^*$, and choose $c$ such that the shifted form map $F_c$ is invertible. Put $C=F_c^{-1}j$ and $B=i$. Then

$$
\mathbb H_\theta(z)=F_c\bigl(I-(z+c)CB\bigr),
\qquad
H_N(i\theta)-z
=\bigl(I-(z+c)BC\bigr)(H_N(i\theta)+c).
\tag{18}
$$

The bounded $I-UV/I-VU$ Fredholm identity gives equal Fredholm status and index in (18). In particular the form regularizer composed with $j$ is not silently assumed to take values in $D(H_N(i\theta))$. An operator-domain regularizer can instead be built from a form regularizer $G$ as

$$
(H_N(i\theta)+c)^{-1}
\bigl[I+(z+c)iGj\bigr],
\tag{19}
$$

with its errors computed using (17) and the corresponding left identity. Its range lies in the actual operator domain by construction.

This proves the upper inclusion in (3). Along the path $z-ta$ in (10), the Fredholm index is constant and eventually equals zero in the left half-plane where (5) gives the actual inverse. Hence the index is zero everywhere off (2). Analytic Fredholm theory on the connected complement gives the stated meromorphic resolvent.

## Nonnormal internal spectral vector

For the opposite inclusion use the full internal sum $A_{\mathcal P}$, rather than trying to choose an approximate vector separately in each child. Fix $\lambda\in\sigma(A_{\mathcal P})$. Exactly one of the following alternatives suffices.

* If $A_{\mathcal P}-\lambda$ is not bounded below, there are unit vectors in its operator domain with residual norm tending to zero.
* If it is bounded below, its range is closed. Since it is not invertible, that range is proper, and $\ker(A_{\mathcal P}^*-\bar\lambda)\ne0$.

Thus either the operator or its adjoint has unit approximate vectors $v_n$ with bounded operator graph norm. The shifted coercive energy estimate bounds their common internal form norms uniformly. Approximate each in that form norm by the algebraic tensor product of physical compact child form cores, including a fixed finite center Clifford vector. Continuity of the form map preserves the vanishing form residual. After normalization, in one fixed sign $\varepsilon\in\{+1,-1\}$ this gives

$$
\|v_n\|=1,
\qquad \sup_n\|v_n\|_{\mathcal V_{\rm int}}<\infty,
\qquad
\|\mathbb B_\varepsilon(\lambda_\varepsilon)v_n\|_{
\mathcal V_{\rm int}^*}\longrightarrow0,
\tag{20}
$$

where $\mathbb B_\varepsilon(\lambda_\varepsilon)$ is the form map of $A_{\mathcal P}(i\varepsilon\theta)-\lambda_\varepsilon$, with $\lambda_+=\lambda$ and $\lambda_-=\bar\lambda$. The adjoint alternative includes residual spectrum without assuming that every child spectral point has right approximate eigenvectors.

## Escaping physical channel packet

Fix $z=\lambda+at$ in one channel set, $t\ge0$, and choose $\xi\in\mathbb R^{9(k-1)}$ with $|\xi|^2/2=t$. Let $C_0$ be a generic separated center shape whose finite exchange images are distinct. Choose smooth normalized center packets

$$
f_n(C)=L_n^{-9(k-1)/2}
f\bigl((C-R_nC_0)/L_n\bigr)e^{i\xi\cdot C},
\qquad L_n\to\infty,\quad L_n/R_n\to0.
\tag{21}
$$

Their free kinetic residual at $t$ tends to zero in $L^2$, and their center form norms remain bounded. In the adjoint alternative use the same real free kinetic energy and the conjugate coefficient $\bar a$.

After choosing the compact internal core vector $v_n$, choose $R_n$ larger than its entire child-support radius divided by the fixed relative width, larger than the square root of the maximum child potential on that support divided by the low-potential threshold, and larger than all chart and comparison radii. Also require $R_n\gg L_n$. Then the whole product support lies strictly inside a padded low-potential channel tube:

$$
\sum_a|B_a|\ll R_n,
\qquad V_N(b)\ll R_n^2,
\qquad
\min_{a\ne d}|c_a-c_d|\asymp R_n.
\tag{22}
$$

This selection is possible for every compact form-core approximation; no restriction is placed on the original child's spectrum or on the operator's domain.

Project the tensor packet onto the physical finite exchange space by averaging its translates. The center supports are disjoint for large $n$, so the normalized average has unit norm and preserves the vanishing residual and bounded form norm. The fixed vacuum section has no additional exchange character. Denote this retained packet by $F_n$ and embed it into the actual parent by

$$
u_n=JF_n.
\tag{23}
$$

The vacuum-domain theorem gives $\|u_n\|=1$ and uniformly bounded parent form norm. The retained model residual tends to zero by (20)–(21). The actual $PP$ error and the relevant mixed block in (6) tend to zero as $R_n\to\infty$. Testing against the retained and complementary decomposition therefore gives

$$
\|\mathbb H_{\varepsilon\theta}(z_\varepsilon)u_n\|_{
\mathcal Q_N^*}\longrightarrow0,
\qquad z_+=z,\quad z_-=\bar z.
\tag{24}
$$

To pass from local to global test vectors, insert a smooth padded tube cutoff equal to one near the support of $u_n$. Its multiplication norm on the actual form space is uniformly bounded by the charge product rule. Locality makes insertion exact in the pairing, so (24) is a global form-antidual estimate. No operator-domain norm approximation of a complex child eigenvector is used.

The supports of $u_n$ escape to infinity. They are weakly null in the real parent form space: pair first with a compact physical form-core vector, whose charge and function supports eventually become disjoint, and then use density and the uniform form bound. A Fredholm form map cannot have a weakly null bounded sequence with norm bounded below and residual tending to zero. In the adjoint case the same conclusion applies to the form adjoint, which is Fredholm exactly when the original form map is. Equation (18) transfers this failure to the associated operator.

Thus every point in (2) is in the Fredholm essential spectrum of the actual global operator. Together with the upper inclusion this proves (3).

## Positive real pole away from the channel set

Assume $0<\theta<\theta_N$ and put $\Omega_\theta=\mathbb C\setminus\Sigma_{N,\theta}$. The actual fixed-rank map fixes the origin, has uniformly small $D\Phi_s-I$, and has bounded correction derivatives of every fixed finite order. On the gauge-averaged polynomial Gaussian space $\mathscr D_N$, its entire-test pullback $T_s$ therefore has Gaussian decay and lies in the common charge domain. The [complex Gaussian totality proof](su2-real-distorted-pole.md#complex-gaussian-totality) applies in the finite dimension $9(N^2-1)$ and gives totality of both $T_{i\theta}\mathscr D_N$ and $T_{-i\theta}\mathscr D_N$. The real unitary identity and common-form holomorphy give, initially near a sufficiently negative spectral parameter,

$$
\langle T_{-i\theta}\psi,
(H_N(i\theta)-z)^{-1}T_{i\theta}\phi\rangle
=\langle\psi,(H_N-z)^{-1}\phi\rangle,
\qquad \psi,\phi\in\mathscr D_N.
\tag{25}
$$

No unshifted all-rank spectral wedge is needed to reach a positive real point outside the channel set. If $z\in\Omega_\theta$ has positive imaginary part, the path $z-ta$, $t\ge0$, stays in $\Omega_\theta$ by (10), its imaginary part increases, and it reaches the common left half-plane. Hence $\Omega_\theta\cap\{\operatorname{Im}z>0\}$ is connected to the initial region through the physical resolvent domain. Meromorphic continuation of (25), and totality of both test families, remove every possible distorted pole there and extend (25) throughout this upper-half-plane region.

Fix $E>0$ with $E\notin\Sigma_{N,\theta}$. Closedness of the channel set supplies a full complex neighborhood of $E$ in $\Omega_\theta$. For $z=E+i\eta$, self-adjointness of $H_N\ge0$ gives $\|(H_N-z)^{-1}\|\le\eta^{-1}$ and

$$
-(z-E)(H_N-z)^{-1}\longrightarrow P_E
\quad\text{strongly as }\eta\downarrow0,
\qquad P_E=\mathbf1_{\{E\}}(H_N).
\tag{26}
$$

The finite Laurent expansion of the distorted resolvent, (25), and totality imply that every coefficient of order greater than one vanishes. With $\Pi_\theta(E)=0$ at a regular point and otherwise its finite Riesz projection, the remaining coefficient gives

$$
\langle T_{-i\theta}\psi,\Pi_\theta(E)T_{i\theta}\phi\rangle
=\langle\psi,P_E\phi\rangle.
\tag{27}
$$

Thus $E$ is a physical eigenvalue if and only if it is a distorted pole. Every such pole has order one, is semisimple, and has

$$
\dim\ker(H_N-E)
=\operatorname{rank}\Pi_\theta(E)
=\dim\ker(H_N(i\theta)-E)<\infty.
\tag{28}
$$

The pairing (27) defines the bijection $\mathcal A_\theta(E)P_E\phi=\Pi_\theta(E)T_{i\theta}\phi$. It is well defined and onto by totality and finite dimension, just as in the [SU(4) finite transfer proof](su4-real-distorted-pole.md#finite-eigenspace-transfer). It is not an evaluation of a physical eigenfunction at complex coordinates.

For the multiplicity statement, restrict the [actual fixed-rank charge estimate](fixed-rank-balanced-deformation-induction.md#result) to physical vectors. The [original charge-domain argument](holomorphic-physical-supercharge.md#original-charge-domain) is dimension-independent and gives $D(Q_{N,\alpha}(0))=\mathcal Q_N$ and $Q_{N,\alpha}(0)^2=H_N$. Its small-relative-bound continuation, exactly as in the [SU(4) common charge-domain proof](su4-real-distorted-pole.md#actual-common-charge-domain), gives closed charges on $\mathcal Q_N$, their adjoint identity, and

$$
\begin{aligned}
Q_{N,\alpha}(s)^2&=H_N(s),
&D(Q_{N,\alpha}(s)^2)&=D(H_N(s)),\\
\{Q_{N,\alpha}(s),Q_{N,\beta}(s)\}
&=2\delta_{\alpha\beta}H_N(s)
&&\text{on }D(H_N(s)).
\end{aligned}
\tag{29}
$$

These conclusions use the anchored charge graph, not merely sectoriality of the scalar form. The actual chain rule on Gaussian tests is $Q_{N,\alpha}(s)T_s\phi=T_sQ_{N,\alpha}(0)\phi$. The charges preserve the finite Riesz space by their common square domain, so $\mathcal A_\theta(E)$ intertwines all sixteen charges, fermion parity, and the preserved compact symmetries. On the semisimple real eigenspace the normalized charges $E^{-1/2}Q_{N,\alpha}(i\theta)$ form the complex Clifford algebra on sixteen generators. Consequently the dimension in (28) is $256m_E$, and its two parity dimensions are $128m_E$ each.

This corollary concerns the complete physical space. It asserts no $256$ divisibility for an isolated ordinary representation component, no finite Riesz-space statement at a point of $\Sigma_{N,\theta}$, and no local finiteness of the positive channel set. It applies on every compact positive interval disjoint from that closed set; meromorphy then gives finitely many physical eigenvalues on such an interval.

## Limit of the conclusion

The proof establishes the complete fixed-rank channel set (4) and the actual global equality (3), with index zero and meromorphic resolvent off it. All estimates depend on the fixed rank, chosen small angle, and finite geometric margins. No uniform-in-rank deformation angle or estimate is asserted.

The argument does not identify the exact channel set in a prescribed ordinary or superspin sector, turn child continua into isolated thresholds, prove local finiteness of positive threshold sums, or exclude normalizable positive-energy states. Those issues require additional symmetry and point-spectrum information.
