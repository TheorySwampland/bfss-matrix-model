# Fixed-rank global current and first moment

Date: 2026-10-20. Batch: 060. Status: a fixed-rank theorem obtained by a finite induction through the cluster partition lattice, followed by the actual weak charge-current argument. The induction retains complete child operators and includes every inherited threshold. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Theorem

For each fixed integer $n\ge2$ and each finite $M>0$, there is a finite constant $C_{n,M}$ such that the physical SU($n$) BFSS Hamiltonian satisfies

$$
\boxed{
H_n\psi=E\psi,\qquad 0<E\le M
\quad\Longrightarrow\quad
\|\langle X\rangle^{1/2}\psi\|^2
\le C_{n,M}\|\psi\|^2.
}
\tag{1}
$$

Every spatial angular type, superspin, child continuum, and child threshold is included. The estimate is uniform as $E\downarrow0$ within the positive spectrum. Its constants need not be uniform as $n$ or $M$ increases.

It follows that

$$
\boxed{
\sum_{0<E\le M}\dim\ker(H_n-E)<\infty
\qquad(n<\infty,\ M<\infty).
}
\tag{2}
$$

Thus positive point spectrum cannot accumulate at any finite nonnegative energy, even when angular sectors vary. The theorem permits an empty positive point set, a finite positive point set, or an unbounded positive point set. It does not decide the existence question in the research problem.

The proof is not an iteration of nonthreshold spectral estimates. The geometric induction constructs a common principal field at each fixed rank. The source transfer uses the exact child Hamiltonians and does not assume any child moment or point-finiteness theorem. These two finite constructions prove (1) directly at the chosen rank.

## Finite geometric induction

Fix a maximum rank $n$ before choosing any geometric parameter. Consider the finite family of positive integer mass lists obtained by contracting subsets of at most $n$ unit labels. For each list with $m$ entries, use its mass-normalized center space

$$
Z_{\mathbf m}
=\left\{(z_1,\ldots,z_m):\sum_i m_i z_i=0\right\},
\qquad \dim Z_{\mathbf m}=9(m-1).
\tag{3}
$$

The common weight is

$$
w_{\mathbf m}
=\sum_T \rho^{-5}
\prod_{\substack{C\text{ internal in }T\\C\ne\text{root}}}
\rho_C^{-9/2},
\tag{4}
$$

with coefficient one for every labeled rooted binary tree. The [fixed-rank cluster plateau current](fixed-rank-cluster-plateau-current.md) proves the following simultaneous induction over the number $k$ of blocks.

The binary construction supplies the first stage. At stage $k=3,\ldots,m-1$, flatten the entire normal space $X_{\mathcal P}$ of each $k$-block partition $\mathcal P$, using one common scalar radius floor for every partition and mass list at that stage. The same-stage overlaps are protected: if $\mathcal P\ne\mathcal Q$ have $k$ blocks, their equivalence-relation join has fewer than $k$ blocks. Two narrow tubes therefore meet only inside an earlier plateau, unless their join has one block, which is impossible away from the total origin for sufficiently narrow tubes. The replacement points remain in that earlier plateau, so both corrections vanish on the overlap.

Every active earlier partition on a sufficiently narrow new tube coarsens the new partition. Otherwise two labels in a small new block would belong to distinct earlier macro blocks with a fixed positive separation. Each earlier correction is radial in its complete normal space. For $\mathcal Q$ coarser than $\mathcal P$,

$$
X_{\mathcal P}\subset X_{\mathcal Q},
\qquad
|x_{\mathcal Q}|^2
=|x_{\mathcal P}|^2+u_{\mathcal Q}(y_{\mathcal P})^2.
\tag{5}
$$

Consequently the entire old field is radial in $x_{\mathcal P}$, including across activation boundaries of earlier corrections. The new normal composition is therefore well defined and convex. These are statements about the actual stored corrections, rather than radiality of an arbitrary nested composition.

