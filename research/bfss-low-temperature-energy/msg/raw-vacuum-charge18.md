# Raw Gaussian vacuum and residual charge

This independent check verifies an actual positive axial Gaussian family from [the ordered live comparison](../work/ordered-live-curl-comparison.md), rather than an arbitrary matrix-potential example. Its combined residual invariant vacuum has a reduced slow density with strictly positive weight in every integer-spin sector. Therefore a partial trace taken in the raw fixed cross-coordinate tensor product cannot assign all nontrivial slow representations a vanishing reference fast-excitation weight. The effect is independent of the overall separation scale. It persists for a sufficiently large but fixed Dirichlet row/column cap, with the cap ground energy retained explicitly.

This is a statement about a scalar positive-curl oscillator comparison family and its residual projection. It is not a heat bound or counterexample for the complete live BFSS Hamiltonian. In particular, it does not include the live angular square, the slow supersquare, or a fermion vacuum overlap. Those distinctions are kept below. The full [entry](../ENTRY.md) and [problem](../input/problem.md) remain the task specification.

## Actual background

Set `p=2`, `q=1`, `N=3`, and fix `R>0`, `τ>0`. For `n∈S²`, let

\[
P_n=\frac{I+n\cdot\sigma}{2},\qquad
B_1^+=\frac R3I_2,\qquad B_1^-=-\frac{2R}3,
\]
\[
B_2^+=\tau R P_n-\frac{\tau R}3I_2,
\qquad B_2^-=-\frac{\tau R}3,
\qquad B_j^\pm=0\quad(j\ge3).
\tag{1}
\]

Each full block-diagonal matrix is traceless. The rectangular difference operators are exactly

\[
e=RI_2,\qquad D_2=\tau R P_n,\qquad D_j=0\quad(j\ge3).
\tag{2}
\]

All differences commute, and the curl curvature defect is zero. To put the entire orbit strictly inside a spectral box with constants `a>1,b>0`, choose a fixed `κ∈(1,a)`, set the lower gap `r₀=R/κ`, and choose `0<τ<b/κ`. Then `r₀I<e<ar₀I` and `||D||<br₀` uniformly in `n`. No limit `τ→0` is required.

Write `w=√(1+τ²)`. The actual curl and oblique metric are block diagonal in the eight transverse spatial slots:

\[
K_{22}=R^2I_2,\qquad G_{22}=I_2+\tau^2P_n,
\]
\[
K_{jj}=R^2(I_2+\tau^2P_n),\qquad G_{jj}=I_2
\quad(j=3,\ldots,9).
\tag{3}
\]

Thus the positive Riccati solution `AGA=K` is

\[
A_{22}=R[I_2+(w^{-1}-1)P_n],\qquad
A_{jj}=R[I_2+(w-1)P_n]\quad(j=3,\ldots,9).
\tag{4}
\]

Every frequency block `Ω_jj` has eigenvalues `Rw,R`. In particular, the complete real oscillator gap above its simple Gaussian ground state is `R`.

## Gaussian overlap

Use the fixed fast space `F=L²(C¹⁶,dZ)` with eight complex color doublets. The physical real coordinates are `√2 Re Z` and `√2 Im Z`; the constant measure conversion does not affect normalized overlaps. In complex measure, the normalized positive Gaussian of the full precision `A(n)` is

\[
v(n;Z)=\left(\frac{2N}{\pi}\right)^8
\det_{\mathbb C}A(n)^{1/2}
\exp[-N Z^*A(n)Z].
\tag{5}
\]

This is the normalization in [the ordered Gaussian source](../work/ordered-gaussian-fisher.md). For any two positive complex precisions `A,B` of equal size,

\[
\langle v_B,v_A\rangle
=\frac{\sqrt{\det A\det B}}{\det[(A+B)/2]}.
\tag{6}
\]

The factor `N` and a common scale `R` cancel. For one color doublet, write `A_c(n)=I+(c−1)P_n` and `x=n·n′`. Then

