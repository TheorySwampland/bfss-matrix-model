# Regular chart graph comparison

Date: 2026-10-12. Status: a local comparison of actual extraction operators on the regular SU(3) overlap. The proof uses the accepted scalar fast line and its finite parameter and oscillator bounds, together with the physical slice geometry. It is not a global assembled channel theorem. The deduction has not been independently reviewed.

## Result

Fix a compact normalized regular three-center region with all pair distances bounded below, inside the overlap of a $2+1$ chart and a three-singleton chart. At physical radius $R$, every pair distance is between $cR$ and $CR$, with $c>0$ fixed. Constants may depend on this region, in particular on $c$.

Let $L_{111}$ extract the full scalar root vacuum in the intrinsic regular normal chart. Let $L_{(12)3}$ first extract the covariant cross-block line and then the scalar internal $1+1$ line. Include the exact physical density in both maps. Identify their eighteen scalar coordinates by the trace metric and their Cartan Clifford factors by the same labeled color frame. Compact fast cutoffs are chosen equal to one on a smaller tube.

For a physical charge-form vector $u$ supported in a slightly smaller annular overlap, these actual maps obey

$$
\boxed{
\|(L_{(12)3}-L_{111})u\|
\le C R^{-3/2}\|u\|+C R^{-2}q_3[u]^{1/2}.
}
\tag{1}
$$

The same estimate holds between any two nested charts on their regular overlap, after the exact Jacobi-coordinate and Clifford identification. A finite smooth local frame cover is allowed. Equation (1) is a graph estimate on actual inputs; it is not smallness in the unrestricted ambient $L^2$-operator norm of a coordinate translation.

If $\vartheta_j$ are smooth scalar functions of the common commuting coordinates, homogeneous of degree zero in the annulus, with $\sum_j\vartheta_j=1$ on the overlap, their leading first-order cutoff sources cancel after all outputs have been placed in that common fully scalar channel. The remaining source $\mathcal E_Ru$ satisfies

$$
\boxed{
\|\mathcal E_Ru\|
\le C R^{-5/2}\|u\|+C R^{-3}q_3[u]^{1/2}.
}
\tag{2}
$$

This local assertion does not place the uncancelled, singly extracted $2+1$ coefficients into one global product-channel domain. That separate issue is described below.

## Input and normalization

