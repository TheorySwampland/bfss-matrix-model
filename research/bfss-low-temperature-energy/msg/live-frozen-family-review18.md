# Live frozen-family review

## Verdict

The new section “Actual frozen-family comparison with a slower remainder” in [the continuation response](live-next-response18.md#actual-frozen-family-comparison-with-a-slower-remainder) passes independent review. The cap slope, Young coefficient, complete-child repair, slow fermion bound, charged frozen excitation, all four remainder constants, and actual Dirichlet closure are valid as written. No substantive correction is required.

This is an actual all-state quadratic-form comparison on the specified ordered spectral box and row/column cap. It removes every block derivative from the retained fast operator family at the price of the stated `O(N²/√r)` scalar allowance, in addition to the separately retained curvature defect. It supplies no tensor-product heat estimate or global cover. A canonical source named `work/ordered-live-frozen-family.md` is justified by the verified result; canonical promotion, status changes, and commits remain with the root.

Lacia read the full [entry](../ENTRY.md) and [problem](../input/problem.md), then checked the argument against the exact [coherent curvature form](../work/coherent-curvature-form.md), [ordered oblique kinetic form](../work/ordered-oblique-block-kinetic.md), [live curl comparison](../work/ordered-live-curl-comparison.md), and frozen annihilation calculation. This review concerns the new freezing argument, rather than repeating the previously completed live comparison review. The supplementary Clifford obstruction check below was independently delegated.

## Hypothesis

Use `N=p+q`, `p≥q≥1`, `h=pq`, `a≥1`, `b≥0`, `L>0`, and an invariant open Dirichlet domain with

\[
rI\le e\le arI,\qquad \|D\|\le br,
\qquad
\left\|\sum_jZ_jZ_j^*\right\|,
\left\|\sum_jZ_j^*Z_j\right\|
\le L^2/r.
\]

All coordinate norms are the full physical Hilbert–Schmidt norms. In the real kinetic notation, `E=L₁*L₁≥r²I`; this is the real version of the squared distinguished difference. Set

\[
\mu=\frac{4L^2}{r^3},\qquad
\delta=\frac{2L}{r^{3/2}},\qquad
\kappa=1-\delta,
\qquad 0<\delta<1,\qquad 0<\eta<1.
\]

Thus the claim requires `r>(2L)^{2/3}`. No assertion of nonempty interior at the degenerate endpoint choices `a=1` or `b=0` is needed: the theorem is conditional on the stated open domain.

The coefficient space contains the complete slow and fast fermion factors, and may contain any finite external factor. Residual block equivariance is retained. Every subsequent comparison is on the same joint vector, with no vacuum or factorization assumption.

## Cap slope

Put `Q_Y=Σ_jY_j²`. Its two diagonal blocks are exactly `Σ_jZ_jZ_j*` and `Σ_jZ_j*Z_j`, so the two cap assumptions imply `||Q_Y||≤L²/r`. For every cross anti-Hermitian matrix `K`,

\[
\begin{aligned}
\|C_YK\|^2
&=\sum_j\|KY_j-Y_jK\|_{\rm HS}^2\\
&\le2\sum_j\bigl(\|KY_j\|_{\rm HS}^2+
\|Y_jK\|_{\rm HS}^2\bigr)\\
&\le4\|Q_Y\|\,\|K\|_{\rm HS}^2.
\end{aligned}
\]

Each of the two sums in the middle line is bounded by `||Q_Y||||K||²`, by trace cyclicity. Consequently

\[
\|C_YE^{-1/2}\|^2
\le\frac{4L^2}{r^3}=\mu.
\]

The same estimate bounds the adjoint `E^{-1/2}C_Y*` on a general block derivative tuple. No rectangular-versus-real trace factor has been omitted.

## Angular freezing

For arbitrary vectors `u,v` and `0<δ<1`, completing a scalar square gives

\[
\|u-v\|^2
\ge(1-\delta)\|u\|^2
-\frac{1-\delta}{\delta}\|v\|^2.
\]

Apply this pointwise with

\[
u=E^{-1/2}(\ell f-D^*P_Yf),\qquad
v=E^{-1/2}C_Y^*P_Bf.
\]

The physical factor `1/(2N)` is common to the angular and block kinetic forms. Therefore

\[
q_{\rm ang}[f]
\ge\kappa q_{{\rm ang},0}[f]
-\frac{\kappa\mu}{\delta}q_{T_B}[f]
=\kappa q_{{\rm ang},0}[f]-\delta\kappa q_{T_B}[f].
\]

This uses only a pointwise comparison of the actual differentiated section. It does not expand or integrate the live angular square, so no derivative of `C_Y`, no connection adjoint, and no moving divergence is silently discarded.

## Child repair

The coherent curvature comparison with parameter `ε=δ` retains `κH_ch` and incurs `(κ/δ)V_Y`. The full mixed fermion comparison with parameter `η` retains `(1−η)F_ex`, leaves the complete fast minimum `ε_f` unchanged, and incurs `8N|Y|²/(ηr)`. Combining these with angular freezing leaves the child expression

\[
\begin{aligned}
\kappa H_{\rm ch}-\delta\kappa T_B
&=\kappa^2H_{\rm ch}
+\delta\kappa(H_{\rm ch}-T_B)\\
&=\kappa^2H_{\rm ch}
+\delta\kappa(V_{\rm int}+F_s).
\end{aligned}
\]

This identity is exact. In particular, it does not invoke an unavailable comparison `T_B≤cH_ch`.

The box controls the internal slow Yukawa multiplication explicitly. For a fixed eigenvalue of the opposite distinguished block, all distinguished cross differences lie in `[r,ar]`; hence either child's eigenvalue diameter is at most `(a−1)r`, and certainly at most the `ar` used in the draft. For each transverse index, `||D_j||≤||D||≤br`. The spectrum of the single difference operator `D_j` consists of all differences of an eigenvalue of `B_j^+` and one of `B_j^-`. Thus all such differences have magnitude at most `br`; comparison through any eigenvalue of the opposite block gives an internal diameter at most `2br`.

On the complexified internal adjoint color space, the norm of the adjoint action of a Hermitian matrix is its eigenvalue diameter. Since each gamma has norm one, the slow Hermitian one-particle Dirac matrix obeys

\[
\|\mathscr A_s(B)\|
\le(a+16b)r.
\]

The relative central color has zero adjoint action. The remaining color dimension is `d_s=p²+q²−2`, with sixteen spin components for each color. The complete Majorana quadratic operator has minimum `−¼Tr|𝒜_s|`, so

\[
F_s(B)\ge-B_sI,
\qquad B_s=4d_s(a+16b)r.
\]

Hence `V_int≥0` gives exactly

\[
\kappa H_{\rm ch}-\delta\kappa T_B
\ge\kappa^2H_{\rm ch}-\delta\kappa B_sI.
\]

The bound is deliberately coarse but valid even for noncommuting child matrices. For `p=q=1`, `d_s=0` and the repair reduces to the exact free-center identity. The sharper replacement `a→a−1` in `B_s` is optional and unnecessary for the claimed theorem.

## Frozen charged excitation

With `S=E+D*D`, `G=I+DE^{-1}D*`, `K=C*C`, and `Ω=(G^{1/2}KG^{1/2})^{1/2}`, define

\[
\Pi_{\rm fr}=P_Y-DS^{-1}\ell,
\qquad
\mathcal B_{\rm fr}
=G^{1/2}\Pi_{\rm fr}-iN\Omega G^{-1/2}Y.
\]

At every fixed `B`, momentum completion yields

\[
T_Y+T_{{\rm ang},0}
=\frac1{2N}\Pi_{\rm fr}^*G\Pi_{\rm fr}
+\frac1{2N}\ell^*S^{-1}\ell.
\]

All coefficients here are independent of `Y`, except the explicit linear coordinate multiplier. Each component of `DS^{-1}ℓ` is Hermitian, and

\[
[(\Pi_{\rm fr})_i,Y_j]=-i\delta_{ij}I.
\]

These are the only commutators needed when summing the annihilation squares. The coefficients of `𝓑_fr` act on coordinate indices and are scalar on the finite coefficient space; consequently its linear position multiplier commutes with every charge matrix. Neither `[ℓ_u,ℓ_v]=0` nor commutation with the fast fermion Hamiltonian is required. The result is

\[
\mathcal N_b^\ell(B)
:=T_Y+T_{{\rm ang},0}+V_{\rm lin}-E_B
=\frac1{2N}\mathcal B_{\rm fr}^*\mathcal B_{\rm fr}
+\frac1{2N}\ell^*S^{-1}\ell\ge0.
\]

This calculation requires only positive `K`, not commuting background differences. Since it differentiates solely in `Y`, making `B` a variable again introduces no derivative of `G`, `K`, `Ω`, or `ℓ`. The identity therefore applies directly on the joint compact core and on arbitrary cap-supported vectors. No product domain is needed.

## Remainder

After the child repair, retain only `κT_Y` from `T_Y`; the discarded `δT_Y` is positive. The remaining fast terms satisfy the exact rearrangement

\[
\begin{aligned}
&\kappa(T_Y+T_{{\rm ang},0})+V_{\rm lin}+\epsilon_f
+(1-\eta)F_{\rm ex}\\
&\quad=\kappa\mathcal N_b^\ell
+(1-\eta)F_{\rm ex}
+(E_B+\epsilon_f)-\delta E_B+\delta V_{\rm lin}.
\end{aligned}
\]

Use the established pointwise bound `E_B+ε_f≥−Δ_curl` and discard the positive `δV_lin`. The spectral box gives `G≤gI`, `K≤k²r²I`, with `g=1+b²` and `k=√(a²+2b²)`. There are `16pq` real coordinate modes, so

\[
E_B=\tfrac12\operatorname{Tr}_{\mathbb R}\Omega
\le8pq\,k\sqrt g\,r.
\]

The four scalar losses are respectively

\[
\begin{aligned}
\delta\kappa B_s
&=\frac{8L\kappa(p^2+q^2-2)(a+16b)}{\sqrt r},\\
\delta E_B
&\le\frac{16Lpq\,k\sqrt g}{\sqrt r},\\
\frac\kappa\delta V_Y
&\le\frac\kappa\delta\frac{7NqL^4}{4r^2}
=\frac{7Nq\kappa L^3}{8\sqrt r},\\
\frac{8N}{\eta r}|Y|^2
&\le\frac{16NqL^2}{\eta r^2}.
\end{aligned}
\]

They agree exactly with `𝓡_slow` in the draft. Both scalar mass terms keep coefficient one. Consequently the displayed theorem has the verified coefficients `κ²` on the complete child, `κ` on the charged bosonic excitation, and `1−η` on the complete fast fermion excitation.

For fixed `a,b,L,η`, the scalar allowance is `O(N²/√r)` as `r→∞`, uniformly over `p+q=N`. Its first term is generally of order `p²+q²`, so it should not be described as `O(pq/√r)` uniformly for unbalanced splits. The draft correctly retains the larger rank dependence. Also, only `𝓡_slow/N²` is proved to vanish by this argument: without an additional commutator restriction, the separately displayed `Δ_curl` can be as large as a constant times `pqr`.

## Domain

On the chosen compact equivariant core, `H_ch` is nonnegative by the traced child supercharge identity before any child-singlet projection. The other retained terms are sums of first-order squares or positive multiplication forms. The frozen column `𝓑_fr` has smooth coefficients on the ordered region and a dense formal-adjoint domain. The column `S^{-1/2}ℓ` is multiplication. Their closures define the nonnegative frozen excitation form; the child form is the closure of its supercharge column on the joint core.

For fixed `N,r,a,b`, the established estimate

\[
\Delta_{\rm curl}(B)
\le\sqrt2(a^2+b^2)pqr
\]

makes the entire negative correction bounded. Adding that constant and `𝓡_slow` to the physical core form therefore controls every retained nonnegative form, since `κ²,κ,1−η` are strictly positive. Applied to differences of a sequence converging in the actual physical Dirichlet form norm, this makes the sequence Cauchy in each retained graph or form norm. Closability identifies their limits with the same Hilbert-space vector. The bounded curvature multiplication converges in norm expectation, and the inequality passes to the limit.

This establishes the claimed comparison on the actual Dirichlet closure. It does not assume boundary regularity, a product domain, independent finiteness of bare child kinetic and quartic expectations, or an enlargement of the physical domain. No external-charge norm occurs in the estimate, although each coefficient space under consideration is finite dimensional.

## Supplementary Clifford check

The earlier principal-column obstruction also passes its stated narrow scope. For fixed slow color `a` and fast color `u`,

\[
C_{1a}^*C_{1u}
=W_u:=\sum_{\beta=1}^{16}\psi_\beta^a\psi_\beta^u.
\]

There is no omitted factor: `(Γ¹)^TΓ¹=I`. With normalized trace `τ` on the complete Fock space, the stated Majorana normalization gives

\[
\tau(W_u^*W_v)=4\delta_{uv}.
\]

Thus these operators are independent, and preservation of their Gram products by an output-space unitary forces every live correction coefficient to vanish. The linearized claim is precise when `t(s)=st^{(1)}+O(s²)` and all requested column equalities have errors `O(s²)`; it then forces `t^{(1)}=0`. A common Majorana rotation has slow-to-fast coefficient `Γ^I T_{au}`; a scalar output-index rotation contributes no such color block to first order, and the unchanged distinguished coefficient forces `T_{au}=0`.

This is a coefficient identity on the complete Fock space. It is not an obstruction after compression to selected states or to a coherent transformation of coordinates and operators. It is logically separate from the successful frozen-family form comparison proved above.

## Charged number coercivity

The subsequently appended “Charged frozen number coercivity on the box” section also passes. Its exact equality is

\[
q_{\mathcal N_b^\ell}[f]
=\|\mathcal L^{1/2}(a_A-v)f\|^2+q_{\rm orb}[f],
\]

where `ℒ=A^{1/2}GA^{1/2}` and

\[
a_A=\frac{A^{-1/2}P_Y}{\sqrt{2N}}
-i\sqrt{\frac N2}A^{1/2}Y,
\qquad
v=\frac{A^{-1/2}DS^{-1}\ell}{\sqrt{2N}}.
\]

Indeed `ΩG^{-1/2}=G^{1/2}A`, so `𝓑_fr=G^{1/2}(Π_fr−iNAY)`, and the two sides have identical quadratic norm. The bounds `A≥r/√g`, `||D||≤br`, and `S≥r²I` give

\[
\|A^{-1/2}DS^{-1/2}\|^2\le b^2\sqrt g/r,
\qquad
r\|vf\|^2\le b^2\sqrt g\,q_{\rm orb}[f].
\]

Writing `a_Af=(a_A−v)f+vf` and applying weighted Cauchy–Schwarz proves the draft's stated coefficient `1/(1+b²√g)`. At `b=0`, the shift vanishes and the same result follows directly. Under the unitary coordinate squeeze `Y=√r A^{-1/2}z`, the derivative transforms as `P_Y=r^{-1/2}A^{1/2}P_z`, so `a_A` becomes exactly

\[
a_0=(P_z-iNr z)/\sqrt{2Nr},
\qquad N_0=r\sum_j a_{0,j}^*a_{0,j}.
\]

The later [Woodbury refinement](charged-coercivity-refinement18.md) is also correct. To avoid collision with the precision `A`, write its row coefficient as `R=G^{1/2}DS^{-1/2}`. For

\[
b_0=G^{1/2}(P_Y-iNAY),\quad
b_\ell=b_0-G^{1/2}DS^{-1}\ell,\quad
z_f=S^{-1/2}\ell f,
\]

one has `b_0f=b_ℓf+Rz_f` and

\[
RR^*=G-I.
\]

Therefore the row `(I,R)` has squared norm `||G||≤g`, proving the improved frozen comparison

\[
\mathcal N_b^\ell\ge g^{-1}\mathcal N_b^0.
\]

There is a stronger matrix-weighted consequence of the same exact identity. The row `G^{-1/2}(I,R)` satisfies

\[
\bigl[G^{-1/2}(I,R)\bigr]
\bigl[G^{-1/2}(I,R)\bigr]^*=I,
\]

so it is a contraction. Applied to `(b_ℓf,z_f)`, this gives

\[
\begin{aligned}
q_{\mathcal N_b^\ell}[f]
&=\frac{\|b_\ell f\|^2+\|z_f\|^2}{2N}\\
&\ge\frac{\|G^{-1/2}b_0f\|^2}{2N}
=\frac{\|(P_Y-iNAY)f\|^2}{2N}\\
&=\|A^{1/2}a_Af\|^2
\ge\frac r{\sqrt g}\|a_Af\|^2.
\end{aligned}
\]

Consequently the strongest coefficient established in this check is

\[
\boxed{
\mathcal U_B\mathcal N_b^\ell(B)\mathcal U_B^*
\ge\frac1{\sqrt g}N_0,
\qquad g=1+b^2.
}
\]

The charge vector may have arbitrary finite noncommuting operator components. The contraction acts on its complete output vector and requires no commutator or Casimir estimate. All matrices in the row identity depend only on `B`, and no `B` derivative occurs, so the conclusion holds on the joint compact core, fiberwise cap domains, and their indicated form closures. A `B`-dependent finite fermion unitary preserves the conclusion. The positive coordinate squeeze does change the child derivative, and estimating that changed complete child operator remains a separate task.

## Conditional combined comparison

The subsequently added “Conditional combined reference comparison” passes as a conditional assembly, with the strongest established charged constant `c₀=g^{-1/2}`. This check takes the complete fermion dressing bound with `C_F=622080` and the bosonic bound

\[
\mathcal E_{\rm sq}
\le\frac{\beta_q}{r^3}N_0+\frac{8C_{\rm sq}pq}{r^2}
\]

as stated input hypotheses. It does not repeat the independent audits of those inputs. If an independently checked rank-independent bound replaces `β_q` by `β_*`, the same substitution is valid everywhere below.

Let `W_F` be the complete fast fermion unitary and `𝒰_B` the positive bosonic coordinate squeeze. They act on separate fast factors, depend only on `B`, and commute as unitaries on the full direct integral. They leave every block mass multiplier unchanged. The fermion input gives

\[
W_FH_{\rm ch}W_F^*
\ge\theta_FH_{\rm ch}
-\frac{\theta_F}{1-\theta_F}C_F\frac{pq}{r^2},
\qquad
W_FF_{\rm ex}W_F^*\ge r\,\mathsf n_{\rm ex}.
\]

Conjugating the frozen-family result by `W_F` therefore retains `κ²θ_FH_ch` and incurs precisely `κ²θ_F C_F pq/[(1−θ_F)r²]`. In the frozen charged operator, the unitary only conjugates the finite charge tuple; every component remains Hermitian and independent of `Y`. Thus the charge-uniform coercivity applies without change after the subsequent coordinate squeeze.

The bosonic hypothesis and coherent child-square comparison then give

\[
\mathcal U_B(\kappa^2\theta_FH_{\rm ch})\mathcal U_B^*
\ge\kappa^2\theta_F\theta_BH_{\rm ch}
-\frac{\kappa^2\theta_F\theta_B}{1-\theta_B}
\left(\frac{\beta_q}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}\right).
\]

