# SU(4) refinement neck current

Date: 2026-10-16. Batch: 049. Status: an actual comparable-scale $3+1\leftrightarrow2+1+1$ extraction and full Hamiltonian neck comparison, with the complete SU(2) child retained. The calculation also identifies why this collar result does not yet control an arbitrarily deep SU(3) child continuum. The [ENTRY](../ENTRY.md) was read in full. These deductions await independent review.

## Collar and common coefficient

Consider a $3+1$ chart, and inside its rank-three child a $2+1$ chart. Let $y\in\mathbb R^9$ be the outer Jacobi center and $x\in\mathbb R^9$ the child Jacobi center. Fix a padded overlap on which

$$
|y|\asymp R,\qquad cR\le |x|\le CR,\qquad
|B_2|\le\epsilon |x|,
\tag{1}
$$

and all three fine center gaps are at least $cR$. The constants $c>0$ and $\epsilon>0$ are fixed before taking $R\to\infty$. The child $B_2$ is a full noncommuting SU(2) matrix tuple. Its physical Hamiltonian, all angular types, and its entire continuous spectrum remain in the coefficient space.

Let $J_o$ be the actual $3+1$ external-vacuum embedding, $T$ the actual $2+1$ vacuum embedding inside its SU(3) child, and $J_f$ the direct $2+1+1$ embedding. The two extractions are

$$
L_n=T^*J_o^*,\qquad L_f=J_f^*.
$$

They include the exact orbit density, the scalar-normal coordinate change, compact fast cutoffs, and the physical Clifford identification. Both outputs belong to the same fine model,

$$
K_f=H_2^{\rm phys}+T_x+T_y,\qquad
T_x+T_y=-\tfrac12\Delta_{(x,y)},\qquad S_{f,\alpha}^2=K_f .
\tag{2}
$$

This equality of output spaces is local to the common refinement collar. It does not identify the full $H_3+T_y$ coefficient with an $H_2+T_x+T_y$ coefficient.

## Actual section comparison

There is an exact finite-matrix and vacuum-line factorization at the common fine block-diagonal base, followed by controlled phase, cutoff and displaced-base errors. These are different statements.

At a fine base $b=C+B_2$, split the external color space into the off-block colors inside the rank-three child and the colors joining that child to the outside singleton:

$$
\mathfrak n_f=\mathfrak n_{\rm in}\oplus\mathfrak n_{\rm out}.
$$

Because $b$ is block diagonal for both partitions, every $K_i=\operatorname{ad}(b_i)$ preserves this orthogonal splitting. The orbit map, its normal projection, $S=-\sum_iK_i^2$, and the fermion Dirac matrix $\mathcal D=\sum_iK_i\otimes\gamma^i$ split on the same two sectors. Therefore the Gaussian exponent and fermion complex structure of the [fixed-partition vacuum](fixed-partition-fast-vacuum.md),

$$
\Omega=(\Pi(I\otimes S^{1/2})\Pi)|_{N_b},
\qquad J_F=\mathcal D(-\mathcal D^2)^{-1/2},
$$

are direct sums. The uncut Gaussian and fermion vacuum line at this base consequently factor into the inner and outer factors. This argument permits noncommuting $B_2$; it uses block invariance, not simultaneous diagonalization of the child.

The actual positive-overlap phases use different scalar reference tuples: the direct fine reference retains the inner center $x$, whereas the coarse outer reference has a scalar rank-three child. Exact line factorization therefore does not by itself give exact section factorization. Keep the actual sections and write their phase ratio at the fine base as $\sigma(C,B_2)\in U(1)$. It is a smooth gauge-invariant scalar on the padded normalized cone. On a commuting $B_2$, the root factors can be identified with real occupied eight-planes; their overlaps are real and remain positive in these fixed small cones. Thus the two positive-overlap prescriptions agree there and $\sigma=1$.

