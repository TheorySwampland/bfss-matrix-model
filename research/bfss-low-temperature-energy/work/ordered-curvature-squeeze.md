# Ordered curvature squeeze

The curvature-column restriction already used in the useful ordered heat bound removes the additional small-transverse hypothesis from the rank-independent bosonic squeeze estimate. The spectral-box constants `a,b` may be arbitrary fixed finite numbers. A curvature-only parametrix gives the actual precision resolvent in row/column norm. Differentiating the original Riccati integral then controls every physical block direction, including directions leaving the curvature-restricted set.

The positive symmetric squeeze and the full fast Hilbert space are unchanged. The result replaces the rank-dependent `β_q` in the completed bosonic and live heat sources by an explicit constant independent of both ranks. It introduces no external charge bound and no vacuum projection. The original spectral box, actual cross cap, and curvature-column restriction remain genuine hypotheses.

The [ordered-gap inertia inverse](ordered-gap-inertia-inverse.md), [ordered bosonic squeeze](ordered-bosonic-squeeze.md), and [ordered live reference heat](ordered-live-reference-heat.md) supply the completed starting results. All 38 numbered displays, the unrestricted derivative, both rectangular orientations, and the exact downstream substitution passed the [independent whole-result review](ordered-curvature-squeeze-review.md). Those earlier sources remain unchanged.

## Physical space and constant

Let `N=p+q`, `p≥q≥1`, and let `H=Hom(C^q,C^p)`. The physical Hermitian difference operators are

\[
D_I Z=B_I^+Z-ZB_I^-,\qquad e=D_1,\qquad
D=(D_2,\ldots,D_9)^{\mathsf T}.
\tag{1}
\]

Assume, with fixed `r>0`, `a≥1`, `b≥0`, and `ρ≥0`,

\[
rI\le e\le arI,\qquad\|D\|_{2\to2}\le br,
\qquad
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]
\le\frac{\rho^2}{r^2}I.
\tag{2}
\]

For a rectangular tuple `Y=(Y_j)`, define

\[
\|Y\|_{\rm rc}
=\max\left\{\left\|\sum_jY_jY_j^*\right\|^{1/2},
\left\|\sum_jY_j^*Y_j\right\|^{1/2}\right\}.
\tag{3}
\]

All row/column operator norms are induced by (3), on any of the fixed spatial tuple lengths in the formulas. The underlying rectangular Hilbert norm is complex Hilbert–Schmidt norm. The physical real cross norm is `sqrt(2)` times that norm. Norms of Hermitian block variations below are the full physical Hilbert–Schmidt norm.

Let `C` be the axial curl with components `eY_j` and `D_iY_j−D_jY_i`, and set

\[
K=C^*C,\quad G=I+De^{-2}D^*,\quad AGA=K,\quad A>0,
\quad\Lambda=e^2+D^*D,\quad L_\Lambda=\Lambda^{1/2}.
\tag{4}
\]

The scalar `L` without a subscript will later denote the cross-cap parameter, not this inertia square root. Put

\[
g=1+b^2,\qquad k=\sqrt{a^2+2b^2},\qquad
M=1+64b^2,\qquad J=8(a+7b),
\]
\[
C_0=28+128ab+448b^2,\qquad
C_1=C_0M^2+8bJ(1+M),\qquad
r^3\ge2C_1\rho.
\tag{5}
\]

The final inequality is the only new scale restriction. It concerns curvature, not the size of `b`. The established Hilbert bounds are

\[
r^2I\le K\le k^2r^2I,\quad I\le G\le gI,
\quad \frac r{\sqrt g}I\le A\le krI,
\quad\Omega=G^{1/2}AG^{1/2}\ge rI.
\tag{6}
\]

## Rectangular norm and scalar inertia

For a Hermitian difference `TZ=UZ−ZV`, choosing a common scalar shift from the centers of the two spectral intervals gives