The earlier scalar fermion loss is unchanged by this step; it is not multiplied by `θ_B`. The bosonic unitary commutes with `𝔫_ex`. Consequently the draft's sequential coefficients are correct:

\[
\begin{aligned}
c&=\kappa^2\theta_F\theta_B,\\
\gamma_B&=\frac\kappa{\sqrt g}
-\frac{\kappa^2\theta_F\theta_B\beta_q}
{(1-\theta_B)r^3},\\
\gamma_F&=1-\eta.
\end{aligned}
\]

Under the explicit curvature restriction `Δ_curl≤ρpq/r²`, the scalar allowance is

\[
\mathcal R_{\rm ref}
=\mathcal R_{\rm slow}
+\left[
\rho+\frac{\kappa^2\theta_F}{1-\theta_F}C_F
+\frac{8\kappa^2\theta_F\theta_B}{1-\theta_B}C_{\rm sq}
\right]\frac{pq}{r^2}.
\]

Write `S_sq(B)=√r A(B)^{-1/2}` to distinguish the coordinate squeeze from angular inertia. The resulting actual comparison is

\[
\widehat H_{N,m}
\ge cH_{\rm ch}+\gamma_BN_0
+\gamma_Fr\,\mathsf n_{\rm ex}
+M_m(B)+\frac{Nm^2}{2}|S_{\rm sq}(B)z|^2
-\mathcal R_{\rm ref}I.
\]

