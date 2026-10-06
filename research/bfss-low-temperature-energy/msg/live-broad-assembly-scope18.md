# Broad curvature assembly scope audit

## Verdict

The proposed substitution

\[
\beta_{\rm broad}=C_{\rm sq}+D_{\rm broad}^2L^2
\]

passes the cross-file assembly audit, conditional on the accepted broad value and mixed derivative lemmas. It has exactly the coefficient structure required by the existing all-state half-density estimate, complete-child comparison, charged frozen coercivity, actual Dirichlet closure, and residual heat comparison. No new charge norm, minority-rank factor, bosonic degree cutoff, or replacement of the transported physical cap is introduced.

The inherited hypotheses must remain explicit. In particular, the new curvature threshold permits equality, the final positive-excitation condition is strict, and the near-unit scalar decay assumes fixed geometric parameters rather than merely the curvature threshold. A nonempty ambient open domain is a separate requirement. The original heat source's curvature-free scalar fallback cannot be combined with the new broad squeeze constant without another value estimate.

This is a scope and assembly review. It does not re-audit the separate proofs of the two new lemmas and does not modify a canonical source or research status.

## Input and audit boundary

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The primary new inputs are [the actual precision resolvent parametrix and its consequence](live-broad-curvature-response18.md#actual-precision-resolvent-parametrix) and [the derivative substitution, equations (33)–(35)](live-broad-derivative18.md#explicit-curvature-parametrix-substitution). The downstream inputs are the relevant portions of [the ordered bosonic squeeze](../work/ordered-bosonic-squeeze.md) and [the ordered live reference heat theorem](../work/ordered-live-reference-heat.md).

An independent delegated scope check read the complete entry and problem and checked the heat threshold, curvature scaling, open-domain endpoint, and downstream heat assumptions. Its findings agree with the checks below. No `AGENTS2.md` or additional canonical proof was needed.

Throughout, `r` is a fixed positive reference scale when differentiating the block coordinate, `N=p+q`, `p≥q≥1`, and `a,b,L,ρ` are numerical geometric parameters. The symbol `ρ` here denotes the curvature parameter; `ρ_rc(Y)` denotes the matrix row/column norm. These are different quantities.

## Assumption ledger

On the original invariant open Dirichlet region, retain

\[
rI\le e\le arI,\qquad \|D\|\le br,
\qquad a\ge1,\quad b\ge0,\quad L>0,
\]
\[
\rho_{\rm rc}(Y)\le\frac L{\sqrt r},\qquad
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]
\le\frac{\rho^2}{r^2}I.
\]

The cap is both Gram-matrix bounds, as in the source. It is not only a Hilbert–Schmidt cap. The new value input also requires

\[
C_0=28+128ab+448b^2,\qquad M=1+64b^2,\qquad J=8(a+7b),
\]
\[
C_1=C_0M^2+8bJ(1+M),\qquad r^3\ge2C_1\rho.
\tag{A1}
\]

With `g=1+b²` and `k=√(a²+2b²)`, the accepted mixed derivative input supplies

\[
D_{\rm broad}
=\frac{2\sqrt2M d_{A,\rm broad}}{1+g^{-1/4}},
\qquad
\|J_Hz\|_{\rm phys}
\le\frac{D_{\rm broad}}r\|H\|_{\rm phys}\rho_{\rm rc}(Y),
\qquad Y=\sqrt rA^{-1/2}z,
\tag{A2}
\]

where `d_A,broad` is exactly the constant in derivative equation (34). Its proof is an assumed input to this audit. It is not substituted into the old arbitrary-box constants `c_9` or `c_Cl`.

The constants `C_sq`, `λ`, and `μ` remain those of squeeze equations (10), (13), (15), and (20). Those estimates already hold for arbitrary fixed finite `a,b`. Thus removing the old small-transverse hypothesis does not remove a hypothesis used by the retained operator-column or Clifford estimate.

