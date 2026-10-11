# Regular singleton occupation

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. This is a new deduction, not independently reviewed. It handles the regular three-singleton and noncommuting parts of the proposed global high-spin lower bound. The occupied $2+1$ channel form comparison is a separate step.

## Result

Fix $\delta>0$ separating the regular three-singleton region from the $2+1$ collision stratum in the normalized SU(3) annulus. There is a Spin(9)- and gauge-covariant bosonic number operator $\mathcal N$ on its intrinsic fast normal bundle. Its finite-occupation projection satisfies

$$
\boxed{
\mathbf1_{[0,M]}(\mathcal N)\,\mathscr H_\lambda=0
\quad\text{if}\quad \lambda_3>M+16.
}
\tag{1}
$$

The full SU(3) Clifford fiber is retained; the constant 16 is a convenient uniform bound, not an optimized constant. In particular the projection is not a vacuum projection, and no assumption on fast fermionic ground occupation is made.

If $\Psi$ is a physical type-$\lambda$ vector supported in the corresponding tube and in $L\le |X|\le2L$, $L\ge1$, and $u$ is its unitary normal-bundle representation, then

$$
\boxed{
\langle u,\mathcal N u\rangle
\le C_\delta\left(\|\Psi\|^2+L^{-1}q_3[\Psi]\right).
}
\tag{2}
$$

Equations (1)–(2) give the direct local form bound

$$
\boxed{
q_3[\Psi]\ge
L\left[\frac{(\lambda_3-16)_+}{C_\delta}-1\right]\|\Psi\|^2.
}
\tag{3}
$$

For $\lambda_3^{(k)}\ge ak$, $L\ge rk^{1/3}$, and total energy at most $C_0k^{4/3}$, this bounds the regular-singleton squared norm by $O_\delta(r^{-1})$, uniformly after a dyadic annular partition. The squared norm outside all commuting tubes is $O_\delta(r^{-4})$. Thus the exterior mass relevant to the global leading coefficient lies in the $2+1$ tube up to these errors.

This conclusion needs no derivative estimate for a growing-occupation spectral projection: that projection is used only to prove a representation exclusion and a norm bound. Its projected vector is never inserted into the Hamiltonian quadratic form.

## Intrinsic normal bundle

Let $\mathcal C_{\rm reg}$ be the manifold of commuting traceless Hermitian nine-tuples with three distinct joint eigenvalue vectors. Locally choose an ordered eigenbasis and write

$$
C_i=\operatorname{diag}(c_i^1,c_i^2,c_i^3),
\qquad \sum_{a=1}^3c^a=0,
\qquad d_{ab}=c^a-c^b\in\mathbb R^9.
$$

On the regular set under consideration,

$$
c_\delta L\le |d_{ab}|\le C L,
\qquad |C|\asymp L.
\tag{4}
$$

The manifold has dimension $18+6=24$: eighteen diagonal center coordinates and six gauge-orbit coordinates. Its trace-metric normal space has dimension 48. For each of the three real two-dimensional color root planes, its spatial factor is $d_{ab}^\perp$. Thus

$$
N_C\mathcal C_{\rm reg}
\simeq\bigoplus_{a<b}d_{ab}^\perp\otimes\mathbb R^2_{ab}.
\tag{5}
$$

The regular commuting set in the normalized annulus, with a fixed lower separation as in (4), is compact after enlarging slightly within the regular set. It is a smooth embedded manifold there. To see the only possible degeneracy, differentiate the map from ordered diagonal tuples and $SU(3)/T^2$ into the ambient space. Its off-diagonal gauge derivative is $w_{ab}\mapsto d_{ab}w_{ab}$, whose norm is bounded below by (4). The diagonal derivatives are orthogonal to these directions. The finite Weyl quotient does not affect local smoothness.

The tubular neighborhood theorem and compactness therefore give a uniform normal neighborhood of radius $\eta_\delta L$, with smooth nearest-point projection $X\mapsto C(X)$. It has the intrinsic coordinates

$$
X=C+Y,\qquad Y\in N_C\mathcal C_{\rm reg},\qquad |Y|<\eta_\delta L.
$$

Nearest-point projection is unique in this neighborhood, so it commutes exactly with spatial rotations and color conjugation. No globally chosen eigenbasis or normal frame is needed. Local eigenbasis changes, the residual torus, and Weyl permutations act by unitary changes of the root-space description (5).

This argument uses the normal bundle of the full commuting manifold, including its gauge orbit, rather than first eliminating a longitudinal momentum. Gauge-equivariant wavefunctions remain equivariant sections throughout. The ambient kinetic energy then directly controls all vertical normal derivatives.

