# SU(4) coisometric return reduction

Date: 2026-10-20. Batch: 060. Status: an exact enlargement and matching of the inherited source coordinates, followed by elimination of the exterior mismatch block using the established regular reference. The reduction retains the partial spectator defect, the double-leaf count, and every finite reference coordinate. It does not diagonalize the remaining full Gram or prove the complete weighted physical return theorem. These deductions await independent review. The unit [entry](../ENTRY.md) was read in full.

## Fixed operator

Keep the actual positive reference and flattened source of [inherited return Gram](su4-inherited-return-gram.md):

$$
K=H_4+\mathcal J\mathcal J^*,\qquad
G(z)=(K-z)^{-1},\qquad
\mathcal M(z)=1-\mathcal J^*G(z)\mathcal J.
\tag{1}
$$

The source contains the nested $31$ leaves, the complete $22$ spectator rows, the direct $211$ rows, the persistent lifted $W_3$ columns, and the finite parent $W_4$ column. Its actual cuts are not replaced by projections.

Fix a compact real neighborhood on which the separately constructed reference satisfies

$$
G^\pm(z):\mathcal Y_t\longrightarrow\mathcal D_{-t}
\tag{2}
$$

with a uniform norm and continuous boundary values. Choose one weight
$1/2<t<3/2$ before choosing any new exterior radius. The source spaces used for the mismatch coordinate below have their ordinary unweighted Hilbert norms. The active product coordinates can retain their different, stronger weights.

## Coisometric enlargement

Let $Q:\widetilde{\mathscr X}\to\mathscr X$ be any coisometry, so $QQ^*=1$. Replacing $\mathcal J$ by $\widetilde{\mathcal J}=\mathcal JQ$ changes no physical operator:

$$
\widetilde{\mathcal J}\widetilde{\mathcal J}^*
=\mathcal J\mathcal J^*,\qquad
\widetilde{\mathcal M}
=(1-Q^*Q)+Q^*\mathcal M Q.
\tag{3}
$$

Under $\widetilde{\mathscr X}=\ker Q\oplus\operatorname{Ran}Q^*$, the new return is exactly $1_{\ker Q}\oplus\mathcal M$. Thus this operation adds identity coordinates, including at a cutoff kernel; it requires no inverse of the original Gram.

For an actual contraction $U:\mathscr F\to\mathscr C$ from a common fine source to a coarse spectator source, set

$$
D_U=(1-UU^*)^{1/2},\qquad
Q_U=[U,D_U]:\mathscr F\oplus\mathscr C\to\mathscr C.
\tag{4}
$$

Since $Q_UQ_U^*=1$, a coarse column $A:\mathscr C\to\mathcal H_4$ can be replaced exactly by

$$
[AU,\ AD_U].
\tag{5}
$$

The second column is retained. It contains the unshared spectator and the actual cutoff defect. It is not generally orthogonal in physical space to $AU$.

For example, if $B=AU+E$ and the weights $a,b$ are compatible scalar multipliers with $a^2+b^2=1$, completion followed by rotation of the two fine copies changes

$$
[aA,bB]\quad\longmapsto\quad
[AU+b^2E,\ abE,\ aAD_U].
\tag{6}
$$

This is an exact column identity after the coisometric enlargement and unitary rotation. When $E=0$, the middle column is zero and its return is identity. The other two columns still have their full cross Gram.

## Actual partial spectator map

At $22\to211$ take the actual comparison map

$$
U=1_{\mathscr E}\otimes I_{2\to11}\otimes1_y,
\tag{7}
$$

with the prescribed Jacobi and Clifford transport and padded scalar cutoffs. It is a contraction because the fast section is normalized and the scalar cutoffs have modulus at most one. Its coarse range belongs to the complete SU(2) spectator space, which remains in $AD_U$.

For a single scalar frame component the actual cut Gaussian gives

$$
U^*U=g,\qquad 0\le g\le1,
\tag{8}
$$

where $g$ is a scalar multiplier on the common fine coordinates, times the identity on the retained finite fiber. Separate finite frame components before applying (4); their original squared partition is retained. Formula (8) is not replaced by $g=1$.

The square root in (4) is harmless for the weighted maps actually needed here. An explicit formula is

$$
D_U=1-U k(g)U^*,\qquad
k(r)=\frac1{1+\sqrt{1-r}},\quad 0\le r\le1.
\tag{9}
$$

The coefficient lies between $1/2$ and $1$. Since $U$ and $U^*$ have the established weighted physical embedding bounds, and $k(g)$ commutes with the fine radial weight, (9) preserves every fixed finite range of those weighted Hilbert spaces.

