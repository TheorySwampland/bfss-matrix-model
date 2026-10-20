# SU(4) inherited threshold return

Date: 2026-10-20. Batch: 059. Status: the exact return for the complete actual recursive penalty, a positive elliptic normalization of its coordinate space, compact norm-continuous inverses for every complete product return with weight greater than one, and an exact local coherent seam identity with a five-half-power form gain. The construction retains repeated channel coordinates, the full continuous child, and the persistent SU(3) probe columns. A global weighted Fredholm return for the original SU(4) Hamiltonian is not proved: the remaining physical refinement source must be assembled with its differentiated Gram terms. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The forum is closed and there is no partner unit. The actual [reference inverse](su4-reference-current-realization.md) is an input, rather than a construction repeated here. The new companion [return Gram](su4-inherited-return-gram.md) gives the exact coordinate and incidence algebra. The [inherited source](su4-inherited-return-source.md) and [finite return](su4-inherited-finite-return.md) distinguish the new interface and boundary-selection issues from the completed binary opening calculation.

## Complete coordinate map

Let $\mathscr E_2^+$ be the complete finite SU(2) positive point band used in the reference, and let $\iota_2:\mathscr E_2^+\to\mathcal H_2$ be its isometric inclusion. Put

$$
B_2=\sqrt\gamma\,\iota_2,\qquad
V_2=B_2B_2^*.
\tag{1}
$$

Choose a finite column map $B_3$ with $B_3B_3^*=t_3W_3$, and define the exact child column map

$$
\mathcal J_3=
\left(\left(I_{32,b}(B_2\otimes1_x)\right)_b,\ B_3\right),
\qquad
\mathcal J_3\mathcal J_3^*=V_3.
\tag{2}
$$

Every $I=L^*$ in this note is the original cut embedding, including its squared-cover weight. In particular (2) is not an uncut direct sum of ideal openings.

Write $B_4B_4^*=t_4W_4$. The exact parent map $\mathcal J$ has the following columns:

$$
\begin{array}{c|c|c}
\text{row}&\text{column into }\mathcal H_4&\text{coordinate}\\ \hline
31&I_{31}(\mathcal J_3\otimes1_y)
&\mathscr C_3\widehat\otimes L^2_y\\
22,\ 1&I_{22}(B_2\otimes1_{\mathcal H_2}\otimes1_y)
&\mathscr E_2^+\widehat\otimes\mathcal H_2\widehat\otimes L^2_y\\
22,\ 2&I_{22}(1_{\mathcal H_2}\otimes B_2\otimes1_y)
&\mathcal H_2\widehat\otimes\mathscr E_2^+\widehat\otimes L^2_y\\
211&I_{211}(B_2\otimes1_{x,y})
&\mathscr E_2^+\widehat\otimes L^2_{x,y}\\
\text{parent probe}&B_4&\mathbb C^{n_4}.
\end{array}
\tag{3}
$$

Here $\mathscr C_3$ is the coordinate space of (2), including $\mathbb C^{n_3}$. All original chart labels are retained. The direct sum is restricted to the prescribed gauge and graded permutation representation; the two $22$ columns are exchanged together. The finite-dimensional term in $\mathscr C_3$ becomes $\mathbb C^{n_3}\otimes L^2_y$ in (3). It is therefore an infinite-dimensional parent coordinate.

By direct multiplication of the column row,

$$
\boxed{
\mathcal J\mathcal J^*
=\sum_aI_aV_aI_a^*+t_4W_4
=V_4+t_4W_4,\qquad
K:=H_{4,\rm r}=H_4+\mathcal J\mathcal J^*.
}
\tag{4}
$$

There are no cross terms between different input summands in $\mathcal J\mathcal J^*$. In contrast, every cross term is present in the coordinate Gram operator

$$
\Gamma=\mathcal J^*\mathcal J.
\tag{5}
$$

No inverse or inverse square root of $\Gamma$ is used. It generally has an infinite-dimensional kernel. Equation (4) keeps exactly the fixed reference of the preceding batch.

## Exact nonreal return

For nonreal $z$, set $R_K(z)=(K-z)^{-1}$ and

$$
\mathcal M(z)=1-\mathcal J^*R_K(z)\mathcal J.
\tag{6}
$$

All factors in (6) are bounded on the unweighted coordinate Hilbert space $\mathscr C$. The bounded perturbation resolvent identity gives

