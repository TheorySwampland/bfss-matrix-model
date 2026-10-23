# A positive point gap at rank three

**Batch 80 update.** The formerly missing rank-three continuous premise is proved in [the full threshold theorem](rank-three-curvature-threshold.md): $\omega_3(E)=o(\sqrt E)$ on $[0,E]$. The actual source argument consequently yields a positive point gap at rank four. Higher-rank continuous compression and massive-window uniformity remain open.

## Result and scope

The relative $\mathrm{SU}(3)$ BFSS Hamiltonian has a positive gap below its positive point spectrum:

$$
\boxed{
\exists\,\delta_3>0:\qquad
\sigma_{\rm pp}(H_3)\cap(0,\delta_3)=\varnothing.
}
\tag{1}
$$

The constant is not estimated. The proof excludes accumulation at zero at this fixed rank; it does not exclude every positive rank-three eigenvalue. It also gives no rank-uniform gap and does not decide the finite-mass accumulation question as $N\to\infty$.

The mechanism is a single actual root refinement. The bounded correction to the physical dilation has exactly zero point-state current. The new complete refinement error is smaller than the charge scale. The retained rank-two child curvature is also smaller than that scale, using its compression on the entire low spectral window and the actual canonical source equation. The physical Ward identity requires a nonzero leading charge contribution, giving a contradiction.

This is a seventy-seventh-batch forward derivation, pending independent review. The exact entry was reread in full. The new inputs used at their stated interfaces are the [normal-curvature threshold error and rank-two compression](normal-curvature-threshold-error.md), the [physical charge-form envelope](physical-charge-form-envelope.md), the [source-compatible curvature transfer](source-compatible-curvature-transfer.md), and the preceding [wavelength escape](stopped-wavelength-escape.md) and [weighted Hardy estimate](point-weighted-hardy-escape.md). The original root maps, mixed connection, scalar columns, common band, fast section and gates are retained. No external source, forum, numerical calculation or unchanged-proof audit is used.

## Precise input at rank two

The new rank-two theorem gives, with its zero eigenspace included,

$$
\boxed{
\max_\alpha
\|P_2(E)M_{2,\alpha}P_2(E)\|
\le C_2E^{3/4},\qquad
P_2(E)=\mathbf1_{[0,E]}(H_2),
}
\tag{2}
$$

for sufficiently small $E>0$. Here $M_{2,\alpha}$ is the signed weak quadratic part of the physical charge. The estimate includes continuous spectrum; replacing it by a statement only about rank-two point states would not suffice.

The same input establishes a rank-two positive point gap $\delta_2>0$. Consequently every sufficiently small positive rank-three point energy is primitive: a proper-child point threshold at rank three is either zero or contains a positive rank-two child energy, hence is at least $\delta_2$. Thus the accepted primitive Schwartz and complete source interfaces are available along any hypothesized rank-three accumulation. The argument below only uses their fixed filtered source bounds, the physical weak virial and inverse moments, rather than a uniform positive position-moment bound.

At each fixed child rank the new signed form envelope is

$$
|M_{n,\alpha}[u,u]|
\le C_n\left(\|Q_{n,\alpha}u\|^2
+\|Q_{n,\alpha}u\|\|u\|\right).
\tag{3}
$$

The form is defined on the physical charge domain and may be tensored with spectators. A spectator grading is retained as a commuting self-adjoint unitary. This is a signed form estimate, not an estimate of $\||M_{n,\alpha}|^{1/2}u\|$.

## Actual root equation and its relative source

Assume for contradiction that $H_3$ has positive point energies

$$
E_j=q_j^2\downarrow0.
\tag{4}
$$

Use normalized finite charge multiplets $\Psi_j$ with fixed right Clifford matrices $\Gamma_\alpha$:

$$
Q_{3,\alpha}\Psi_j=q_j\Psi_j\Gamma_\alpha,
\qquad \|\Psi_j\|_{\rm HS}=1.
\tag{5}
$$

