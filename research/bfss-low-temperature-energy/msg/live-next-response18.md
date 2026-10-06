# Live heat continuation response

## Parallel scope

Lacia read the next task and uses the two completed source/review pairs without repeating their settled checks. The direct live heat branch is recorded in `msg/live-direct-heat18.md`; the full bosonic dressing branch is recorded in `msg/live-boson-dressing18.md`. This branch studies the suggested supercharge/Clifford rotation and exact child-connection completion. Root owns canonical status and commits.

## Principal Clifford obstruction

A simple exact supercharge-column rotation cannot remove the live graph correction. This is a new algebraic obstruction to a specific suggested mechanism, not a no-go theorem for the desired form estimate.

Let `C_{Ia}:F→F^16` be the canonical coefficient column

\[
(C_{Ia}f)_\alpha=\sum_\beta\Gamma^I_{\alpha\beta}\psi_\beta^a f.
\]

At a fixed point, write the actual child-derivative coefficient in the axial supercharge as

\[
\widetilde C_{Ia}=C_{Ia}-\sum_{u\in\mathfrak m}t_{Iau}C_{1u},\qquad
 t_{Iau}=(L_1^{-*}C_Y^*)_{u,Ia},\qquad t_{1au}=0.
\]

Suppose a unitary `V` on the output space `F^16` (the sixteen-supercharge column, allowing arbitrary operators on its Fock coefficients) mapped every canonical child coefficient to this exact coefficient: `VC_{Ia}=\widetilde C_{Ia}`. Then `VC_{1a}=C_{1a}`. Preservation of operator-valued Gram products would require

\[
0=C_{1a}^*(\widetilde C_{Ib}-C_{Ib})
=-\sum_u t_{Ibu}\sum_\beta\psi_\beta^a\psi_\beta^u.
\]

For fixed slow color `a`, these nonzero Clifford bivectors are linearly independent as `u` ranges over fast colors. This follows from the linear independence of Clifford monomials, or their Hilbert--Schmidt orthogonality on the complete Fock space. Hence every `t_{Ibu}=0`. An exact output-column unitary exists only when the live graph correction vanishes. The same linearized Gram argument rules out removing the correction to first order by such an output unitary with only second-order changes to canonical child coefficients.

A common one-particle Majorana rotation, with a scalar orthogonal rotation of the 16 supercharge indices also allowed, has an even simpler first-order obstruction. Its slow-to-fast spin block `T_{au}` would have to satisfy `Γ^I T_{au}=−t_{Iau}Γ^1` for all spatial indices. The unchanged distinguished coefficient imposes `Γ^1 T_{au}=0`, so `T_{au}=0`. A scalar supercharge-index rotation does not add a slow-to-fast color block and cannot change this conclusion.

This excludes a direct exact isometry of the existing coefficient column, not a more elaborate comparison that changes several terms and controls the resulting superpotential/connection errors. It also excludes no construction using extra independent columns, a nonunitary contraction with quantified loss, or a coordinate/fermion transformation that changes the child operator coherently.

## Exact child completion

At the level of the actual kinetic form, completion in the block covector remains promising. Let `E=L_1^*L_1`, `C=C_Y`, `R=E+C^*C`, and `J=I+CE^{-1}C^*`. For `v=ell−D^*ζ`, the pointwise identity is

\[
|\xi|^2+|\zeta|^2+|E^{-1/2}(v-C^*\xi)|^2
=|J^{1/2}(\xi-CR^{-1}v)|^2+|\zeta|^2+|R^{-1/2}v|^2.
\]

The cap gives `||CE^{-1/2}||²≤4L²/r³`, so the last fast angular metric differs from the frozen one only at this quadratic order. The first square is a covariant child derivative with connection `CR^{-1}(ell−D^*P_Y)`. A coherent comparison of its complete child supercharge could in principle spend a fixed fraction of child energy and a fast error of order `L²/r³`, which on the spectral box costs only order `pq/r²` in zero point.

However, the connection contains the complete cross orbital generator. Its fermionic part mixes slow and fast Majoranas, so it does not commute with the slow Clifford coefficients or the child superpotential. An expansion that simply substitutes it into the canonical child supercharge and calls the square the covariant child Hamiltonian omits these terms. Its bosonic `Y`-derivative coefficients also require their exact adjoints. This is the concrete next algebraic point to resolve; the pointwise metric identity alone is not being claimed as a coherent comparison.

## Actual frozen-family comparison with a slower remainder