The scalar profiles are coherent under contraction. Before stage $k$, restriction to the macro space of a $k$-block partition equals the completed construction on its $k$ contracted masses. Earlier stages have fewer than $k$ blocks, so their radius replacements can be made inside that macro space and commute exactly with restriction. The new stage changes that restriction to an inflated macro value; the proof uses this actual value as the chart potential and does not identify it with an independently chosen canonical field.

The induction reserves width inside every earlier plateau and may halve its guaranteed width at each later stage. If a new partition refines an earlier one, its inflation remains in that earlier normal space and uses the reserved slack. Otherwise their join is strictly coarser, and the hierarchical width choices put the intersection inside that deeper protected plateau. The finite number of stages leaves a positive final width for every partition.

The induction has finitely many stages and finitely many partitions at each stage. All geometric margins and finite derivative bounds are chosen at the fixed rank. No uniform choice over all ranks is required.

## General critical tensor

The compatible-tree contraction at a partition $\mathcal P=\{C_1,\ldots,C_k\}$ is

$$
w_{\mathcal P}^{\mathrm{comp}}
=A(x)B(y,v_1,\ldots,v_r),
\qquad
A(x)=\prod_{i=1}^{r}A_i(x_i),
\quad v_i=|x_i|^2,
\tag{6}
$$

where $r$ counts its nonsingleton blocks. The internal weight $A_i$ is the sum of binary-tree products containing every internal node of the block, including its root, all with exponent $-9/2$. If $d_i=9(|C_i|-1)$, then

$$
x_i\cdot\nabla\log A_i=-d_i/2.
\tag{7}
$$

The macro factor depends on the internal variables only through the squared radii $v_i$. On the active macro-angular compact set,

$$
Q:=B/B_0
=1-\sum_i k_i(y)v_i
+O\!\left(\frac{(\sum_i v_i)^2}{R^4}\right),
\qquad k_i=O(R^{-2}).
\tag{8}
$$

Put $s^2=\sum_i v_i$, $E_x=x\cdot\nabla_x$, and
$L_A=\Delta_x+2\nabla_x\log A\cdot\nabla_x$. Criticality in each block gives the exact identity

$$
\boxed{L_AQ=4\sum_i v_iQ_{v_iv_i}.}
\tag{9}
$$

Both $L_A$ and $E_x^2-2E_x$ annihilate every quadratic term in (8). For a normal-radial potential $U$, the purely normal weight-change expression is

$$
-\frac{U_s}{s}\frac{L_AQ}{Q}
-\left(U_{ss}-\frac{U_s}{s}\right)
\frac{(E_x^2-2E_x)Q}{s^2Q}
-U_{sss}\frac{E_xQ}{sQ}.
\tag{10}
$$

Thus the sole quadratic contribution is

$$
\frac{2sU_{sss}}{Q}\,
\frac{\sum_i k_i v_i}{s^2}.
\tag{11}
$$

The slow radius-floor anisotropy budget controls (11). It does not grow a new tensor as the number or dimensions of the blocks increase. The complete mixed macro-normal expression, including the term $-(\Delta_yU_s)E_xQ/(sQ)$, has the same small budget. The internal angular singularities remain in $A$ and have a favorable Laplacian sign.

For an incompatible tree, retain every node internal to a block of $\mathcal P$ and complete those forests. At least one newly added internal node supplies a factor $(s/R)^{9/2}$. Common tiny nodes cancel exactly. Laminarity controls the internal-crossing gradient contractions, so no lower bound is imposed on a nested internal radius.

Equations (6)–(11) are the general version of the rank-five $221$ calculation. They cover, for example, the three independent pair radii of a $222$ partition and the two anisotropic internal tree sums of a $33$ partition. These are consequences of the same block-critical identity, not separate radiality assumptions.

## One bounded principal field

The geometric construction gives a smooth convex homogeneous degree-five potential $\Phi_n$ on $Z_n\setminus\{0\}$. For every proper partition it is exactly independent of the whole internal normal coordinate on a sufficiently deep fixed cone. Put

