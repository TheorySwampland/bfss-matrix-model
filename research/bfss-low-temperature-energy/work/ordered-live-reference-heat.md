# Ordered live reference heat

An actual local heat comparison holds on the ordered spectral box and row/column cross-coordinate cap. The proof removes the live mixed block derivative, repairs the complete child coefficient with an explicit bound on the remaining slow fermion multiplication, and then applies the complete fermionic and bosonic dressings. The final comparator contains canonical complete children, fixed bosonic and fermionic occupations, and the exact residual gauge action. Arbitrary finite external charge is allowed.

The repair has a scalar cost of order `N²/√r`, rather than the smaller `pq/r²` scale of the separate dressing errors. A stated curvature-column restriction is needed to keep the background defect at the latter scale. On a general spectral box the bosonic separation condition depends on the smaller block rank. An additional small-transverse condition makes that separation condition uniform in both ranks while allowing broad noncentral distinguished blocks.

The [problem](../input/problem.md) fixes the Hamiltonian and trace. The completed [live curl comparison](ordered-live-curl-comparison.md) supplies the exact chart, scalar allowances, and curvature defect. The [coherent curvature form](coherent-curvature-form.md) supplies its complete-child and full-fermion comparison. The [ordered fermion dressing](ordered-fermion-dressing.md) and [ordered bosonic squeeze](ordered-bosonic-squeeze.md) supply the complete reference transformations. The invariant trace bookkeeping is the established [residual heat comparison](near-unit-two-block-heat.md#exact-charged-heat-bound).

All 35 numbered displays, the actual Dirichlet closure, charged coercivity, complete coefficient accounting, and residual projected heat statement passed the [independent review](ordered-live-reference-heat-review.md).

## Domain and parameter

Let `N=p+q`, `p≥q≥1`, `h=pq`, and let `H=S(U(p)×U(q))`. Use the exact ordered axial slice with `Y_1=0` and difference operators

\[
D_I Z=B_I^+Z-ZB_I^-,\qquad e=D_1,\qquad D=(D_2,\ldots,D_9)^{\mathsf T}.
\tag{1}
\]

On the chosen invariant open Dirichlet domain assume

\[
rI\le e\le arI,\qquad \|D\|\le br,
\qquad r>0,\quad a\ge1,\quad b\ge0,
\tag{2}
\]
\[
\left\|\sum_{j=2}^9Z_jZ_j^*\right\|\le\frac{L^2}{r},\qquad
\left\|\sum_{j=2}^9Z_j^*Z_j\right\|\le\frac{L^2}{r},\qquad L>0.
\tag{3}
\]

Here `Y_j` has upper rectangular entry `Z_j`. Strict versions may define the open domain. The full physical norm obeys `|Y|²≤2qL²/r`. No normal-map injectivity or scalar-center perturbation assumption is made.

Define

\[
g=1+b^2,\qquad k=\sqrt{a^2+2b^2},\qquad
\delta=\frac{2L}{r^{3/2}},\qquad\kappa=1-\delta,
\qquad 0<\delta<1,
\tag{4}
\]
\[
0<\eta,\theta_F,\theta_B<1,\qquad
c=\kappa^2\theta_F\theta_B.
\tag{5}
\]

The complete canonical child operator `H_ch` includes both ambient-normalized child BFSS operators, every slow fermion, and the free nine-dimensional relative center. It is nonnegative before child-singlet projection.

For a useful scalar curvature remainder, also assume, with `ρ≥0`,

\[
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]
\le\frac{\rho^2}{r^2}I.
\tag{6}
\]

Use `ρ>0` to impose a nonempty strict open restriction. This is a genuine additional geometric hypothesis. Without (6), every statement below remains valid after replacing `ρh/r²` by the explicit box allowance `sqrt(2)(a²+b²)hr`.

Let `C_sq`, `β_q`, and `β_*` denote the explicit constants in the bosonic squeeze source, with its cap parameter equal to `L`. Choose the excitation-error constant `β_sq` by either of the following two valid rules:

\[
\beta_{\rm sq}=\beta_q
\quad\text{on the general box (2)},
\tag{7}
\]
\[
\beta_{\rm sq}=\beta_*
=C_{\rm sq}+1152k a^2(a+1/2)^2L^2
\quad\text{if additionally }b\le\frac1{32(a+1)}.
\tag{8}
\]

In (7), `β_q` is affine in the smaller rank `q`; in (8), every displayed constant is independent of both ranks. Both versions are estimates on the entire bosonic Hilbert space, restricted only by the stated physical support cap.