Relative to $d\operatorname{vol}_{\mathcal C}(C)\,dY$, the ambient measure has a positive tubular density $j(C,Y)$. On a smaller fixed tube,

$$
c_\delta\le j\le C_\delta,
\qquad
|\nabla_Y\log j|\le C_\delta L^{-1}.
\tag{6}
$$

These estimates follow from scaling the compact normalized tube; equivalently, $j$ is the determinant of one minus the shape operator in the normal direction. Multiplication by $j^{1/2}$ gives the unitary flat-fiber representative $u$. A vector supported in a smaller tube extends by zero to the entire normal bundle in the vertical $H^1$ space. This extension is equivariant.

## Covariant number operator

For each root plane let $Y_{ab}\in d_{ab}^\perp\otimes\mathbb R^2_{ab}$, a real space of dimension sixteen. Define the fiberwise bosonic number operator

$$
\mathcal N_C
=\sum_{a<b}\left[
\frac{-\Delta_{Y_{ab}}+|d_{ab}|^2|Y_{ab}|^2}{2|d_{ab}|}-8
\right].
\tag{7}
$$

Its spectrum is the set of nonnegative integers. Equation (7) uses the natural frequency of each separated root oscillator; the three frequencies need not agree. The total number projection $P_{\le M}(C)$ is smooth in $C$ for each fixed integer $M$ and exactly covariant under Spin(9), gauge transformations, and permutations. The spectrum of the number operator is fixed even when the physical oscillator frequencies cross. Thus no frequency-ordering or eigenvalue-crossing convention is required.

The bosonic vacuum is the normalized positive Gaussian with exponent

$$
-\frac12\sum_{a<b}|d_{ab}|\,|Y_{ab}|^2.
$$

It is invariant under the stabilizer of $C$. The degree-$m$ creation space is the symmetric tensor space $\operatorname{Sym}^m(N_C\mathcal C_{\rm reg}\otimes\mathbb C)$. This description is intrinsic and agrees across every normal-frame transition. Tensor (7) and its projection with the identity on the entire finite Clifford module $F_3$. The resulting projection preserves physical gauge equivariance. Projecting further to residual-torus or Weyl conditions can only remove representations.

## Angular exclusion

At a generic commuting tuple the center vectors span a two-plane in $\mathbb R^9$. Its pointwise spatial stabilizer is $\operatorname{Spin}(7)$. Under this stabilizer, each $d_{ab}^\perp$ splits as the seven-dimensional vector representation plus one trivial direction. Consequently every weight in a degree-$m$ creation space has first orthogonal coordinate at most $m$.

For one color, the Clifford rotation module is

$$
F^{(1)}=44\oplus84\oplus128.
$$

Its largest first Spin(9) weight is 2. The eight-color SU(3) module is the graded tensor product of eight such modules, so every Spin(7) weight appearing in $F_3$ has first coordinate at most 16. This uses the same Clifford identification and orthogonal branching already recorded in [singleton-threshold.md](singleton-threshold.md). Thus every Spin(7) highest weight $\nu$ in a fiber of the band $\mathcal N\le M$ satisfies

$$
\nu_1\le M+16.
\tag{8}
$$

Now restrict a Spin(9) highest weight $\lambda$ through Spin(8) to Spin(7). The orthogonal interlacing rules give

$$
\lambda_1\ge\mu_1\ge\lambda_2\ge\mu_2\ge\lambda_3
\ge\mu_3\ge\lambda_4\ge|\mu_4|,
$$

and

$$
\mu_1\ge\nu_1\ge\mu_2\ge\nu_2\ge\mu_3\ge\nu_3\ge|\mu_4|.
$$

Every Spin(7) component of $V_\lambda$ therefore obeys

$$
\nu_1\ge\lambda_3.
\tag{9}
$$

On each generic rotation orbit of the slow base, sections of the finite band form the induced representation from its Spin(7) fiber. Frobenius reciprocity, (8), and (9) imply that the band contains $V_\lambda$ only if $\lambda_3\le M+16$. Direct integration over the center Gram matrix and the color-frame variable preserves this exclusion.

Collinear but pairwise distinct center tuples do not invalidate the statement. They form a measure-zero subset of the eighteen-dimensional center base. Alternatively, their Spin(8) stabilizer contains a Spin(7) subgroup with the same bounds. A global choice of the two-plane or of its frame is unnecessary for this argument.

This proves (1). Since $\mathcal N$ commutes with the global rotation action, its spectral projections also show the form inequality

$$
\boxed{
\mathcal N\big|_{\mathscr H_\lambda}\ge(\lambda_3-16)_+.
}
\tag{10}
$$