Both regulator coefficients are exactly one. This follows by keeping the positive mass separate in both coherent child comparisons, since both dressings commute with `M_m(B)`. Equivalently, a version of each input inequality written with a scaled massive child may be supplemented with the unchanged residual mass. No weakening of the mass is required for the displayed form estimate.

## Transported support and closure

The fermion dressing is multiplication and does not change support. The bosonic transformation sends the physical domain exactly to

\[
\widehat\Omega
=\{(B,z):(B,S_{\rm sq}(B)z)\in\Omega\}.
\]

In particular the two physical Gram caps become the conditions on `Y=S_sq(B)z`. They cannot be replaced by caps on `z` with the same radius. The scalar determinant factor in the coordinate unitary is smooth and positive on the original ordered box; it maps its smooth compact core bijectively to the smooth compact core on `Ω̂`. Residual covariance maps invariant sections to invariant sections throughout.

When `γ_B>0`, all retained forms on the right of the last display are nonnegative, and `c,γ_F` are also strictly positive. Their columns are closable on the transformed compact core. The bounded scalar lower correction makes every physical-core approximating sequence Cauchy in the reference child and number form norms. The same form-norm argument already used for the frozen-family theorem therefore extends the assembled lower bound to the actual transported Dirichlet closure. There is no boundary regularity or product-domain assumption at this stage.