Put

\[
\gamma_B=\frac\kappa{\sqrt g}
-\frac{\kappa^2\theta_F\theta_B\beta_{\rm sq}}
{(1-\theta_B)r^3},
\qquad\gamma_F=1-\eta,
\qquad\gamma_B>0.
\tag{9}
\]

The strict final inequality is the explicit separation condition. For example, `θ_F=θ_B=1/2` and `r³≥κβ_sq sqrt(g)` give `γ_B≥κ/(2sqrt(g))`. No claim that this condition is rank-uniform is made for (7) when `q` grows.

## Frozen family from the actual kinetic form

Let `E=L_1^*L_1` be the angular inertia, `C_YK=([K,Y_j])_{j≥2}`, and let `ell` contain the complete fermionic and finite external orbital generators. The actual angular square is

\[
q_{\rm ang}[f]
=\frac1{2N}\left\|E^{-1/2}
(\ell f-C_Y^*P_Bf-D^*P_Yf)\right\|^2.
\tag{10}
\]

The cap bounds its mixed coefficient by

\[
\|C_YE^{-1/2}\|^2\le\frac{4L^2}{r^3}=\delta^2.
\tag{11}
\]

Indeed, for cross anti-Hermitian `K`,

\[
\sum_j\|[K,Y_j]\|_{\rm HS}^2
\le2\sum_j(\|KY_j\|_{\rm HS}^2+\|Y_jK\|_{\rm HS}^2)
\le4\left\|\sum_jY_j^2\right\|\|K\|_{\rm HS}^2.
\]

Both Gram caps are used to bound the last operator norm. Define the genuinely frozen derivative square, whose coefficients may still depend multiplicatively on `B`, by

\[
q_{\rm ang,0}[f]=\frac1{2N}\|E^{-1/2}(\ell-D^*P_Y)f\|^2.
\]
\[
q_{\rm ang}\ge\kappa q_{\rm ang,0}-\delta\kappa q_{T_B}.
\tag{12}
\]

This is the vector inequality `|x−y|²≥(1−δ)|x|²−(1−δ)|y|²/δ`, followed by (11).

Apply coherent curvature comparison with parameter `ε=δ` and the full mixed-fermion comparison with parameter `η`. The resulting child term is `κH_ch`, while the scalar negative terms on the cap are bounded by

\[
\frac{7Nq\kappa L^4}{4\delta r^2}
+\frac{16NqL^2}{\eta r^2}.
\tag{13}
\]

After (12), the intermediate kinetic loss is repaired by the exact identity

\[
\kappa H_{\rm ch}-\delta\kappa T_B
=\kappa^2H_{\rm ch}+\delta\kappa(V_{\rm int}+F_s)
\ge\kappa^2H_{\rm ch}-\delta\kappa B_sI,
\tag{14}
\]
\[
B_s=4(p^2+q^2-2)(a+16b)r.
\tag{15}
\]

There is no assertion that the complete child energy dominates its bare kinetic term. Equation (14) retains the entire quartic and signed Yukawa correction before using a separate bound on its negative part.

For (15), the distinguished internal eigenvalue diameter of either child is at most `ar`, since every upper-minus-lower difference lies in `[r,ar]`. For a transverse index, `||D_j||≤br` bounds each cross-block eigenvalue difference in absolute value by `br`; the triangle inequality through an eigenvalue of the other block bounds each internal diameter by `2br`. Hence the slow one-particle adjoint Dirac matrix has norm at most `(a+16b)r`. Its Majorana minimum is minus one quarter of its absolute trace. There are 16 spin components and `p²+q²−2` noncentral slow colors; the relative central direction contributes zero. This proves (15) on the full slow Fock space.

Let `K=C^*C` be the positive axial curl matrix, `G=I+DE^{-1}D^*`, and `A>0` its precision, `AGA=K`. Write `S=E+D^*D`, `Ω=(G^{1/2}KG^{1/2})^{1/2}`, and `E_B=(1/2)Tr_R Ω`. The complete charged frozen bosonic excitation is

\[
\mathcal N_b^\ell(B)
=T_Y+T_{\rm ang,0}+V_{\rm lin}-E_B
=\frac1{2N}\mathcal B_\ell^*\mathcal B_\ell
+\frac1{2N}\ell^*S^{-1}\ell\ge0,
\tag{16}
\]
\[
\mathcal B_\ell
=G^{1/2}(P_Y-DS^{-1}\ell)-iN\Omega G^{-1/2}Y.
\]