The base has two relative spatial vectors, so unrestricted orbital motion can supply two long rows. The third long row in this region must be carried by the occupied normal fiber or by the bounded Clifford representation. Equation (10) is the quantitative version of that fact.

## Raw estimate

Write the actual BFSS form as $q_3=T+V_4+V_F$. Its finite Clifford dimension gives the pointwise bound

$$
\|V_F(X)\|\le C|X|.
$$

On an annulus $L\le|X|\le2L$ this implies

$$
T[\Psi]+\langle V_4\rangle_\Psi
\le q_3[\Psi]+CL\|\Psi\|^2.
\tag{11}
$$

At a commuting base point, the linearized commutator map on the root-normal component is $Y_{ab}\mapsto d_{ab}\wedge Y_{ab}$. Since $Y_{ab}\perp d_{ab}$,

$$
|d_{ab}\wedge Y_{ab}|^2=|d_{ab}|^2|Y_{ab}|^2.
$$

The quadratic commutator remainder is bounded by $C|Y|^2$. Using (4) and shrinking $\eta_\delta$ absorbs it into the linear term, giving

$$
V_4(C+Y)\ge c_\delta L^2|Y|^2
\tag{12}
$$

throughout the tube. This is uniform for fixed $\delta$, including collinear center configurations.

For fixed $C$, differentiation in $Y$ is differentiation along an orthonormal ambient normal subspace. Hence the ambient kinetic form controls the vertical gradient of the untransformed wavefunction. After the density conjugation, (6) gives

$$
\|\nabla_Yu\|^2
\le C_\delta\left(T[\Psi]+L^{-2}\|\Psi\|^2\right).
\tag{13}
$$

Equations (4), (7), (12), and (13) imply

$$
\begin{aligned}
\langle\mathcal N\rangle_u
&\le C_\delta\left[L^{-1}\|\nabla_Yu\|^2+L\||Y|u\|^2\right]\\
&\le C_\delta\left[L^{-1}(T+\langle V_4\rangle)+L^{-3}\|\Psi\|^2\right]\\
&\le C_\delta\left[L^{-1}q_3[\Psi]+\|\Psi\|^2\right],
\end{aligned}
$$

which is (2). Combining it with (10) proves (3). These are form-domain inequalities; compactly supported smooth equivariant vectors supply a core, and the inequalities extend by closure. There is no higher oscillator-moment assumption.

## Requested occupation cutoff

For comparison with the occupied $2+1$ argument, let the total normalized vector have energy at most $E_*=C_0k^{4/3}$ and choose on an annulus

$$
M_L=\left\lceil A\left(1+\frac{E_*}{L}\right)\right\rceil.
\tag{14}
$$

Markov's inequality and (2) give

$$
\|(1-P_{\le M_L})u\|^2
\le\frac{C_\delta}{A}\,
\frac{\|\Psi\|^2+q_3[\Psi]/L}{1+E_*/L}.
\tag{15}
$$

If $L\ge rk^{1/3}$ and $\lambda_3^{(k)}\ge ak$, then

$$
\frac{M_L+16}{k}
\le\frac{A+17}{k}+\frac{AC_0}{r}.
$$

For fixed $A$, first take $r$ large enough that $AC_0/r<a/2$, and then $k$ large enough that $(A+17)/k<a/2$. Equation (1) makes $P_{\le M_L}u=0$ exactly. Thus (15) estimates the whole regular-singleton component.

The norm convention matters: (15) is an $O(A^{-1})$ bound for **squared** norm. It gives norm $O(A^{-1/2})$. Taking a cutoff proportional to $A^2$ instead would give norm $O(A^{-1})$, with the corresponding stronger condition $r\gg A^2$.

The direct number gap (10) is stronger here: it yields squared norm $O_\delta(r^{-1})$ without introducing $A$. Both arguments retain all oscillator levels needed by the raw energy estimate and do not replace that estimate by a vacuum approximation.

## Invariant partition and noncommuting boundary

On the normalized compact annulus, the commuting locus consists of the $2+1$ stratum and the regular three-singleton stratum. The all-coincident tuple is excluded by the annular radius. Choose invariant neighborhoods as follows:

* A fixed small $2+1$ tube, whose width is controlled by $\delta$.
* A regular singleton tube covering the remainder of the commuting locus, with pair separations bounded below by a positive $\delta$-dependent constant and with normal radius as above.
* A complement separated by a positive $\delta$-dependent distance from the entire commuting locus.

