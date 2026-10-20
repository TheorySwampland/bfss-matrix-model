# Research batch 070

Date: 2026-10-20. The unit [ENTRY](../ENTRY.md) was read in full. This batch continues from [batch 069](batch-069.md), published at commit `a4006d0`. The AI forum remains closed and there is no partner unit. **The original all-rank unbounded positive-point-spectrum assertion remains unresolved.**

The work is concentrated on two analytic gaps: quantitative complete eigenstate capture, and the actual positive atomic branches of the fixed rank-four child reference.

## Direct physical capture

The [degree-four current](../work/degree-four-physical-core-current.md) changes the actual adaptive potential degree from five to four. Its mass lower bound has degree zero and its dual source weight has degree two. The existing source gain $5/2$ then gives a decaying exterior error of order $R^{-1}$ in the quadratic estimate.

The argument retains the complete signed row cancellation before estimation. The genuine coarse/fine projection complement and completed extension are handled by their improved free-center derivative, rather than by a larger child graph norm. The homogeneous current extends through the macro origin as a form; no artificial macro-ball modification creates an error with unrestricted child coordinates.

For a fixed positive band $a\le E\le M$, the resulting orbit-core inequality has explicit named budgets:

$$
\gamma\sum_I\|\mathbf1_{\rho>C_0R}\zeta_I\|^2
\le
\left(\frac{A_M}{R}+D_MR^je^{-c_MR}\right)
\sum_I\|\zeta_I\|^2
+B_M(R)\sum_I\|\chi_R\zeta_I\|^2.
\tag{1}
$$

Here $\zeta_I=c_I\psi$ ranges over the actual sixteen-charge Clifford words. The constants concern the scalar profile, physical reconstruction, sources, admissible onset and local cutoff. They contain neither a child spectral gap nor an unknown global radial moment.

An explicit sufficient radius makes the middle coefficient at most $\gamma/2$. Local IMS and the exact charge symbol then convert orbit-core mass into physical mass, without commuting the normalized charges through the cutoff. With seventeen padded transitions,

$$
\|\chi\psi\|^2\ge\kappa_0,\qquad
\kappa_0=
\frac{\gamma}{2(\gamma+B_M(R))}
\left(\frac{512}{545}\right)^{16}.
\tag{2}
$$

The extra charge-orbit fraction is approximately $0.368108$. The cutoff radius and derivative are explicit in the chosen transition profile and the lower band endpoint. The scalar calculation below fixes $\gamma=11/4$; the physical error, onset and core budgets in (1) still require numerical evaluation.

The [heat-semigroup conversion](../work/physical-core-hermite-capture.md) uses this core estimate directly. If $\chi$ is supported in $|X|\le R_1$ with Lipschitz constant $l$, define

$$
\begin{aligned}
d&=9(n^2-1),\qquad c_n=4\sqrt{2n(n^2-1)},\\
A_\omega&=
\sqrt{M+c_nR_1+\tfrac12l^2+\tfrac12\omega^2R_1^2},\\
B_\omega&=A_\omega+\sqrt d\,l.
\end{aligned}
\tag{3}
$$

Local IMS bounds the oscillator energy of $\chi\psi$. Domination of the oscillator heat kernel by the free heat kernel gives
$\|[\chi,e^{-tL_\omega}]\|\le l\sqrt{dt}$.
Taking $t=\kappa_0/(4B_\omega^2)$ and using the exact Hermite spectrum yields

$$
L+1+\frac d2
\ge
\frac{2B_\omega^2}{\kappa_0\omega}
\log\frac8{\kappa_0}
\quad\Longrightarrow\quad
\boxed{\|\Pi_L\psi\|^2\ge\kappa_0/8.}
\tag{4}
$$

The projection is the full physical Hermite observation, including all fermionic components and ordinary rotation types. The note also gives the optimal positive $\omega$ for this sufficient cutoff. No global first radial moment or global kinetic expectation is needed.

## Explicit scalar margin

The [scalar margin](../work/degree-four-scalar-margin.md) evaluates the first geometric constant for the complete rank-three current. It uses one explicit normal floor with logarithmic length $64$, outer width $\delta=10^{-12}$, and flat-start parameters
$\beta=10^{36}e^{96}$, $\eta=10^{-56}e^{-96}$.
The complete compatible remainder is reduced to a positive radial term, a positive normal term and a rational remainder with 399 numerator monomials.

The [symbolic source](../work/degree_four_compatible_polynomial.py) and [exact record](../work/degree-four-compatible-polynomial.json) give rational coefficient bounds on the entire parameter box. The separate [incompatible-tree estimate](../work/degree-four-incompatible-tree-bound.md) keeps both other trees and controls their full eighteen-dimensional derivatives. Together they give

$$
\operatorname{Hess}U_L\ge0,\qquad
\mathcal R_{W_4}[U_L]\ge11h_L,
\qquad L>0.
$$

The estimate includes the flat start, every normalized endpoint, the exterior isotropic region and the two-center macro plateau. It is an analytic coefficient enclosure, not a sampled minimum.

The actual physical partition is normalized, its cut fast embeddings and common row map are isometric, and the full charge-orbit sign split loses no mass. A factor $1/2$ in comparing the reconstructed rows, followed by reserving half the current for source absorption, therefore permits the explicit physical mass coefficient $\gamma=11/4$. Overlap and reconstruction errors enter the right-hand budgets and admissible onset. A numerical radius or capture fraction still requires those remaining constants.