$$
\begin{aligned}
\mathcal M(z)^{-1}
&=1+\mathcal J^*(H_4-z)^{-1}\mathcal J,\\
(H_4-z)^{-1}
&=R_K(z)+R_K(z)\mathcal J\mathcal M(z)^{-1}
\mathcal J^*R_K(z).
\end{aligned}
\tag{7}
$$

These identities prove invertibility for nonreal $z$; they do not estimate the original boundary resolvent. For a physical source $g$, the coordinate and reconstruction equations are exactly

$$
\begin{aligned}
x&=\mathcal J^*u,&
\mathcal M(z)x&=\mathcal J^*R_K(z)g,\\
u&=R_K(z)g+R_K(z)\mathcal Jx.
\end{aligned}
\tag{8}
$$

The right side of (7) is not used to assume the desired threshold estimate for $H_4$.

Redundant coordinates are harmless in this exact algebra. If $\mathcal Jx=0$, then $\mathcal M(z)x=x$. Thus a kernel of the Gram operator is an identity block of the return, not an additional physical null state. Discarding all cross-Gram terms would change that block and the active return.

To normalize differential order, take a fixed positive diagonal coordinate operator $\mathsf D\ge1$. Its entries can be chosen as follows, with a fixed sufficiently large positive mass $m$:

$$
\begin{array}{c|c}
\text{coordinate}&\mathsf D\text{ entry}\\ \hline
31\text{ inherited leaf}&T_x+T_y+m\\
31\text{ child probe}&T_y+m\\
22\text{ one-leaf coordinate}&H_{2,\rm spectator}+T_y+m\\
211&T_x+T_y+m\\
\text{parent probe}&1.
\end{array}
\tag{9}
$$

The fixed finite leaf energies can be included in $m$ or added as a bounded finite-dimensional diagonal matrix. This choice is independent of $z$ and does not require any model spectral gap at $\tau$. The actual cut graph bounds imply

$$
\mathcal J\mathsf D^{-1/2}:\mathscr C\longrightarrow D(Q_4)
\quad\text{bounded}.
\tag{10}
$$

For example, the inherited row uses the two complete cut embeddings successively; $T_x+T_y+m$ controls their finite-leaf product graph. The $22$ row retains the spectator's full $H_2$ form graph. The probe columns have the finite form moments supplied by the reference construction.

Define the normalized return as a form on $D(\mathsf D^{1/2})$,

$$
\mathcal L(z)
=\mathsf D^{1/2}\mathcal M(z)\mathsf D^{1/2}.
\tag{11}
$$

Its inverse for nonreal $z$ is the bounded operator

$$
\mathcal L(z)^{-1}
=\mathsf D^{-1}
+\mathsf D^{-1/2}\mathcal J^*(H_4-z)^{-1}
\mathcal J\mathsf D^{-1/2}.
\tag{12}
$$

This fixes a complete coordinate space and normalization for a subsequent Fredholm analysis. The regular reference LAP alone does not extend (6) or (11) to arbitrary negatively weighted coordinate inputs: the columns in (3) persist at infinity and supply no source weight gain. A boundary return must first separate its complete product part and its genuinely decaying remainder.

## Complete product return

There is an exact inverse for each such complete product part, including its inherited continuum and probe coordinates. The following lemma makes that input explicit.

Let $H_0=b+T_y$ on a complete physical product space, where $b\ge0$ is one of the actual child Hamiltonians or a sum of them, and $y$ contains at least nine free dimensions. Let $C:\mathscr C_a\to\mathscr H_a$ be the actual model penalty column map, so

$$
H_1=H_0+CC^*.
\tag{13}
$$

Choose the corresponding positive coordinate operator $D_a$ from (9). Suppose $C$ and $D_a^{-1/2}$ have the fixed weighted maps stated below. Define

$$
M_a(z)=1-C^*(H_1-z)^{-1}C,\qquad
L_a(z)=D_a^{1/2}M_a(z)D_a^{1/2}.
\tag{14}
$$

For nonreal $z$ the exact formula is

$$
\boxed{
L_a(z)^{-1}
=D_a^{-1}
+D_a^{-1/2}C^*(H_0-z)^{-1}CD_a^{-1/2}.
}
\tag{15}
$$

In particular, none of the child return factors in (14) is replaced by an inverse of a finite matrix. Formula (15) is obtained from the same bounded perturbation identity as (7), now for the explicitly known complete product pair (13).

