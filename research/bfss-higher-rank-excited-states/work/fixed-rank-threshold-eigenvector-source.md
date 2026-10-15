# Fixed-rank threshold eigenvector source

Date: 2026-10-16. Batch: 048. Status: an actual fast-complement moment reduction, a point-band conic source estimate valid through nested child thresholds, and a precise retained-source criterion for full point finiteness. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review. The criterion is not asserted to hold for the full all-rank retained equation.

## Actual eigenvector reduction

Fix a finite rank $N$ and an energy ceiling $M$. Use the actual invariant cluster cover and covariant fast projections of [fixed-rank complement and Schur form](fixed-rank-complement-schur.md), at zero distortion. On one fixed separated channel tube write

$$
K_{\mathcal P}
=B_{\mathcal P}+T_C,
\qquad
B_{\mathcal P}=\sum_jH_{n_j}^{\rm phys},
\qquad
T_C=-\tfrac12\Delta_C,
\qquad
d_C=9(k-1)\ge9.
\tag{1}
$$

The complete child forms, center Clifford module, and graded equal-block exchange are retained. Let $J$ be the actual normalized fast-vacuum embedding, $P=JJ^*$, and $Q=1-P$. For a physical eigenvector $H_N\psi=E\psi$, $0<E\le M$, take its finite normalized-charge orbit $(\zeta_I)_I$ and set

$$
f_I=J^*\tau\zeta_I,\qquad
g_I=Q\tau\zeta_I,\qquad
\tau\zeta_I=Jf_I+g_I,\qquad
r=\langle C\rangle.
\tag{2}
$$

Here $\tau$ has fixed inner and outer margins in the full relative cone. The center radius is comparable with the physical radius $\rho=\langle X\rangle$ on its support. The same fiber projection is used at every center radius.

The [actual eigenvector complement theorem](fixed-rank-eigenvector-complement.md) proves

$$
\boxed{
\sum_I\left(
\|r^{a+3/2}g_I\|^2
+\|r^{a+1}g_I\|_{\mathcal Q_N}^2
\right)
\le C_{N,M,a}\sum_I\|\rho^a\zeta_I\|^2,
}
\tag{3}
$$

whenever the right side is finite. The form norm in (3) uses the actual physical local form and the smooth center weight. It is not a separate unweighted kinetic-plus-quartic norm. At $a=0$ the hypothesis is automatic and the constant is uniform throughout $0<E\le M$. No distance from $E$ to a child threshold occurs.

The proof uses the actual localized eigenvalue equation. On a center annulus $r\asymp R$, the real mixed form has norm $O(R^{-1})$, while the fast complementary operator has gap $cR$. Its Schur minimizer therefore has form norm $O(R^{-1})$ and Hilbert norm $O(R^{-3/2})$ times the retained form norm. The actual complement differs from that minimizer by the exact cutoff source. A one-charge localization identity bounds that difference at the same orders. Fixed-fast and potential-cutoff derivatives are supported where $V_4\ge c\rho^2$; the established [transverse exponential estimate](transverse-eigenfunction-localization.md) gives every required polynomial weight there before any projection is applied.

This conclusion concerns actual eigenvectors, including eigenvectors at inherited positive thresholds. It supplies no decay for the retained coefficient $f_I$ by itself.

## Location of the first-moment obstruction

Choose finitely many channel cutoffs and a coercive remainder as in the invariant cover. Apply (2) to each channel. The coercive remainder has every finite spatial moment by transverse localization. Equation (3) then gives, for a fixed eigenvector and every $0\le s\le3/2$,

$$
\boxed{
\rho^s\psi\in L^2
\quad\Longleftrightarrow\quad
r_{\mathcal P}^{\,s}J_{\mathcal P}^*
\tau_{\mathcal P}\psi\in L^2
\quad\text{for every member of the finite channel cover}.
}
\tag{4}
$$