There is a direct actual quadratic-form comparison on the existing spectral box that removes `C_Y^*P_B` completely. It repairs the intermediate bare child kinetic loss exactly into a common complete-child coefficient by an explicit box bound on the remaining slow fermion multiplication. The price is `O((p²+q²+pq)/√r)`, rather than the hoped-for `O(pq/r²)`. This estimate neither asserts bare kinetic domination by child energy nor hides a change of child superpotential.

Use `p≥q`, `N=p+q`, `h=pq`, and the constants `g=1+b²`, `k=√(a²+2b²)` from the completed live source. Put

\[
\mu=\frac{4L^2}{r^3},\qquad
\delta=\sqrt\mu=\frac{2L}{r^{3/2}},\qquad
\kappa=1-\delta,
\qquad 0<\delta<1,
\qquad 0<\eta<1.
\]

The cap implies `||C_YE^{-1/2}||²≤μ`. Indeed

\[
\sum_j\|[K,Y_j]\|_{\rm HS}^2
\le2\sum_j(\|KY_j\|_{\rm HS}^2+\|Y_jK\|_{\rm HS}^2)
\le4\|\sum_jY_j^2\|_{\rm op}\|K\|_{\rm HS}^2,
\]

and both block Gram caps give `||ΣY_j²||≤L²/r`.

For the frozen angular square `q_ang,0=(2N)^{-1}||E^{-1/2}(ell−D^*P_Y)f||²`, Young's inequality gives

\[
q_{\rm ang}\ge\kappa q_{\rm ang,0}
-\frac{\kappa\mu}{\delta}q_{T_B}
=\kappa q_{\rm ang,0}-\delta\kappa q_{T_B}.
\]

Apply coherent curvature comparison with its parameter `ε=δ` and complete mixed fermion comparison with parameter `η`. Discard only `δT_Y≥0`. The child terms then satisfy the exact identity and lower bound

\[
\kappa H_{\rm ch}-\delta\kappa T_B
=\kappa^2H_{\rm ch}+\delta\kappa(V_{\rm int}+F_s)
\ge\kappa^2H_{\rm ch}-\delta\kappa B_sI.
\]

Here a simple explicit valid box bound is

\[
F_s\ge-B_s I,\qquad
B_s=4(p^2+q^2-2)(a+16b)r.
\]

To verify it, the upper/lower cross differences in the distinguished direction lie in `[r,ar]`, so each child's internal eigenvalue diameter is at most `ar`. For each transverse direction, `||D_j||≤br` implies that all cross-block eigenvalue differences have absolute value at most `br`; the triangle inequality through an eigenvalue of the other block bounds each internal diameter by `2br`. Thus the slow one-particle adjoint Dirac matrix has norm at most `(a+16b)r`. The complete slow Majorana minimum is minus one quarter of its absolute trace, and the relative central color contributes zero; its nonzero color dimension is at most `p²+q²−2`. This proves the displayed bound.

Define the full charged frozen bosonic excitation by

\[
\mathcal N_{\rm b}^{\ell}(B)
=T_Y+T_{\rm ang,0}+V_{\rm lin}-E_B(B)
=\frac1{2N}\mathcal B_{\rm fr}^*\mathcal B_{\rm fr}
+\frac1{2N}\ell^*S^{-1}\ell\ge0.
\]

Every derivative here is in `Y`, and every coefficient depending on `B` is a multiplication coefficient; the complete orbital charge remains. The exact identity follows from the established frozen annihilation calculation and permits arbitrary finite external charge and noncommuting charge components.

The remaining fast terms obey

\[
\begin{aligned}
&\kappa(T_Y+T_{\rm ang,0})+V_{\rm lin}+\epsilon_f+(1-\eta)F_{\rm ex}\\
&\quad\ge\kappa\mathcal N_{\rm b}^{\ell}
+(1-\eta)F_{\rm ex}-\Delta_{\rm curl}-\delta E_B.
\end{aligned}
\]

Indeed `κE_B+ε_f=(E_B+ε_f)−δE_B≥−Δ_curl−δE_B` and the omitted potential is `δV_lin≥0`. The box gives `E_B≤8pq k√g r`.

Combining these displays proves the actual compact-core form inequality

\[
\boxed{
\widetilde H_{N,m}
\ge\kappa^2 H_{\rm ch}
+\kappa\mathcal N_{\rm b}^{\ell}(B)
+(1-\eta)F_{\rm ex}(B)
+M_m(B)+M_m(Y)
-\Delta_{\rm curl}(B)-\mathcal R_{\rm slow}(r)I,
}
\]