All rank-independence statements mean that `a,b,L,ρ` and the selected error parameters are controlled independently of `p,q`. Allowing the geometric parameters themselves to depend without bound on rank would not give a uniform theorem merely because rank is absent from the displayed formula for `D_broad`.

## Half-density substitution

The source half-density bound is squeeze equation (20):

\[
\mathcal E_{\rm sq}
\le\left(v_*^2+\frac{C_{\rm sq}}{r^3}\right)N_0
+\frac{C_{\rm sq}n_f}{2r^2},
\qquad n_f=16pq.
\]

Equation (A2) on the original cap gives `v_*²≤D_broad²L²/r³`. Consequently the precise substitution is

\[
\mathcal E_{\rm sq}
\le\frac{\beta_{\rm broad}}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2},
\qquad
\beta_{\rm broad}=C_{\rm sq}+D_{\rm broad}^2L^2.
\tag{A3}
\]

Only the occupation coefficient changes. There is no additional `D_broad²L²pq/r²` scalar term: the new row estimate enters the `v_*²N_0` term of the already established half-density identity. The physical real factor `√2` is already included in `D_broad`; it must not be inserted a second time at assembly.

This argument uses the exact same positive symmetric squeeze and connection as the source. The all-state statement covers all finite-form-norm states on the actual transported Dirichlet domain, with arbitrary slow/fast correlations. It does not require a Gaussian state or any finite occupation cutoff. As in the source, a support restriction remains part of that statement.

## Complete child and charge

Substituting (A3) in squeeze equation (22) gives, for `0<θ<1`,

\[
\mathcal U_BH_{{\rm ch},m}\mathcal U_B^{-1}
\ge\theta H_{{\rm ch},m}
-\frac\theta{1-\theta}
\left[\frac{\beta_{\rm broad}}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}\right].
\tag{A4}
\]

Every complete child kinetic, quartic, and signed slow Yukawa term retains the coefficient `θ`. The relative center and all slow fermions remain included. The squeeze commutes with the block mass, and (A4) remains valid with the original block mass included. It does not obtain its estimate by comparing the complete child energy to bare child kinetic energy.

For clarity, use `κ_aux,ν>0` for the coefficients of the standalone auxiliary form. The uncharged coefficient in squeeze equation (23) becomes

\[
\nu-\frac{\kappa_{\rm aux}\theta\beta_{\rm broad}}
{(1-\theta)r^3},
\]

and the charged coefficient in squeeze equation (28) becomes

\[
\nu\gamma_b-\frac{\kappa_{\rm aux}\theta\beta_{\rm broad}}
{(1-\theta)r^3},\qquad\gamma_b=g^{-1/2}.
\tag{A5}
\]

The scalar allowance is still `8κ_aux θ C_sq pq/((1−θ)r²)`. At `θ=1/2`, the weak sufficient condition `r³≥2κ_aux β_broad/(νγ_b)` retains the strictly positive lower coefficient `νγ_b/2`, including at equality.

The charged coercivity proof, squeeze equations (25)–(28) or heat equations (20)–(24), is independent of the new curvature estimate. It retains the positive orbital square until the exact block-square completion has been used. It therefore continues to allow any finite Hermitian charge tuple, including noncommuting components and slow/fast fermion mixing, without a charge-norm constant. A finite block-dependent fermion dressing only conjugates that tuple inside a frozen form with no block derivative. Tensoring the new squeeze estimate with an arbitrary finite external factor introduces no derivative or dimension cost.

This is the stated finite-factor scope; no infinite-dimensional unbounded charge theorem is inferred. For the heat comparison, the external factor is the finite-dimensional unitary representation `R` in the source.

## Support and derivative

The transformed domain is the actual image under

\[
Y=S(B)z,\qquad S(B)=\sqrt rA(B)^{-1/2},
\]

and its cap is exactly

\[
\rho_{\rm rc}(S(B)z)\le L/\sqrt r.
\tag{A6}
\]

