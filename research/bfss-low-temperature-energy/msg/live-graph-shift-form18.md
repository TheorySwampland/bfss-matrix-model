# Graph leakage translation and complete form

## Scope

This note gives an exact unitary transport of the fixed-graph leakage-retaining reference in [the frozen graph source](../work/sparse-root-graph-form.md), followed by two valid form comparisons. It addresses [the shift task](live-graph-shift-task18.md). The shift removes the component of the slow leakage that lies in the diagonal curl range. The transformed reference retains an interacting potential, the full Clifford space, a derivative connection, and the paired half-Yukawa term. No heat theorem or physical moving chart is asserted.

The complete entry and problem were read during this task sequence. The graph projection, its earlier review, and all canonical sources remain unchanged. All derivatives below are physical real Hilbert derivatives for the Hilbert–Schmidt metric, including the traceless constraint on the diagonal variables.

## Root shift and metric

Write `B=D+A∈S`, `Y∈F`, and let `L=FC_BB=F(−i[A,A])`. For an ordered fast pair `ij`, put `d=d_i−d_j∈R⁹`, and assume `|d|≥r>0` on the domain under consideration. Two-form norms use the sum over `I<J`. Define

\[
s_{ij}=i\frac{\iota_dL_{ij}}{|d|^2},
\qquad
P_d^{\wedge}L_{ij}=\frac{d\wedge\iota_dL_{ij}}{|d|^2},
\qquad
L_{\perp,ij}=(1-P_d^{\wedge})L_{ij}.
\tag{1}
\]

Here `(ι_d L)_J=Σ_I d_I L_IJ`, with the antisymmetric extension of `L`. The operator `P_d^∧` is the orthogonal projection onto the range of `v↦d∧v`. Contraction twice by `d` vanishes, and Hermiticity gives

\[
d\cdot s_{ij}=0,
\qquad s_{ji}=\overline{s_{ij}},
\qquad
(C_{Ds})_{ij}=-i\,d\wedge s_{ij}=P_d^{\wedge}L_{ij}.
\tag{2}
\]

The positive sign in `s` is therefore necessary for the convention `Z=Y+s`. With this convention,

\[
C_{DY}+L=C_{DZ}+L_\perp,
\qquad
\|C_{DY}+L\|_{\rm HS}^2
=\|C_{DZ}\|_{\rm HS}^2+\|L_\perp\|_{\rm HS}^2.
\tag{3}
\]

Equation (3) concerns only the diagonal curl and leakage. The additional curl involving `A` is retained below. There is no hidden root normalization: for a Hermitian tuple supported on one unordered pair, the Hilbert–Schmidt norm squared is `2Σ_I |s_I,ij|²`; the same factor two occurs for its Hermitian two-form output. Thus (1)–(3) use precisely the real root metric of the frozen source.

## Triangular unitary

Let `Ω` be a fixed open domain inside the positive-gap region, and set

\[
\widehat\Omega=\{(B,Z):(B,Z-s(B))\in\Omega\},
\qquad
(Uf)(B,Z)=f(B,Z-s(B)).
\tag{4}
\]

The coordinate Jacobian is triangular with unit diagonal, so `U:L²(Ω)⊗ℱ→L²(Ω̂)⊗ℱ` is unitary and acts as the identity on the entire Clifford factor `ℱ`. Let `J(B)=d_Bs(B):S⁹→F⁹`. With `P=−i∂` in physical orthonormal real coordinates,

\[
UP_YU^*=P_Z,
\qquad
UP_BU^*=P_B+J(B)^*P_Z.
\tag{5}
\]

The sign in (5) is positive. For example, differentiating `f(B,Z−s(B))` at fixed `Z` gives `∂_B(Uf)=U∂_Bf−J^*U∂_Yf`. No determinant factor or fermion rotation is present. The coefficients of `J` depend only on `B`, so `J^*P_Z` is symmetric on the compact smooth core. The covariant momenta in (5) commute: mixed second derivatives of `s` cancel, and `P_Z` commutes with `J`. Their squares must nevertheless be understood with their full operator ordering; expanding them as constant coefficients would omit derivatives of `J`.