$$
\begin{aligned}
q_n&=(5\Phi_n)^{1/5},
&
h_N&=(1+q_n/N)^{-4},
\\
\Psi_N'(u)&=u^4(1+u/N)^{-4},
&
U_N&=\Psi_N(q_n).
\end{aligned}
\tag{12}
$$

With the same common weight everywhere, the plateau note proves

$$
\operatorname{Hess}U_N\ge0,
\qquad
\mathcal R_{w_n}[U_N]\ge c_nh_N\rho,
\qquad N>0.
\tag{13}
$$

The bounded-current induction applies the exact composition derivatives at each stage, uniformly over the compact cutoff parameter $q_n/(N+q_n)$. It does not infer (13) merely from positivity of the unbounded potential.

For a proper cluster $C$, its partition into $C$ and all remaining singletons occurs at one of the constructed stages. Consequently, for one sufficiently small fixed $\varepsilon_n>0$,

$$
\rho_C<\varepsilon_n\rho
\quad\Longrightarrow\quad
\nabla U_N\cdot P_Cz=0,\qquad
(\operatorname{Hess}U_N)P_Cz=0.
\tag{14}
$$

Elsewhere $\rho_C\ge\varepsilon_n\rho$. Applying this alternative to each logarithmic tree derivative gives uniform bounds

$$
|\nabla U_N\cdot\nabla\log w_n|\le C_nh_N\rho^3,
\qquad
|(\operatorname{Hess}U_N)\nabla\log w_n|
\le C_nh_N\rho^2.
\tag{15}
$$

All nested radii are covered by (14), regardless of how many are small simultaneously.

## Complete product current

For a physical partition $\mathcal P$ use the complete reference

$$
K_{\mathcal P}
=\sum_{C\in\mathcal P}H_{|C|}^{\mathrm{phys}}
-\tfrac12\Delta_{\mathbb R^{9(|\mathcal P|-1)}},
\qquad S_{\mathcal P}^2=K_{\mathcal P}.
\tag{16}
$$

The center Clifford factor, graded tensor structure, and equal-block exchange restriction remain present. The macro field is the actual plateau restriction of (12), extended independently of every matrix variable of each retained child. It therefore commutes with every complete child Hamiltonian, including on noncommuting child configurations.

Choose the padded physical cover after fixing the geometric widths. Its refinement collars lie inside the relevant plateaus. In common fine Jacobi coordinates, all participating principal fields agree exactly and are inactive in every newly resolved direction.

Let $A_{\mathcal P,N}$ be the symmetric first-order macro current, and let $\mathcal E_{\mathcal P,N}$ denote its positive weighted form. Equations (13)–(15), the finite final angular jets, and the radial cutoff estimates give

$$
\begin{aligned}
\mathcal E_{\mathcal P,N}[f]
&\ge c_n\|h_{\mathcal P,N}^{1/2}R_{\mathcal P}^{1/2}f\|^2,
\\
\|R_{\mathcal P}^{-5/2}A_{\mathcal P,N}f\|^2
+\|R_{\mathcal P}^{-5/2}i[S_{\mathcal P},A_{\mathcal P,N}]f\|^2
&\le C_n\mathcal E_{\mathcal P,N}[f].
\end{aligned}
\tag{17}
$$

A fixed inner modification contributes only a bounded complete-product form error. The constants are uniform in $N$, every child spectral variable, and every actual internal scale.

## Rank-independent source transfer

The [fixed-rank hybrid current source](fixed-rank-hybrid-current-source.md) extends the actual all-rank bulk source through the entire finite incidence cover. Its new general organization is as follows.

For a coarse partition $\mathcal P$ and a finer reference $\mathcal F$, resolve every coarse block directly into its $\mathcal F$ blocks. On a noncoercive interface, each newly resolved Jacobi scale is comparable to the total annular scale $R$ by the fixed fine-center gap and weighted variance. Their direct product embedding has an actual complementary gap $c_nR$. This follows from the single-factor form estimates and