\[
\|T\|_{{\rm rc}\to{\rm rc}}\le\|T\|_{2\to2}.
\tag{7}
\]

Indeed `||U−cI||+||V−cI||` can be made equal to the Hilbert norm `max_{i,j}|u_i−v_j|`, and left/right multiplication has the same bound on both Gram norms. A skew-Hermitian difference obeys the same statement after multiplication by `i`.

Each commutator in (2) is a skew-Hermitian difference between child commutators. Thus

\[
\|[D_I,D_J]\|_{\rm rc}\le\frac\rho r,
\qquad
\|D\|_{\rm rc},\ \|D^*\|_{\rm rc}\le8br,
\qquad\|e^{-1}\|_{\rm rc}\le r^{-1}.
\tag{8}
\]

The last bound follows from `e^{-te}Z=e^{-tB_1^+}Ze^{tB_1^-}` and the ordered gap. Finite spatial coefficient sums give the two column/row bounds. The completed completely bounded scalar-inertia estimate gives

\[
\|e^{-t\Lambda}\|_{\rm cb}\le e^{-tr^2},\qquad
\|\Lambda^{-\alpha}\|_{\rm cb}\le r^{-2\alpha},
\qquad
\|e^{-tL_\Lambda}\|_{\rm cb}\le e^{-tr}.
\tag{9}
\]

The square-root semigroup bound follows by the positive scalar subordination formula. Completely bounded estimates act componentwise on both tuple Gram norms, so they imply the corresponding row/column bounds. No simultaneous diagonalization is used.

## Curvature perturbation of the squared product

Let `Λ_8=I_8⊗Λ` and define the transverse block matrix and column

\[
\mathcal F_{ij}=[D_i,D_j],\qquad
T_i=[e^2,D_i]+\sum_{j\ne i}D_j[D_j,D_i],
\qquad 2\le i,j\le9.
\tag{10}
\]

The exact curl and product identities are

\[
K=\Lambda_8-DD^*+\mathcal F,
\]
\[
\boxed{
KG=\Lambda_8+\mathcal F+Te^{-2}D^*,\qquad
GK=\Lambda_8+\mathcal F+De^{-2}T^*.
}
\tag{11}
\]

For the first product, initially obtain
`KG=Λ_8+F+([Λ,D]+FD)e^{-2}D*`. Its `i`th column coefficient simplifies to `T_i`: the terms `[D_j,D_i]D_j` from `[Λ,D_i]` cancel against `[D_i,D_j]D_j` from `FD`. This cancellation keeps the exact order of `e` and every transverse difference. The second identity is the Hilbert adjoint of the first; `F` is self-adjoint as a block matrix.

Each of the 28 unordered transverse pairs contributes a spatial skew block of norm one times its commutator. Moreover,

\[
\|\mathcal F\|_{\rm rc}\le28\frac\rho r,
\qquad
\|T\|_{\rm rc},\ \|T^*\|_{\rm rc}
\le8(2a+7b)\rho.
\]
\[
\|KG-\Lambda_8\|_{\rm rc},\ \|GK-\Lambda_8\|_{\rm rc}
\le C_0\frac\rho r.
\tag{12}
\]

The adjoint row is estimated explicitly term by term; no unsupported equality between a general row/column norm and its adjoint is invoked.

Bounded semigroup perturbation of (9), followed by (5), gives

\[
\|e^{-tKG}\|_{\rm rc},\ \|e^{-tGK}\|_{\rm rc}
\le e^{-(r^2-C_0\rho/r)t}\le e^{-r^2t/2},
\]
\[
\boxed{
\|(KG+s)^{-1}\|_{\rm rc},\ \|(GK+s)^{-1}\|_{\rm rc}
\le\frac1{s+r^2/2},\qquad s\ge0.
}
\tag{13}
\]

