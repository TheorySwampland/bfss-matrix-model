# Physical Gauss closure and coherent graph form

## Result and scope

This note addresses [the physical closure task](live-graph-physical-closure-task18.md), after reading the complete [entry](../ENTRY.md) and [problem](../input/problem.md). The committed [physical slice](../work/sparse-root-graph-slice.md), graph form, graph shift, and frozen heat theorem remain fixed.

Two new conclusions are proved. First, the full physical Gauss law gives an exact ordered formula for the fast longitudinal momentum, including its slow and normal momentum terms. Its charge-only part has an `O(N²/r²)` kinetic allowance on the complete fermion module, and this allowance can be extracted without reducing the normal fast kinetic coefficient. Second, Haar localization of the invariant full-supercharge density gives an actual coherent comparison with a positive reduced graph form. This comparison transports the graph with its color frame and includes the full Gauss correction, normal connection, translation, and density terms.

The positive reduced graph form is not yet identified with the accepted frozen interacting fiber operator plus a controlled base form. Its remaining first-order Gauss term is displayed explicitly. No finite physical heat estimate is inferred from the comparison alone.

## Physical coordinate and ordered Gauss solve

Use the actual injective chart, invariant domain, and exact isometry from the committed slice theorem. A physical singlet is represented by `f(B,Y)` in the weighted space

\[
\mathscr H_W=L^2(\mathcal Q_+,W(B,Y)\,dB\,dy;\mathcal F),
\qquad
\Psi(\operatorname{Ad}_{e^{iK}}(B+Y))=R_{\mathcal F}(e^{iK})f(B,Y).
\tag{1}
\]

Its closed image is denoted `mathcal M`. Throughout this note, `r>0` and `tau` are uniform bounds on the actual variables in the slice domain: every fast gap satisfies `omega_ij≥r`, the physical Gram cap is `rho(Y)≤tau`, and the slow vertex cap is `s_i^A≤sigma²`. They are not reference-center bounds. The complete cocycle and all stabilizer conditions are imposed on the image. The normal derivative is vertical in `Y`; the slow derivative `nabla_B^nor` is horizontal for the moving normal bundle. Set

\[
\pi_B=-i\nabla_B^{\rm nor},\qquad \pi_Y=-i\nabla_Y.
\tag{2}
\]

At the slice center `K=0`, let `p=PΨ|_{B+Y}` denote the complete ambient momentum vector, decomposed orthogonally into slow, fast normal, and fast longitudinal components. This notation initially means the action on a smooth physical core state, not separate self-adjoint operators on the reduced space.

For every Hermitian color generator `k`, define the full real orbit map `O_Xk=i[k,X]`. In the following definitions of `R_D` and `M`, restrict its input to the fast color space. Let `Omega` act on each of its two real fast root colors by `omega_ij`, and write

\[
R_D=O_D\Omega^{-1},\qquad
M=O_{A+Y}\Omega^{-1},\qquad
C=\Pi_{\rm diag}M,\qquad
M_S=P_SM,\quad M_N=P_{\rm nor}M,
\]
\[
V=I+R_D^*M-C^*C.
\tag{3}
\]

Here `P_S` acts on all nine slow tuple components, whereas `Pi_diag` keeps only the diagonal components. The map `R_D` is an isometry onto the fast longitudinal space. The physical normal slope from the slice theorem satisfies `L_Y^*R_D=C`; the diagonal output of `O_A` vanishes. The same `V` is the normalized Schur matrix in the zero-angle Jacobian.

For later explicit estimates put

\[
a=\frac{2(\sqrt\Delta\,\sigma+\tau)}r,
\qquad c=\frac{2\tau}r,
\qquad v=1-a-c^2>0.
\tag{4}
\]

The tuple commutator estimate `||O_U||≤2rho(U)`, the sparse cap `rho(A)≤sqrt(Delta)sigma`, and the Gram cap give `||M||≤a`, `||C||≤c`, and `||V⁻¹||≤v⁻¹`. No upper fast frequency is used.