\[
\det A_c(n)=c,
\qquad
\det\frac{A_c(n)+A_c(n')}{2}
=\frac{(c+1)^2}{4}
\left[1-\left(\frac{c-1}{c+1}\right)^2\frac{1+x}{2}\right].
\tag{7}
\]

The choices `c=w` and `c=w⁻¹` have the same value of the square in brackets. There is one reciprocal slot and seven direct slots, so

\[
\boxed{
\langle v(n'),v(n)\rangle=K(n\cdot n'),\qquad
K(x)=\left[\frac{1-\chi}{1-\chi(1+x)/2}\right]^8,
\qquad
\chi=\left(\frac{w-1}{w+1}\right)^2.
}
\tag{8}
\]

Here `0<χ<1`, and `K(1)=1`. The exponent is exactly eight, not four or sixteen: each complex two-dimensional color slot contributes one determinant ratio in (6).

## Combined invariant projection

Let `S=L²(S²,dn)`, with normalized measure `dn=dΩ/(4π)`. The residual `SU(2)` acts on the background by `P_n↦gP_ng⁻¹` and on all cross doublets by `Z_j↦gZ_j`. With the fast pullback action `(U_F(g)h)(Z)=h(g⁻¹Z)`, equation (5) satisfies

\[
U_F(g)v(n)=v(g\cdot n).
\tag{9}
\]

The residual central `U(1)` acts by a common phase on the cross doublets, under which every Gaussian is invariant. The `SU(2)` center sends `Z↦−Z` and fixes `n`; the Gaussian is even, so it creates no sign obstruction. All slow representations here have integer spin and trivial residual central charge.

Let `P` be the combined residual invariant projection on `S⊗F`, and let `P₀` be multiplication by `|v(n)⟩⟨v(n)|`. The map

\[
(Jf)(n)=f(n)v(n)
\tag{10}
\]

is an isometry and an intertwiner from the scalar slow action to the combined action. Hence `P₀=JJ*` commutes with `P`. Since the only invariant scalar functions on the transitive orbit `S²` are constants,

\[
PP_0=J|1\rangle\langle1|J^*=|\Psi\rangle\langle\Psi|,
\qquad \Psi(n)=v(n),\qquad\|\Psi\|=1.
\tag{11}
\]

This is a single **combined invariant** vacuum, but it is not a product of a fixed fast vector and a constant slow function in the raw tensor product.

Taking its fast partial trace gives a positive trace-one operator on `S`:

\[
R_0=\operatorname{Tr}_F(PP_0),\qquad
(R_0f)(n)=\int_{S^2}K(n\cdot n')f(n')\,dn'.
\tag{12}
\]

On the spin-`ℓ` spherical-harmonic space, of dimension `2ℓ+1`, its scalar eigenvalue is

\[
c_\ell=\frac12\int_{-1}^1K(x)P_\ell(x)\,dx,
\qquad
\sum_{\ell\ge0}(2\ell+1)c_\ell=1.
\tag{13}
\]

In fact `c_ℓ>0` for every integer `ℓ≥0`. Rodrigues' formula and `ℓ` integrations by parts give

\[
c_\ell=
\frac{1}{2^{\ell+1}\ell!}
\int_{-1}^1K^{(\ell)}(x)(1-x^2)^\ell\,dx>0,
\tag{14}
\]

because every derivative of the function in (8) is positive. In particular,

\[
c_1=\frac12\int_{-1}^1xK(x)\,dx>0,
\qquad
c_1=\frac{4\chi}{3}+O(\chi^2)
=\frac{\tau^4}{12}+O(\tau^6).
\tag{15}
\]

Thus the nontrivial slow weight can be small in a narrow-shear limit, but it is strictly positive for every fixed nonzero `τ`. All these quantities are independent of `R`.

## Actual frozen-family heat statement

Let

\[
h_R(n)=H_{\rm osc}(n)-E_{\rm B},\qquad
\mathsf L_R=\int_{S^2}^{\oplus}h_R(n)\,dn.
\tag{16}
\]

The oscillator uses the actual scalar matrices in (3), with physical kinetic coefficient `G/(2N)` and potential coefficient `NK/2`. Its subtracted zero point is independent of `n`, and `h_R(n)≥0` has the simple ground projection `P₀(n)` and gap `R`. This is an actual self-adjoint direct-integral operator; it contains no derivatives in `n`.

The combined projection commutes with `L_R`. The invariant Hilbert space can be identified with the stabilizer-invariant fast space at a fixed north-pole background. The projected heat trace is consequently bounded by the ordinary fast oscillator trace and is finite. Its positive fast partial trace

\[
R_\beta^{(R)}=\operatorname{Tr}_F(Pe^{-\beta\mathsf L_R})
\]

is well defined and satisfies

\[
\boxed{\quad R_\beta^{(R)}\ge R_0.\quad}
\tag{17}
\]

This follows from `e^{−βL_R}≥P₀`, commutation with `P`, and positivity of the partial trace. The projected heat and its partial trace converge in trace norm to (11) and (12) as `βR→∞` with `τ` fixed.

Suppose a proposed raw-coordinate comparison had a representation bound

\[
R_\beta^{(R)}\le
e^{\beta o(R)}\sum_{\ell\ge0}
\frac{w_\ell(\beta R)}{2\ell+1}\mathsf P_\ell,
\tag{18}
\]

where the reference fast vacuum is trivial and each nontrivial reference multiplicity weight decays exponentially at some positive `R`-scale. Then (17) restricted to spin one requires

\[
c_1\le e^{\beta o(R)}\frac{w_1(\beta R)}3,
\]

which is impossible as `R→∞` at fixed `β>0`. The allowed factor `exp[β O(pq/r₀²)]` is of this negligible size for the present fixed ranks and fixed ratio `R/r₀=κ`. A fixed positive prefactor does not repair the vanishing charged weight either.

The contradiction concerns the raw partial trace, not the validity of a form comparison retaining the complete child operator. A block-dependent squeeze can make the fast vacuum a fixed residual-trivial reference vector, but that transformation also changes the slow derivative. Dropping its derivative cost and keeping the old partial trace are different operations.

## Fixed Dirichlet cap

For `q=1`, the column cap is `Σ_{j=2}^9|Z_j|²<ℒ²/R`. It implies the row cap, because the largest eigenvalue of the positive matrix `ΣZ_jZ_j*` is at most its trace. Thus the simultaneous cap is exactly the fixed ball

\[
\mathcal B_{\mathcal L,R}
=\left\{Z:\sum_{j=2}^9|Z_j|^2<\frac{\mathcal L^2}{R}\right\}.
\tag{19}
\]

For the original lower gap `r₀=R/κ` and cap parameter `L`, this is the required cap after setting `ℒ=√κ L`. The domain is preserved by the residual action and does not depend on `n`.

Let `h_R^{D,ℒ}(n)=H_osc^{D,ℒ}(n)−E_B`. Uniform ellipticity and the scalar real potential on this connected ball give a simple positive Dirichlet ground state `v_ℒ(n)`. It can be chosen positive and normalized, so the family is equivariant without a phase ambiguity. Scaling `Z↦√R Z` and rotating `n` show that its ground energy has the form

\[
\min\operatorname{spec}h_R^{D,\mathcal L}(n)=R\epsilon_{\mathcal L},
\qquad \epsilon_{\mathcal L}>0,
\tag{20}
\]

where `ε_ℒ` is independent of both `R` and `n`. There is no literal zero mode on this finite Dirichlet cap.

The existing [bounded-shear cutoff estimate](../work/bounded-shear-gaussian-cap.md), equations (9) and (19), with `N=3`, `s=8`, `g=w²`, inner radius `ℒ/2`, and outer radius `ℒ`, gives

\[
0<\epsilon_{\mathcal L}
\le\frac{w^2}{3\mathcal L^2}
\frac{\delta_{\mathcal L}}{1-\delta_{\mathcal L}},\qquad
\delta_{\mathcal L}
=2\exp\left[-3\left(\frac{\mathcal L^2}{8w}-16\log9\right)\right],
\tag{21}
\]

whenever `δ_ℒ<1`. In particular `ε_ℒ→0` exponentially as `ℒ→∞`.

Extend `v_ℒ(n)` by zero to the full fast space. The full oscillator gap `R` then gives

\[
1-|\langle v_\mathcal L(n),v(n)\rangle|^2\le\epsilon_\mathcal L,
\qquad
\|v_\mathcal L(n)-v(n)\|\le\sqrt{2\epsilon_\mathcal L}.
\tag{22}
\]

The positive phases have been used, and the estimate is uniform on the orbit. Let `K_ℒ(n·n′)=⟨v_ℒ(n′),v_ℒ(n)⟩` and let `c_{1,ℒ}` be its spin-one eigenvalue. Equations (8), (13), and (22) imply

\[
\|K_\mathcal L-K\|_\infty\le2\sqrt{2\epsilon_\mathcal L},
\qquad
|c_{1,\mathcal L}-c_1|\le\sqrt{2\epsilon_\mathcal L}.
\tag{23}
\]

For any proposed strictly positive reference charged rate `ν`, choose a sufficiently large **fixed** cap such that

\[
\epsilon_\mathcal L<\min\{\nu,c_1^2/8\}.
\tag{24}
\]

Then `c_{1,ℒ}>c₁/2`. Repeating the equivariant ground-family projection argument gives, on spin one,

\[
\operatorname{Tr}_{F_\mathcal L}
\left(Pe^{-\beta\mathsf L_R^{D,\mathcal L}}\right)
\ge c_{1,\mathcal L}e^{-\beta R\epsilon_\mathcal L}I_{\mathrm{spin}\,1}.
\tag{25}
\]

Consequently a proposed charged upper weight `O(e^{−βνR})`, even multiplied by `e^{βo(R)}`, cannot bound (25) as `R→∞` at fixed `β`. The ratio grows at least like a positive constant times `exp[βR(ν−ε_ℒ)−βo(R)]`.

This finite-cap statement retains the Dirichlet ground energy. It applies to the raw scalar positive-curl comparison family. It does not discard a physical charge or orbital term from the complete ambient Hamiltonian and then call the result an ambient heat counterexample.

## Angular cost and open-domain scope

There is a direct scale check on the full-fiber family. Differentiating (8) at coincidence gives

\[
\langle\Psi,-\Delta_{S^2}\Psi\rangle
=\sum_{\ell\ge0}(2\ell+1)\ell(\ell+1)c_\ell
=2K'(1)=\frac{8\chi}{1-\chi}.
\tag{26}
\]

In the physical block coordinates (1), the induced orbit metric is

\[
\operatorname{Tr}(dB_2^+)^2
=\frac{(\tau R)^2}{2}|dn|^2.
\]

Thus the angular component of the flat child kinetic form, with coefficient `1/(2N)`, has expectation

\[
\frac{8\chi}{N\tau^2R^2(1-\chi)}
\tag{27}
\]

in this normalized orbit state. This is an `R⁻²` derivative cost, compatible with the scale of a controlled squeeze comparison. Equation (27) is a calculation for the angular kinetic component on the orbit; it does not construct a normalizable state in all unconstrained block directions or account for their boundary conditions.

The orbit itself has lower dimension than a full open block-coordinate domain. It is a valid kinematic test of a purported fiberwise or orbitwise partial-trace lemma. The nonzero charge content is also stable under small generic background perturbations: `A(B)` and the normalized Gaussian depend continuously on `B`, and the fixed fast spin-one projection of `v(B)` has nonzero norm at (1). At the model orbit that squared norm equals `3c₁`; by continuity it remains positive in a neighborhood. Disintegrating an invariant open-domain measure into residual orbits retains these nonzero orbitwise components. This explains why the effect is not caused by choosing a single measure-zero point. It does not replace the domain analysis needed for an actual live heat theorem.

Finally, this calculation uses the complete bosonic fast space. Adding a moving fermionic ground factor requires its own equivariance and overlap calculation. Quotienting the gauge orbit before tracing, or applying a slow-dependent fiber trivialization, changes the partial-trace operation. Neither may be substituted silently into (12), (17), or (25).

## Independent check

An independent branch verified the complex determinant normalization, the reciprocal/direct-slot exponent eight, equivariance including the `SU(2)` center, the normalized spherical-harmonic eigenvalues, positivity of every `c_ℓ`, and the expansion `c₁=τ⁴/12+O(τ⁶)`. A second targeted check verified the finite-cap bound (21), the gap and zero-extension argument, both constants in (23), the rate comparison (24)–(25), the cap conversion, and the uncapped angular-cost constants (26)–(27). No numerical approximation is used in these statements.

The finite-cap extension (C1)–(C5) in [the main direct-heat report](live-direct-heat18.md#finite-cap-extension) was also checked against this derivation. Its constants agree after `Λ=ℒ`, `g=w²`, and `c=κ`. Taking its explicit upper bound `bar ε_Λ<min(ν/2,c₁²/8)` supplies both strict choices used there. In the charged reference estimate, `νR` must be an actual lower excitation rate for the relevant nontrivial representation; a trivial reference vacuum alone specifies positivity of that rate, not an arbitrary numerical value for it.