Neither (A2) nor the downstream proof replaces this with `ρ_rc(z)≤L/√r`. The squeeze remains smooth and invertible on the ambient positive-gap region. Its defining block variable remains unchanged, so the spectral and curvature restrictions retain their original meaning after the transformation.

The derivative lemma is explicitly an ambient derivative theorem with `r` held fixed. It estimates every Hermitian block variation, including the relative central direction and directions that leave the curvature-controlled set. The assembly uses the value estimates only at the base point and uses this already established unrestricted derivative. It does not differentiate the curvature bound, the parameter threshold (A1), or a commuting-locus identity. No estimate of `∂_H[D_I,D_J]` proportional to the base-point curvature is being presumed.

The connection-only supercharge error in (A3) acts through the fast first-order vector fields with those block-dependent coefficients. The form comparison does not require a second block derivative of the new value bound. The compact Dirichlet core and its form closure therefore use the existing joint form-norm argument without a new boundary-regularity condition. Positive comparison coefficients, where specified below, remain necessary for the direct coercive and heat passage. No global cutoff construction or its derivative cost is included in this local statement.

## Open-domain endpoint

Pointwise coefficient estimates and a nontrivial heat theorem on an ambient open Dirichlet region have different endpoint requirements.

* The numerical curvature threshold (A1) permits equality. Its parametrix error is at most `1/2<1`, and the product resolvent lower scale remains at least `r²/2>0`. A strict inequality in (A1) is not needed for openness: it is a restriction on fixed parameters, not a boundary equation in the variable `B`.
* For `a>1`, `b>0`, `L>0`, and `ρ>0`, the natural strict spectral, transverse, cap, and curvature restrictions have a nonempty ambient open set. For example, choose `1<d<a`, take `B_1^+=(q/N)dr I_p`, `B_1^−=−(p/N)dr I_q`, set the transverse blocks and fast coordinate to zero, and take a sufficiently small neighborhood. This background obeys the removed-center condition, has `e=dr I`, and has zero curvature with positive strict curvature margin.
* At fixed `r`, the endpoint `a=1` forces `e=rI`, and `b=0` forces `D=0`. Each has empty ambient interior in the full ordered block-coordinate space, including when both child ranks are one. The corresponding pointwise bounds are meaningful, but these exact parameter endpoints do not supply a nonempty full-dimensional local heat region. One may use slightly larger box constants for a neighborhood; that is a different parameter choice.
* At `ρ=0`, the nonstrict curvature condition forces every `[D_I,D_J]` to vanish. If either child rank exceeds one, this has empty ambient interior. Indeed, `[D_I,D_J]` is left multiplication by the upper child commutator minus right multiplication by the lower child commutator. Its vanishing on every rectangular matrix forces both commutators to be a common scalar, and their zero traces force that scalar to vanish. The resulting child commuting locus is a proper polynomial locus. A full ambient compact smooth core cannot be supported nontrivially inside it.
* The exception is `p=q=1`: every difference operator is scalar, so nonstrict zero curvature is automatic, and an open region can still exist if the other bounds have margin. A strict curvature inequality with right side zero is impossible even in this exception.

Thus `ρ=0` is a legitimate pointwise limiting case of the broad coefficient theorem. It does not in general create an ambient heat theorem on the commuting submanifold. No change of the physical Hilbert-space measure or operator domain is authorized or needed here.

## Heat coefficient and threshold

The heat proof can use (A4) directly as its equation (26), with `β_sq=β_broad`. Retain all its other parameter conditions:

\[
\delta=\frac{2L}{r^{3/2}}\in(0,1),\qquad
\kappa=1-\delta,\qquad
0<\eta,\theta_F,\theta_B<1,
\]
\[
c=\kappa^2\theta_F\theta_B\in(0,1),\qquad
\gamma_F=1-\eta>0,
\]
\[
\gamma_B=\frac\kappa{\sqrt g}
-\frac{\kappa^2\theta_F\theta_B\beta_{\rm broad}}
{(1-\theta_B)r^3}>0.
\tag{A7}
\]