Give each infinite coordinate its total remaining radius $\varrho_a$, including every spectator child and every center. On a finite coordinate set the radius to one. Put
$\mathscr C_{a,s}=\varrho_a^{-s}\mathscr C_a$.
For the actual models below, every fixed finite weight satisfies

$$
CD_a^{-1/2}:\mathscr C_{a,s}\longrightarrow
\mathscr H_{a,s},
\qquad
D_a^{-1/2}C^*:\mathscr H_{a,-s}\longrightarrow
\mathscr C_{a,-s}.
\tag{16}
$$

The cut positive-leaf columns have all required child moments and preserve their actual spectator coordinates. Their physical radius is comparable with the coordinate radius on each cut tube. The child probe columns have the required finite moments; they introduce the fixed internal radius only through those moments. The maps for $D_a^{-1/2}$ follow from its massive form-resolvent integral and the bounded scalar charge commutator. These facts prove (16), with constants depending on the chosen weight.

The complete product estimate in [positive threshold resolvent](su4-positive-threshold-resolvent.md#complete-product-inverse) gives, for every $s>1$,

$$
(H_0-z)^{-1}:
\mathscr H_{a,s}\longrightarrow\mathscr H_{a,-s}
\tag{17}
$$

uniformly and norm continuously up to either side of a compact real energy interval. All child spectra are retained. One can see the uniform bound directly by resolving $b$: the center factor is the nine-dimensional free resolvent at $z-\lambda$, whose critical two-sided weight-one bound is uniform in $\lambda\ge0$. Passing to the total radius only inserts bounded multipliers. For norm continuity at $s>1$, first restrict $\lambda$ to a compact set and then use the large positive $\lambda$ resolvent gap.

The total-weight map (17) is compact. Choose $1<s_0<s$. The bound at $s_0$ makes truncation at either total-radius end have norm error $O(R^{-(s-s_0)})$. On the doubly truncated block the product equation gives local $H^2$ regularity, and Rellich compactness applies. This argument would fail if only the outer coordinate were truncated while an entire child remained unrestricted.

The massive term $D_a^{-1}:\mathscr C_{a,s}\to\mathscr C_{a,-s}$ is compact by the same full-radius truncation and local ellipticity. Equations (15)--(17) therefore prove

$$
\boxed{
L_a(z)^{-1}:\mathscr C_{a,s}\longrightarrow\mathscr C_{a,-s}
\text{ is compact and extends in norm continuously from each half-plane},
\qquad s>1.
}
\tag{18}
$$

This is a boundary inverse family selected by the actual product resolvent in (15). It does not define an unrestricted boundary value of every product in (14) on arbitrary growing coordinate fields.

## Actual product list

For the $31$ row,

$$
H_0=H_3+T_y,\qquad
H_1=h_3+T_y,\qquad
C=\mathcal J_3\otimes1_y.
\tag{19}
$$

The return in (14) is the full child return tensored with its outer spectator. After Fourier transform in $y$ it is

$$
1-\mathcal J_3^*
\left(h_3-\left(z-\frac{|p_y|^2}{2}\right)\right)^{-1}
\mathcal J_3.
\tag{20}
$$

Formula (15) inverts the complete object using $H_3+T_y$. It includes every child point level, its continuous thresholds, and the off-diagonal coupling between inherited leaf columns and $B_3$. A child compact Gram error becomes a persistent parent operator after tensoring with $1_y$, and is not omitted from (20).

For $22$,

$$
\begin{aligned}
H_0&=H_2^{(1)}+H_2^{(2)}+T_y,\\
H_1&=h_2^{(1)}+h_2^{(2)}+T_y,\\
C&=(B_2\otimes1,\ 1\otimes B_2)\otimes1_y.
\end{aligned}
\tag{21}
$$

Since $V_2$ commutes with $H_2$, this model has an additional exact count decomposition. On a sector where $n\in\{1,2\}$ children belong to the penalized point band, the active physical penalty is $n\gamma$. After normalizing the synthesis row to a coisometry, the active return is

$$
\frac{H_0-z}{H_0+n\gamma-z},
\tag{22}
$$

and the orthogonal source-difference coordinate has return one. The case $n=2$ is a real double penalty, unlike two atlas copies of one surviving pair. The full spectator continuum belongs to the $n=1$ sector. The equal-block physical subspace is preserved by this decomposition.

For $211$,

$$
H_0=H_2+T_x+T_y,\qquad
H_1=h_2+T_x+T_y,\qquad
C=B_2\otimes1_{x,y}.
\tag{23}
$$

On a leaf energy $e$, the active return is
$(e+T_x+T_y-z)(e+\gamma+T_x+T_y-z)^{-1}$.
The input and output retain both independent center variables. The $31$ child probe sector has only one free center, but it is already included exactly in (19)--(20), rather than treated as a parent finite border. Only $B_4$ in (3) is genuinely finite dimensional.

Equations (18)--(23) supply all complete product inverses needed by a recursive return construction. They require no positive gap on a continuous child complement and no implication from total-energy nonthresholdness to child-energy nonthresholdness.

## Refinement and differentiated Gram

The exact incidence algebra explains which part of the physical assembly is still necessary. On a common fine collar with one surviving positive pair, identify the repeated leading coordinate sections by the actual Jacobi and Clifford maps. If their real weights are $w_p$ and $\sum_pw_p^2=1$, their leading synthesis row is

$$
C_{\rm inc}f=\sum_pw_pf_p,\qquad
C_{\rm inc}C_{\rm inc}^*=1,\qquad
P=C_{\rm inc}^*C_{\rm inc}.
\tag{24}
$$

Its Gram matrix is $P$, rather than the identity on all copies. Thus a two-copy overlap has
$P=\left(\begin{smallmatrix}a^2&ab\\ab&b^2\end{smallmatrix}\right)$
and kernel generated by $(b,-a)$. The actual Gram in (5) retains the corresponding column overlaps and their finite geometric corrections.

The weights depend on center ratios. Therefore diagonalizing (24) pointwise does not commute with the kinetic operator. Already for the scalar model $T=-\Delta/2$,

$$
[T,w_p]=-\nabla w_p\cdot\nabla-\frac12\Delta w_p,
\qquad
|\nabla w_p|=O(R^{-1}),\quad
|\Delta w_p|=O(R^{-2}).
\tag{25}
$$

These terms belong to the principal coupled return unless a coherent synthesis cancels them. A useful exact identity is

$$
C_{\rm inc}^*TC_{\rm inc}
\ne \operatorname{diag}(T,\ldots,T)P
\tag{26}
$$

in general; their difference contains precisely the first-order terms in (25). Keeping $P$ but dropping its derivatives is not a valid quotient construction.

Likewise, a cut $22$ column containing an entire spectator child does not have the finite-child neck estimate of the binary point-opening theorem. Its cutoff $\vartheta(B_{\rm spectator}/r_y)$ acts on arbitrary spectator states. The commutator $[S,\vartheta]$ is only $O(R^{-1})$ on that full graph; no finite-dimensional child tail supplies the extra powers. Its Gram can have a genuine infinite-dimensional kernel from coordinate fields outside the cone. This is independent of how many moments the penalized positive leaf has.

The new source companion separates this interface term from the actual fast Schur remainder, which still has the five-half-power gain on the complete slow graph. There is a local coherent cancellation with this same stronger rate. On a padded comparable-scale fine collar, suppose actual dressed columns have a common fine Hamiltonian $L$ and obey

$$
(H_4-z)J_j^{\rm d}=I_j(L-z)+E_j,\qquad
E_j:\mathcal V_b\longrightarrow\mathcal Y_{b+5/2}.
\tag{26a}
$$

Let $I_*$ be one representative. The established arbitrary-form-vector extraction comparison gives
$\|(I_j^*-I_*^*)v\|\le CR^{-3/2}\|v\|_{D(Q_4)}$.
Choose $w_j=\theta_j^2$, depending only on the common fine centers, with $\sum_jw_j=1$ and $|d^kw_j|\le C_kR^{-k}$. Define
$I_{\rm bl}=\sum_jI_jw_j$ and
$J_{\rm bl}^{\rm d}=\sum_jJ_j^{\rm d}w_j$.
The exact source identity is

$$
\boxed{
(H_4-z)J_{\rm bl}^{\rm d}-I_{\rm bl}(L-z)
=\sum_jE_jw_j+\sum_j(I_j-I_*)[L,w_j].
}
\tag{26b}
$$

The common leading derivative vanishes because $\sum_j[L,w_j]=0$. Since $[L,w_j]:H^1\to L^2$ has norm $O(R^{-1})$ on the annulus,

$$
|\langle v,(I_j-I_*)[L,w_j]f\rangle|
\le CR^{-5/2}\|v\|_{D(Q_4)}\|f\|_{\mathcal V}.
\tag{26c}
$$

This estimate tests arbitrary physical form vectors and slow graph inputs; it is not restricted to parent eigenstates. The source companion records the actual local normal-shear treatment needed for (26a). In particular the coordinate pullback stays exact on $H^1$ coefficients.

Equations (26b)--(26c) do not normalize the Gram or show that $I_{\rm bl}I_{\rm bl}^*$ equals the original squared-cover penalty. The independent coordinates in (3), with their exact cross-Gram entries, must still be related to this coherent local synthesis. A fast-dependent center shear is small on the relevant graph but need not be close to the identity in unfiltered $L^2$ operator norm. Also, an inner $L^{-5/2}$ source in a deep $31$ region with $L\ll R$ cannot be assigned an outer $R^{-5/2}$ weight. The exact child return must remain in that region. These are the remaining global matching issues; the local seam calculation does not settle them.

## Selected kernel and remaining estimate

The product inverse (18) is the appropriate starting object for a selected outgoing or incoming return. A raw equation $\mathcal L^+(\tau)x=0$ on a negatively weighted space is insufficient for kernel identification. Even a free Helmholtz equation has non-square-integrable spherical waves in those spaces. The finite-return companion gives an example with an analytic gapped reference and zero dressed source, so radiation-free source division alone cannot impose the missing model boundary condition.

A completed construction should give an exact selected equation on a fixed weighted coordinate space, schematically

$$
\mathcal B^\pm(z)x
=x+\mathcal R_{\rm prod}^\pm(z)\mathcal V_{\rm rem}^\pm(z)x
=b^\pm(z)g,
\tag{27}
$$

where $\mathcal R_{\rm prod}^\pm$ uses the complete inverses (18) through the actual matched refinement system. All nondecaying Gram blocks, their derivative couplings, and the persistent child probe self-energy must be included in its principal part. It is not enough to place independent copies of (18) on a block diagonal and call their interface errors compact.

The sufficient quantitative next statement is a globally assembled remainder with more than two effective spatial powers, retaining its source derivatives and exact reflected identity. For the known binary five-half-power source, one may use the exponents

$$
s=\frac98,\qquad t=\frac34,\qquad
\mathcal F:\mathscr C_a\longrightarrow\mathcal Y_{\min(a+5/2,A)},
\qquad A>2,
\tag{28}
$$

together with the appropriate graph normalization and finite-coordinate terms. The [optical-first kernel theorem](threshold-optical-first-kernel.md) then supplies a mechanism for the genuine zero-energy opening branches once their selected return equation has this form.

The source companion also proves the corresponding conditional bootstrap at the bottom of a complete $22$ edge. At $E=\lambda$, its remaining operator is the nonnegative full product $L_0=H_2+T_y$. Resolving the full $H_2$ spectrally and using uniform massive Newton bounds gives, for the exponents needed here,
$L_0^{-1}:X_b\to\mathcal V_q$ when $q\le0$ and $q<b-2$. Positivity and the scalar cutoff identity make the local kinetic pairing real before square integrability. After the regular optical source has weight above two, this same product estimate yields the unweighted form graph. Thus the whole bottom-energy child continuum is compatible with the optical-first kernel argument, conditional on the assembled reflected return and its source estimates.

At an energy above the bottom of an inherited branch, the positive cutoff argument cannot be copied: subtracting that energy introduces a potentially divergent negative norm term. Such a branch must use its selected product inverse, its actual open-channel radiation condition, and the corresponding kernel bootstrap. The scalar zero-energy Newton argument cannot simply be assigned to every coordinate in (3).

The exact algebra (4)--(12), the compact continuous complete product inverse (18), and the local seam implication (26a)--(26c) are proved here. They settle the coordinate multiplicity, the persistent probe issue at product level, the local coherent seam rate, and the absence of a separate unresolved product threshold bound. The missing global result is the differentiated, matched refinement return and its weighted remainder estimate. Until that estimate and the selected kernel argument are supplied, no Fredholm theorem for (27), no true parent eigenspace identification, and no reduced threshold inverse for the original $H_4$ is asserted.