For necessity, contraction by the normalized section is bounded, commutes with the center weight, and is used only where $r_{\mathcal P}\asymp\rho$. For sufficiency, reconstruct every localized vector as $Jf+g$; the complement has the claimed weight by (3), and the squared partition recovers the full norm. No position support is assigned to a coefficient after an internal spectral projection.

In particular, the first spatial moment of an actual eigenvector is entirely a retained-channel question. By [eigenfunction moment](eigenfunction-moment.md), its finiteness is equivalent to membership in the bosonic form domain and to finite separate kinetic, quartic, and absolute Yukawa expectations. Equation (4) therefore localizes that domain obstruction without assuming its resolution.

The uniform version is also useful. If the original retained coefficients obey a uniform bound

$$
\sum_{\mathcal P}\|r_{\mathcal P}^{1/2}
J_{\mathcal P}^*\tau_{\mathcal P}\psi\|^2
\le C_M\|\psi\|^2
\qquad
(H_N\psi=E\psi,\ 0<E\le M),
\tag{5}
$$

then (3) and the coercive piece give the same uniform first moment for the full eigenvectors. Local elliptic regularity gives a uniform local $H^2$ bound at bounded energies. Rellich compactness on each fixed ball and the uniform first-moment tail then make the normalized eigenvector family relatively compact in the physical Hilbert space. Consequently

$$
\sum_{0<E\le M}\dim\ker(H_N-E)<\infty.
\tag{6}
$$

This includes possible threshold eigenspaces and energies tending to zero. Formula (6) is a consequence of the additional bound (5); it is not inferred from the fast-complement estimate alone.

## Full internal point band

There is a new source estimate that is unconditional for every proper SU(4) channel, and has a precise proper-child hypothesis at higher rank.

For each child let $P_j^{\rm pp}$ be its full point-spectral projection, including its zero eigenspace if present. Define the internal point band

$$
P_b=\mathbf1_{[0,\Lambda]}(B_{\mathcal P})P_{\rm pp}(B_{\mathcal P}),
\qquad
\beta=\left(1+\sum_j|B_j|^2\right)^{1/2},
\tag{7}
$$

with the center Clifford factor and physical exchange restriction understood. The letter $B_j$ in the radius denotes the child's matrix coordinate; $B_{\mathcal P}$ denotes the operator in (1).

The point projection of a physical tensor sum contains only products of genuine child point projections. More explicitly, for an energy $e$,

$$
\mathbf1_{\{e\}}(B_{\mathcal P})
=\mathop{\bigoplus}_{e_1+\cdots+e_k=e}
\widehat\bigotimes_j\mathbf1_{\{e_j\}}(H_{n_j}),
\tag{8}
$$

before the finite Clifford factor and reducing exchange restriction. A rank-one child is scalar at zero. To prove (8), use the joint spectral measure of the commuting self-adjoint child factors. On a simple tensor its measure is a product measure. A sum-energy hyperplane has zero product measure if any factor is non-atomic: hold all other coordinates fixed and apply Fubini in that factor. Density of simple tensors proves the projection identity. In particular, internal continuous spectrum does not create an additional point projection of the tensor sum.

Assume that every proper child has finite total positive point multiplicity below $\Lambda$ and that its bounded point band obeys

$$
\left\|\langle B_j\rangle^{3/2}
\mathbf1_{[0,\Lambda]}(H_{n_j})P_j^{\rm pp}\right\|<\infty.
\tag{9}
$$

Then tensor positivity and $\beta^{3/2}\le C_k\sum_j\langle B_j\rangle^{3/2}$ give

$$
\boxed{\|\beta^{3/2}P_b\|<\infty.}
\tag{10}
$$

Indeed, $P_b$ is a subprojection of the tensor product of the bounded child point bands, since all child energies are nonnegative. The full weighted operator bounds in (9) therefore suffice for (10); positive point finiteness is the convenient input that derives (9) from individual positive eigenvector moments.

The zero eigenspace causes no extra assumption: the established [all-rank zero-mode moment](zero-mode-moment.md) gives every vector in it the weight $3/2$, and the closed graph theorem makes the corresponding multiplication map bounded on that closed eigenspace. Existence of a zero mode is not needed for this argument.