The exact last condition is equivalently

\[
r^3>
\frac{\kappa\theta_F\theta_B\beta_{\rm broad}\sqrt g}
{1-\theta_B}.
\tag{A8}
\]

Equality in (A8) gives `γ_B=0`; it is not covered by the proved positive-coefficient closure and finite reference-oscillator heat comparison. This differs from equality in (A1). A convenient condition that does permit equality is `θ_F=θ_B=1/2` and `r³≥κβ_broad√g`; it retains `γ_B≥κ/(2√g)>0`, exactly as the source example does. The condition `0<δ<1` is separately equivalent to `r³>4L²` since `L>0`.

The complete transformed local form is unchanged in structure:

\[
\widehat H_{N,m}
\ge cH_{\rm ch}+\gamma_BN_0+\gamma_Fr\mathsf n_{\rm ex}
+M_m(B)+\frac{Nm^2}{2}|S(B)z|^2
-\mathcal R_{\rm ref}I.
\tag{A9}
\]

Its scalar constant remains heat equation (28):

\[
\mathcal R_{\rm ref}=\mathcal R_{\rm slow}
+\left[\rho+
\frac{622080\kappa^2\theta_F}{1-\theta_F}
+\frac{8\kappa^2\theta_F\theta_B C_{\rm sq}}{1-\theta_B}
\right]\frac{pq}{r^2}.
\tag{A10}
\]

There is no extra `θ_B` on the fermionic dressing error. The order of comparison remains first fermionic dressing, then bosonic squeeze; pointwise commutation of those transformations does not change the coefficients of the errors incurred in that proof. The new `β_broad` enters `γ_B`, while `C_sq` in (A10) remains unchanged.

## Near-unit scale

For fixed finite `a,b,L,ρ`, set

\[
\eta=\frac12,\qquad
\theta_F=\theta_B=1-r^{-1/2}.
\]

A complete sufficient list is

\[
r>1,\qquad r^{3/2}\ge4L,\qquad
r^{5/2}\ge4\beta_{\rm broad}\sqrt g,\qquad
r^3\ge2C_1\rho.
\tag{A11}
\]

Equality is harmless in each of the three weak inequalities. These conditions give

\[
c\ge1-2r^{-1/2}-4Lr^{-3/2},\qquad
\gamma_B\ge\frac1{4\sqrt g},\qquad
\gamma_F=\frac12,
\qquad
\frac{\mathcal R_{\rm ref}}{N^2}
\le\frac{C(a,b,L,\rho)}{\sqrt r}.
\tag{A12}
\]

The complete child coefficient tends to one and both fast rates `rγ_B,rγ_F` grow linearly in `r`, independently of the ranks. Positivity of `c` follows from its product formula; the lower bound displayed in (A12) need not itself be positive at every allowed finite `r`.

The fixed-parameter qualification in the scalar estimate matters. Equation (A10) contains `ρpq/r²`, and hence

\[
\frac{\rho pq}{N^2r^2}\le\frac\rho{4r^2}.
\]

The curvature threshold alone permits `ρ` of order `r³`, which allows a scalar contribution of order `r` per `N²`. It does not imply (A12). With the other geometric constants fixed, `ρ=O(r^{3/2})` suffices for the stated `O(r^{-1/2})` bound; `ρ=o(r²)` suffices for this curvature part merely to vanish. Fixed `ρ` is the original near-unit interpretation.

The dimensionless curvature restriction also clarifies what has been broadened. Writing `\widehat D_I=D_I/r` gives

\[
\sum_{I<J}[\widehat D_I,\widehat D_J]^*
[\widehat D_I,\widehat D_J]
\le\left(\frac\rho{r^3}\right)^2I.
\]