The Riccati identity implies `(AG)²=KG` and `(GA)²=GK`. The two products are similar to positive Hilbert matrices, and their principal square roots are exactly `AG` and `GA`. Applying subordination to the first line of (13) therefore yields

\[
\|e^{-tAG}\|_{\rm rc},\ \|e^{-tGA}\|_{\rm rc}
\le e^{-rt/\sqrt2}.
\tag{14}
\]

These are genuine pointwise value estimates for the actual products.

## Precision resolvent

Woodbury inversion and scalar inertia first give

\[
G^{-1}=I-D\Lambda^{-1}D^*,\qquad
\|G^{-1}\|_{\rm rc}\le M.
\tag{15}
\]

The commutator square-root identity and (9) imply

\[
L_\Lambda[L_\Lambda,D_i]+[L_\Lambda,D_i]L_\Lambda=[\Lambda,D_i],
\qquad
\|[\Lambda,D_i]\|_{\rm rc}\le2(a+7b)\rho,
\]
\[
\|[L_\Lambda,D]\|_{\rm rc}\le\frac{J\rho}{r}.
\tag{16}
\]

Here the Sylvester integral uses the scalar semigroup on both sides. It also bounds the adjoint row componentwise with the same constant.

Define the self-adjoint Hodge candidate

\[
A_0=L_{\Lambda,8}-DL_\Lambda^{-1}D^*.
\tag{17}
\]

The square-root difference `X=AG−L_{Λ,8}` solves `(AG)X+XL_{Λ,8}=KG−Λ_8`. Using (9), (12), and (14) in its integral inverse gives `||X||rc≤C_0ρ/r²`. Together with

\[
L_{\Lambda,8}G^{-1}-A_0
=-[L_\Lambda,D]\Lambda^{-1}D^*,
\]
\[
\boxed{
\|A-A_0\|_{\rm rc}\le C_A\frac\rho{r^2},
\qquad C_A=C_0M+8bJ.
}
\tag{18}
\]

No positivity of `A_0` is required.

For `u≥0`, set

\[
R_u=(L_\Lambda+u)^{-1},\qquad
T_u=e^2+uL_\Lambda,\qquad
P_u=(I+DT_u^{-1}D^*)R_{u,8}.
\tag{19}
\]

The semigroups of `e²` and `L_Λ` have completely bounded decay rates `r²` and `r`. The finite-dimensional Trotter product, at every amplification, consequently gives

\[
\|T_u^{-1}\|_{\rm cb}\le\frac1{r(r+u)},\qquad
\|R_u\|_{\rm cb}\le\frac1{r+u},\qquad
\|P_u\|_{\rm rc}\le\frac{M}{r+u}.
\tag{20}
\]

This argument does not commute `e²` with `L_Λ`.

The parametrix has the exact residual

\[
\boxed{
(A_0+u)P_u
=I+[L_\Lambda,D]T_u^{-1}D^*R_{u,8}.
}
\tag{21}
\]

To verify it, use `(L_{Λ,8}+u)D=D(L_Λ+u)+[L_Λ,D]`, `D*D=Λ−e²`, and

\[
(L_\Lambda+u)-L_\Lambda^{-1}(\Lambda-e^2)
=L_\Lambda^{-1}(e^2+uL_\Lambda).
\]

The residual in (21) has norm at most `8bJρ/[r(r+u)²]`. Adding the error `(A−A_0)P_u` gives

\[
\|(A+u)P_u-I\|_{\rm rc}
\le\left[C_0M^2+8bJ(1+M)\right]\frac\rho{r^3}
\le\frac12.
\]
\[
\boxed{
\|(A+u)^{-1}\|_{\rm rc}\le\frac{2M}{u+r}
\qquad(u\ge0).
}
\tag{22}
\]

The final step is an ordinary Neumann inverse in the row/column operator Banach algebra. Thus the actual precision, not only its commuting approximation, has the required rank-independent resolvent.

## Mixed derivative