The condition needed to retain at least half the available bosonic coefficient is explicitly

\[
r^3\ge
\frac{2\kappa\theta_F\theta_B\sqrt g}{1-\theta_B}\,\beta_q.
\]

This is sufficient together with `0<δ<1`; the simpler replacement `κ≤1` yields a parameter-only sufficient lower bound on `r`. If `β_q` grows proportionally to `q`, this condition is rank uniform only for bounded `q`. A proved `β_*` independent of the ranks removes that dependence. The assembly does not establish the bosonic hypothesis itself.

## Projected heat consequence

The heat step is valid after two explicit choices. First discard the nonnegative fast mass `Nm²|S_sq(B)z|²/2`; retaining it would still couple `B` and `z`. Second choose a residual-invariant canonical product domain

\[
\mathcal D_+\times\mathcal D_-\times\mathcal D_C
\]

containing the projection of `Ω̂` onto the internal child and orthonormal relative-center coordinates. The full coordinate spaces always provide such a containing product. The coordinate squeeze need not be defined outside its original box: only the canonical reference comparison operator is defined on the containing product.

Zero extension maps each transformed compact-core vector isometrically into the containing product tensored with the full reference fast fiber, preserving its residual invariance. The reference form has the same value on this extension. Passing to the reference form closure gives an isometric form-domain inclusion. Ordinary min–max then bounds the physical Dirichlet heat trace by `exp(β𝓡_ref)` times the heat trace of this containing canonical comparator on its invariant subspace. No positivity of an internal scalar kernel or unproved pathwise fermion inequality is involved.