The first form-graph bound also follows from the actual scalar coefficient. The normalized Gaussian and padded cutoff estimates give bounded local second derivatives of $g$, with their usual inverse-radius scale on an exterior annulus. Apply the elementary nonnegative-function estimate to $1-g$:

$$
|\nabla g|^2\le C(1-g)
\tag{10}
$$

locally, with the corresponding scaled constant. Therefore $\sqrt{1-g}$ and $k(g)$ have bounded weak first derivatives. The scalar charge commutator of $k(g)$ is bounded. Combining this fact with the original form-preserving maps for $U,U^*$ proves the form bound for (9). This argument is specific to the actual scalar cut section; a graph bound for the square root of an arbitrary contraction is not being assumed.

On $\ker U^*$, $D_U$ is the identity. On an exact isometric plateau it kills the shared range. Between those regions it remains the operator (9). In particular $1-UU^*$ is never used as an orthogonal projection.

## Finite global matching

The finite padded refinement cover permits an exact source subdivision before matching. If $\sum_j\zeta_j^2=1$ on one source, replace a column $A$ by the row $\{A\zeta_j\}_j$. This is another instance of (3); no commutation of $A$ with a cutoff is needed. Use such subdivisions to separate the comparable-scale neck pieces from the deep complete-product pieces.

For one common fine neck let $A_p:\mathscr X_p\to\mathcal H_4$ be its actual weighted path columns. Complete every coarse path with its actual contraction $U_p:\mathscr F\to\mathscr X_p$:

$$
A_p\longmapsto[A_pU_p,\ A_pD_{U_p}].
\tag{11}
$$

A direct fine path uses $U_p=1$. Include all original scalar weights in $A_p$. In the common fine coordinates write the established matching identity as

$$
A_pU_p=J_0w_p+E_p,\qquad
\sum_p w_p^2=1.
\tag{12}
$$

Here $J_0$ is the common physical fine column and the nonnegative $w_p$ are its scalar incidence weights. All noncommuting physical cutoff placements remain in $E_p$; they have not been moved through an internal projection. The actual extraction comparison gives the exterior estimate for $E_p^*$ stated below.

Choose a smooth orthogonal matrix $O(w)$ whose first column is $w$. This can be done uniformly even when an individual chart weight vanishes. For example let $e=(1,\ldots,1)/\sqrt n$ and first use

$$
H(w)=
2\frac{(e+w)(e+w)^*}{\|e+w\|^2}-1,
\qquad H(w)e=w.
\tag{13}
$$

Compose with a fixed orthogonal matrix taking the first coordinate to $e$. Since $w$ is nonnegative and has norm one, the denominator in (13) is bounded away from zero. The matrix and its finite derivatives are uniformly bounded functions of $w$; its spatial derivatives have the scale of the original partition. Extend it outside the padded neck by a fixed smooth choice, where the corresponding source subdivision has vanished.

Apply this unitary only to the shared fine copies in (11). Equation (12) gives the exact new columns

$$
J_{\rm a}=J_0+\sum_pE_pw_p,\qquad
E_{{\rm r},j}=\sum_pE_p\,O_{pj}(w),\quad j>1,
\tag{14}
$$

together with every unchanged defect column $A_pD_{U_p}$. The leading common section cancels from each $E_{{\rm r},j}$ exactly. This formula does not require $w_p$ to commute with $U_p$ or with a coarse column.

Perform these operations a finite number of times on the source subdivisions of the refinement hierarchy. All maps are globally bounded coisometries or unitaries on the direct-sum source. The resulting exact row has the form

$$
\widetilde{\mathcal J}=[A_0,E_{\rm r}],
\qquad
K=H_4+A_0A_0^*+E_{\rm r}E_{\rm r}^*.
\tag{15}
$$

The row $A_0$ contains the active fine columns, all coarse defect columns, the unsplit deep complete-product columns, the persistent $W_3$ columns, and the original finite parent border. Every exact identity coordinate introduced by (3) remains separate. No spanning inverse of the full Gram is used.

Two different positive leaves are not treated as two copies of one incidence weight. The $22$ double-point sector retains its coefficient $\sqrt{2\gamma}$ from the exact two-leaf column. The transformations preserve $\widetilde{\mathcal J}\widetilde{\mathcal J}^*$, so the one-leaf and two-leaf penalty counts remain $\gamma$ and $2\gamma$.

## Summed mismatch estimate