Let `H=(H_I^+⊕H_I^−)` be any physical Hermitian block variation, with the reference `r` held fixed, and write `h=||H||phys`. Define

\[
M_K=a^2+64b^2,\qquad
d_K=\sqrt{18}(a+8b)+2k,
\qquad
d_G=\sqrt2b\left(8\sqrt g+\sqrt{1+64b^2}\right).
\tag{23}
\]

The actual coefficient derivatives satisfy

\[
\|\dot K Y\|_{\rm HS}\le d_Krh\|Y\|_{\rm rc},\qquad
\|\dot GY\|_{\rm HS}\le\frac{d_G}r h\|Y\|_{\rm rc},\qquad
\|K\|_{\rm rc}\le M_Kr^2.
\tag{24}
\]

For completeness, row/column Cauchy--Schwarz gives `||dot C Y||HS≤2h||Y||rc` and `||dot C* W||HS≤sqrt(18)h||W||rc`. Combining these with `||C||rc≤(a+8b)r` and `||C*||₂→₂≤kr` proves the first bound. For `M_D=De^{-1}`, retain the ordered derivatives
`dot M_D=(dot D−M_D dot e)e^{-1}` and
`dot M_D*=e^{-1}(dot D*−dot e M_D*)`.
The two mixed bounds are `sqrt(2g)h/r` and `sqrt(2(1+64b²))h/r`; multiplying by `||M_D*||rc≤8b` or `||M_D||₂→₂≤b` proves the second inequality in (24). The final inequality follows from `K=I_8⊗e²+C_t*C_t` and `||C_t||rc,||C_t*||rc≤8br`. These computations include the axial direction and the relative central color. No smallness of a derivative of curvature is assumed.

For `s≥0`, write

\[
T_s=K(GK+s)^{-1}=(G+sK^{-1})^{-1},\qquad
A=\frac1\pi\int_0^\infty s^{-1/2}T_s\,ds.
\tag{25}
\]

Conjugating the positive square-root integral by `G^{-1/2}` proves this identity in its displayed order. Differentiating it gives

\[
\dot A=\frac1\pi\int_0^\infty s^{-1/2}
\left[s(KG+s)^{-1}\dot K(GK+s)^{-1}
-T_s\dot G T_s\right]ds.
\tag{26}
\]

The left Hilbert factors and right row/column factor satisfy

\[
\|(KG+s)^{-1}\|_{2\to2}\le\frac{\sqrt g}{s+r^2},\qquad
\|T_s\|_{2\to2}\le\frac{k^2r^2}{s+k^2r^2},\qquad
\|T_s\|_{\rm rc}\le\frac{M_Kr^2}{s+r^2/2}.
\tag{27}
\]

The second inequality uses the positive inverse in (25), `G≥I`, and `K^{-1}≥(k²r²)^{-1}I`. Equations (13), (24), and (27) in (26), followed by the elementary scalar integrals, give

\[
\boxed{
\|\dot A Y\|_{\rm HS}\le d_Ah\|Y\|_{\rm rc},
\qquad
d_A=\frac{\sqrt g\,d_K}{1+1/\sqrt2}
+\frac{\sqrt2\,kM_Kd_G}{k+1/\sqrt2}.
}
\tag{28}
\]

The integrals used are
`π^{-1}∫₀∞s^{1/2}/[(s+x²)(s+y²)]ds=1/(x+y)` and
`π^{-1}∫₀∞s^{-1/2}/[(s+x²)(s+y²)]ds=1/[xy(x+y)]`.

At a background satisfying (2), every matrix in (25)--(26) is evaluated at that background. The derivative is the actual ambient derivative on the open positive-gap region. It need not preserve (2)'s curvature restriction. The formula differentiates `K` and `G`, not a Hodge identity valid only on a constrained locus or an error bound on that locus.

## Fractional derivative and actual cap

Using the exact positive half-power derivative,