The comparator before projection is a tensor sum of the two child operators, the relative-center oscillator, and

\[
r\gamma_B\mathsf n_b+r\gamma_F\mathsf n_{\rm ex},
\qquad \mathsf n_b=N_0/r.
\]

There are `16pq` bosonic modes and `16pq` complex fermionic excitation modes. Thus its complete fast trace is exactly

\[
\operatorname{Tr}_{\rm fast}
e^{-\beta r(\gamma_B\mathsf n_b+\gamma_F\mathsf n_{\rm ex})}
=\left[
\frac{1+e^{-\beta r\gamma_F}}
{1-e^{-\beta r\gamma_B}}
\right]^{16pq}.
\]

Projection does not turn the whole comparison into a product of child-singlet traces. Let `H=S(U(p)×U(q))`, and decompose the complete internal child Hilbert space as `⊕_λ V_λ⊗ℳ_λ`, where only representations with trivial relative central action occur. Let `Z_λ(u;m')` be the multiplicity trace on `ℳ_λ` for the ambient-normalized massive child sum. Decompose the reference fast space with its two occupation gradings, and let

\[
w_\nu(s_B,s_F)
=\operatorname{Tr}_{\text{fast multiplicity of }\nu}
e^{-s_B\mathsf n_b-s_F\mathsf n_{\rm ex}}.
\]