where

\[
\boxed{
\mathcal R_{\rm slow}(r)
=\frac{2L\kappa}{\sqrt r}\,4(p^2+q^2-2)(a+16b)
+\frac{16Lpq k\sqrt g}{\sqrt r}
+\frac{7Nq\kappa L^3}{8\sqrt r}
+\frac{16NqL^2}{\eta r^2}.
}
\]

The last two terms are precisely `(κ/δ)V_Y` and mixed-Yukawa cap bounds. For fixed box/cap constants and `η`, this remainder is `O(N²/√r)`, tending to zero per ambient degree of freedom as `r→∞`. The common child coefficient is `κ²`, the complete charged fast bosonic excitation coefficient is `κ`, the complete fast fermion excitation coefficient is `1−η`, and both mass coefficients remain one. All live block derivatives have been removed from the fast operator family.

The terms on the right are nonnegative except the displayed bounded scalar/multiplication defects. The spectral box bounds `Δ_curl` at fixed parameters as in the completed source; therefore the same form-norm Cauchy argument extends this inequality to the actual Dirichlet closure, without enlarging the physical domain or regularity assumptions on its boundary.

This is not yet a tensor-product heat bound: `N_b^ell(B)` and `F_ex(B)` depend on `B`, the charge can mix slow and fast fermions, and physical residual equivariance remains. Nevertheless it is a new actual frozen-family excitation comparison, not a principal-symbol estimate. Its slow remainder quantifies exactly what the more difficult coherent rotation/connection argument must improve. Proposed source filename after independent verification: `work/ordered-live-frozen-family.md`.

## Charged frozen number coercivity on the box

The complete positive orbital remainder also supplies an all-state reference bosonic excitation bound after the positive squeeze. This avoids estimating the external charge itself.

Use the physical real matrices and `S=E+D^*D`. Let

\[
a_A=\frac1{\sqrt{2N}}A^{-1/2}P_Y-i\sqrt{\frac N2}A^{1/2}Y,
\quad
v=\frac1{\sqrt{2N}}A^{-1/2}DS^{-1}\ell,
\quad
\mathcal L=A^{1/2}GA^{1/2}\ge rI,
\quad
q_{\rm orb}=\frac1{2N}\|S^{-1/2}\ell f\|^2.
\]

The exact frozen identity is

\[
q_{\mathcal N_b^\ell}[f]
=\|\mathcal L^{1/2}(a_A-v)f\|^2+q_{\rm orb}[f].
\]

The box bounds give

\[
\|A^{-1/2}DS^{-1/2}\|^2
\le\frac{b^2\sqrt g}{r},
\qquad
r\|vf\|^2\le b^2\sqrt g\ q_{\rm orb}[f].
\]

For `t=b²√g`, weighted vector Cauchy--Schwarz now gives, including arbitrary noncommuting finite charge components,

\[
r\|a_Af\|^2
\le(1+t)\left(r\|(a_A-v)f\|^2+q_{\rm orb}[f]\right)
\le(1+t)q_{\mathcal N_b^\ell}[f].
\]

For `b=0`, `v=0` and the same conclusion is immediate. Under the exact bosonic coordinate squeeze `Y=√r A^{-1/2}z`, `a_A` becomes the fixed-frequency annihilator `a_0=(P_z−iNr z)/√(2Nr)`. Thus, on every finite external/fermion coefficient space,

\[
\boxed{\quad
\mathcal U_B\mathcal N_b^\ell(B)\mathcal U_B^*
\ge\frac1{1+b^2\sqrt g}\,N_0,
\qquad N_0=r\sum_j a_{0,j}^*a_{0,j}.
\quad}
\]

The estimate keeps the orbital remainder until it has paid for the charge-dependent shift. It is valid before and after any `B`-dependent finite fermion dressing, since no `B` derivative appears in this frozen identity. It does not itself estimate the squeeze derivative inside the child Hamiltonian; that is the active bosonic-dressing branch.

## Conditional combined reference comparison

The new frozen-family inequality and charged number coercivity combine with the bosonic branch's currently unreviewed full-Fock squeeze estimate and root's completed ordered fermion dressing. This would produce an actual reference-excitation comparison, not merely a formal insertion of the fermion result. The dependence on the new bosonic estimate is kept explicit until its independent check.