In particular the transported kinetic form is exactly

\[
\widehat T[f]
=\frac1{2N}\left(
\|(P_B+J^*P_Z)f\|^2+\|P_Zf\|^2
\right).
\tag{6}
\]

The compact smooth cores and the Dirichlet closures of the transported supercharge tuple correspond under `U`. A variable graph or a gauge quotient would require a separate chart construction and is not included in this assertion.

## Exact surviving reference

For distinct tuple labels define the mixed curl

\[
C_{UV,IJ}=-i([U_I,V_J]+[V_I,U_J]),
\qquad
C_{UU,IJ}=-i[U_I,U_J].
\tag{7}
\]

Thus the mixed convention is twice the pure convention when the two arguments coincide. Let `C_r=S(C_BB+C_YY)+F C_BY+L` be the retained tensor of the frozen source. Substitution of `Y=Z−s(B)` gives the exact output channels

\[
\boxed{
\begin{aligned}
\widehat C_{{\rm r},S}
&=S C_{BB}+S C_{ZZ}-S C_{Zs}+S C_{ss},\\
\widehat C_{{\rm r},F}
&=C_{DZ}+L_\perp+F C_{AZ}-F C_{As}.
\end{aligned}}
\tag{8}
\]

Every term in (8) is retained. In particular, `F C_AZ` is an interacting fast curl, `−F C_As` is a residual source, and the slow-output quadratic term in `Z` survives. Orthogonality in (3) does not make the full square of the second line a sum of a diagonal oscillator and a nonnegative remainder: the terms involving `A` have cross terms with both displayed channels.

Let `s` also label an orthonormal slow coordinate, with spatial index `I_s` and color index `a_s`, and let `u` label an orthonormal fast coordinate. Write

\[
c_{\alpha s}=\sum_\beta\Gamma^{I_s}_{\alpha\beta}\psi_\beta^{a_s},
\qquad
E_\alpha=\frac1{\sqrt N}\sum_{s,u}c_{\alpha s}J_{us}P_{Z,u},
\qquad
\widehat W_\alpha
=\sqrt N\sum_{I<J,a,\beta}
\widehat C_{{\rm r},IJ}^{a}\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a.
\tag{9}
\]

Use `K_B,K_Z` with the original complete Clifford coefficients and the corresponding flat coordinate momenta. Then

\[
\boxed{
\widehat Q_{{\rm r},\alpha}:=UQ_{{\rm r},\alpha}U^*
=K_{B,\alpha}+K_{Z,\alpha}+E_\alpha+\widehat W_\alpha,
\qquad
\widehat H_{\rm r}=\frac1{16}\sum_\alpha\widehat Q_{{\rm r},\alpha}^2\ge0.
}
\tag{10}
\]

Its exact scalar and Clifford form is

\[
\boxed{
\widehat H_{\rm r}
=\widehat T
+\frac N2\sum_{I<J}\left(
\|\widehat C_{{\rm r},S,IJ}\|_{\rm HS}^2
+\|\widehat C_{{\rm r},F,IJ}\|_{\rm HS}^2\right)
+F_{\rm e}(B,Z-s(B))+\frac12F_{SF}(B).
}
\tag{11}
\]

The notation `F_e(B,Y)` means the even-tensor Yukawa of the frozen source evaluated on `X=B+Y`. Conjugation simply substitutes `Y=Z−s(B)` in this multiplication operator. The paired half-Yukawa coefficient is unchanged. There is no separate derivative correction to add to (11), because the kinetic connection and transported supercharge already encode the coordinate change.

The physical mass and the cap become exactly

\[
\widehat M_m=\frac{Nm^2}{2}\sum_I
\left(\|B_I\|_{\rm HS}^2+\|Z_I-s_I(B)\|_{\rm HS}^2\right),
\qquad
\sum_I(Z_I-s_I(B))^2\le\tau^2I.
\tag{12}
\]