Residual covariance of both dressings supplies exactly this unchanged invariant decomposition. The fixed bosonic and fermionic reference vacua are residual trivial. Hence the exact projected internal-fast trace of the containing comparator is

\[
\sum_\lambda
Z_\lambda(\beta c;m/\sqrt c)
\,w_{\lambda^*}(\beta r\gamma_B,\beta r\gamma_F).
\]

There is no representation-dimension factor in this sum, since `(V_λ⊗V_{λ*})^H` is one dimensional. By contrast, summing `dim(V_ν)w_ν` gives the full fast trace displayed above. The fast vacuum contribution alone is the product of the two complete canonical child-singlet traces; all charged child multiplicities remain in the complete projected sum. An unprojected upper envelope may instead use the product of the full all-state child traces and the full fast trace.

The mass argument in the exact projected expression needs to be stated. Since

\[
cH_{\rm child}+M_m
=cH_{{\rm child},\,m/\sqrt c},
\]

the exact child inverse temperature is `βc` and its mass is `m/√c`. Because `0<c<1`, one may use the original mass `m` at inverse temperature `βc` as a weaker upper bound, after explicitly dropping the additional positive `(1−c)M_m` on each internal child. Merely writing “child traces at inverse temperature `βc`” without specifying this mass choice leaves an avoidable ambiguity.