\[
\partial_HA^{1/2}
=\frac1\pi\int_0^\infty u^{1/2}
(A+u)^{-1}\dot A(A+u)^{-1}\,du,
\]
\[
\boxed{
\|(\partial_HA^{1/2})Y\|_{\rm HS}
\le\frac{2Md_A}{\sqrt r(1+g^{-1/4})}
h\|Y\|_{\rm rc}.
}
\tag{29}
\]

The left resolvent uses the Hilbert lower bound `A≥r/sqrt(g)`; the right resolvent uses (22). Their scalar integral is `1/[sqrt(r)(1+g^{-1/4})]`. Thus unequal Hilbert and row/column lower scales are retained exactly.

Let the original positive symmetric squeeze and its connection be

\[
\mathsf S=\sqrt r A^{-1/2},\qquad Y=\mathsf S z,
\qquad J_H=\mathsf S^{-1}\partial_H\mathsf S.
\]
\[
J_Hz=-r^{-1/2}(\partial_HA^{1/2})Y.
\tag{30}
\]

The identity follows by differentiating `A^{-1/2}A^{1/2}=I`; it holds on the actual transported cap and does not replace that cap by a cap on `z`. Restoring the physical real cross norm gives

\[
\boxed{
\|J_Hz\|_{\rm phys}
\le\frac{D_{\rm broad}}r\,h\|Y\|_{\rm rc},
\qquad D_{\rm broad}=\frac{2\sqrt2 M d_A}{1+g^{-1/4}}.
}
\tag{31}
\]

On the original simultaneous Gram cap `||Y||rc≤L/sqrt(r)`, consequently,

\[
\boxed{
\sup_{B,z}\|H\mapsto J_Hz\|_{\rm phys}^2
\le\frac{D_{\rm broad}^2L^2}{r^3}.
}
\tag{32}
\]

The adjoint map between rectangular orientations preserves both Hilbert--Schmidt and row/column norms. The opposite physical orientation is the corresponding conjugate system with the fixed sign in the difference convention; its positive curl, metric, and precision are unchanged by that identification. Thus all value and derivative bounds hold with the same constants on both orientations. The one factor `sqrt(2)` in (31) is exactly the physical realification factor, with no further multiplicity.

## Complete squeeze and heat consequence

Let `C_sq(a,b)` be the already proved arbitrary-box operator-column and Clifford constant from the ordered bosonic squeeze source. Its full half-density calculation uses the physical row bound only through the left side of (32). Therefore it now gives, on every fast state supported in the actual cap,

\[
\boxed{
\beta_{\rm broad}=C_{\rm sq}+D_{\rm broad}^2L^2,
\qquad
\mathcal E_{\rm sq}
\le\frac{\beta_{\rm broad}}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}.
}
\tag{33}
\]

The canonical complete-child comparison is correspondingly

\[
\mathcal D_BH_{{\rm ch},m}\mathcal D_B^*
\ge\theta H_{{\rm ch},m}
-\frac\theta{1-\theta}
\left[\frac{\beta_{\rm broad}}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}\right],
\qquad0<\theta<1.
\tag{34}
\]

Every child kinetic, quartic, and signed Yukawa term has the common retained coefficient. This is the same full-fiber coordinate unitary and same actual moved cap as in the completed source; no low-occupation truncation or vacuum projection is made. Its established form-closure argument applies with the new scalar constant. Arbitrary finite external factors remain allowed, and the exact charged coercivity `D_B N_b^ell D_B*≥N_0/sqrt(g)` is unchanged.

In the completed ordered live reference heat theorem, use `β_sq=β_broad`. All its actual form inequalities, transported-domain statements, mass accounting, external residual multiplicities, and heat bounds then hold on (2) and the cross cap, subject to (5) and its positive bosonic-excitation condition