Thus the fast cap is transported as a translated domain; it is not silently replaced by the same centered cap for `Z`. A proved bound on the shift can separately give a centered enlargement.

## Flat supercharge and chain-rule correction

One useful positive comparison reference keeps the same translated superpotential but uses flat momenta:

\[
Q_{0,\alpha}=K_{B,\alpha}+K_{Z,\alpha}+\widehat W_\alpha,
\qquad
H_0=\frac1{16}\sum_\alpha Q_{0,\alpha}^2\ge0.
\tag{13}
\]

Its Clifford multiplication term is not obtained by simply keeping the Yukawa in (11). Define

\[
F_{\rm conn}
=-\frac{i}{16\sqrt N}
\sum_{\alpha,s,u}c_{\alpha s}J_{us}\partial_{Z,u}\widehat W_\alpha
=-\frac i{16}\sum_{s,u,K<L,b,\beta,\gamma}
J_{us}(\partial_{Z,u}\widehat C_{{\rm r},KL}^{b})
(\Gamma^{I_s}\Gamma^{KL})_{\beta\gamma}
\psi_\beta^{a_s}\psi_\gamma^b.
\tag{14}
\]

The traced first-order term in `{E,Ŵ}` vanishes because `tr(Γ^IΓ^KL)=0`; (14) is the remaining multiplication term. There is no scalar normal-ordering term. In general `Γ^IΓ^KL` has both one-gamma and three-gamma parts; no Jacobi cancellation for this transformed flat reference is assumed. Directly,

\[
\boxed{
H_0=T_B+T_Z+\frac N2\|\widehat C_{\rm r}\|^2
+F_{\rm e}(B,Z-s)+\frac12F_{SF}(B)-F_{\rm conn},
}
\]
\[
\widehat H_{\rm r}
=H_0+(\widehat T-T_B-T_Z)+F_{\rm conn}.
\tag{15}
\]

Equivalently the new flat-reference chain-rule correction is `Ξ=−F_conn`, with the positive `+i/(16√N)` sign in the first expression of (14). The connection is an exact coordinate pullback, so the traced kinetic square has no extra Clifford curvature. Deleting the connection while retaining the uncorrected Yukawa would not give (13). Nor does `||J||=O(r⁻¹)` imply that `F_conn` is small: `∂_Z Ŵ` contains the large diagonal gap. For a variation of `A` at fixed `D`, the exact identity `C_D(δ_As)=P_D^∧(δ_A L)` shows that its leading product can remain of order `δ_A L`. Completing the bosonic square does not remove the paired fermionic effect.

The connection column has the exact scalar square

\[
T_J[f]:=\frac1{16}\sum_\alpha\|E_\alpha f\|^2
=\frac1{2N}\|J^*P_Zf\|^2.
\tag{16}
\]

Indeed, the fast derivatives commute with every coefficient `J_us`; their products are symmetric in the slow column indices. The Clifford anticommutator and the gamma trace then give precisely the factor `1/(2N)`.

For `0<θ<1`, completing the whole supercharge square gives the all-state form identity and inequality

\[
\widehat H_{\rm r}-\theta H_0+\frac\theta{1-\theta}T_J
=\frac{1-\theta}{16}\sum_\alpha
\left(Q_{0,\alpha}+\frac{E_\alpha}{1-\theta}\right)^2\ge0,
\]
\[
\boxed{\widehat H_{\rm r}\ge\theta H_0-\frac\theta{1-\theta}T_J.}
\tag{17}
\]

This comparison holds first on the transported compact smooth core and then on the common closed form domain where the displayed supercharge and kinetic terms are finite. It retains the complete positive flat supercharge reference, including its chain-rule correction. The negative term is an explicit weighted fast kinetic form, not a scalar error and not a proved oscillator loss for the interacting reference. Exact unitary transport of the graph domain of `Q_r` alone does not prove that its graph norm controls the bare fast momentum or that it equals the graph domain of `Q_0`; that stronger domain equivalence is not assumed.

