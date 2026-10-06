# Broad transverse curvature response

## Scope

The completed bosonic squeeze and live heat pairs are frozen. This branch studies arbitrary fixed spectral-box constants `a,b` under the already needed curvature-column restriction. A value/resolvent branch is recorded in `msg/live-broad-resolvent18.md`; a distinct derivative/Sylvester branch is recorded in `msg/live-broad-derivative18.md`. No new canonical source is authorized before independent review of a complete result.

## Direct squared-product identity

Let `Λ=e²+D*D`, `Λ_8=I_8⊗Λ`, and let the transverse commutator block matrix be

\[
\mathcal R_{ij}=[D_i,D_j],\qquad i,j\in\{2,\ldots,9\}.
\]

The exact positive curl matrix satisfies

\[
K=\Lambda_8-DD^*+\mathcal R.
\]

Multiplying in the correct order by `G=I+De^{-2}D*` gives

\[
\boxed{\quad
KG=\Lambda_8+\mathcal E,
\qquad
\mathcal E=[\Lambda,D]e^{-2}D^*+\mathcal R G.
\quad}
\]

Here the column `[Λ,D]` has entries `[Λ,D_j]`. The identity follows by writing `ΛD=DΛ+[Λ,D]` and using `Λ−D*D=e²`; it does not commute `e` through `D_j`. Taking Hilbert adjoints gives the corresponding exact formula for `GK=(GA)²`.

The Riccati identity gives another exact identity,

\[
KG=(AG)^2,\qquad GK=(GA)^2.
\]

Each commutator `[D_I,D_J]` is itself a difference operator between anti-Hermitian child commutators. Multiplication by `i` makes it a Hermitian difference. Its row/column operator norm is bounded by its Hilbert operator norm by the already proved difference-operator argument. Consequently the curvature restriction supplies a small row/column bound for every commutator, even though generic Hilbert operators would not have that property.

If the resulting explicit bound is `||E||rc≤C(a,b)ρ/r`, bounded semigroup perturbation of the completely bounded scalar inertia immediately yields

\[
\|e^{-tKG}\|_{\rm rc},\ \|e^{-tGK}\|_{\rm rc}
\le e^{-(r^2-C(a,b)\rho/r)t}.
\]

For `r³>C(a,b)ρ`, finite-dimensional subordination then gives rank-independent decay for both `e^{-tAG}` and `e^{-tGA}`. This is precisely the Sylvester input needed by the derivative branch, without requiring any variation to preserve the small-curvature set.

## Metric resolvent and alternate squeeze

The metric already has a row/column resolvent for arbitrary fixed `b`, without curvature:

\[
(G+tI)^{-1}
=\frac1{1+t}\left[I-D((1+t)e^2+D^*D)^{-1}D^*\right].
\]

The middle inverse is another ordered scalar inertia. Using the conservative row/column bounds `||D||,||D*||≤8br` gives

\[
\|(G+tI)^{-1}\|_{\rm rc}
\le\frac1{1+t}\left(1+\frac{64b^2}{1+t}\right).
\]

The value branch independently derived this identity and its fractional-power consequences.

Even if the positive symmetric precision squeeze `A^{-1/2}` remains harder to control in row/column norm, an exact alternative is available. Let

\[
\Omega=G^{1/2}AG^{1/2},\qquad
S=\sqrt r\,G^{1/2}\Omega^{-1/2}.
\]

Then

\[
S^*AS=rI,\qquad S^{-1}GS^{-*}=\Omega/r.
\]

Its full coordinate half-density unitary maps the actual Gaussian to the same fixed scalar Gaussian and transforms the complete uncharged bosonic excitation to `a_0^*Ω a_0`, with `Ω≥rI`. Both `G^{±1/2}` and `Ω^{±1/2}` can be controlled through the metric resolvent and similarity of `Ω` with `AG`. This suggests a way to complete a full squeeze theorem without first proving a separate semigroup bound for `A` itself. Its derivative row and Clifford/column estimates must still be checked explicitly before making an all-state claim.

## Actual precision resolvent parametrix

The positive symmetric squeeze can be retained: there is a curvature-only parametrix for the actual precision resolvent. The following constants are deliberately coarse and independent of rank.

Use the value branch's sharper exact identities

\[
KG=\Lambda_8+\mathcal R+Te^{-2}D^*,\qquad
GK=\Lambda_8+\mathcal R+De^{-2}T^*,
\]

where

\[
T_i=[e^2,D_i]+\sum_{j\ne i}D_j[D_j,D_i].
\]

Under the physical curvature hypothesis, both perturbations are bounded in row/column norm by `C_0ρ/r`, with