Their supports admit a smooth squared partition of unity invariant under gauge transformations and Spin(9). One construction starts with a smooth scalar partition subordinate to invariant open sets, averages its nonnegative functions over the compact groups, and then normalizes by the positive square root of the sum of their squares. Coverage and support remain valid. This uses no angular chart multiplier.

After dilation to radius $L$, each derivative is bounded by $C_\delta/L$. Therefore the exact IMS cost is at most $C_\delta L^{-2}\|\Psi\|^2$. The normal bundle can be described with local frames for calculation; those frame transitions are not additional localization cutoffs and do not alter the rotation type.

On the complementary support, compactness and the fact that $V_4$ vanishes exactly on commuting tuples give

$$
V_4(X)\ge c_\delta L^4.
$$

The Yukawa bound then yields

$$
q_3[\Psi_{\rm nc}]
\ge(c_\delta L^4-CL)\|\Psi_{\rm nc}\|^2.
\tag{16}
$$

For sufficiently large $L$, this is at least $(c_\delta/2)L^4\|\Psi_{\rm nc}\|^2$. Before that absorption, the elementary bound is $(q_3[\Psi_{\rm nc}]+CL\|\Psi_{\rm nc}\|^2)/(c_\delta L^4)$ for its squared norm. Thus the boundary between the commuting tube and its complement is controlled by the actual quartic potential and the $O(L)$ Yukawa term, not by an unproved oscillator approximation outside the tube.

## Dyadic summation

Let $\Psi_k$ be normalized, physical, of type $\lambda^{(k)}$ with $\lambda_3^{(k)}\ge ak$, supported in $|X|\ge L_0=rk^{1/3}$, and satisfying $q_3[\Psi_k]\le E_*=C_0k^{4/3}$. Use an invariant dyadic radial partition and the preceding shape partition. Write $\Psi_{j,s}$ for the resulting components, with $L_j\asymp2^jL_0$ and $s\in\{21,111,\mathrm{nc}\}$. Bounded overlap gives

$$
\sum_{j,s}\|\Psi_{j,s}\|^2=1,
\qquad
\sum_{j,s}q_3[\Psi_{j,s}]
\le E_*+C_\delta L_0^{-2}.
\tag{17}
$$

Every multiplier is invariant, so each localized vector stays in the same physical rotation sector. In particular its BFSS form is nonnegative. No estimate is lost by bounding a partial sum of localized energies by the right side of (17).

For large enough $k$, (3) and $\lambda_3\ge ak$ imply

$$
\sum_j\|\Psi_{j,111}\|^2
\le\frac{C_{\delta,a}}{kL_0}
\sum_jq_3[\Psi_{j,111}]
\le\frac{C_{\delta,a,C_0}}r+o_k(1).
\tag{18}
$$

Similarly, (16) gives

$$
\sum_j\|\Psi_{j,\mathrm{nc}}\|^2
\le\frac{C_\delta}{L_0^4}
\sum_jq_3[\Psi_{j,\mathrm{nc}}]
\le\frac{C_{\delta,C_0}}{r^4}+o_k(1).
\tag{19}
$$

Thus

$$
\boxed{
\sum_j\|\Psi_{j,21}\|^2
\ge1-\frac{C_{\delta,a,C_0}}r
-\frac{C_{\delta,C_0}}{r^4}-o_k(1).
}
\tag{20}
$$

All constants are uniform in $k$, the annular index, and oscillator occupation, for fixed $\delta$. They need not stay bounded as $\delta\downarrow0$. The order of limits is therefore $k\to\infty$, then $r\to\infty$ with $\delta$ fixed, followed by any required $\delta\downarrow0$ limit in the separate $2+1$ comparison.

The cutoff version also sums without an infinite-annulus loss. From (15), using $L_j+E_*\ge E_*$,

$$
\begin{aligned}
\sum_j\|\Psi_{j,111}\|^2
&\le\frac{C_\delta}{A}
\sum_j\left[
\|\Psi_{j,111}\|^2+
\frac{q_3[\Psi_{j,111}]}{L_j+E_*}\right]\\
&\le\frac{C_\delta}{A}
\left[1+\frac{E_*+C_\delta L_0^{-2}}{E_*}\right].
\end{aligned}
$$

It is important to sum these weighted estimates rather than assign an independent $C_\delta/A$ error to every annulus.

## Companion result

The regular singleton and noncommuting portions of the high-spin exterior comparison are controlled by (18)–(20). The occupied $2+1$ comparison is now supplied by [global-high-spin-bottom.md](global-high-spin-bottom.md), which combines these estimates with the nonnegative internal form to prove the global spectral-bottom asymptotic. Neither argument establishes a favorable subleading binding correction.