Every first base derivative of $\sigma$ also vanishes on that commuting locus. Derivatives tangent to it vanish because its restriction is constant. An off-diagonal child derivative has a nonzero weight under the stabilizing diagonal torus, whereas $\sigma$ is invariant, so that derivative is zero. The same statement holds at a degenerate commuting tuple using its larger stabilizer. Applying the [commuting-curvature estimate](commuting-curvature-induction.md) to $\sigma-1$ and separately to its first derivatives, with the available finite higher-derivative bounds, gives

$$
|\sigma-1|\le C\kappa_2/R^2,\qquad
|d_b\sigma|\le C\kappa_2/R^3,
\qquad \kappa_2^2=\sum_{i<j}\|[B_{2,i},B_{2,j}]\|^2.
$$

No rephasing is made. The fixed direct fast cutoff need not be the product of the two nested cutoffs either; their discrepancy, with any fixed finite derivatives, is smaller than every prescribed inverse power of $R$ on the comparable-scale collar.

The nested outer section is evaluated at a child configuration containing the inner fast coordinate. It is therefore not this product away from the base. Its parameter derivative is $O(R^{-1})$ in each fixed oscillator norm. The inner fast moment is $O(R^{-1/2})$, so this dependence contributes $O(R^{-3/2})$ to the composite bra.

After the exact linear normal and density identification, the residual coordinate transition has

$$
b'=b+O(|Z|^2/R),\qquad
Z'=Z+O(|Z|^2/R),\qquad
U_F=I+O(|Z|/R),
\tag{3}
$$

with the corresponding homogeneous derivative bounds. There is no linear displacement of the fine block-diagonal base: the first gauge correction is off-block, and its commutator with a block-diagonal base is off-block. All fast frequencies in (1) are comparable to $R$. Thus $\||Z|^m\chi\|_f\le C_mR^{-m/2}$.

The proof of [regular chart graph comparison](regular-chart-graph-comparison.md) now applies with the SU(2) base variables retained. The phase difference contributes $CR^{-2}\|\kappa_2u\|$. The local quartic comparison and bounded fast width give $\|\kappa_2u\|^2\le Cq_4[u]+CR\|u\|^2$, so this has the required rate as well. Applying the fundamental theorem of calculus to the $O(|Z|^2/R)$ displacement, and using the actual local kinetic estimate
$\|\nabla u\|^2\le Cq_4[u]+CR\|u\|^2$, gives

$$
\boxed{
\|(L_n-L_f)u\|
\le CR^{-3/2}\|u\|+CR^{-2}q_4[u]^{1/2}.
}
\tag{4}
$$

This is a bound from the actual physical form domain into the fine Hilbert space. It is not an $O(R^{-3/2})$ operator bound between two full form domains. A fast derivative of a section difference can cost $R^{1/2}$; a small slow coordinate translation is not small from $H^1$ to $H^1$ without further information.

The exact trace Jacobi transformation identifies the two center coordinates in (2). The retained SU(2) Clifford factor is unchanged. The physical equal-singleton exchange acts in the same way on both sides, so the comparison restricts to its invariant subspace.

## Shared physical cutoff

Let $\eta_R$ be one real physical cutoff supported in the padded overlap. Apply both extractions to the same $\eta_R\zeta_I$, where $(\zeta_I)_I$ is the finite normalized-charge orbit of an actual eigenvector with $0<E\le M$. Use the same cutoff, rather than two independently chosen channel cone functions. Its ordinary derivative terms are $O(R^{-1})$. Fast-boundary and potential-gate derivatives have coercive physical support and are paid by the established transverse exponential estimate before projection.

Put

$$
f_{n,I}=L_n(\eta_R\zeta_I),\qquad
f_{f,I}=L_f(\eta_R\zeta_I),\qquad
h_{j,I}=L_j(\eta_RQ_\alpha\zeta_I).
\tag{5}
$$

Let $n_R$ include a bounded number of neighboring physical annular masses and charge graphs, together with the source sequences used below. The eigenvector localization identity and bounded overlap give
$\sum_RR^{2a}n_R^2\le C_{a,M}M_a^2$ whenever
$M_a^2=\sum_I\|\rho^a\zeta_I\|^2$ is finite. Equation (4) gives