Let $\nu=3/2$. On a padded fine annulus of radius $L$, the arbitrary-form-vector comparison of [inherited penalty comparison](su4-inherited-penalty-comparison.md), equation (11), gives

$$
\|E_p^*u\|
\le C L^{-\nu}\|u\|_{\mathcal V}
\tag{16}
$$

after including the common scalar cutoff replacement and the original coordinate, density, phase, and fast-section terms. The sharper displayed estimate there contains an additional $L^{-2}$ form term, which is bounded by (16). This is the extraction estimate on arbitrary form vectors, not an eigenstate-only estimate.

The source subdivisions and the matrices in (13) preserve (16). The mismatch kernels are radially local up to the retained rapidly decreasing tails. A bounded-overlap dyadic sum therefore gives, for every fixed finite weight interval,

$$
E_{\rm r}^*:\mathcal D_a\longrightarrow X_{a+\nu},
\qquad
E_{\rm r}:X_b\longrightarrow\mathcal Y_{b+\nu}.
\tag{17}
$$

The second map is the genuine weighted form adjoint of the first. In particular it does not require an unfiltered small Hilbert-operator bound for the embedding difference.

Choose smooth source multipliers $\kappa_R,\eta_R$ with
$\kappa_R^2+\eta_R^2=1$, $\eta_R=0$ below radius $R$, and $\eta_R=1$ above $2R$. Split $E_{\rm r}$ by another coisometry and put

$$
E_R=E_{\rm r}\eta_R,\qquad
A=[A_0,E_{\rm r}\kappa_R].
\tag{18}
$$

Then $K=H_4+AA^*+E_RE_R^*$ exactly. The core mismatch column is retained as an actual source; it is not declared finite rank.

For the fixed $t$ in (2), the annular sum yields

$$
\boxed{
\|E_R^*\|_{\mathcal D_{-t}\to X_0}
=\|E_R\|_{X_0\to\mathcal Y_t}
\le C R^{-(\nu-t)}.
}
\tag{19}
$$

Indeed the contribution on radius $L$ is bounded by
$L^{-\nu}L^t$ times the localized $\mathcal D_{-t}$ norm. Squaring and summing with bounded overlap gives (19); the separated tails have the stronger bounds already retained in (17).

## Massive redundant block

The exterior mismatch block of the exact return is

$$
B_R^\pm(z)=1-E_R^*G^\pm(z)E_R.
\tag{20}
$$

Equations (2) and (19) give the uniform estimate

$$
\|B_R^\pm(z)-1\|
\le C R^{-2(\nu-t)}
=C R^{-(3-2t)}.
\tag{21}
$$

Choose $R$ only after the fixed reference constants have been chosen, so that the right side is below $1/2$. The block is then invertible on the ordinary Hilbert source, with inverse norm at most two. Its inverse is continuous at both real boundaries. Adjoint reflection is exact:

$$
B_R^-(\lambda)=B_R^+(\lambda)^*.
\tag{22}
$$

No active weight $s>1$ occurs in this argument. The mismatch is paired with itself through the regular reference, so its three-half-power gain is used twice.

## Exact Schur reduction and reference

In the coordinates $[A,E_R]$, the nonreal return is

$$
\begin{pmatrix}
1-A^*GA&-A^*GE_R\\
-E_R^*GA&B_R
\end{pmatrix}.
\tag{23}
$$

Eliminating the invertible lower block gives exactly

$$
1-A^*G_R(z)A,\qquad
G_R(z)=G(z)+G(z)E_RB_R(z)^{-1}E_R^*G(z).
\tag{24}
$$

The usual block factorization proves (24) on the nonreal Hilbert spaces. It also holds on any boundary source core where the displayed maps have already been defined. It does not assume that the raw active return has an action on every negatively weighted space.

By the resolvent identity,

$$
\boxed{
G_R(z)=(K_R-z)^{-1},\qquad
K_R=K-E_RE_R^*=H_4+AA^*.
}
\tag{25}
$$

Thus the reduction is still an exact return to the original $H_4$. The new reference is self-adjoint on $D(H_4)$ and nonnegative. The original finite parent border and the persistent child probe remain in $A$.

Equation (24) and the bounded factors (19)--(21) prove

$$
G_R^\pm(z):\mathcal Y_t\longrightarrow\mathcal D_{-t}
\tag{26}
$$

uniformly and continuously on the same fixed neighborhood. Hence there is no reference atom there. This assertion is for the chosen weight $t$, fixed before $R$; it does not claim a bound uniform as $t\downarrow1/2$.