\[
C_0=28+128ab+448b^2,\qquad
M=1+64b^2,\qquad J=8(a+7b).
\]

Set `L_Λ=Λ^{1/2}` (not the cross-cap radius), with scalar inertia semigroup `||exp(−t L_Λ)||cb≤exp(−rt)`. The commutator Sylvester identity gives

\[
L_\Lambda[L_\Lambda,D_i]+[L_\Lambda,D_i]L_\Lambda=[\Lambda,D_i],
\]
\[
\|[\Lambda,D_i]\|_{\rm rc}\le2(a+7b)\rho,
\qquad
\|[L_\Lambda,D]\|_{\rm rc}\le\frac{J\rho}{r}.
\]

Here the final column norm is bounded conservatively by the sum of its eight component operator norms. The same bound holds for the adjoint row by applying the integral formula componentwise.

Define the self-adjoint Hodge candidate

\[
A_0=L_{\Lambda,8}-D L_\Lambda^{-1}D^*.
\]

Since `(AG)²=KG`, the square-root difference `X=AG−L_{Λ,8}` solves

\[
(AG)X+X L_{\Lambda,8}=KG-\Lambda_8.
\]

If `C_0ρ/r³≤1/2`, the value semigroup bounds give

\[
\|X\|_{\rm rc}\le\frac{C_0\rho}{r^2},
\qquad
\|G^{-1}\|_{\rm rc}\le M.
\]

Moreover

\[
L_{\Lambda,8}G^{-1}-A_0
=-[L_\Lambda,D]\Lambda^{-1}D^*.
\]

Consequently

\[
\boxed{\quad
\|A-A_0\|_{\rm rc}
\le C_A\frac\rho{r^2},
\qquad C_A=C_0M+8bJ.
\quad}
\]

For `u≥0`, put

\[
R_u=(L_\Lambda+u)^{-1},\qquad
T_u=e^2+uL_\Lambda,\qquad
P_u=(I+D T_u^{-1}D^*)R_{u,8}.
\]

Both `e²` and `L_Λ` have completely bounded semigroup decay with rates `r²` and `r`. The finite-dimensional Trotter product therefore proves

\[
\|T_u^{-1}\|_{\rm cb}\le\frac1{r^2+ur},\qquad
\|R_u\|_{\rm cb}\le\frac1{r+u},\qquad
\|P_u\|_{\rm rc}\le\frac{M}{r+u}.
\]

No commutation between `e` and `L_Λ` is needed for this step. The parametrix has an especially simple exact defect:

\[
\boxed{\quad
(A_0+u)P_u
=I+[L_\Lambda,D]T_u^{-1}D^*R_{u,8}.
\quad}
\]

To verify it, use `(L_{Λ,8}+u)D=D(L_Λ+u)+[L_Λ,D]`, `D*D=Λ−e²`, and the exact ordered cancellation

\[
(L_\Lambda+u)-L_\Lambda^{-1}(\Lambda-e^2)
=L_\Lambda^{-1}(e^2+uL_\Lambda)=L_\Lambda^{-1}T_u.
\]

The residual defect has norm at most `8bJρ/[r(r+u)²]`. Adding `(A−A_0)P_u` yields

\[
\|(A+u)P_u-I\|_{\rm rc}
\le\left[C_0M^2+8bJ(1+M)\right]\frac\rho{r^3}.
\]

Define

\[
C_1=C_0M^2+8bJ(1+M)\ge C_0.
\]

Under the single scale restriction `r³≥2C_1ρ`, the error is at most `1/2`; its inverse is an ordinary Neumann series in the row/column operator Banach algebra. Hence the actual precision, with no transverse smallness restriction, obeys

\[
\boxed{\quad
\|(A+u)^{-1}\|_{\rm rc}\le\frac{2M}{r+u}\qquad(u\ge0).
\quad}
\]

This is the missing fractional-calculus input for the mixed physical derivative and the original positive symmetric squeeze. The only added smallness is on curvature through `ρ/r³`; every fixed transverse box parameter `b` is allowed. The algebra and semigroup/parametrix estimate are being sent for independent checks before any source promotion.

## Complete derivative and all-state consequence

The independent value checks and derivative bridge now provide a complete candidate extension. Set

\[
g=1+b^2,\qquad k=\sqrt{a^2+2b^2},\qquad
M_K=a^2+64b^2,
\]
\[
d_K=\sqrt{18}(a+8b)+2k,\qquad
d_G=\sqrt2 b\left(8\sqrt g+\sqrt{1+64b^2}\right),
\]
\[
d_A=
\frac{\sqrt g\,d_K}{1+1/\sqrt2}
+\frac{\sqrt2\,kM_Kd_G}{k+1/\sqrt2},
\qquad
D_{\rm broad}=\frac{2\sqrt2 M d_A}{1+g^{-1/4}}.
\]