\[
\gamma_B=\frac\kappa{\sqrt g}
-\frac{\kappa^2\theta_F\theta_B\beta_{\rm broad}}
{(1-\theta_B)r^3}>0,
\qquad\kappa=1-\frac{2L}{r^{3/2}}>0.
\tag{35}
\]

No small-transverse assumption and no factor depending on the smaller rank remain. For fixed `a,b,L,ρ`, take `η=1/2` and `θ_F=θ_B=1−r^{-1/2}`. A complete sufficient parameter list is `r>1`, `r^{3/2}≥4L`, `r^{5/2}≥4β_broad sqrt(g)`, and (5). The exact inherited coefficients then satisfy

\[
c\ge1-2r^{-1/2}-4Lr^{-3/2},\qquad
\gamma_B\ge\frac1{4\sqrt g},\qquad\gamma_F=\frac12,
\qquad\frac{\mathcal R_{\rm ref}}{N^2}
\le\frac{C(a,b,L,\rho)}{\sqrt r}.
\tag{36}
\]

Thus the common complete-child coefficient tends to one, both fast reference gaps grow linearly, and the scalar allowance divided by `N²` vanishes.

The pointwise coefficient theorem includes the parameter endpoints in (2). A nontrivial heat application additionally needs an actual ambient open Dirichlet region satisfying the hypotheses. Strict inequalities with `a>1`, `b>0`, `L>0`, and `ρ>0` admit such regions around separated scalar blocks. In general, `a=1`, `b=0`, or zero curvature force lower-dimensional constraints and do not provide a full-dimensional heat domain. Zero curvature is automatic for `p=q=1`, so that case can admit an open region when the remaining bounds have margin. Equality in (5), which restricts fixed parameters, is harmless.

The completed heat source also describes a curvature-free fallback with a larger scalar defect. That fallback cannot retain `β_broad`: the present squeeze derivative itself uses the curvature restriction. Dropping curvature requires reverting to the previously proved rank-dependent `β_q`, or to the independent small-transverse constant when its hypotheses hold, in addition to changing the scalar defect.

## Absolute curvature scale

The fixed `ρ` formulation is convenient but stronger than needed for a vanishing normalized heat allowance. Suppose instead that the actual curvature-column size is bounded by `c_curv≥0`:

\[
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]
\le c_{\rm curv}^2 I,\qquad
r^2\ge2C_1c_{\rm curv}.
\tag{37}
\]

Substitute `ρ=r c_curv` throughout the proof. The value bounds, mixed derivative, and `β_broad` are unchanged; only the curvature separation condition becomes the second inequality in (37). The scalar curvature defect in the completed heat theorem is `c_curv pq/r`. With the near-unit parameter choice and the other three scale conditions preceding (36), its complete normalized scalar allowance therefore satisfies

\[
\boxed{
\frac{\mathcal R_{\rm ref}}{N^2}
\le\frac{C(a,b,L)}{\sqrt r}
+\frac{c_{\rm curv}}{4r}.
}
\tag{38}
\]

For fixed `a,b,L`, bounded absolute curvature therefore permits the same `O(r^{-1/2})` normalized error, and more generally `c_curv=o(r)` permits a vanishing error. All reference-gap and common-child coefficient estimates remain as in (36). This direct corollary does not allow generic box curvature of order `r²`, and it does not estimate the curvature from child energy.

## Scope

The theorem controls the actual precision value and its full physical derivative for arbitrary fixed spectral-box constants, using the quantified small curvature scale `ρ/r³`, equivalently `c_curv/r²`. The proof depends on the physical difference-operator structure: it does not infer matrix row/column bounds from generic Hilbert spectral bounds.

The fixed spectral box, simultaneous cross Gram cap, and curvature-column restriction remain actual hypotheses. The new result removes the small-transverse or minority-rank limitation of the previous local theorem; it does not remove the curvature restriction, construct a global cover, estimate accumulated localization, or prove the full rank-first thermal limits.