$$
\sum_j(1-P_j)\ge1-\prod_jP_j.
\tag{18}
$$

The product charge defect is a finite sum of one-factor defects in orthogonal one-excitation sectors. Its retained adjoint sees only those sectors. Thus arbitrarily many simultaneously resolved children introduce no new mixed child-charge tensor.

The minimal-domain corrected charge lift has Hilbert size $O(R^{-3/2})$, complete graph size $O(R^{-1})$, retained left inverse exactly one, and charge residual $O(R^{-5/2})$. All unaltered children remain complete nonnegative spectators. The correction may be nonlocal in spectator child variables; no spectator support is asserted.

A deep inner scale $L\ll R$ is never refined in a lateral comparison. Its entire dynamics remains inside the exact coarse child. The corrected extension is assembled only where its output satisfies $R\le CL$, which makes its $L^{-5/2}$ residual admissible in the outer $5/2$ norm. A dyadic partition in the active inner scale alone preserves this bound.

The direct and nested physical extractions are compared in the terminal fine space. The direct-sum commuting-curvature estimate controls every noncommuting terminal child simultaneously. Gaussian and actual physical graph bounds give a retained Hilbert difference $O(R^{-3/2})n_R$. Subtracting the two actual charge equations then gives the same bound in the complete retained graph. This stronger graph statement applies to the retained row after the inner adjoint extraction. The physical complement and lift correction still have only the $O(R^{-1})$ complete graph bound.

The physical complementary current is instead controlled by the improved free macro derivative

$$
\|g_R\|+\|p_{\mathrm{macro}}g_R\|
\le C_{n,M}R^{-3/2}n_R,
\qquad
\sum_Rn_R^2\le C_{n,M}\|\psi\|^2.
\tag{19}
$$

The proof uses three padded charge equations and $S^2\ge T_{\mathrm{macro}}$, in one of the finitely many center dimensions at rank $n$.

## Exact ordinary-source cancellation

Fix one physical charge and split an energy-$E$ eigenspace into its $q=\pm\sqrt E$ parts. These projections are orthogonal contractions. Construct the $q$-dependent lift separately on each part, so its partner is $h=qf$ and its second source is $G=qF$. Combining the two final weighted norms costs at most a fixed factor two. If the bulk estimate uses the finite normalized-charge orbit, apply this procedure to each of its members. No simultaneous eigenbasis for the supercharges is assumed.

The source theorem gives complete two-column equations

$$
Sf=h+B+N_{\mathrm{ord}},
\qquad
Sh=Ef+B'+N'_{\mathrm{ord}},
\qquad h=qf,
\tag{20}
$$

with actual bulk and corrected radial-source bound