Only `Y` derivatives occur in (16). The fixed-background annihilation identity is valid with arbitrary finite charge components, without requiring their commutation with each other or with the fermion operator.

Let `ε_f` be the complete fast fermion minimum and `F_ex=F_f−ε_f≥0`. The completed curvature-defect theorem and box frequency bound give

\[
E_B+\epsilon_f\ge-\Delta_{\rm curl}(B),\qquad
E_B\le8pqk\sqrt g\,r.
\tag{17}
\]

Discarding the positive terms `δT_Y` and `δV_lin` therefore yields the actual form comparison

\[
\boxed{
\begin{aligned}
\widetilde H_{N,m}\ge{}&
\kappa^2H_{\rm ch}+\kappa\mathcal N_b^\ell(B)
+(1-\eta)F_{\rm ex}(B)+M_m(B)+M_m(Y)\\
&-\Delta_{\rm curl}(B)-\mathcal R_{\rm slow}I,
\end{aligned}
}
\tag{18}
\]
\[
\boxed{
\mathcal R_{\rm slow}
=\frac{8L\kappa(p^2+q^2-2)(a+16b)}{\sqrt r}
+\frac{16Lpqk\sqrt g}{\sqrt r}
+\frac{7Nq\kappa L^3}{8\sqrt r}
+\frac{16NqL^2}{\eta r^2}.
}
\tag{19}
\]

Every block derivative in (18) belongs to the complete canonical child operator. The displayed fast operator is a family of genuine operators in `Y`, not the live mixed derivative in (10). The scalar cost of obtaining this separation is fully present in (19).

## Complete charged bosonic coercivity

The charge can be removed from the lower reference excitation bound without estimating its norm. Define

\[
u_f=(P_Y-iNAY)f.
\]
\[
2Nq_{\mathcal N_b^\ell}[f]
=\|G^{1/2}(u_f-DS^{-1}\ell f)\|^2
+\|S^{-1/2}\ell f\|^2
=\|u_f\|^2+\|E^{-1/2}(\ell f-D^*u_f)\|^2.
\tag{20}
\]

This is the same exact Woodbury square completion used for arbitrary Hilbert-space-valued covectors, now applied to the annihilation column. It is a norm identity; no differential commutator is introduced. In particular,

\[
\mathcal N_b^\ell\ge\frac1{2N}(P_Y-iNAY)^*(P_Y-iNAY).
\tag{21}
\]

For

\[
a_A=\frac1{\sqrt{2N}}A^{-1/2}P_Y-i\sqrt{\frac N2}A^{1/2}Y,
\qquad A\ge\frac r{\sqrt g}I,
\]
\[
q_{\mathcal N_b^\ell}[f]\ge\|A^{1/2}a_Af\|^2
\ge\frac r{\sqrt g}\|a_Af\|^2.
\tag{22}
\]

The positive scalar squeeze is

\[
Y=\mathsf S(B)z,\qquad \mathsf S(B)=\sqrt r A(B)^{-1/2}.
\tag{23}
\]

Its half-density unitary `D_B` sends `a_A` to the fixed-frequency annihilation column `a_0=(P_z−iNr z)/sqrt(2Nr)`. Thus

\[
\boxed{\quad
\mathcal D_B\mathcal N_b^\ell(B)\mathcal D_B^*
\ge\frac1{\sqrt g}N_0,
\qquad N_0=r\sum_j a_{0,j}^*a_{0,j}.
\quad}
\tag{24}
\]

The charge may mix slow and fast fermions and may have arbitrary finite external norm. Its positive square in (20) is retained until the inequality is proved. A finite fermion unitary depending on `B` only changes the charge tuple by conjugation and leaves (20)--(24) valid.

## Coherent reference comparison

Let `D_F` be the full fast-Fock dressing from the ordered fermion theorem, with orientation chosen to map the actual excitation to its fixed reference polarization. Its two needed inequalities are

\[
\mathcal D_FF_{\rm ex}\mathcal D_F^*\ge r\mathsf n_{\rm ex},
\]
\[
\mathcal D_FH_{\rm ch}\mathcal D_F^*
\ge\theta_F H_{\rm ch}
-\frac{\theta_F}{1-\theta_F}\frac{622080pq}{r^2}I.
\tag{25}
\]

The full bosonic squeeze source, on the exactly transported physical cap, proves