Under the original spectral box and curvature column hypothesis, with `r³≥2C_1ρ`, the value proof gives

\[
\|(GK+t)^{-1}\|_{\rm rc}\le\frac1{t+r^2/2},\qquad
\|(A+u)^{-1}\|_{\rm rc}\le\frac{2M}{u+r}.
\]

The independently checked bridge differentiates the actual integral

\[
A=\frac1\pi\int_0^\infty t^{-1/2}K(GK+t)^{-1}\,dt
\]

and estimates its exact derivative in mixed physical-Hilbert/row-column norm. It gives `||(∂_H A)Y||_HS≤d_A ||H||phys ρ_rc(Y)` for every physical block variation, including directions that do not preserve the curvature restriction. Fractional differentiation and the exact moved-cap identity

\[
J_Hz=-r^{-1/2}(\partial_HA^{1/2})Y,
\qquad Y=\sqrt r A^{-1/2}z,
\]

then yield

\[
\boxed{\quad
\|J_Hz\|_{\rm phys}
\le\frac{D_{\rm broad}}r\,\|H\|_{\rm phys}\rho_{\rm rc}(Y),
\qquad
v_*^2\le\frac{D_{\rm broad}^2L^2}{r^3}
\quad\text{on the actual cap}.\quad}
\]

The original arbitrary-box operator-column and Clifford constants `C_sq` remain unchanged, so the completed all-state half-density calculation gives

\[
\beta_{\rm broad}=C_{\rm sq}+D_{\rm broad}^2L^2,
\qquad
\mathcal E_{\rm sq}
\le\frac{\beta_{\rm broad}}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}.
\]

Every constant is independent of both ranks for arbitrary fixed `a,b`. The positive symmetric squeeze is unchanged. Its actual transported support, all-state coherent child comparison, and arbitrary finite external charge scope are exactly those in the completed source.

Therefore the completed `ordered-live-reference-heat.md` applies with `β_sq=β_broad` on the full fixed spectral box, requiring only the original curvature restriction, the new explicit curvature scale condition `r³≥2C_1ρ`, and its existing positive-excitation condition. No small-transverse restriction and no minority-rank dependence remain. The same near-unit parameter choice yields `c≥1−2r^{-1/2}−4Lr^{-3/2}`, uniformly positive fast rates, and scalar error per `N²` of order `r^{-1/2}`.

The value argument has passed its assigned independent check and root's independent new-algebra readback (`msg/live-broad-root-check18.md`). The derivative bridge has passed its distinct independent check. A separate whole-result audit now checks the combined constants, orientation, domain, unrestricted derivative, and exact downstream scope in `msg/live-broad-whole-review18.md`. No completed canonical source has been modified.

## Completed result

The complete 38-equation proof has now passed the independent whole-result audit, with separate value and derivative transcription checks. It is promoted as [ordered curvature squeeze](../work/ordered-curvature-squeeze.md), with its independent review in `work/ordered-curvature-squeeze-review.md`. All earlier canonical sources remain frozen. The new pair preserves the original positive symmetric squeeze, every physical block variation, both rectangular orientations, the actual transported cap, all fast states, and arbitrary finite external charge. Root owns integration and commits.

The complete near-unit conditions are `η=1/2`, `θ_F=θ_B=1−r^{-1/2}`, `r>1`, `r^{3/2}≥4L`, `r^{5/2}≥4β_broad sqrt(g)`, and `r³≥2C_1ρ`. A nontrivial heat application additionally requires an actual ambient open Dirichlet region; pointwise endpoint estimates alone do not supply one. The old heat source's curvature-free scalar-defect fallback cannot keep `β_broad`, since curvature now enters the precision derivative bound itself.

The root-requested absolute-curvature corollary is included and independently checked. If the actual curvature-column norm is at most `c_curv`, substitute `ρ=r c_curv`. The scale condition becomes `r²≥2C_1 c_curv`, while all value, derivative, and squeeze constants are unchanged. The near-unit scalar heat remainder satisfies

\[
\frac{\mathcal R_{\rm ref}}{N^2}
\le\frac{C(a,b,L)}{\sqrt r}+\frac{c_{\rm curv}}{4r}.
\]

Thus bounded absolute curvature suffices for the same `O(r^{-1/2})` normalized error. More generally `c_curv=o(r)` suffices for a vanishing normalized error. The theorem does not require absolute commutators to shrink as `1/r`; it does retain a genuine curvature restriction and does not control that curvature by child energy, build a global cover, or prove the prescribed thermal limits.