$$
\sum_{\mathcal P,I,R}R^5
\bigl(\|B_{\mathcal P,I,R}\|^2+
\|B'_{\mathcal P,I,R}\|^2\bigr)
\le C_{n,M}\|\psi\|^2.
\tag{21}
$$

The ordinary cutoff columns are not assigned (21). They are combined in the common retained row. For a real squared partition $\sum_a\theta_a^2=1$, use

$$
P_\theta=\theta\theta^T,\qquad
\Gamma_j=[P_\theta,\partial_jP_\theta],
\qquad
\nabla^\Gamma(\theta f)=\theta\nabla f.
\tag{22}
$$

The covariant charge and current preserve $P_\theta$. Their exact compression cancels the signed IMS and partition-derivative terms on the common row before a positive-current estimate is taken. The remaining row mismatch has complete graph norm $O(R^{-3/2})n_R$ and consequently current cost $O(n_R^2)$. There is no linear mismatch term.

For a change of physical projection, exact macro independence and (19) bound its complementary current by

$$
C_n\left(
R^3\|p_{\mathrm{macro}}g_R\|^2
+R\|g_R\|^2
\right)
\le C_{n,M}n_R^2.
\tag{23}
$$

Subtracting the complete two-column identities of the coarse and nested retained rows leaves only defects with the $R^{-5/2}$ norm. Both ordinary source columns remain in this subtraction. Direct simultaneous refinements cover skipped levels and multiple active children; no associativity of separately cut corrected lifts is assumed.

The finite partition lattice, bounded-overlap annuli, (21), and (23) therefore give the complete estimate

$$
|\text{bulk and ordinary interface current}|
\le\epsilon\mathcal E_N+
C_{\epsilon,n,M}\|\psi\|^2.
\tag{24}
$$

## Weak identity and physical reconstruction

For an inner product conjugate-linear in the first slot, the exact weak identity associated with $Sf=h+F$, $Sh=Ef+G$ is

$$
\mathcal C_N[f]
=2\operatorname{Re}i
\left(\langle G,A_Nf\rangle-\langle A_Nh,F\rangle\right)
+2\operatorname{Re}\langle F,i[S,A_N]f\rangle.
\tag{25}
$$

At fixed $N$ the first-order coefficients are bounded. The complete-product resolvent regularization and auxiliary compact cutoff justify (25) using the unweighted charge graphs. The compact cutoff is removed before $N\to\infty$. The same compact approximants carry (22), so this justification presumes neither a first moment nor a differentiated source.

Use (17) on the weighted source, retain the signed cancellation in (24), and choose $\epsilon$ small. The resulting positive form satisfies

$$
\mathcal E_N\le C_{n,M}\|\psi\|^2
\qquad(N>0).
\tag{26}
$$

Only the upper energy bound enters: the charge factors obey $|q|\le\sqrt M$, the complementary inverse uses a fixed fast gap, and the macro momentum split is chosen above the fixed energy ceiling. No internal spectral gap or lower positive energy endpoint occurs.

On the physical cover all macro radii are comparable to $\langle X\rangle$. Fast-boundary and potential-gate terms have the required weights before projection by the established transverse localization. The fast complement and the retained comparison errors have summable first mass because

$$
\sum_R R(R^{-3/2}n_R)^2\le C\sum_Rn_R^2.
\tag{27}
$$

Hence (17) and (26) yield

$$
\int\langle X\rangle
\left(1+\frac{C_n\langle X\rangle}{N}\right)^{-4}
|\psi(X)|^2\,dX
\le C_{n,M}\|\psi\|^2.
\tag{28}
$$

The integrand weight increases to $\langle X\rangle$. Monotone convergence proves (1).

## Point multiplicity

Every normalized positive eigenvector with $E\le M$ satisfies

$$
\|\mathbf1_{\langle X\rangle>R}\psi\|^2
\le C_{n,M}/R.
\tag{29}
$$

On each fixed physical ball, the eigen-equation and bounded local polynomial coefficients give a uniform ordinary local $H^1$ bound. The finite fermionic fiber and the physical gauge restriction preserve the usual local compactness. Rellich compactness together with (29) makes the full family precompact in $L^2$.

Eigenvectors at distinct energies are orthogonal, and orthonormal bases can be chosen within each eigenspace. An infinite total point multiplicity below $M$ would contradict precompactness. This proves (2), with no angular-sector restriction.

The first moment also supplies the separate kinetic, quartic, and absolute Yukawa expectations by the established physical cutoff argument. The proof gives no increasing-rank or increasing-energy estimate for their constants. In particular, a fixed-rank point-count theorem does not decide a finite-mass accumulation question in which the rank varies.

## Zero endpoint

The source construction also covers $E=0$, without a normalized zero-energy charge orbit. If $\psi\in\ker H_n$, positivity and $Q_\alpha^2=H_n$ imply $Q_\alpha\psi=0$ for every physical supercharge. Use the singleton family consisting of $\psi$. Every charge-partner norm in the actual complement estimate is then zero.

The localized physical form identity is the zero-energy identity
$q_n[\eta\psi]=\tfrac12\||\nabla\eta|\psi\|^2$. The complementary operator retains its growing fast gap. The bulk defect is still the exact sum of the retained diagonal defect and the actual complementary feedback; its second partner $F(Q_\alpha\psi)$ vanishes. Transverse localization applies at zero, and the corrected local lift admits $q=0$ because its inverse uses the fast complementary gap.

All hybrid lifts and finite-row connections are linear. Consequently their two-column identity has $h=0$ and $G=0$. The weak current becomes

$$
\mathcal C_N[f]
=2\operatorname{Re}\langle F,i[S,A_N]f\rangle.
\tag{30}
$$

The same weighted bulk bound and signed ordinary-source transfer apply. Equations (26)–(28) therefore hold uniformly for $0\le E\le M$. In particular,

$$
\boxed{
\|\langle X\rangle^{1/2}\psi\|^2
\le C_{n,M}\|\psi\|^2
\quad(\psi\in\ker H_n),
\qquad
\dim\ker H_n<\infty.
}
\tag{31}
$$

The last assertion follows from the same local compactness and tail argument. Thus the entire point multiplicity in $[0,M]$ is finite. This extension asserts neither existence nor uniqueness of a zero mode; it uses no positive-energy normalization at the zero endpoint.

## Induction boundary

The construction closes the first-moment and point-finiteness step at every finite rank. It uses the common geometric field, complete charge source, physical projection comparison, and signed partition cancellation at their actual proved scopes. It does not infer a threshold resolvent bound from those eigenstate estimates.

A subsequent nonthreshold limiting absorption induction needs additional facts: a realized self-adjoint flow generator, the full localized current regularity, bounded complete-band child corrections, and their actual physical lifts. The [fixed-rank complete child current](fixed-rank-complete-child-current.md) proves those operator steps from the established all-rank flow and local comparison construction. Its only additional spectral premise is the complete bounded-energy point finiteness now supplied by (2) and (31).

In detail, let $\mathcal P_m=\sigma_{\mathrm p}(H_m)\cap(0,\infty)$, let $\mathcal E_m=\{0\}\cup\mathcal P_m$, and put $\mathcal E_1=\{0\}$. The inherited threshold set is

$$
\Theta_n=
\bigcup_{\substack{n_1+\cdots+n_k=n\\k\ge2,\ n_j\ge1}}
\bigl(\mathcal E_{n_1}+\cdots+\mathcal E_{n_k}\bigr).
\tag{32}
$$

It is locally finite by (2) and nonnegativity of all summands. The complete-current induction constructs nonnegative child speed functions with quadratic zeros at their actual point and inherited threshold values. It removes repeated inherited roots before multiplication, so quadratic control survives each rank step. Refining a child threshold inside a parent partition gives exactly another proper parent partition in (32).

The bounded complete-current time average includes every child atom and continuum. It uses the abstract bounded-current virial identity, rather than assuming that a threshold child eigenvector lies in a conjugate-generator domain. The actual energy-filtered Gaussian intertwiners transfer the noncompact corrections and their Hamiltonian currents with a positive Hölder modulus. A separate smoothing argument supplies the generator domain only for the nonthreshold parent atoms that must be removed. These are the operator arguments that connect point finiteness to the next rank.

Consequently, for every fixed $n$, every compact $I\subset(0,\infty)\setminus\Theta_n$, and every $s>1/2$, choose a slightly larger nonthreshold interval family $J$ and let $\Pi_{n,J}$ be its complete finite parent point projection. Then

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\left\|
\langle X\rangle^{-s}(1-\Pi_{n,J})
(H_n-\lambda-i\mu)^{-1}
(1-\Pi_{n,J})\langle X\rangle^{-s}
\right\|<\infty.
}
\tag{33}
$$

The two reduced boundary values are norm continuous through the parent eigenvalues in $I$. The same induction excludes positive singular-continuous spectrum: away from the locally finite threshold set it is excluded by (33), and a singular-continuous measure cannot be supported on the remaining countable set.

Equation (33) is a nonthreshold physical LAP. Neither it nor the first-moment theorem asserts a threshold LAP, uniform increasing-energy or increasing-rank rates, or existence of positive eigenstates.