For $N=4$, every proper child has rank at most three. The [SU(2) eigenfunction theorem](su2-positive-eigenfunction-decay.md), [SU(3) all-label polynomial decay](su3-all-label-polynomial-decay.md), and [SU(3) full point count](su3-zero-accumulation.md) supply (9) and the stated point finiteness for every fixed $\Lambda$. Thus (10) is an actual unrestricted SU(4) point-band estimate. It includes all child angular types and all multiplicities, and includes rank-three child eigenvalues lying at rank-two thresholds. Such rank-three eigenfunctions need not be Schwartz; their already proved $s<5/2$ range is sufficient.

At a larger rank, (9) is the explicit additional child input. The fixed-rank spectral hierarchy alone does not prove it.

## Conic source through nested point thresholds

Let $\vartheta(B,C)$ be a smooth physical child-ratio cutoff. Assume

$$
|d\vartheta|\le C/r,
\qquad
\operatorname{supp}d\vartheta\subset\{\beta\ge c r\}.
\tag{11}
$$

The typical transition also has $\beta\le Cr$. Let $S_\alpha$ be a complete reference channel charge with $S_\alpha^2=K_{\mathcal P}$. Its cutoff commutator is a finite sum of bounded Clifford symbols times derivatives of $\vartheta$. Extend the physical point projection by zero on any intermediate ambient fermion/color space when a single symbol component is considered.

Adjunction, (10), and the support in (11) imply the fixed-center operator estimate

$$
\boxed{
\|P_b[S_\alpha,\vartheta](\cdot,C)\|
\le C_\Lambda r^{-5/2}.
}
\tag{12}
$$

Indeed, if $A(B,C)$ is one bounded symbol coefficient, then

$$
\begin{aligned}
\|P_bA\,\partial\vartheta\|
&=\|\overline{\partial\vartheta}\,A^*P_b\|\\
&\le C r^{-1}
\|\mathbf1_{\{\beta\ge cr\}}A^*P_b\|\\
&\le C r^{-5/2}\|\beta^{3/2}P_b\|.
\end{aligned}
\tag{13}
$$

The scalar radius commutes with each pointwise symbol; no angular-generator bound is used. The argument is unchanged for a smooth bounded moving symbol. Consequently, for every finite center weight $a$,

$$
\boxed{
\|r^{a+5/2}P_b[S_\alpha,\vartheta]f_+\|
\le C_{\Lambda,a}\|r^a f_+\|.
}
\tag{14}
$$

The same child-position moment is used at every value of $a$. It is not consumed repeatedly by an outer moment bootstrap. The estimate is taken before any unsupported claim about conic support of $P_bf_+$.

Equation (14) pays the entire point-band contribution of a conic cutoff source, including every resonant level in that band and every nested positive threshold eigenstate. It does not pay the continuous internal part of that source, and it does not estimate the retained bulk defect of the actual fast-vacuum reduction.

## Full-channel response without a child LAP

The companion [multi-child threshold response](multi-child-threshold-response.md) proves another unrestricted statement. For any self-adjoint nonnegative internal $B_{\mathcal P}$ in (1), and any $q>2$,

$$
\langle C\rangle^{-q}
(K_{\mathcal P}-z)^{-1}
\langle C\rangle^{-q}
\tag{15}
$$

has norm-$C^1$ outgoing and incoming continuations to the real axis, on their respective physical sides. The energy derivative is continuous through all child atoms, continua, and nested thresholds. The result also has an energy-antidual/form-domain version, with the complete $B_{\mathcal P}^{1/2}$ energy retained.

The proof uses the factorization of the time evolution into $e^{-itB_{\mathcal P}}$ and the free-center propagator. The first factor is unitary. Weighted free propagation is integrable both with and without one factor of time when $q>2$ and $d_C\ge9$, so the resolvent and its derivative are norm-convergent integrals. No child limiting-absorption theorem, finite child window, or angular truncation is needed.