For the orthonormal relative-center coordinate `x∈R⁹`, the retained operator is

\[
-\frac c{2N}\Delta_x+\frac{Nm^2}{2}|x|^2,
\]

with frequency `m√c`. Enlarging the center domain to all of `R⁹`, and including its sixteen real fermions, gives exactly the claimed factor

\[
\frac{256}{[2\sinh(\beta m\sqrt c/2)]^9}.
\]

Combining this center bound, the projected multiplicity sum, and `exp(β𝓡_ref)` gives the conditional physical heat upper bound. The argument is for the physical singlet coefficient space; adding an external finite representation requires its actual tensor factor in the invariant multiplicity calculation. The form estimates themselves retain their previously stated uniform external-charge scope.

The projected heat and containing-domain argument received a separate delegated check, which independently confirmed the need to state the fast-mass discard and the child mass rescaling. These are bookkeeping clarifications of the heat theorem, not changes to the verified form inequality.

## Final source promotion

The final integrated [ordered live reference heat source](../work/ordered-live-reference-heat.md) has now received a complete transcription and scope check against this record. All 35 numbered displays pass. Its heat theorem explicitly drops the positive fast mass and the surplus `(1−c)M_m` on each child, so its remaining child traces use the original mass `m` at inverse temperature `βc`. Its external residual trace uses the correct two occupation weights and a single final `dim R` factor.

The subsequently added near-unit choice also passes. With `θ_F=θ_B=1−r^{-1/2}`, `η=1/2`, `δ≤1/2`, and `r^{5/2}≥4β_*√g`, one has `c≥1−2/√r−4L/r^{3/2}`, `γ_B≥1/(4√g)`, and `γ_F=1/2`. Both dressing errors are `O(pq/r^{3/2})`, so the full allowance divided by `N²` is `O(r^{-1/2})` uniformly in the ranks on the stated small-transverse domain.

The bosonic source and its independent review are now durable, so this integrated theorem is no longer conditional on an unaudited squeeze estimate. The final applicable review has been promoted to [ordered live reference heat review](../work/ordered-live-reference-heat-review.md), preserving this detailed history. The proof was not edited by the reviewer.