## Independent kinetic loss

For `0<ε<1`, define `η=ε⁻¹−1`. Applying Young's inequality to (6) gives

\[
\widehat T\ge(1-\varepsilon)T_B+T_Z-\eta T_J.
\tag{18}
\]

Thus if `||J||≤ν` one obtains

\[
\widehat T\ge(1-\varepsilon)T_B+
\left(1-(\varepsilon^{-1}-1)\nu^2\right)T_Z.
\tag{19}
\]

Adding the unchanged potential and Yukawa of (11) to (18) is a valid lower form comparison. It does not assert that the resulting operator is positive or is a supercharge square. In particular (18) alone cannot replace the Yukawa of (11) by that of (13).

For `ν=O(r⁻¹)` and `ε=r⁻¹/²`, the slow kinetic loss is `O(r⁻¹/²)` and the uniform fast kinetic loss is `O(r⁻³/²)`. A lower gap `|d|≥r` alone does not turn the latter into a uniform `O(N²r⁻¹/²)` oscillator zero-point allowance, because the fast frequencies can be arbitrarily larger than `r`.

There is a suitable weighted version. Let `Ω_abs(B)` multiply every spatial component and both real root colors of the fast pair `ij` by `|d_ij|`. If a physical Hilbert derivative estimate establishes

\[
\|\Omega_{\rm abs}^{1/2}J\|^2\le\kappa_w^2,
\tag{20}
\]

then pointwise in `B` and hence as a form,

\[
T_J\le\kappa_w^2 T_{\Omega^{-1}},
\qquad
T_{\Omega^{-1}}[f]
=\frac1{2N}\langle P_Zf,\Omega_{\rm abs}^{-1}P_Zf\rangle.
\tag{21}
\]

Equations (17) and (18) may use (21) with their distinct coefficients `θ/(1−θ)` and `η`. A bound `κ_w²=O(r⁻¹)` therefore has the required frequency weight. The quantitative proof of (20), including graph constants, belongs to the separate derivative calculation; none is inferred here from the unweighted bound alone.

## Conditional oscillator accounting

The following calculation applies to the frozen diagonal oscillator only. It quantifies a possible allowance and does not establish that the interacting form (11) or (15) has that oscillator as a lower comparator.

Freeze `B`, let `n_F` be the number of unordered fast pairs, and use a kinetic loss `c κ_w²T_{Ω⁻¹}` for some `c≥0`. Its scalar kinetic coefficient on pair `ij` is

\[
b_{ij}=1-\frac{c\kappa_w^2}{|d_{ij}|},
\qquad
\delta_{\max}=\frac{c\kappa_w^2}{r}<1.
\tag{22}
\]

There are sixteen real transverse harmonic coordinates per unordered pair, each of frequency `|d_ij|` before the loss. The bosonic zero-point decrease, with the original diagonal Yukawa left at its original coefficient, is exactly

\[
\mathcal E_{\rm vac}
=8\sum_{ij\in F,\ i<j}|d_{ij}|(1-\sqrt{b_{ij}})
\le\frac{8c\kappa_w^2}{1+\sqrt{1-\delta_{\max}}}\,n_F
\le8c\kappa_w^2n_F.
\tag{23}
\]

Thus `κ_w²=O(r⁻¹)` and `c=O(r¹/²)` imply an `O(N²r⁻¹/²)` frozen oscillator allowance without an upper-gap bound. A common coefficient multiplying the whole oscillator and its fermionic partner preserves their cancellation; the relative additional kinetic loss is the part that must be counted in (23). The two real longitudinal coordinates per pair remain nonoscillatory. They have a positive kinetic coefficient under (22), but this does not replace the full Gauss reduction or control derivative effects of a moving transverse decomposition.

A sharper matrix form is also available. For a frozen positive semidefinite frequency matrix `Ω_osc`, a kinetic loss matrix `E≥0` with `δ=||E||<1` changes the bosonic ground energy by