$$
\|f_{n,I}-f_{f,I}\|+\|h_{n,I}-h_{f,I}\|
\le C_MR^{-3/2}n_R .
\tag{6}
$$

The principal cutoff term has a common slow Clifford symbol. More precisely, the geometric bra calculation, now including the multiplier $[Q_\alpha,\eta_R]$, gives

$$
\boxed{
\|(L_n-L_f)[Q_\alpha,\eta_R]\zeta_I\|
\le C_MR^{-5/2}n_R .
}
\tag{7}
$$

One can prove (7) without claiming that a Clifford multiplier preserves the cancelling charge graph. In the direct coordinate integral, differentiate the product of the smooth cutoff symbol and the original input. Its symbol and derivative have sizes $R^{-1}$ and $R^{-2}$, respectively. Formula (3), the Gaussian moments, and the ordinary physical kinetic estimate then give $R^{-5/2}\|\zeta_I\|+R^{-3}q_4[\zeta_I]^{1/2}$. The difference between the physical symbol and its common slow symbol is $O(|Z|/R^2)$, with the same fast-bra norm. Coercive cutoff tails are smaller than every prescribed inverse power.

This shared-cutoff hypothesis is substantive. Separate conic cutoffs have separate leading $R^{-1}$ source terms. They may be assembled into a common squared partition, but neither term may simply be omitted from its individual equation.

## Inner complementary reconstruction

The [retained supercharge calculation](fixed-rank-retained-supercharge.md) proves, on a fixed real channel,

$$
\|\Delta f\|\le CR^{-5/2}\|f\|_{\mathcal V_K},
\qquad
\|Ug\|\le C\bigl(R^{-3/2}\|g\|_{\mathcal V_Q}
+R^{-1}\|g\|\bigr),
\tag{8}
$$

where $\Delta=J^*Q_\alpha J-S_\alpha$ and $U=J^*Q_\alpha Q$. These are complete child-graph estimates. The [actual eigenvector complement](fixed-rank-eigenvector-complement.md) gives
$\|g_R\|_{\mathcal V_Q}\le CR^{-1}n_R$ and
$\|g_R\|\le CR^{-3/2}n_R$. Consequently the outer and direct-fine bulk charge defects are $O(R^{-5/2})n_R$.

The singly outer-extracted coefficient is not an eigenvector of $K_o=H_3+T_y$. Its two actual charge equations, including the shared cutoff, have the form

$$
S_of-h=F,\qquad S_oh-Ef=G,\qquad
\|F_R\|+\|G_R\|\le CR^{-1}n_R .
\tag{9}
$$

The coarse bulk part is smaller; the displayed bound allows every ordinary cutoff source. For a complementary test $z$ in the inner $2+1$ splitting,

$$
k_o[z,f]-E\langle z,f\rangle
=\langle S_oz,F\rangle+\langle z,G\rangle .
\tag{10}
$$