Let `mathsf C_F=(C(t^u))_{u∈F}` be the vector of the original fermionic color charges. The full singlet relation is

\[
O_X^*p=\mathsf C\,f.
\tag{5}
\]

Its sign follows from `G(k)=iV_k+C(k)=−O_X(k)\cdot P+C(k)`. Using the fast components of this full relation does not posit a fast gauge algebra.

Write `p_L=R_D^*p`. Differentiation along the slice tangent gives `p_N=pi_Y f` and `pi_B f=p_S+C p_L`. Substituting into (5), after multiplying by `Omega⁻¹`, gives the exact result

\[
\boxed{
p_L=\mathcal L f,
\qquad
\mathcal L=V^{-*}
\left(\Omega^{-1}\mathsf C_F-M_S^*\pi_B-M_N^*\pi_Y\right),
}
\]
\[
\boxed{
p_S=\pi_Bf-C\mathcal Lf,
\qquad p_N=\pi_Yf,
\qquad p_{\rm long}=R_D\mathcal Lf.
}
\tag{6}
\]

Indeed the longitudinal coefficient is
`I+M^*R_D−M_S^*C=I+M^*R_D−C^*C=V^*`.
Every coefficient in (6) acts on the left of the derivative shown. In particular, `V^{-*}`, `Omega⁻¹`, and the momentum operators have not been commuted. Squaring means taking the norm of the full first-order expression; expanding its adjoint must retain all coefficient derivatives.

## Exact full-Fock charge allowance

The complete fermion space is the exterior Fock space of eight complex adjoint species. With
`a_s^b=(psi_{2s−1}^b+i psi_{2s}^b)/sqrt(2)`, the charges are

\[
C(t^a)=-if^{abc}\sum_{s=1}^{8}a_s^{b\dagger}a_s^c.
\]

In the normalization `Tr(t^at^b)=delta_ab`, their exact maximal quadratic Casimir is

\[
\boxed{
\left\|\sum_{a=1}^{N^2-1}C(t^a)^2\right\|
=24N(N^2-1).
}
\tag{7}
\]

For completeness, every weight of `Lambda(g_C)` lies below `2rho` in positive-root order: omit some positive-root weights and add some negative-root weights to the sum of all positive roots. Thus every dominant constituent highest weight of eight copies lies below `16rho`. The Casimir `(lambda,lambda+2rho)` increases in this order on dominant weights. The wedge of all positive-root vectors is a highest vector of weight `2rho`; taking it in all eight species realizes `16rho`. Since roots have squared length two and `|rho|²=N(N²−1)/12`, the maximum is `(16rho,18rho)=24N(N²−1)`. This is a complete-Fock estimate, not a one-particle estimate.

Split the exact longitudinal operator into a differential and charge part:

\[
\mathcal L=\mathcal L_0+b_F,
\qquad
\mathcal L_0=-V^{-*}(M_S^*\pi_B+M_N^*\pi_Y),
\qquad
b_F=V^{-*}\Omega^{-1}\mathsf C_F.
\tag{8}
\]

The charge vector contributes only to slow and longitudinal momentum. Equations (4), (7) imply

\[
\boxed{
\frac1{2N}
\left(\|Cb_F f\|^2+\|b_F f\|^2\right)
\le\mathcal E_C\|f\|^2,
\qquad
\mathcal E_C=
\frac{12(N^2-1)(1+c^2)}{v^2r^2}.
}
\tag{9}
\]

The estimate is pointwise in the bosonic variables and uses `sum_{u∈F}C(t^u)²≤sum_aC(t^a)²`. The components of the charge vector need not commute.

The physical kinetic density is invariant, so its exact Haar reduction is

\[
q_T^{\rm phys}[f]
=\frac1{2N}\int W\left(
|\pi_Yf|^2+|\pi_Bf-C\mathcal Lf|^2+|\mathcal Lf|^2
\right)dq.
\tag{10}
\]