\[
\mathcal D_BH_{\rm ch}\mathcal D_B^*
\ge\theta_B H_{\rm ch}
-\frac{\theta_B}{1-\theta_B}
\left[\frac{\beta_{\rm sq}}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}\right].
\tag{26}
\]

Both transformations preserve the block coordinate, commute with its mass, and preserve residual equivariance. They act on different fast factors and commute pointwise. Their derivative comparisons apply to arbitrary correlated slow and fast states; neither projects to a vacuum.

Conjugate (18) first by `D_F`, use (25), then conjugate by `D_B` and use (24) and (26). With (6), this proves

\[
\boxed{
\begin{aligned}
\widehat H_{N,m}\ge{}&
 cH_{\rm ch}+\gamma_BN_0+\gamma_Fr\mathsf n_{\rm ex}
+M_m(B)+\frac{Nm^2}{2}|\mathsf S(B)z|^2
-\mathcal R_{\rm ref}I,
\end{aligned}
}
\tag{27}
\]
\[
\boxed{
\mathcal R_{\rm ref}
=\mathcal R_{\rm slow}
+\left[\rho+
\frac{622080\kappa^2\theta_F}{1-\theta_F}
+\frac{8\kappa^2\theta_F\theta_B C_{\rm sq}}{1-\theta_B}\right]
\frac{pq}{r^2}.
}
\tag{28}
\]

The coefficients `c`, `γ_B`, and `γ_F` are exactly (5) and (9). In particular, the fermionic dressing error does not acquire an extra factor `θ_B`: it was incurred before the second conjugation. The complete child kinetic, quartic, and slow Yukawa terms have the single coefficient `c`; both physical mass terms retain coefficient one, with the fast mass written in its transformed coordinates.

The transformed cap is exactly `rho_rc(S(B)z)≤L/sqrt(r)`. No assertion identifies it with a fixed cap on `z`. All form inequalities are proved there before zero extension or domain enlargement.

## Domain passage

The inequalities first hold on the actual compact smooth equivariant Dirichlet core, with arbitrary finite external factors. The source transformations are smooth unitary coordinate or finite-Fock maps on the ordered region and transport that core to its actual image. No change of physical support precedes the comparison.

For (18), the retained child form, charged frozen annihilation form, fast fermion excitation, and masses are nonnegative. The box bounds `Δ_curl` at every fixed parameter set and rank. Adding (19) and that bounded defect bounds all retained forms by the physical form norm. Applying the core estimate to differences of an approximating sequence and using closability therefore extends (18) to the actual Dirichlet closure.

The same argument applies to (27), because `c>0`, `γ_B>0`, and `γ_F>0`. The completed dressing sources give the needed joint form closures on the transported domain; their estimates also control the derivative errors without a separate bare kinetic bound. No boundary regularity or product-domain hypothesis is required for this passage.

## Exact residual heat comparison

Fix a finite-dimensional unitary representation `R` of `SU(N)` and let `Z_{Ω,R}(β)` be the actual external multiplicity heat trace on the invariant Dirichlet region under discussion. For an irreducible representation this trace omits the physical isotypic factor `dim R`, as in the earlier charged heat theorem.

Choose any product of invariant canonical child Dirichlet domains containing the internal-coordinate projection of the actual region. The full child spaces are always an allowed choice. Extend the transformed sections by zero into that product, the full relative-center space, and the complete fast reference fiber. The comparator is defined canonically on this larger space; the physical chart or squeeze need not extend outside the original region.

For the tensor comparator, discard the nonnegative transformed fast mass in (27). Split the block mass into child and relative-center terms. On each child,

\[
cH_i+M_m^{(i)}\ge cH_{i,m},
\tag{29}
\]

where the original mass `m` is used after discarding exactly `(1−c)M_m^{(i)}≥0`. Retain the complete center expression `cT_C+M_m(C)`. Its nine oscillator frequencies are `m sqrt(c)`, and its relative-center fermion multiplicity is 256. Thus no change of mass is hidden in the child inverse-temperature statement below. Without discarding that child mass surplus, the exact rescaled child mass would be `m/sqrt(c)`.

Decompose the complete two-child space into residual central-trivial types,

\[
\mathcal I=\bigoplus_{\lambda\in\widehat H_0}
 V_\lambda\otimes\mathcal M_\lambda,
\qquad
Z_\lambda(u)=\operatorname{Tr}_{\mathcal M_\lambda}e^{-u h_\lambda},
\]
\[
\mathcal F_{\rm ref}
=\bigoplus_{n_b,n_f\ge0}\mathcal F_{n_b,n_f},
\tag{30}
\]