Write its constants as in `msg/live-boson-dressing18.md`:

\[
\mathcal E_{\rm sq}\le\frac{\beta_q}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2},\qquad
C_F=622080,
\qquad c_0=(1+b^2)^{-1/2}=g^{-1/2}.
\]

First conjugate by the complete fermion dressing with parameter `θ_F`, then by the bosonic squeeze with parameter `θ_B`, where both parameters lie in `(0,1)`. These two full-fiber unitaries commute pointwise and leave `B` fixed. Their exact domains and the row/column cap are transported, not replaced by a reference cap. Positivity of the retained orbital remainder pays for the complete finite charge shift as proved above. Thus the final proposed form coefficients are

\[
c=\kappa^2\theta_F\theta_B,
\qquad
\gamma_B=\kappa c_0-
\frac{\kappa^2\theta_F\theta_B\beta_q}{(1-\theta_B)r^3},
\qquad
\gamma_F=1-\eta.
\]

After any imposed curvature restriction `Δ_curl≤ρpq/r²`, the scalar allowance would be

\[
\mathcal R_{\rm ref}
=\mathcal R_{\rm slow}
+\left[\rho+
\frac{\kappa^2\theta_F}{1-\theta_F}C_F
+\frac{8\kappa^2\theta_F\theta_B}{1-\theta_B}C_{\rm sq}\right]
\frac{pq}{r^2}.
\]

The resulting actual transformed operator would satisfy

\[
\widehat H_{N,m}
\ge c H_{\rm ch}
+\gamma_B N_0+\gamma_F r\,\mathsf n_{\rm ex}
+M_m(B)+\frac{Nm^2}{2}|S(B)z|^2
-\mathcal R_{\rm ref}I.
\]

Every derivative in the right side is now a canonical child or fixed reference oscillator derivative. Under `γ_B>0`, zero extension of the actual transformed Dirichlet domain into the product of a containing child/center domain and the complete fast reference fiber gives an ordinary min--max heat comparison. The residual covariance of both dressings preserves the exact physical invariant multiplicities, and their reference vacua are residual trivial. At inverse temperature `β`, the complete fast trace is

\[
\left[\frac{1+e^{-\beta r\gamma_F}}{1-e^{-\beta r\gamma_B}}\right]^{16pq}.
\]

The earlier exact residual multiplicity argument then applies to complete child traces at inverse temperature `βc`; the center factor with its full mass retained is `256/[2sinh(βm√c/2)]^9`. This still requires the usual containing product child domain or full child domain when writing a factorized envelope. It does not assume child-singlet projection.

For example, fixed `q` and fixed geometric constants allow `r` large enough that `γ_B≥κc_0/2`, while the scalar allowance remains `O(N²/√r)+O(pq/r²)`. The new issue for unrestricted balanced-rank boxes is the `q` in `β_q`. The bosonic branch now has a separately checking stronger row/column argument on `b≤1/[32(a+1)]`, replacing `β_q` by `β_*=C_sq+D_sq(a,b)²L²`, with `D_sq=24√(2k)a(a+1/2)`. Once its independent review passes, the assembled reference comparison and heat estimate are rank-uniform on that explicitly restricted broad-axial box.


## Exact charged refinement

Root supplied the sharper exact row identity in `msg/charged-coercivity-refinement18.md`, and Lacia checked it directly. Let `b_0` and `b_ell` be the uncharged and charged annihilation columns in their original physical normalization. Put `z=S^{-1/2}ell f` and `R=G^{1/2}DS^{-1/2}`. Then

\[
b_0f=b_\ell f+Rz,\qquad
RR^*=G^{1/2}DS^{-1}D^*G^{1/2}=G-I,
\]

because `DS^{-1}D^*=I−G^{-1}`. Hence `||R||²≤b²`, and the row-operator bound gives the strictly stronger comparison

\[
\boxed{\quad
\mathcal N_b^\ell\ge g^{-1}\mathcal N_b^0,
\qquad
\mathcal U_B\mathcal N_b^\ell\mathcal U_B^*\ge g^{-1}N_0.
\quad}
\]

No charge commutator or charge norm appears. This supersedes the earlier valid but weaker `1/(1+b²√g)` coefficient in the assembled result; `c_0=1/g` is now used above. The independent frozen-family reviewer is adding this short refinement to the review.

## Proposed durable assembly