Apply Young only to the joint slow and longitudinal vector in this formula. For `0<epsilon<1`, this yields

\[
\boxed{
q_T^{\rm phys}[f]\ge
\frac1{2N}\int W|\pi_Yf|^2dq
+(1-\varepsilon)q_{\rm orb,0}[f]
-(\varepsilon^{-1}-1)\mathcal E_C\|f\|_W^2,
}
\]
\[
q_{\rm orb,0}[f]=\frac1{2N}\int W
\left(|\pi_Bf-C\mathcal L_0f|^2+|\mathcal L_0f|^2\right)dq.
\tag{11}
\]

The ordinary normal kinetic coefficient in (11) remains exactly one. The differential orbital term is positive but still contains both slow and normal momenta; it has not been replaced by the fermionic Casimir. For fixed `epsilon` the scalar charge allowance is `O(N²/r²)`, while `epsilon=r⁻¹/²` gives `O(N²/r³/²)` and a coefficient tending to one. The earlier tangent-projection kinetic floor remains valid without a charge allowance; (11) serves a different purpose by isolating the actual charge contribution in the exact Gauss completion.

## Actual reduced supercharge

Let
`c_{alpha,Ia}=sum_beta Gamma^I_{alpha beta}psi_beta^a`
in the fixed physical color basis. Define the complete ambient momentum reconstructed from (6) by

\[
\mathcal P f=(\pi_Bf-C\mathcal Lf)+\pi_Yf+R_D\mathcal Lf,
\tag{12}
\]

where the three terms are embedded in the mutually orthogonal slow, normal, and longitudinal subspaces. The exactly reduced physical supercharge on the smooth physical image is

\[
\mathcal Q_\alpha^{\rm phys}
=\frac1{\sqrt N}\sum_{I,a}c_{\alpha,Ia}\mathcal P_{Ia}
+W_{{\rm full},\alpha}(B,Y).
\tag{13}
\]

This follows by evaluating the original first-order operator at the slice center. Its orbital fermion connection has been converted into the full Gauss charge term in (6), not omitted. The other original Gauss constraints remain encoded in `mathcal M`. Equation (13) is the transport of the full gauge-invariant supercharge, so it maps the physical image into itself on the core.

Let `W_err` be the completed graph error column, whose tensor is `S C_BY+F C_YY`, and let `W_r=W_full−W_err` be the leakage-retaining column. The actual reduced graph column is

\[
\boxed{
\mathcal Q_{{\rm r},\alpha}^{\rm phys}
=\frac1{\sqrt N}\sum_{I,a}c_{\alpha,Ia}\mathcal P_{Ia}
+W_{{\rm r},\alpha}(B,Y)
=\mathcal Q_\alpha^{\rm phys}-W_{{\rm err},\alpha}(B,Y).
}
\tag{14}
\]

There is no assertion that this graph column preserves the residual cocycle image. Its positive quadratic form is nevertheless well defined there and on a suitable larger graph domain.

The explicit first-order term distinguishing (14) from the expression obtained by retaining only slow and normal momenta is

\[
\boxed{
\mathcal D_{G,\alpha}f
=\frac1{\sqrt N}\sum_{I,a}c_{\alpha,Ia}
\left[(-C+R_D)V^{-*}
\left(\Omega^{-1}\mathsf C_F-M_S^*\pi_B-M_N^*\pi_Y\right)f\right]_{Ia}.
}
\tag{15}
\]

The two summands `−C` and `R_D` in (15) have orthogonal ambient output sectors. Formula (15) retains the complete inverse-frequency ordering. In particular, the orbital `M_N^*pi_Y` term cannot be discarded when paying only the charge allowance (9).

## Haar-localized coherent comparison