where the child operators have ambient coefficient `N` and mass `m`. The reference fermion occupation is bounded above by `16pq`, but the infinite sum convention is harmless because the other spaces are zero. Define the exact invariant multiplicity trace

\[
\mathcal Z_R^H(u,s_b,s_f)
=\sum_\lambda Z_\lambda(u)
\sum_{n_b,n_f\ge0}e^{-s_bn_b-s_fn_f}
\dim\operatorname{Inv}_H
(V_R^*|_H\otimes V_\lambda\otimes\mathcal F_{n_b,n_f}).
\tag{31}
\]

Both reference vacua are residual trivial. The unitary dressings preserve the physical residual action, so restriction to these invariant multiplicities is exact. Min--max, zero extension, and the product trace give the actual local heat bound

\[
\boxed{
Z_{\Omega,R}(\beta)
\le e^{\beta\mathcal R_{\rm ref}}
\frac{256}{[2\sinh(\beta m\sqrt c/2)]^9}
\mathcal Z_R^H(\beta c,\beta r\gamma_B,\beta r\gamma_F),
\qquad \beta,m>0.
}
\tag{32}
\]

Unlike the earlier live-square statement, the operator on the right of (27) now has only canonical child derivatives and a fixed fast occupation grading. No projected Golden--Thompson step with a moving Gaussian vacuum is needed.

If the child multiplicity traces satisfy envelopes

\[
Z_{i,\lambda_i}^{(N),m}(\beta c)
\le(\dim V_{\lambda_i})B_i(\beta c)
\quad\text{for every occurring type},
\tag{33}
\]

then the ordinary irreducible dimension identity applied degree by degree gives

\[
\boxed{
\frac{Z_{\Omega,R}(\beta)}{\dim R}
\le e^{\beta\mathcal R_{\rm ref}}
\frac{256}{[2\sinh(\beta m\sqrt c/2)]^9}
\left[\frac{1+e^{-\beta r\gamma_F}}
{1-e^{-\beta r\gamma_B}}\right]^{16pq}
B_p(\beta c)B_q(\beta c).
}
\tag{34}
\]

For a rank-one child take its envelope to be one. Equation (33) is an envelope over complete multiplicity sectors, not a replacement by child-singlet traces. The fixed finite-dimensional external representation affects only the exact invariant multiplicities and the final factor `dim R`; none of the geometric, derivative, or scalar constants depends on its highest weight.

## Near-unit choice

Under the rank-independent small-transverse version (8), fix the geometric constants and choose `η=1/2` and `θ_F=θ_B=1−r^{-1/2}` for sufficiently large `r>1`. If `δ≤1/2` and `r^{5/2}≥4β_* sqrt(g)`, the explicit coefficients satisfy

\[
c\ge1-\frac2{\sqrt r}-\frac{4L}{r^{3/2}},\qquad
\gamma_B\ge\frac1{4\sqrt g},\qquad
\gamma_F=\frac12,\qquad
\frac{\mathcal R_{\rm ref}}{N^2}\le\frac{C(a,b,L,\rho)}{\sqrt r}.
\tag{35}
\]

For the bosonic inequality, the subtraction in (9) is at most `β_*/r^{5/2}≤1/(4sqrt(g))`, while `κ≥1/2`. For the scalar bound, both coherent dressing losses are at most a constant times `pq/r^{3/2}`; (19), `pq≤N²/4`, and `Nq≤2pq` control the remaining terms. Thus complete child coefficients can tend to one while the scalar cost per ambient degree of freedom tends to zero and both fast reference gaps grow linearly in `r`. Equation (35) remains a local statement on the specified domains.

## Scope

Equations (18) and (27)--(34) are actual local form and heat comparisons for the physical Hamiltonian and all fast states. The derivative-decoupling repair keeps complete children but weakens the inverse-gap remainder to `O(N²/√r)`. This cost is explicit and cannot be reported as the `O(pq/r²)` coherent allowance still sought on broader domains.

The general-box version (7) requires a separation condition depending on `q`. The small-transverse version (8) removes that rank dependence while retaining arbitrary fixed axial width `a`; its small-transverse condition, cross cap, curvature restriction, and spectral box remain actual hypotheses. No global cover, accumulated localization estimate, or uniform child-envelope recursion is supplied here. The full prescribed thermal limits and low-temperature coefficient remain unproved.