If the in-progress independent bosonic audit passes, the new result warrants one integrated source, `work/ordered-live-reference-heat.md`, containing the general-box frozen-family inequality, exact charged row coercivity, and the actual complete reference-excitation/heat comparison. This is preferable to a separate `ordered-live-frozen-family.md` that would duplicate the first step. The source will distinguish the general-box separation condition depending on `q` from the small-transverse condition that removes this rank dependence. No canonical source for this new assembly has yet been written.


## Reviewed assembly input

The general-box frozen-family comparison, all remainder constants, charged positivity, actual Dirichlet closure, and the stated limited Clifford obstruction passed independent review in `msg/live-frozen-family-review18.md`. That reviewer sharpened the exact Woodbury row to its matrix-weighted contraction, giving

\[
\mathcal N_b^\ell
\ge\frac1{2N}\|(P_Y-iNAY)\,\cdot\,\|^2
=\|A^{1/2}a_A\,\cdot\,\|^2,
\qquad
\mathcal U_B\mathcal N_b^\ell\mathcal U_B^*\ge g^{-1/2}N_0.
\]

This is the coefficient now used in the combined formulas. The bosonic branch independently checked the same identity by completing the exact norm in the charge variable. Its full-Fock squeeze theorem and its rank-independent small-transverse row bound have now passed their own independent audit. The constants are

\[
\beta_* = C_{\rm sq}+1152k a^2(a+1/2)^2L^2
\]

under `b≤1/[32(a+1)]`, and `β_q` as previously displayed for arbitrary fixed box parameters. The integrated proof can therefore be written with completed, separately checked inputs. The composition and projected heat step are receiving their own independent logical check.

## Durable result written

The integrated theorem is now written in `work/ordered-live-reference-heat.md`, using the completed `work/ordered-bosonic-squeeze.md` and its review. Its 35 numbered displays include the general-box derivative-decoupling repair, the exact charged `1/√g` reference coercivity, the sequential complete dressings, actual Dirichlet closure, and the full residual-projected local heat estimate.

The heat comparator explicitly discards the positive transformed fast mass and only the surplus `(1−c)` of each child mass. Thus the displayed child inverse temperature is `βc` at the original mass `m`; the center retains its full mass and frequency `m√c`. The fast multiplicity grading is bivariate when the bosonic and fermionic rates differ.

The final near-unit choice (35) sets `θ_F=θ_B=1−r^{-1/2}` and `η=1/2`. Under the rank-independent small-transverse hypothesis and explicit large-separation conditions, it gives

\[
c\ge1-2r^{-1/2}-4Lr^{-3/2},\qquad
\gamma_B\ge(4\sqrt g)^{-1},\qquad\gamma_F=1/2,
\qquad \mathcal R_{\rm ref}/N^2=O(r^{-1/2}).
\]

Consequently this is an actual near-unit complete-child local heat theorem on an explicitly restricted broad-axial box. It remains weaker in scalar inverse-gap rate than the desired sharper coherent route, and it supplies no covering or recurrence outside that box/cap/curvature restriction.

The final source transcription and the added near-unit parameter substitution are being checked in `work/ordered-live-reference-heat-review.md`; detailed prior review remains `msg/live-frozen-family-review18.md`.

## Completed handoff

The independent final check passes all 35 displays of `work/ordered-live-reference-heat.md`, including the near-unit choice, exact external invariant multiplicities, explicit child and fast mass discards, and Dirichlet closure. The canonical review is `work/ordered-live-reference-heat-review.md`, and the proof now links it. No correction to the mathematical statement was needed at the final transcription stage.

The second completed pair is `work/ordered-bosonic-squeeze.md` and `work/ordered-bosonic-squeeze-review.md`. Its new row/column Banach-algebra argument is included directly in the source, with full independently checked small-transverse hypotheses and constants.

The direct-heat branch is supplementary evidence in `msg/live-direct-heat18.md`, with the independently checked raw-vacuum charged slow-weight example in `msg/raw-vacuum-charge18.md`. It explains why a raw Gaussian partial-trace argument cannot substitute for the completed full bosonic frame transformation. It is not an obstruction to the new actual reference heat theorem, and no separate canonical source was proposed for it.

Root retains all canonical status, journal, and commit ownership. The remaining research requirement is global: cover or transport beyond the spectral box, physical cross cap, small-transverse or rank-dependent separation condition, and curvature-column restriction, with an accumulated localization and complete child-envelope recurrence adequate for the original rank-first thermal limit. The new theorem does not supply those global inputs or the prescribed low-temperature coefficient.