\[
\mathcal E_{\rm vac}
=\frac12\operatorname{Tr}\left[
\Omega_{\rm osc}-\sqrt{\Omega_{\rm osc}(I-E)\Omega_{\rm osc}}
\right]
\le\frac{\operatorname{Tr}(\Omega_{\rm osc}E)}
{2(1+\sqrt{1-\delta})}.
\tag{24}
\]

For positive definite `Ω_osc`, integrate the trace-square-root derivative along `Ω_osc(I−tE)Ω_osc`. The inequality `Ω_osc(I−tE)Ω_osc≥(1−tδ)Ω_osc²` and operator monotonicity of the inverse square root give the stated bound. Positive semidefinite frequencies follow by a limiting argument. Formula (24) allows cross terms involving the longitudinal sector in a frozen oscillator matrix; it does not differentiate the moving oscillator basis. For `E=ηJJ*`, it shows directly why a weighted trace `Tr(Ω_osc JJ*)`, rather than only `||J||²`, controls the zero-point cost.

## Full Gauss transport and endpoint

The original physical generators transport by the same unitary. In the exact original ordering,

\[
\widehat G^a=f^{abc}\left(
\widehat x_I^b\widehat p_I^c-\frac i2\psi_\alpha^b\psi_\alpha^c
\right),
\qquad
\widehat x=(B,Z-s(B)),
\qquad
\widehat p=(P_B+J^*P_Z,P_Z).
\tag{25}
\]

No projected structure tensor replaces `f`, and no slow Gauss algebra or independent root constraint is introduced. Physical singlet vectors map to the common kernel of the exact transported generators. The fixed graph reference is not asserted to preserve this kernel; the preceding inequalities hold as full-space forms and hence on vectors in that domain.

The proved transport endpoint is (10)–(12), with the complete surviving operator (8) and (11). The proved positive-reference comparison is (17), with the explicit flat-reference correction (14)–(15). The kinetic comparison (18) is separately valid. Weighted derivative estimates can make their fast kinetic allowances compatible with the conditional oscillator calculation (23) or (24). A complete heat argument still needs a comparator controlling the retained `A` curl, the slow-output quadratic term, the residual leakage, all Clifford terms, and the original physical Gauss domain. The fixed-coordinate translation supplies none of the moving-chart or cover construction by itself.

## Massive domain extension

For fixed `N` and `m>0`, the complete comparison with the original physical Hamiltonian does extend to its actual massive Dirichlet form closure on the capped domain. The completed [operator audit](../work/operator-audit.md) gives `H_N,m≥T+Nm²|X|²/4−32(N²−1)/m²`. After transport, its kinetic term is (6), which controls `T_Z`. Thus the massive physical graph norm controls `T_J≤ν²T_Z`. The frozen graph comparison controls `H_r` by the massive physical form plus its finite capped scalar allowance. Finally `Q_0=UQ_rU*−E` controls the flat-supercharge graph norm by these two bounds. Each term of the combined physical comparison therefore extends from the core along the massive physical Dirichlet closure. Its weighted kinetic penalty is finite because `Ω_abs⁻¹≤r⁻¹I`.

This extension uses the original massive physical form, not an unsupported equivalence between the two standalone reference graph norms. The domain-control constants may diverge as `m↓0`; no uniform massless domain conclusion is asserted.

## Independent check

An independent checker confirmed the root-shift sign, its Hermiticity, the physical metric normalization, the unitary orientation, both transformed momentum signs, both output channels in (8), the unchanged half-Yukawa and mass terms, and the Young coefficient `ε⁻¹−1`. The checker separately derived (14)–(17), including the possible three-gamma component and absence of a scalar normal-ordering term. A second check of the oscillator issue established that an unweighted derivative bound and a lower gap are insufficient; the matrix weighted estimate (24) was derived independently. A complete reread of all 25 numbered equations passed, including the sixteen transverse real modes per unordered root in (23), the noncommuting matrix case of (24), and the original Gauss ordering in (25).