The exact inner complementary form has gap $cR$ on (1). Adding the spectator kinetic energy $T_y$ preserves this gap. Its mixed form has norm $O(R^{-1})$, with the complete $H_2+T_x+T_y$ graph retained. Test (10) against the inverse square root of the inner complementary form, exactly as in the inhomogeneous reconstruction in [aggregate weak virial](su3-aggregate-weak-virial.md#inhomogeneous-inner-complement). This gives

$$
\boxed{
f=T f_n+g_{\rm in},\qquad
\|g_{{\rm in},R}\|_{\mathcal V_{K_o}}\le CR^{-1}n_R,\qquad
\|g_{{\rm in},R}\|\le CR^{-3/2}n_R .
}
\tag{11}
$$

The true form domain, its boundary margins, and the finite charge orbit are used in this inverse-square-root argument. No child spectral projection or child eigenfunction expansion occurs.

Applying (8) to (11) makes the additional inner bulk charge defect $O(R^{-5/2})n_R$. Therefore the nested and direct-fine equations have the same $S_f$ and bulk residuals of that order. Their shared cutoff terms differ by (7). Subtracting the equations gives

$$
S_{f,\alpha}(f_{n,I}-f_{f,I})
=h_{n,I}-h_{f,I}+O_{L^2}(R^{-5/2})n_R .
\tag{12}
$$

Since $S_{f,\alpha}^2=K_f$ on the genuine physical domain, (6) and (12) prove the stronger actual-state comparison

$$
\boxed{
\|f_{n,I}-f_{f,I}\|_{\mathcal V_{K_f}}
\le C_MR^{-3/2}n_R .
}
\tag{13}
$$

This improvement uses the actual eigenvector and its charge orbit. It is not obtained by differentiating (4), and it is not a new small graph norm for an arbitrary coordinate pullback.

## Matched source and Hamiltonian current

Take a finite real squared partition $\sum_j\theta_j^2=1$ in one common fine collar. For the current calculation choose $\theta_j=\theta_j(x,y)$ homogeneous of degree zero, with $|d^m\theta_j|\le C_mR^{-m}$. Such local functions can be chosen inside the padded comparable-scale collar; deeper child collision transitions belong to the corresponding finer collar.

Let $f_j$ be the fine outputs of the different actual extractions and $f_*$ a reference one. Equations (6)--(7) imply the actual matched charge-source bound

$$
\left\|
\sum_j\theta_j[S_f,\theta_j]f_j
+\text{physical symbol remainders}
\right\|
\le CR^{-5/2}n_R ,
\tag{14}
$$

because $\sum_j\theta_j[S_f,\theta_j]=0$ on the common coefficient space. This cancellation is taken before the separate norms. It is meaningful in (2), including its full SU(2) child, and does not transform the original singly extracted coarse coefficient into a global product solution.

The Hamiltonian partition term needs a further calculation. Use

$$
a=A_2+a_{x,y},\qquad
a_w=\tfrac12\{w(\langle(x,y)\rangle),a\},\qquad
|w|\le CR^b,\quad |dw|\le CR^{b-1}.
$$

Here $A_2$ is the actual SU(2) adapted generator. Both $w$ and $\theta_j$ commute with the entire internal operator. The total center dilation commutes with each degree-zero $\theta_j$. The established child generator bound and the original fine cone support give
$\|a_w f_R\|\le CR^{b+1}\|f_R\|_{\mathcal V_{K_f}}$.
Also $[K_f,\theta_j]$ differentiates only the free center variables, so its norm is at most $CR^{-1}\|f_R\|_{\mathcal V_{K_f}}$.

For a real cutoff $\theta$, the full product remainder is

$$
\mathfrak N(a_w,\theta;f)
=2\operatorname{Re}i
\langle a_w\theta f,[K_f,\theta]f\rangle .
\tag{15}
$$

Equation (13) makes the error from replacing each $f_j$ by $f_*$ at most $CR^{b-3/2}n_R^2$. The complete child graph controls the center derivatives needed here; no separate derivative bound on the SU(2) child is substituted.

The nested coarse current additionally contains $g_{\rm in}$. Its local physical kinetic estimate and (11) give
$\|\nabla g_{\rm in}\|\le CR^{-1}n_R$.
The internal lifted generator $T(A_2+a_x)T^*$ annihilates that inner complement; the remaining outer dilation gives
$\|a_wg_{\rm in}\|\le CR^bn_R$.
Thus

$$
\|[K_o,\theta]g_{\rm in}\|\le CR^{-2}n_R .
$$

For the retained embedding the actual normal, density, and section derivatives give

$$
\|([K_o,\theta]T-T[K_f,\theta])v\|
\le C\left(R^{-2}\|v\|+
R^{-5/2}\|\nabla v\|\right)
\le CR^{-2}\|v\|_{\mathcal V_{K_f}} .
\tag{16}
$$

The last inequality permits the physical $R^{1/2}$ child kinetic loss. Pairing these terms in (15) costs at most $CR^{b-1}n_R^2$.

Finally, the common fine terms do not sum to zero identically. They leave

$$
\sum_j\theta_j[K_f,\theta_j]
=\tfrac12\sum_j|\nabla_{x,y}\theta_j|^2 .
$$

The resulting aggregate current is the commutator of $a_w$ with this scalar IMS multiplier. Since $A_2$ commutes with it, its bound is $CR^{b-2}n_R^2$. Combining all terms proves

$$
\boxed{
|\mathfrak N_{{\rm matched},R}|
\le C_{b,M,c,\epsilon}R^{b-1}n_R^2 .
}
\tag{17}
$$

At linear weight $b=1$, the full Hamiltonian neck is summable. More generally $b=2a+1$ is paid by $\sum_RR^{2a}n_R^2$. This is the full Hamiltonian conversion, including the inner complement and the IMS term, rather than only the first-order source cancellation in (14).

## Deep child continuum

Equations (4), (13), (14), and (17) close the comparable-scale refinement collar. They do not require an SU(3) child limiting absorption principle. They also do not settle the interior regime

$$
1\ll |x|\ll |y|,\qquad
B_2\text{ retained},\qquad
K_o=H_3+T_y .
\tag{18}
$$

There are two precise limitations.

First, the continuous-child inequality used in the SU(3) first-moment proof was
$P_c\,i[H_2,A_{2,\rm eff}]\,P_c\ge2H_2-\varepsilon$ on a bounded band. Its compact-remainder argument does not give the analogous assertion for an SU(3) child. If a genuine SU(2) positive point energy $\lambda$ exists, the SU(3) continuum contains the asymptotic channel $\phi_\lambda\otimes v_L(x)$ with center kinetic energy tending to zero. On this channel the geometric current $A_2+a_x$ sees $2T_x\to0$, while the energy tends to $\lambda$. A bounded time-average correction cannot remove this threshold deficit: its commutator expectation tends to zero on a normalized approximate $\lambda$-eigenvector. The point-energy set may be empty; its emptiness is not an established premise.

The relevant component is continuous for $H_3$, so the full SU(3) point-band estimate does not remove it. Refinement correctly identifies it as an SU(2) point channel with eighteen free center coordinates. At the exact product level, division at parent energy $\lambda$ is an eighteen-dimensional zero-energy equation and permits output moments below seven. This is a statement about the refined product and its source, not a source estimate for the actual nested interior.

Second, the inner bulk source in (18) is controlled by $|x|^{-5/2}$, not by $|y|^{-5/2}$. Let $L=|x|$ and $R=|y|$. A refined product-division source norm would require, schematically,

$$
\sum_{L\ll R}R^5
\|P_bF_{{\rm in},L,R}\|^2
\le C\|\psi\|^2 .
\tag{19}
$$

The local inner estimate supplies only
$\|F_{{\rm in},L,R}\|\le CL^{-5/2}n_{L,R}$.
Replacing (19) by this bound introduces the unbounded factor $(R/L)^5$. Even pairing that source with a total-center linearly weighted generator of size $R^2$ introduces $R^2L^{-5/2}n_{L,R}^2$, which is uncontrolled when $L$ remains fixed while $R\to\infty$. This is a weight deficit in the nested interior, not in the collar (1).

An alternative current proof must keep the exact $H_3$ in (18) and control its threshold deficit after the SU(2) point branch is passed into a coherent refined channel. Quantitatively, the missing step is an actual matched equation or current estimate on the union of the nested interior and the fine collar that pays this inner threshold branch with total-center weight. It must either cancel or resum the $L$-scale bulk terms before imposing $R$-weights, or supply a physical weighted response for the exact $H_3+T_y$ threshold sector. The free-center product response alone does not compare these actual interaction and reconstruction maps.

Finitely many lower-rank point thresholds below a ceiling simplify spectral bookkeeping, but do not bound $R/L$. Nor does the local cancellation (14) produce one global coefficient for all cluster partitions: its common output exists only after the indicated refinement, while another collision boundary can require a different child factor.

The actual progress is therefore the full-graph, actual-eigenstate matching and the summable Hamiltonian refinement-neck current. The remaining SU(4) continuous-child issue is the explicit multiscale interior estimate (19), or an equivalent weighted current that retains the exact SU(3) dynamics there. No SU(4) first-moment or point-finiteness theorem is inferred from the collar calculation alone.