Let `eta`, `bar eta`, and the invariant domain `Omega` be those of the exact isometry, and put `rho_eta=eta/bar eta`. The full physical supercharge is gauge invariant. Therefore `sum_alpha|Q_alpha Psi|²/16` is an invariant scalar density for an equivariant wavefunction, just as its norm density is. Its Haar localization is exact.

Inside the injective chart transport the graph error with the color frame:

\[
W_{{\rm err},\alpha}^{\rm mov}(\Phi(K,q))
=R_{\mathcal F}(e^{iK})
W_{{\rm err},\alpha}(q)
R_{\mathcal F}(e^{iK})^*.
\tag{16}
\]

This defines a smooth multiplication column on that chart. It need not extend to a globally gauge-invariant graph projection, and no such extension is needed. Covariance of the full supercharge gives

\[
R_{\mathcal F}(e^{iK})^*
\left(Q_\alpha-W_{{\rm err},\alpha}^{\rm mov}\right)\Psi(\Phi(K,q))
=\mathcal Q_{{\rm r},\alpha}^{\rm phys}f(q).
\tag{17}
\]

Thus the Haar-weighted angle integral of this square is exactly its weighted slice norm. The completed scalar cap bound gives the bounded column estimate

\[
\frac1{16}\sum_\alpha
\|W_{{\rm err},\alpha}(q)f\|^2
=V_{\rm err}(q)\|f\|^2
\le\mathcal E_{\rm err}\|f\|^2,
\qquad
\mathcal E_{\rm err}=N^2(2\Delta\sigma^2\tau^2+\tau^4).
\tag{18}
\]

For every `0<theta<1`, pointwise Young in the complete sixteen-component supercharge column, followed by the invariant-density identity, now proves the actual physical form comparison

\[
\boxed{
q_{H_{N,m},\Omega}^{\rm sing}[\Psi]
\ge\theta q_{{\rm r},W}^{\rm phys}[f]
+\int W M_m(B,Y)|f|^2dq
-\frac\theta{1-\theta}\mathcal E_{\rm err}\|f\|_W^2,
}
\]
\[
q_{{\rm r},W}^{\rm phys}[f]
=\frac1{16}\sum_\alpha
\|\mathcal Q_{{\rm r},\alpha}^{\rm phys}f\|_W^2,
\qquad
M_m(B,Y)=\frac{Nm^2}{2}(|B|^2+|Y|^2).
\tag{19}
\]

This applies the coherent comparison to the invariant full-supercharge density before any integration by parts. It introduces no IMS or cutoff derivative term and does not insert a fixed-frame potential into a weighted projected kinetic operator. Moving-frame, density, and coefficient derivatives remain in the first-order form (14); they would reappear if that form were expanded into a second-order operator.

For `tau=L/sqrt(r)` and `theta=1−r⁻¹/²`, the scalar error in (19), divided by `N²`, is `O(r⁻¹/²)` for bounded graph and amplitude data. The physical regulator coefficient is unchanged.

## Half-density and translation

The preceding formula uses the actual weighted wavefunction. If it is flattened by `u=W^{1/2}f`, every ordered momentum in (6), (12)–(15) must be replaced by

\[
\pi_A\ \longmapsto\
\Pi_A=\pi_A+\frac i2\,D_A\log W,
\tag{20}
\]

where `D_A` is the corresponding horizontal or vertical vector field. This is the exact first-order half-density rule; it is not a scalar estimate of the resulting drift. The full chart half-density and orbital Maurer–Cartan terms of the frozen slice theorem are consistent with (20) after the angle integral and equivariant reduction. They are not extra terms to add a second time.

For the completed normal section `s(B)`, use the translated normal coordinate `Z=Y+s(B)`. The exact substitution before half-density flattening is

\[
\pi_Y\longmapsto P_Z,
\qquad
\pi_B\longmapsto\pi_B^{\rm nor,Z}
+(\nabla_B^{\rm nor}s)^*P_Z,
\qquad
W\longmapsto W_s(B,Z)=W(B,Z-s(B)).
\tag{21}
\]