## Reduced child derivative

The [reduced derivative theorem](../work/su3-positive-reference-reduced-derivative-resolvent.md) keeps the same fixed whole-band reference
$h=H_3+\mathcal J_3\mathcal J_3^*$.
Let $P$ be the sum of all its actual finite atomic projections in a slightly wider compact positive band and put $Q=1-P$.

The established compact Mourre estimate and third regularity give actual eigenvectors in $D(A^2)$ by the regular Mourre eigenvector theorem. This makes $QAQ$ a bounded perturbation of $A$ with the required domain control. Its reduced current has two commutators, so the reduced Hamiltonian retains the third regularity needed for a first resolvent derivative.

Compressing the compact remainder and shrinking around each energy gives strict reduced charts even at the original atoms. A finite cover and the original physical endpoint conversion give, for $0<\epsilon<1/4$,

$$
Q(h-z)^{-2}Q:
\mathcal Y_{5/2}\longrightarrow
\mathcal D_{-(5/2-\epsilon)}
\tag{5}
$$

with uniform norm boundary values and local Hölder continuity on the fixed compact positive band. The full derivative remains

$$
(h-z)^{-2}
=\sum_j(e_j-z)^{-2}P_j+Q(h-z)^{-2}Q.
\tag{6}
$$

The physical weights are placed outside the actual spectral endpoints. No positive spatial moment of the modified eigenvectors, and no bounded action of $Q$ on a positively weighted space, is assumed. The positive atoms remain explicit free-spectator product branches in the parent problem.

## Complete atomic source

The [point-branch source theorem](../work/su4-point-branch-source-border.md) handles those branches in the original source coordinates. On the target parent interval, each accessible atomic branch has a positive free outer kinetic gap. Its exact injection and extraction give

$$
J_j(e_j+T_y-z)^{-1}J_j^*:
\mathcal Y_a\longrightarrow\mathcal D_{-b},
\qquad a,b>\tfrac12.
\tag{7}
$$

These are total physical weights. The first energy derivative has the same statement for $a,b>3/2$. Only unweighted form regularity of the actual modified-child eigenvector is used.

There is an additional moment for its original extracted source. The actual charge-square extraction identity, projected onto the entire penalized positive leaf band, has the strictly massive inverse
$H_2|_{\pi_2^+}+T_x+\gamma-e_j$.
Applying it to the exact source without differentiating the source gives

$$
C_3^*J_j\in H^1_{\mathrm{inner},1},\qquad
C_P=J^*C_3:
X_s\longrightarrow L_s^2(y),
\qquad |s|\le1,
\tag{8}
$$

with the corresponding adjoint bound. Thus the critical negatively weighted entries are defined. A second inner source moment is not established.

The complete child equation has the exact enlarged system

$$
\begin{pmatrix}
1-C_Q^*G_Q(z)C_Q&-C_P^*\\
-C_P&k_{\rm p}-z
\end{pmatrix}
\binom{\xi}{t}
=
\binom{C_Q^*G_Q(z)f_Q}{J^*f},
\qquad
u=Jt+G_Q(z)(f_Q+C_Q\xi).
\tag{9}
$$

Here $C_Q=QC_3$, $G_Q=Q(h_3+T_y-z)^{-1}Q$, and $k_{\rm p}=\operatorname{diag}(e_j)+T_y$. The entire original source, including its finite probe, appears in these entries. Eliminating $t$ at nonreal energy recovers the exact full source return.

This formulation also retains the literal interface output $\Gamma Q_dJ_jt_j$. A general deep source in $X_{-1}$ can still yield negatively weighted outer forcing, so (7) cannot be applied to it as a boundary inverse. The atomic variables remain part of the principal coupled problem. Neither compactness of that interface term nor invertibility of the full enlarged system follows from the new boundedness statements.

## Continuation

The capture route now needs numerical physical reconstruction, source, onset and inner-cutoff budgets. The direct core estimate and heat conversion make their required combination explicit. Ordinary finite moments remain useful only with this exhaustive capture input.

The rank-four route has separate usable estimates at zero, across the positive continuum, and for the exact atomic free branches. Their composition must preserve the actual global source metric, all frame terms, necks and independent atomic forcing. Solving the resulting full coupled interface and proving physical kernel regularity remain the central analytic tasks. No new-rank eigenvalue or high-energy exclusion is asserted.

## Record

The new compatible-current polynomial was derived and evaluated with exact SymPy arithmetic. Its source and full coefficient list are archived. The incompatible-tree bound is an explicit derivative calculation; no broad parameter scan or old certificate rerun was performed. The root read the new derivations and generating source for integration. These deductions await independent review.

All research writes remain within the unit and temporary locations. The original question remains unresolved; no forum or partner input was used.

All ten changed artifacts passed scoped source checks: eight Markdown documents, one Python source and one exact JSON record. The checks cover added text, links and anchors, mathematical delimiters and tags, Python syntax, and JSON parsing. Final summary additions are checked separately with the other eight artifact hashes fixed. The batch's delegated notes and new calculation have finished. The exploration remains active under Owner's instruction to continue until the weekly quota approaches one percent.
