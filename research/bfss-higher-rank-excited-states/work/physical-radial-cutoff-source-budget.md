# Physical radial cutoff source budget

Date: 2026-10-20. Batch: 072. Status: an explicit numerical bound for the original physical inner-radial-cutoff column, including its normalized direct extraction and complete-product current pairing. This evaluates one actual component of the core budget. It does not evaluate the complete hybrid inner-source budget or the admissible exterior onset. The [ENTRY](../ENTRY.md) was read fully.

The operator inputs are the exact charge equation in [fixed-rank homogeneous extraction](fixed-rank-homogeneous-extraction.md), equations (3)–(4) and (11), the normalized [physical fast embedding](fixed-rank-vacuum-reduction.md), equation (3), and the [complete-product dual bound](degree-four-complete-product-dual-bound.md), equation (16). The latter uses the fixed batch-071 profile and joint dual norm \(D=2\cdot10^9\).

## Actual column

Write \(\rho=\langle X\rangle\), let \(R\ge1\), and fix the smooth increasing bump-integral switch \(\theta\) already specified in [quintic normal floor margin](quintic-normal-floor-margin.md). It is zero below one, one above two, and \(\|\theta'\|_\infty\le5\). Choose the exterior cutoff

$$
\chi_R(X)=\theta(\rho/R),\qquad
\mathcal A_R=\{R\le\rho\le2R\},\qquad
|\nabla\chi_R|\le\frac5R\mathbf1_{\mathcal A_R}.
\tag{1}
$$

All choices here are explicit. The physical channel cover, its normalized shape margins, fast widths, and admissible onset are the existing actual ones; the estimate below is independent of their numerical values wherever those charts are valid.

For one physical real supercharge \(Q\), the principal Clifford symbol gives the exact pointwise identity

$$
|[Q,\chi_R]v|^2
=\frac12|\nabla\chi_R|^2|v|^2,
\qquad
\|\rho^2[Q,\chi_R]v\|^2
\le200R^2\|\mathbf1_{\mathcal A_R}v\|^2.
\tag{2}
$$

The potential part commutes with the scalar cutoff. This is an actual physical charge identity on the gauge-invariant space.

Let \(\tau_j\) be the fixed physical channel cutoffs, chosen with \(\sum_j\tau_j^2\le1\), and let \(J_j\) include the actual coordinate, density, gauge and fast-fiber identifications. The original inner-radial column is

$$
D_{j,R}v=J_j^*\tau_j[Q,\chi_R]v.
\tag{3}
$$

Indeed, inserting \(v=\chi_R\psi\) into the exact extraction equation gives

$$
S_jf_j
=J_j^*\tau_j\chi_RQ\psi
+F_j^{\mathrm b}(\chi_R\psi)
+J_j^*[Q,\tau_j]\chi_R\psi
+D_{j,R}\psi,
\qquad f_j=J_j^*\tau_j\chi_R\psi.
\tag{4}
$$

Thus (3) isolates a specified existing source column. It does not assign a norm bound to the other three terms by renaming them.

## Coefficient-one extraction

The true normal geometry in [multi-child normal form](multi-child-ungauged-normal-form.md), equations (6), (9) and (14), has \(b=C\oplus_aB_a\) in the block-diagonal color space and \(Y\) in its orthogonal off-block space. The child blocks are traceless. Hence, exactly,

$$
\rho^2
=1+|C|^2+\sum_a|B_a|^2+|Y|^2
\ge r_{j,+}^2:=1+|C|^2.
\tag{5}
$$

This holds with noncommuting retained children. Gauge conjugation preserves the norm; the density and Clifford unitaries preserve scalar multiplication. The compactly cut fast section is renormalized fiberwise, so \(J_j^*J_j=1\) exactly. Fiber Cauchy–Schwarz and the squared physical partition therefore give

$$
\sum_j\|r_{j,+}^2D_{j,R}v\|^2
\le\sum_j\|\rho^2\tau_j[Q,\chi_R]v\|^2
\le200R^2\|\mathbf1_{\mathcal A_R}v\|^2.
\tag{6}
$$

There is no unspecified geometry, overlap, or child-energy coefficient in (6). In particular, this proof does not commute \(\chi_R\) through \(J_j\); that commutation generally fails.

## Matched current source

Fix \(H\psi=E\psi\) with \(1/2\le E\le1\), and use the complete normalized-charge orbit \(\zeta_I=c_I\psi\). Split one charge into \(q=\pm\sqrt E\) components. Multiplication by \(c_1\) permutes the orbit up to signs, so for every scalar multiplier \(a(X)\),

$$
\sum_{I,\pm}\|a\Pi_\pm\zeta_I\|^2
=\sum_I\|a\zeta_I\|^2,\qquad
\Pi_\pm=\tfrac12(1\pm c_1).
\tag{7}
$$

The sums introduce no factor equal to the number of charge words. For the extracted sign component the partner is \(v=qf\), and the second source is \(G=qF\). The exact weak identity in [hybrid current source](fixed-rank-hybrid-current-source.md), equation (38), consequently bounds the contribution of any selected source column by

$$
|\mathfrak R(F;f)|
\le2\left(4E+1\right)^{1/2}
\|r_+^2F\|
\left(\|r_+^{-2}Af\|^2
+\|r_+^{-2}i[S,A]f\|^2\right)^{1/2}.
\tag{8}
$$

The factor \(4E+1\) matters: the weak identity contains both \(\langle G,Af\rangle\) and \(\langle Av,F\rangle\). Its relevant source pair is bounded by \((2qF,F)\), rather than just \((G,F)\).

Applying (6)–(8) to the direct radial columns, and summing the current energies, gives the fully specified matched-source norm bound

$$
N_{\mathrm{cut}}^2
\le1000R^2
\sum_I\|\mathbf1_{\mathcal A_R}\zeta_I\|^2.
\tag{9}
$$

The complete-product dual norm \(D=2\cdot10^9\), followed by Young's inequality, therefore yields

$$
|\mathfrak R_{\mathrm{cut}}|
\le\varepsilon\mathcal E_{\mathrm{sum}}
+\frac{4\cdot10^{21}}{\varepsilon}R^2
\sum_I\|\mathbf1_{\mathcal A_R}\zeta_I\|^2.
\tag{10}
$$

In particular, if one allocates half the positive current to this component alone, its numerical core coefficient is
\(\boxed{B_{\mathrm{cut}}(R)=8\cdot10^{21}R^2}\).
If several source components share the absorption allowance, (10) gives the coefficient for their chosen smaller allocation. The annular mass is bounded by any padded physical core cutoff equal to one on \(\rho\le2R\).

For any positive band \(0<E\le M\), the same argument gives

$$
N_{\mathrm{cut}}^2
\le200(4M+1)R^2
\sum_I\|\mathbf1_{\mathcal A_R}\zeta_I\|^2,\qquad
|\mathfrak R_{\mathrm{cut}}|
\le\varepsilon\mathcal E_{\mathrm{sum}}
+\frac{8\cdot10^{20}(4M+1)}{\varepsilon}R^2
\sum_I\|\mathbf1_{\mathcal A_R}\zeta_I\|^2.
\tag{11}
$$

Thus the half-current allocation gives
\(\boxed{B_{\mathrm{cut},M}(R)=1.6\cdot10^{21}(4M+1)R^2}\).
This component has no dependence on a positive lower band endpoint: the orbit identity (7) is exact at each \(E>0\). The \(M=1\) value recovers (9)–(10).

## Form-domain variant

For this first-order source alone, one may instead use the \(C^1\), \(W^{2,\infty}\) cutoff
\(\chi_R=3s^2-2s^3\) on \(s=(\rho-R)/R\in[0,1]\), extended by zero and one. The weak charge identity uses only its bounded first derivative and extends by form approximation. Its one-dimensional weighted derivative coefficient obeys

$$
\max_{0\le s\le1}6s(1-s)(1+s)^2
=\frac{321+153\sqrt{17}}{256}<4.
\tag{12}
$$

Thus (2), (6), and (9) improve respectively from \(200R^2\) to \(8R^2\), and from \(1000R^2\) to \(40R^2\). At \(\varepsilon=1/2\) the corresponding coefficient is \(3.2\cdot10^{20}R^2\). The default smooth choice (1) avoids imposing this lower-regularity cutoff on unrelated differentiated terms in the full construction.

## Remaining transfer

The source transport in [hybrid current source](fixed-rank-hybrid-current-source.md), equations (17) and (20), uses the direct isometry \(T\):

$$
(S_o-q)\mathcal L_q-T(S_f-q)=\mathcal D_q,\qquad
T^*T=1,\qquad
\|r_{o,+}^2Tv\|\le\|r_{f,+}^2v\|.
\tag{13}
$$

The last inequality follows from the orthogonal Jacobi decomposition and the fact that \(T\) is the identity on the unchanged outer centers. Thus a single such direct transport preserves the bound for the selected source. Common-row isometric assembly and orthogonal row compression preserve it as well when using their specified squared partition.

This does not control the state correction \(\mathcal L_q=T+Z_q\), which need not be contractive, or the residual \(\mathcal D_q(\kappa f)\), correction-cutoff commutators, and additional incidence repetitions. Their numerical evaluation still requires the actual complementary gap, coordinate derivatives, normalized shape margins, and assembly coefficients in the hybrid construction. The physical chart onset is also still unspecified.

Accordingly (10) is a numerical physical input to the direct core inequality, with no hidden constant for this column. It is not the whole \(B_M(R)\), and it supplies neither a numerical \(R_*\) nor a complete capture certificate.