The full coarse defect $A_pD_{U_p}$ remains among the active source columns. Its possible further energy elimination is a complete-product calculation. Neither (24) nor the smallness of the mismatch justifies deleting its Gram with the shared fine column.

## Reflection and optical identity

All columns and source transformations above are independent of the spectral parameter. Consequently

$$
G_R^-(\lambda)=G_R^+(\lambda)^*
\tag{27}
$$

as weighted form maps. More precisely, define

$$
F_+(\lambda)
=1+E_RB_R^+(\lambda)^{-1}E_R^*G^+(\lambda)
:\mathcal Y_t\to\mathcal Y_t.
\tag{28}
$$

The exact resolvent jump identity gives

$$
\boxed{
\operatorname{Im}G_R^+(\lambda)
=F_+(\lambda)^*
\operatorname{Im}G^+(\lambda)
F_+(\lambda).
}
\tag{29}
$$

All pairings in (29) are defined by (2) and (19). This preserves the optical sign and identifies optical zero with that of the explicitly transformed source. It does not silently identify the two sources.

The change of a dressed source identity has a better power than the individual mismatch. By (17),

$$
E_RE_R^*:\mathcal D_a\longrightarrow\mathcal Y_{a+3}.
\tag{30}
$$

Therefore, if an accepted active dressed column obeys
$(K-z)P=I D^{1/2}+F$, then

$$
(K_R-z)P=I D^{1/2}+F_R,\qquad
F_R=F-E_RE_R^*P.
\tag{31}
$$

For $P:X_a\to\mathcal D_a$, the extra term gains three weights. It preserves an existing five-half-power source bound, and its reflected adjoint is retained exactly. Thus the active source calculation need not absorb a linear three-half-power error into its stronger active weights.

## Radiation-free division transfer

The three-weight estimate (30) also transfers the original reference's [radiation-free source division](radiation-free-source-division.md) to $K_R$. Fix $1/2<t\le1$, for example $t=3/4$, in the preceding construction. Let $\Phi\in\mathcal Y_a$ with $a\ge2$ and suppose

$$
\operatorname{Im}\langle\Phi,G_R^+(\lambda)\Phi\rangle=0.
\tag{32}
$$

Set $v=G_R^+(\lambda)\Phi\in\mathcal D_{-t}$. The exact resolvent identity and (30) give

$$
\Phi'=\Phi+E_RE_R^*v
\in\mathcal Y_{\min(a,\,3-t)},\qquad
v=G^+(\lambda)\Phi'.
\tag{33}
$$

This is a gain for the full quadratic perturbation, rather than a separate strong-weight estimate for $E_R$. Since $3-t\ge2$, the transformed source has the two weights required by the original division theorem. At $t=3/4$ its perturbation term has weight $9/4$.

Moreover $E_R^*v=B_R^+(\lambda)^{-1}E_R^*G^+(\lambda)\Phi$, so $\Phi'=F_+(\lambda)\Phi$ exactly. The optical identity (29) therefore turns (32) into

$$
\operatorname{Im}\langle\Phi',G^+(\lambda)\Phi'\rangle=0.
\tag{34}
$$

Apply the original reference division theorem to this same source. It yields $v=G^-(\lambda)\Phi'\in\mathcal D_0$. Finally the invertibility of $B_R^-(\lambda)$ in the incoming Woodbury identity gives $v=G_R^-(\lambda)\Phi$. Thus

$$
\boxed{
\Phi\in\mathcal Y_a,\ a\ge2,\qquad
\operatorname{Im}\langle\Phi,G_R^+(\lambda)\Phi\rangle=0
\quad\Longrightarrow\quad
G_R^+(\lambda)\Phi=G_R^-(\lambda)\Phi\in\mathcal D_0.
}
\tag{35}
$$

The restriction $t\le1$ is what keeps the transformed source in the original theorem's two-weight class. No claim for an arbitrary source in $\mathcal Y_t$ is made.

## Remaining principal operator

The construction supplies global bounded source coordinates and a uniformly invertible exterior mismatch block despite the actual partial spectator map and cutoff kernel. It also supplies a regular reference after eliminating that block.

What remains is the matched active return $1-A^*G_RA$, with the complete child return on a deep $31$ region, both genuine $22$ leaf counts, and the coarse spectator defect retained. The complete-product inverse families of [inherited threshold return](su4-inherited-threshold-return.md) apply to those retained model columns. Their weighted physical assembly and the final optical kernel identification are still separate obligations. No new claim that the overall active Gram is a projection, has a spectral gap, or differs compactly from the identity is made.