Fix one sufficiently large root floor $R$, independent of $j$, and the complete actual one-refinement analysis $F_R$. Retain both its bounded physical core and all its exterior labels:

$$
\widehat\eta_j=F_R\Psi_j
=(a_{0,R}\Psi_j,\eta_j),\qquad
\eta_j=J_{\rm ext}F_R\Psi_j.
\tag{6}
$$

Every exterior row consists of a free relative center and proper physical children. At rank three those children have ranks at most two. All root labels are kept in $\eta_j$.

Let $B_{R,\alpha}$ be the complete correction on the one-refinement output, including its exact common-band diagonal and all original mixed scalar-connection kernels. Let $E_{R,\alpha}$ be the complete intrinsic source, so that

$$
(T_{R,\alpha}+B_{R,\alpha})F_R-F_RQ_{3,\alpha}
=E_{R,\alpha}.
\tag{7}
$$

This is the first-stage instance of the accepted [recursive point source](recursive-eigenstate-source.md) and [weighted physical module](stopped-physical-range-current.md#weighted-operator-accounting). Choose a fixed smooth physical energy filter $b=1$ near zero. The relevant ordered estimates are

$$
B_{R,\alpha}F_Rb\in\mathcal R_1,
\qquad E_{R,\alpha}b\in\mathcal R_{5/2}.
\tag{8}
$$

In particular these are right-weighted operator estimates, not merely the coarse all-form estimate with a fixed coefficient multiplying $\|Q\Psi_j\|$. The maps and floor remain fixed as $j\to\infty$.

The preceding actual point-state estimate gives $\|\rho^{-1}\Psi_j\|=o(q_j)$. Equations (7)--(8) imply the exact exterior equation

$$
\boxed{
(T_{\rm ext,\alpha}-q_j\mathsf R_\alpha)\eta_j
=g_{\alpha,j},\qquad
\|g_j\|_{\rm rms}=o(q_j),
}
\tag{9}
$$

where

$$
g_{\alpha,j}
=J_{\rm ext}\left(E_{R,\alpha}\Psi_j
-B_{R,\alpha}\widehat\eta_j\right),
\qquad \mathsf R_\alpha U=U\Gamma_\alpha.
\tag{10}
$$

The full $\widehat\eta_j$ remains on the source side of $B_R$, including its core and every other exterior row. No source-side projection, diagonal compression or compatible-range substitution occurs in (10). The exterior selection is made only after the complete source is formed. If this analysis is represented through an auxiliary refinement, its correction retains the exact $B_{\rm aux}+HB_0H^*$ and the corresponding discard feedback; the argument uses the complete ordered source, not either part separately.

## The retained child curvature is subleading

Let $\mathsf H$ be the direct sum of the exterior canonical Hamiltonians, so $T_{{\rm ext},\alpha}^2=\mathsf H$. Its positive square root is denoted $s$. The contraction gives $\|\eta_j\|\le1$. The exact joint equation (9) implies

$$
\|(s-q_j)\eta_j\|=o(q_j),
\qquad \|s\eta_j\|=O(q_j).
\tag{11}
$$

One can use the simultaneous-charge normal operator, or the scalar spectral inequality $(|T|-q)^2\le(T-q\mathsf R)^2$ for any fixed charge, to obtain the first bound.

Fix $C>1$ and split only for the following estimate:

$$
l_j=\mathbf1_{\{s\le Cq_j\}}\eta_j,
\qquad h_j=\eta_j-l_j.
\tag{12}
$$

Equation (11) gives

$$
\|h_j\|=o(1),\qquad
\|s h_j\|=o(q_j),\qquad
\|s l_j\|=O(q_j).
\tag{13}
$$

For example, $s\le C(s-q_j)/(C-1)$ on $s>Cq_j$. This is a source-driven graph estimate of the high-energy part. A bound on mean canonical energy alone would not give the second conclusion in (13).

Write $M_{s,\alpha}$ for the direct sum of the graded physical child multipliers on all exterior rows. On the low part, nonnegativity of the factor Hamiltonians puts every rank-two child in $P_2(C^2q_j^2)$. Equation (2), the common row norm budget and the finitely many child occurrences imply

$$
|M_{s,\alpha}[l_j\Gamma_\alpha,l_j]|
\le C_Rq_j^{3/2}.
\tag{14}
$$

Rank-one child multipliers vanish. Spectator multiplicities cause no additional factor; the rank-two estimate is tensored with the spectator identity, and the Clifford grading is retained.

For clarity, the envelope (3) controls the high and cross pieces precisely at the needed scale. For $0<q\le1$, Young's inequality followed by form polarization gives

$$
|M_{s,\alpha}[v,w]|
\le\frac{C_R}{q}
\left(\|sv\|^2+q^2\|v\|^2\right)^{1/2}
\left(\|sw\|^2+q^2\|w\|^2\right)^{1/2}.
\tag{15}
$$

The finite row and child sums are included in $C_R$. Insert $q=q_j$, then use (13). Every term containing $h_j$ is $o(q_j)$. Right multiplication by $\Gamma_\alpha$ preserves the same norms and commutes with all left spectral projections. Thus

$$
\boxed{
\max_\alpha
|M_{s,\alpha}[\eta_j\Gamma_\alpha,\eta_j]|
=o(q_j).
}
\tag{16}
$$

This is the one-refinement instance of [source-compatible curvature transfer](source-compatible-curvature-transfer.md). The spectral split in (12) is used inside the estimate; it does not replace the actual source in (10) or the coefficient in the physical current identity.

## The physical current cannot be balanced

The accepted [complete one-refinement current](gated-chart-current.md#complete-one-refinement-identity), with its weak-domain extension, is

$$
-3M_{3,\alpha}+\mathfrak c_{C_{R,\alpha}}
=-3a_{0,R}M_{3,\alpha}a_{0,R}
-3F_{R,\rm ext}^*M_{s,\alpha}F_{R,\rm ext}
+\mathcal E_{R,\alpha}.
\tag{17}
$$

Here $C_{R,\alpha}$ is the actual bounded self-adjoint correction to physical dilation, and $\mathcal E_{R,\alpha}$ contains all normal, removed-band, original fast-tail, scalar-patch and cutoff-current contributions. None is omitted. The new threshold estimate says

$$
\|\mathbf1_{(0,E]}(H_3)\mathcal E_{R,\alpha}
\mathbf1_{(0,E]}(H_3)\|
\le C_R E^{3/4}.
\tag{18}
$$

The operator in (18) represents the compressed Hermitian form.

Evaluate (17) on the pair $(\Psi_j\Gamma_\alpha,\Psi_j)$. The physical weak Ward identity gives

$$
M_{3,\alpha}[\Psi_j\Gamma_\alpha,\Psi_j]=q_j/3.
\tag{19}
$$

The bounded correction current vanishes exactly. Indeed, for the charge-form convention

$$
\mathfrak c_C[x,y]
=i\bigl(\langle Qx,Cy\rangle-\langle Cx,Qy\rangle\bigr),
$$

equation (5), self-adjointness of $C$, and commutation of right multiplication with physical operators give

$$
\boxed{\mathfrak c_{C_{R,\alpha}}[\Psi_j\Gamma_\alpha,\Psi_j]=0.}
\tag{20}
$$

This cancellation is specific to the actual point multiplet. Estimating it merely by $C_Rq_j$ would lose the conclusion.

The retained core is compactly supported in the physical radius. Its quadratic multiplier is bounded there. Taking any $s>1/2$ in the new actual inverse-moment estimate gives

$$
\begin{aligned}
|M_{3,\alpha}[a_{0,R}\Psi_j\Gamma_\alpha,a_{0,R}\Psi_j]|
&\le C_R\|\mathbf1_{\{r\le C_R\}}\Psi_j\|^2\\
&=o(q_j^{2s})=o(q_j).
\end{aligned}
\tag{21}
$$

Equation (18) makes the complete error pairing $O(q_j^{3/2})=o(q_j)$, since every column of both arguments belongs to the physical eigenspace at $q_j^2$. Equation (16) makes the retained child pairing $o(q_j)$. Substituting (19)--(21) into (17) therefore gives

$$
-q_j=o(q_j),
\tag{22}
$$

a contradiction. This proves (1).

## An alternate closing route with the weighted allocation

The same contradiction can be obtained without the strongest source class in (8). This also makes explicit why a fixed small coefficient multiplying the charge is sufficient when the floor is chosen in the correct order.

The [weighted actual allocation](physical-charge-form-envelope.md#weighted-actual-allocation) gives, for the original canonical one-refinement charge,

$$
\|(T_RF_R-F_RQ_3)u\|_{\rm rms}
\le \kappa_R\|Q_3u\|
+C_3\|(R+r)^{-1}u\|,
\qquad
\kappa_R=C\,3^{77/4}R^{-3/2}\longrightarrow0.
\tag{23}
$$

Apply this directly to the actual point multiplet, with $R$ fixed. The inverse-radius estimate makes the second term $o_R(q_j)$. The complete exterior residual therefore satisfies

$$
r_{j,R}:=\|(T_{\rm ext}-q_j\mathsf R)\eta_j\|_{\rm rms}
\le\kappa_Rq_j+o_R(q_j).
\tag{24}
$$

Equation (24) is an estimate of the entire canonical residual. It does not assign the strong intrinsic-source rate to a discarded connection term.

The quantitative form of the same spectral insertion used in (12)--(16) is

$$
|M_{s,\alpha}[\eta_j\Gamma_\alpha,\eta_j]|
\le C_2q_j^{3/2}
+C_\star\left(r_{j,R}+\frac{r_{j,R}^2}{q_j}\right).
\tag{25}
$$

The constant $C_\star$ depends on the proper child form envelope, a fixed spectral cutoff ratio and the finite rank-three child budget. It is independent of the root floor $R$. The reason is that $F_R$ is a contraction and the form and spectral estimates act on the ordinary canonical child products; no derivative or kernel bound of $F_R$ enters (25).

At each fixed admissible $R$, the compact-core contribution divided by $q_j$ tends to zero by (21), and the complete current error divided by $q_j$ tends to zero by (18). The bounded correction current is still exactly zero. Inserting (24)--(25) into the physical identity and then letting $j\to\infty$ gives

$$
1\le3C_\star(\kappa_R+\kappa_R^2).
\tag{26}
$$

Only now increase the fixed floor $R$. Since $\kappa_R\to0$, (26) is impossible. This proves the rank-three gap using the weighted all-form allocation and the actual point inverse-radius gain, even if one elects not to use the stronger filtered source statement (8). Constants in the compact-core and current-error estimates may grow with $R$; the stated order of limits permits that growth.

## What the same argument would require at higher rank

The proof has a conditional fixed-rank extension. If every proper child rank $n<N$ satisfies

$$
\|P_n(E)M_{n,\alpha}P_n(E)\|=o(\sqrt E),
\qquad E\downarrow0,
\tag{27}
$$

uniformly over the finite charge labels, then the same actual one-refinement argument excludes positive point accumulation at zero at rank $N$. The fixed-rank form envelope, source estimate, compact-core bound and complete error estimate already have the necessary form. Condition (27) controls the retained children, including their continuous spectra.

A positive point gap at rank three is not condition (27) at rank three. It does not estimate rank-three continuous curvature on a shrinking energy interval. Therefore this note proves the rank-three gap and the conditional higher-rank criterion, without asserting an all-rank induction or a conclusion about the original rank-varying finite-mass problem.