The accepted threshold manuscript is version 2026-09-24 at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, with the authority assigned by [input/README.md](../input/README.md). Its [fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `lem:slice` and `lem:fast-line`, gives the exact positive half-density, the scalar product root vacuum, its covariance and phase, and every prescribed finite set of oscillator and parameter bounds. Its linear change from an oblique spectral slice to the perpendicular slice includes the positive Jacobian factor.

For the nonscalar cross-block section, use the covariant section of [covariant channel diagonal form](covariant-channel-diagonal-form.md). On a commuting internal tuple it is exactly the common product root section after the linear quotient-coordinate identification. This statement includes the phase, not only equality of the associated lines. The local geometry and graph-domain interpretation are those of [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md).

Changing a local labeled color frame acts by the same fixed physical gauge representation on the ambient state and by its Cartan restriction on the scalar coefficient. The pair factors are even. Thus reordering them contributes no additional scalar sign. The comparison can be made locally without assuming a global coordinate frame.

## Coordinate estimate

Write $C$ for the commuting scalar tuple and $Z$ for its forty-eight real transverse coordinates. On the fixed normalized regular set, the infinitesimal gauge map has a uniformly bounded right inverse. Its physical inverse is $O(R^{-1})$. The implicit-function theorem therefore gives the transition between any two smooth gauge slices, with uniform finite derivatives on a smaller tube.

Its linear normal part need not approach the identity. For example, the cross-block $e^\perp$ slice and each root's $d_{ab}^\perp$ slice differ by an $O(1)$ oblique transformation. First perform this exact linear quotient transformation, including its positive half-density. The scalar vacuum then agrees exactly in the two representations. After this identification, the remaining transition has

$$
\begin{aligned}
C'&=C+O(|Z|^2/R),\\
Z'&=Z+O(|Z|^2/R),\\
U_F&=I+O(|Z|/R),\\
j_{\rm rem}^{1/2}&=1+O(|Z|/R).
\end{aligned}
\tag{3}
$$

Here $U_F$ is the finite-dimensional fermionic gauge rotation, and $j_{\rm rem}$ is the remaining coordinate Jacobian. Derivatives have the corresponding homogeneous bounds. To justify the absence of a linear scalar displacement, both slices have tangent normal coordinates with zero Cartan component at a commuting tuple. The first gauge adjustment is off-diagonal and likewise has no Cartan component in its action on $C$. A scalar displacement is consequently quadratic. All second derivatives of the normalized transition are bounded; scaling back gives the first two bounds in (3).

The initial linear gauge adjustment can itself have angle $O(|Z|/R)$. Its action on the finite fermion module is the third bound in (3); it should not be omitted merely because its bosonic quotient action was included in the exact linear map. Higher gauge adjustments are smaller. The last bound follows by differentiating the same smooth transition. A stronger parity cancellation in the density is not needed.

The nested cross-block section also depends on the internal normal displacement $Z_{12}$. Its difference from its value on the commuting internal tuple is bounded, in every fixed oscillator norm needed here, by

$$
C|Z_{12}|/R.
\tag{4}
$$

This is the accepted parameter-derivative estimate with normalized internal parameter $B/R$. Since the inner scalar Gaussian has $\||Z_{12}|\chi_{12}\|=O(R^{-1/2})$, its contribution to the composite bra difference is $O(R^{-3/2})$. This comparison concerns one fixed choice of covariant fast charge, or the covariant line constructed in the cited note; no common exact fast kernel at a noncommuting block is assumed.

## Bra estimate

After the exact linear identification, let $\chi_R(C,Z)$ denote the common scalar root section. The root frequencies are uniformly comparable to $R$, so for each fixed nonnegative integer $k$,

$$
\||Z|^k\chi_R(C,\cdot)\|_f\le C_kR^{-k/2}.
\tag{5}
$$

The same estimates hold for the finitely many oscillator derivatives and covariant deformations used in (4). A cutoff at $|Z|\asymp R$ has a tail smaller than every prescribed inverse power, by taking enough of these moments. All paths below remain in a slightly larger regular chart.

The change in the section, fermion action and density contributes $CR^{-3/2}\|u\|$ by (3)–(5). The coordinate displacement contributes a first derivative of the actual input. Apply the fundamental theorem of calculus along a smooth interpolation of the transition. Cauchy–Schwarz in the fast variable and (5) give

$$
\left\|\int \chi_R^*(C,Z)
\frac{|Z|^2}{R}\,\nabla u(C_s,Z_s)\,dZ\right\|_{L^2_C}
\le CR^{-2}\|\nabla u\|.
\tag{6}
$$

For (6), the interpolation has uniformly bounded Jacobian; the transported Gaussian weights satisfy the same moment estimates. Use a slightly enlarged chart to perform the change of variables in the integral. The cutoff tails are absorbed using sufficiently high moments. Thus the estimate is an operator statement on an $H^1$ input, not a Taylor assertion only for a selected Gaussian trial.

The physical annulus has $|X|\le CR$. Since the quartic term is nonnegative and the absolute Yukawa multiplier is at most $CR$,

$$
\|\nabla u\|^2
\le 2q_3[u]+CR\|u\|^2.
\tag{7}
$$

Gauge integration, bounded chart metrics and the positive density transfer (7) to the coordinate derivatives in (6). Density derivatives and gauge-spin terms cost at most $CR^{-1}\|u\|$, which is smaller than the displayed right side for $R\ge1$. Combining (4), (6) and (7) proves (1) on the smooth physical core. Local form-domain approximation and continuity give the stated domain version.

This proof deliberately uses the allowed $R^{1/2}\|u\|$ kinetic loss in (7). Ignoring that loss would give an unjustified stronger error; retaining it still gives exactly $R^{-3/2}$.

## Cutoff cancellation

Extend (\vartheta_j(C)) smoothly by the common commuting-coordinate projection in the regular tube. In the normal chart,

$$
[Q,\vartheta_j]
=c_s(d\vartheta_j(C))+O(|Z|/R^2),
\tag{8}
$$

where $c_s$ is the common free Cartan Clifford symbol, including the chosen charge's normalization. The scalar derivative has size $O(R^{-1})$. Equation (8) follows because the projection has differential equal to the Cartan projection at $Z=0$, with derivative error $O(|Z|/R)$. The fast-bra norm of its remainder is $O(R^{-5/2})$ by (5).

Let $L_j$ be one of the fully extracted nested maps, transported to the common scalar output, and set $f=L_{111}u$. Then

$$
\begin{aligned}
\sum_j c_s(d\vartheta_j)L_ju
&=c_s\!\left(d\sum_j\vartheta_j\right)f
+\sum_j c_s(d\vartheta_j)(L_j-L_{111})u\\
&=\sum_j c_s(d\vartheta_j)(L_j-L_{111})u.
\end{aligned}
\tag{9}
$$

Equations (1), (8) and (9) prove (2). For a squared partition, the corresponding identity is $\sum_j\vartheta_jd\vartheta_j=0$; one must retain the same additional $\vartheta_j$ in the assembled source. Neither identity applies to the separate source of an individual coefficient.

For actual eigenvectors with $0<E\le E_{\max}$, the exact charge localization identity gives

$$
q_3[\beta_R\psi]
\le C(E_{\max}+R^{-2})\|\widetilde\beta_R\psi\|^2
\tag{10}
$$

for compatible annular cutoffs. Thus (2), after dyadic summation, has the desired gain $a\mapsto a+5/2$ whenever the input has weight $a$. This proves the local overlap-source estimate on the actual eigenfunction, with its charge orbit handled in the same way.

## Global boundary

The outputs in (9) have all three root planes extracted. A singly extracted $2+1$ coefficient instead lies in the full SU(2) internal Hilbert space. It has its own product operator $H_2-\Delta_y/2$, and its individual cutoff source still contains an order-$R^{-1}$ retained term. Different collision collars involve different such internal Hilbert spaces.

Consequently one cannot insert (9) directly into a free division estimate for one fixed product operator. A complete argument must build a comparison space and a closed operator joining the three proper-cluster ends to their common scalar end, or must prove an equivalent resolvent gluing statement. It must also control the pieces discarded by the second, internal extraction. Equation (1) is the quantitative physical transition input for that construction; equation (2) verifies cancellation in a common output where cancellation is actually defined. Neither is a proof of a global first moment, an assembled limiting absorption principle, or absence of positive eigenvalues for SU(3).