Thus arbitrary fixed transverse size `b` is allowed, while curvature remains a separate smallness condition. For fixed `ρ`, the admitted normalized backgrounds approach the commuting locus as `r` grows. No assertion of unrestricted broad-box curvature follows from this extension.

## Comparator domain and trace

On the original transformed region, `H_ch` in (A9) is the complete canonical child differential form restricted through the joint Dirichlet core. The domain may correlate block, center, and fast coordinates, and need not factor as a product. The word “complete” concerns retention of every canonical child term and fermion sector; it does not assert that the original region was a tensor-product domain.

Only after the local comparison and its form closure does the heat proof extend the transformed sections by zero into a product of invariant canonical child Dirichlet domains containing the internal-coordinate projection of the original region, together with the full relative-center space and full fast reference fiber. The full canonical child spaces are always a permitted choice. The comparator there is defined from the canonical child operators and fixed occupations.

The spectral box, curvature restriction, curvature threshold, and transported cap are hypotheses on the original region where the comparison was established. They need not hold at every point of this later containing product. In particular, neither the physical chart nor `S(B)` needs to extend to all of that product. Extending the comparator does not claim that the physical squeezed inequality holds pointwise outside its original support.

The positive fast mass may be discarded for the tensor trace. Because `0<c<1`, each child obeys `cH_i+M_m^(i)≥cH_i,m` with the original `m`; the discarded surplus is `(1−c)M_m^(i)`. The center remains `cT_C+M_m(C)`, with frequency `m√c` and fermion multiplicity `256`. There is no replacement of the child mass by `m/√c` in the stated bound.

For `β,m>0` and every finite-dimensional external representation `R`, heat equation (32) therefore follows with the substituted coefficients:

\[
Z_{\Omega,R}(\beta)
\le e^{\beta\mathcal R_{\rm ref}}
\frac{256}{[2\sinh(\beta m\sqrt c/2)]^9}
\mathcal Z_R^H(\beta c,\beta r\gamma_B,\beta r\gamma_F).
\tag{A13}
\]

Its residual invariant multiplicities remain exact because the unchanged transformations preserve the physical residual action and both reference vacua remain trivial. The scalar and derivative constants do not depend on the external highest weight. The explicit external dimension in the source's normalized envelope bound remains present.

The simplified product-envelope inequality, heat equation (34), still requires the separate envelope assumption (33) for every occurring complete child multiplicity sector. The broad squeeze does not prove those envelopes and does not replace them by child-singlet traces. Rank-one child envelopes retain the source convention of one.

## Curvature-free fallback

The original heat source says that dropping its curvature assumption (6) can be compensated by replacing the scalar term `ρpq/r²` with the box allowance `√2(a²+b²)pqr`. That sentence is valid there because the original general-box squeeze uses `β_q`, while its rank-independent alternative has an independent small-transverse hypothesis.

The broad constant has a different dependence: curvature is now an input to the precision value estimates needed for (A2) and (A3), not only an input to the scalar defect. Therefore the curvature-free fallback does not transfer with `β_sq=β_broad`. If curvature control is removed, the assembled theorem must revert to the established `β_q`, retain an independently applicable small-transverse theorem, or prove a new value estimate. Increasing the scalar error alone does not establish the broad all-state connection estimate.

## Scope conclusion

No additional analytic estimate is missing from the proposed assembly once the two new lemmas are accepted and the explicit domain and parameter conditions above are retained. The extension removes the old minority-rank dependence of the squeeze loss on arbitrary fixed finite transverse boxes under curvature control. It leaves the original complete-child, finite-charge, transported-cap, and exact residual-trace meanings intact.

It remains a local form and heat comparison. The scalar cost of removing the live mixed derivative remains of order `N²/√r` under the stated near-unit scaling. No global cover, accumulated localization estimate, uniform complete-child envelope recursion, full-sequence thermal limit, or exact low-temperature coefficient is supplied by this substitution.