The weight in (15) is the center weight. It becomes comparable with the full physical weight only on the original relative cone. An internal spectral projection does not preserve that cone. This distinction must be retained when applying (15) to an actual corrected source.

Moreover (15) concerns the exact product model. Passing to an interacting exterior requires the actual source, interaction, and reconstruction maps on the necessary weighted spaces. The coarse Schur bounds used for distorted Fredholmness do not supply those maps automatically.

## Retained-source criterion

The existing [uniform threshold division](threshold-channel-decay.md#division-uniform-through-every-threshold) identifies the required eigenvector source precisely. If $B\ge0$ is any self-adjoint internal operator and

$$
G_E=\left[I-(1+E)(1+B+T_C)^{-1}\right]f,
\qquad f\in L^2,
\tag{16}
$$

then

$$
\boxed{
\|r^{1/2}f\|
\le C_{d_C}(1+E)\|r^{5/2}G_E\|.
}
\tag{17}
$$

Its proof uses scalar shell division and Hardy inequalities in center momentum, followed by the internal spectral theorem. It has no gap, multiplicity, or discrete-spectrum hypothesis on $B$. The same proof works for every $d_C=9(k-1)\ge9$: the needed Hardy orders are at most three, below $d_C/2$. Lower open channels retain the cancellation forced by $f\in L^2$.

Thus, if the actual original retained coefficients in the finite cover satisfy

$$
\sum_{\mathcal P}
\left\|r_{\mathcal P}^{5/2}
\left[I-(1+E)(1+K_{\mathcal P})^{-1}\right]
J_{\mathcal P}^*\tau_{\mathcal P}\psi\right\|^2
\le C_M\|\psi\|^2,
\tag{18}
$$

uniformly for $0<E\le M$, then (17), (4), and compactness prove the full point count (6). This implication retains all inherited thresholds, including zero relative kinetic energy. It does not assume finite-dimensional internal channels or threshold semisimplicity.

The new point-band estimate (14) has exactly the $5/2$ gain required for its cutoff-source contribution to (18), once that first-order source is passed through the charge regularizers of the actual retained equation. These regularizers preserve every fixed center weight by the [all-weight channel regularizer](all-weight-channel-regularizer.md). The actual fast-complement estimate (3) controls the discarded component. The missing terms are the complete retained bulk source and the continuous part of the conic cutoff source, including their compatibility across nested cluster overlaps.

## What the present Schur estimate supplies

At zero distortion, the accepted general retained form comparison gives only

$$
|q_N[Jf,Jv]-k_{\mathcal P}[f,v]|
\le C R^{-1/2}
\|f\|_{\mathcal V_K}\|v\|_{\mathcal V_K}
\qquad(r\asymp R).
\tag{19}
$$

The mixed estimate is stronger, $O(R^{-1})$, and is exactly what proves (3). The retained estimate (19) was designed for Fredholm assembly. A coefficient decaying by half a power is not a source with the $5/2$ weights in (18), nor does it give the stronger weighted interaction needed to transfer (15). Simply increasing the exterior radius cannot change that weight deficit.

The nine-dimensional zero-relative-energy equation makes this distinction substantive. Its subordinate degree-zero homogeneous tail is $r^{-7}$, which is square integrable and has every weighted $L^2$ moment below $5/2$, but not the endpoint unless its coefficient vanishes. More generally, [threshold channel division](threshold-channel-decay.md) gives $L^2$ channel examples with a residual having two weights and no positive output moment. Even a compatible finite normalized-charge orbit does not remove that example. It is an obstruction to an inference from the current source bound, not an actual BFSS counterexample.

No argument here forces the threshold monopole to vanish, proves Schwartz decay at an inherited threshold, establishes a full higher-rank first moment, or excludes a parent eigenvector there. The actual advances are the all-rank fast-complement moment reduction, the nested point-band conic gain (unconditional for SU(4)), and the complete product-channel $C^1$ response. Closing the actual retained source estimate (18), or an equally strong interacting matching construction, remains necessary before improving the higher-rank point-count hierarchy.