All coefficients `M,C,V` and all graph columns are evaluated at `Y=Z−s(B)`. The cap is the actual translated cap, and the mass becomes `Nm²(|B|²+|Z−s|²)/2`. If the half-density is applied after translation, its horizontal derivative in (20) is the full translated vector field in (21), acting on `log W_s`. In a local orthonormal normal frame, (21) follows from `D_B=∂_B−(A_B y)·∂_y`: translation produces `∂_B s+A_B s=nabla_B^nor s`. The connection and the forced longitudinal geometry are therefore retained separately and consistently.

## Closure and remaining interface

Take the original physical supercharge column to be the graph closure of its invariant compactly supported smooth Dirichlet core. Its complete transported tuple is closed on the isometric image of that graph domain. Equation (18) is a bounded multiplication perturbation from `mathcal M` into the full weighted sixteen-column codomain; its output need not belong to `mathcal M` componentwise. Consequently the reduced graph form in (19) is a closed quadratic form on the same physical image domain, with equivalent graph norms. This proves a physical core-to-closure passage without requiring a uniform derivative bound for the localization weight.

On that invariant core, the squared full-column norm divided by sixteen equals the massless physical Hamiltonian form. The invariant domain is bounded, so its matrix-valued multiplication potential and regulator are bounded. After adding a fixed scalar norm term, the full-column graph norm is therefore equivalent to the invariant Dirichlet `H¹` norm. Its closure is exactly the stated physical invariant Dirichlet form domain.

One may also define the maximal weighted weak-graph realization of the differential tuple (14) on the whole `mathscr H_W`. Its coefficients are smooth on the open chart and its graph is closed by distributional convergence; compactly supported smooth functions make it densely defined. The physical image domain is contained in this maximal domain, by the core formula and the bounded-perturbation graph estimate. Constraint relaxation by min–max therefore yields the extended trace inequality

\[
\boxed{
\operatorname{Tr}_{\rm sing,\Omega}e^{-\beta H_{N,m}}
\le e^{\beta\theta\mathcal E_{\rm err}/(1-\theta)}
\operatorname{Tr}_{\mathscr H_W}
e^{-\beta(\theta H_{{\rm r},W}^{\max}+M_m)}.
}
\tag{22}
\]

This maximal graph realization has no arbitrary Dirichlet condition at the chart cutoff. Equation (22) does not assert that its right-hand side is finite. A comparison with the zero-extended moving-cap Dirichlet sum form still needs an actual image inclusion or a different localization realization.

The precise surviving interaction interface is (15), together with its cross terms against the retained graph column when the complete square is expanded. The charge-only kinetic budget (9) does not bound that entire supercharge correction: the slow and normal orbital momenta remain, and the Clifford contraction need not commute with the charge vector. Likewise, a first-order expansion of the moving graph column differentiates the moving color projection and the true weight. Identifying (19) with the accepted complete frozen operator requires controlling these actual terms, rather than deleting them or replacing their kinetic cost by a uniform fractional loss of the normal fast kinetic energy.

The new result is therefore an exact ordered Gauss completion, its complete-Fock charge allowance, and a closed actual physical coherent graph comparison. The genuine density, the moving-cap Dirichlet image, and the remaining first-order reference comparison must still be supplied before applying the finite frozen heat theorem.

## Independent check

The exact maximal fermion Casimir (7) was independently proved, with a second normalization check. The [independent review](live-graph-closure-gauss-check18.md) passed all twenty-two displays, including the ordered Gauss solve, charge-only kinetic allowance, invariant-density coherent comparison, and exact half-density/translation rules. A separate domain check passed the bounded-perturbation closure, physical Dirichlet graph-domain identification, maximal weak-graph inclusion, and extended min–max trace statement. The charge-only allowance is explicitly distinguished from control of the entire supercharge correction. No identification with the frozen heat operator is asserted. No frozen source, status, journal, or commit was changed.
