# Sparse graph obstruction on the full singlet core

The proposed three-color algebraic obstruction lifts to normalized vectors in the actual compactly supported smooth `SU(3)` singlet core. The construction retains every bosonic coordinate and the full fermion Fock space. Its physical kinetic and regulator costs are `O(t²)`, while the quartic potential of the projected slow graph is `4Nt⁴+O(t³)`. Consequently a scalar remainder depending only on the fixed graph data and fixed root-gap scale cannot control this uncapped all-state comparison.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [sparse slow graph task](live-graph-next-task18.md) were read. This is an obstruction to an uncapped projection estimate for a non-closed slow root set. It does not disprove a construction with explicit coordinate caps or one that retains the mixed-root cancellation coherently.

## Exact matrix calculation

Take `N=3`, fix `R/2<s<R`, and define

\[
D=\operatorname{diag}(-s,0,s),\qquad
H_{ij}=E_{ij}+E_{ji},\qquad A_{ij}=E_{ij}-E_{ji},
\]
\[
M=H_{12}+H_{23}+iA_{13},\qquad
P=M^2-2I=i(A_{12}+A_{23})+H_{13}.
\tag{1}
\]

All three matrices are traceless Hermitian. Because `P` is a polynomial in `M`, `[M,P]=0`. Put `X₁=D`, `X₂=tM`, `X₃=tP`, and `X_I=0` for `I≥4`. In the physical convention of the problem,

\[
V(X)=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{2}
\]

The exact commutator norms are

\[
\|[D,M]\|_{\rm HS}^2
=\|[D,P]\|_{\rm HS}^2=12s^2,
\qquad V(X)=12Ns^2t^2.
\tag{3}
\]

At the diagonal background the slow roots are precisely `12` and `23`; root `13` is fast. Let `π_s` be orthogonal projection onto the Cartan subspace and these two root planes. Then

\[
M_s=\pi_sM=H_{12}+H_{23},\qquad
P_s=\pi_sP=i(A_{12}+A_{23}),
\]
\[
\|[D,M_s]\|_{\rm HS}^2
=\|[D,P_s]\|_{\rm HS}^2=4s^2,
\qquad
[M_s,P_s]=\operatorname{diag}(-2i,0,2i).
\tag{4}
\]

Thus the full BFSS quartic evaluated on the projected coordinates is

\[
V_s(X):=\frac N2\sum_{I<J}
\|[\pi_sX_I,\pi_sX_J]\|_{\rm HS}^2
=4Ns^2t^2+4Nt^4.
\tag{5}
\]

The output commutator in the `t⁴` term is Cartan, so it is not lost even if one also projects the bracket output onto the chosen slow subspace. The full potential is small because the omitted root variables cancel this commutator. This cancellation is the issue; sparsity alone does not bound its amplitude.

## Fixed graph neighborhood

Use the open set where `X₁` has simple ordered eigenvalues. Write

\[
X_1=g\Lambda g^{-1},\qquad
X_I=gU_Ig^{-1}\quad(I=2,\ldots,9),
\tag{6}
\]

where `Λ` lies in the ordered traceless diagonal chamber and `g` is determined up to the residual diagonal torus `T⊂SU(3)`. Let `W` be a fixed relatively compact eigenvalue neighborhood of `D`, chosen small enough that every eigenvalue gap on its closure is at least some `d₀>0`.

The slow graph can also be kept fixed when it is defined using all nine diagonal components rather than only `X₁`. Choose a fixed small `ε>0` and take all transverse matrices within distance `ε` of a residual-torus conjugate of `(tM,tP,0,…,0)`. Every such center has zero transverse diagonal. Hence the transverse diagonal entries throughout the tube are `O(ε)`, independently of `t`. Since `s<R<2s` has strict margins, shrinking `W` and `ε` keeps both adjacent diagonal-point distances below `R` and the `13` distance above `R` throughout the support.

There is therefore no threshold crossing, moving graph boundary, or root-label discontinuity in this construction. The labels are those of the ordered eigenvalues of `X₁`.

For an explicit sufficient choice, take `max_i|λ_i−D_i|≤δ` on `W` and require

\[
(s+2\delta)^2+2\epsilon^2<R^2<(2s-2\delta)^2.
\]

The factor `2ε²` bounds the squared difference of two transverse diagonal vectors when the total Hilbert–Schmidt error is at most `ε`. Such positive fixed `δ,ε` exist because `R/2<s<R`.

## Normalized residual-torus tube

Let the transverse Euclidean space, with physical Hilbert–Schmidt metric, be

\[
\mathcal U=(\mathfrak{su}(3)_{\rm Herm})^8\cong\mathbb R^{64},
\qquad U_*=(M,P,0,\ldots,0),
\]
\[
\Sigma=\{hU_*h^{-1}:h\in T\}\subset\mathcal U.
\tag{7}
\]

The torus stabilizer of `U_*` is exactly the finite center: already `M` has nonzero entries on every off-diagonal root, so a diagonal unitary commuting with it must be scalar. Thus `Σ` is a smooth compact embedded two-dimensional torus, equivalently `T/Z₃`. Its tubular radius is positive. For `tΣ`, that radius and every length scale multiply by `t`, while its second fundamental form is `O(t⁻¹)`.

Fix a nonzero nonnegative smooth function `ρ` supported strictly inside `[0,1)`. For all sufficiently large `t`, define

\[
b_t(U)=\rho\!\left(\frac{\operatorname{dist}(U,t\Sigma)^2}{\epsilon^2}\right),
\qquad
f_t(U)=\frac{b_t(U)}{\|b_t\|_{L^2(\mathcal U)}}.
\tag{8}
\]

The squared distance is smooth throughout this tube. The bump is extended by zero outside it and is smooth because its support stays inside the tubular coordinate domain. Since conjugation by `T` is an isometry preserving `Σ`, both `b_t` and `f_t` are residual-torus invariant.

Tubular coordinates `(x,η)` with `x∈tΣ` and normal vector `|η|<ε` have volume Jacobian `1+O(ε/t)` relative to surface measure times normal Lebesgue measure, uniformly on the compact base. The base has area proportional to `t²`, and the normal dimension is `62`. Therefore, for constants independent of `t`,

\[
c\,t^2\le\|b_t\|_2^2\le C\,t^2,
\qquad
\int_{\mathcal U}|\nabla b_t|^2\le C\,t^2,
\]
\[
\boxed{\qquad
\|f_t\|_2=1,\qquad
\int_{\mathcal U}|\nabla f_t|^2\le C.
\qquad}
\tag{9}
\]

The constants may depend on the fixed width `ε`. The normalized amplitude is of order `t⁻¹`; no shrinking tube width or derivative bound depending on `t` is assumed. Normal-bundle triviality is unnecessary because the cutoff is radial in each normal fiber.

## Full gauge-invariant compact core

Choose `χ∈C_c^∞(W)` and define on the simple-spectrum chart

\[
F_t(X)=c_\chi\,\chi(\Lambda)f_t(U).
\tag{10}
\]

Residual-torus invariance makes this independent of the diagonalizing eigenframe. Local smooth diagonalizations therefore glue to a globally smooth `SU(3)`-invariant scalar function on this chart. Set it to zero outside the chart support. Since `χ` has compact support separated from all eigenvalue degeneracies, this zero extension is smooth on the whole physical configuration space.

The Weyl integration formula for `X₁`, followed by unitary rotation of each remaining matrix, gives

\[
dX=C\,\Delta(\Lambda)^2\,d\Lambda\,dU\,d(gT),
\qquad
\Delta(\Lambda)=\prod_{i<j}(\lambda_i-\lambda_j).
\tag{11}
\]

The Jacobian depends only on `Λ`, not on `U` or `t`. It is bounded above and below by positive constants on the support of `χ`. Choose the constant `c_χ`, independent of `t`, so that `||F_t||₂=1`. The support is compact for every finite `t`, because `Λ` is bounded, the tube around `tΣ` is bounded, and the gauge group is compact.

This construction is performed with the physical measure and wavefunction. It does not flatten the Vandermonde density, so there is no unaccounted density-conjugation potential.

## Physical kinetic estimate

Let `K_a`, `a=1,…,6`, be a physical orthonormal anti-Hermitian basis for the off-diagonal color directions, with `-Tr K_a²=1`; denote the corresponding root gap by `d_a=λ_i−λ_j`. On a residual-torus-invariant scalar slice function, define

\[
\mathcal C_a f(U)
=\sum_{I=2}^9
\langle[K_a,U_I],\nabla_{U_I}f\rangle_{\rm HS}.
\tag{12}
\]

Differentiating the diagonalization in (6), or equivalently evaluating the physical gradient in orthogonal variations of `X₁`, gives the pointwise identity

\[
|\nabla_XF|^2
=|\nabla_\Lambda F|^2+|\nabla_UF|^2
+\sum_{a=1}^6\frac{|\mathcal C_aF|^2}{d_a^2}.
\tag{13}
\]

The diagonal gradient is taken in the physical traceless-diagonal metric. A sign choice in `C_a` has no effect on its square. Equation (13) is the scalar singlet orbital kinetic term; it is not a replacement of a live derivative by a frozen parameter.

On the support, `|U|≤Ct`, and `|d_a|≥d₀`. Since `[K_a,U]` is bounded linearly by `|U|`, equations (9), (11), and (13) imply

\[
\frac1{2N}\int|\nabla_XF_t|^2\,dX
\le C\left[1+(1+t^2)\int|\nabla_Uf_t|^2dU\right]
\le C(1+t^2).
\tag{14}
\]

The fixed `Λ` cutoff contributes only `O(1)`. The exact orbital term contributes at most `O(t²)`; it is retained, rather than assumed to vanish by gauge invariance.

## Full Fock vacuum and Gauss constraint

Pair the sixteen real spin components into eight complex annihilation operators for every color,

\[
c_k^a=\frac{\psi_{2k-1}^a+i\psi_{2k}^a}{\sqrt2},
\qquad k=1,\ldots,8,
\tag{15}
\]

and let `Ω` be their normalized common vacuum in the full physical Fock representation. Gauge transformations act on the color index by the real adjoint representation and do not mix creation with annihilation. The fermionic Gauss generator is number preserving and has no constant term, because the color structure constants contract to zero on equal indices. It annihilates `Ω`. Connectedness of `SU(3)` then gives exact gauge invariance of this vacuum; no residual spin-lift character remains.

Its covariance has the form

\[
\langle\Omega,\psi_\alpha^a\psi_\beta^b\Omega\rangle
=\delta^{ab}C_{\alpha\beta}.
\tag{16}
\]

Every Yukawa term contracts this color delta against an antisymmetric structure constant. Consequently its vacuum expectation is zero for every bosonic configuration and for the actual gamma matrices in the problem:

\[
\langle\Omega,F(X)\Omega\rangle=0.
\tag{17}
\]

This does not assert that `Ω` is a Yukawa eigenvector or a spatial `Spin(9)` singlet; neither property is needed. It does give

\[
\Psi_t(X)=F_t(X)\Omega
\in[C_c^\infty(\mathbb R^{72})\otimes\mathcal F]^{SU(3)},
\qquad\|\Psi_t\|=1.
\tag{18}
\]

Thus the vectors satisfy the complete Gauss constraint and belong to the actual core specified in the problem. The invariant vacuum is constant in the global color trivialization, so it introduces no extra moving-frame derivative.

## Potential estimate on the whole support

Every supported transverse tuple can be written as

\[
U=t\,hU_*h^{-1}+E,\qquad h\in T,\qquad |E|\le\epsilon.
\tag{19}
\]

The chosen nearest point is unique inside the tubular radius, but the estimates use only its existence. Since `[M,P]=0`, the commutator of the two large transverse coordinates is `O(t)` after adding `E`; all other full commutators are also `O(t)`, uniformly over the tube and over `Λ∈supp χ`. Hence

\[
0\le V(X)\le C(1+t^2),\qquad
0\le\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2
\le C_m(1+t^2).
\tag{20}
\]

These estimates hold for every fixed `m≥0`, including the positive mass prescription in the question.

Projection onto the fixed slow graph commutes with the residual torus. The leading projected transverse commutator on (19) is therefore

\[
[\pi_sU_2,\pi_sU_3]
=t^2h[M_s,P_s]h^{-1}+O(t).
\]

Using (4), the full projected quartic satisfies uniformly on the support

\[
V_s(X)=4Nt^4+O(t^3).
\tag{21}
\]

All other projected commutators contribute at most `O(t²)`; the fixed `X₁` bump changes only those lower-order terms. Thus

\[
q_{H_{3,m}}[\Psi_t]\le C_m(1+t^2),\qquad
\langle\Psi_t,V_s\Psi_t\rangle=4Nt^4+O(t^3).
\tag{22}
\]

Combining the two estimates proves, for every fixed `θ>0`,

\[
\boxed{
q_{H_{3,m}}[\Psi_t]
-\theta\langle\Psi_t,V_s\Psi_t\rangle
\longrightarrow-\infty\qquad(t\to\infty).
}
\tag{23}
\]

In particular, no all-state form inequality `H_{3,m}≥θV_s−C` holds on this invariant open chart with finite `C` depending only on the fixed gap and graph data. Those data stay constant: there are two slow edges, maximum slow degree two, and one length-two slow path entering the fast edge `13`.

If a proposed projected slow operator consists of a nonnegative slow kinetic form plus `V_s` and the correspondingly projected Yukawa term, its Yukawa expectation in the same full vacuum is again zero by (16). Its expectation is at least that of `V_s`, so the same countersequence excludes `H_{3,m}≥θH_s−C` for that explicitly defined operator as well. This conditional statement does not presume that a non-Lie-closed slow graph has a canonical BFSS child Hamiltonian or that an arbitrary projected supercharge square has no additional terms.

## Scope and independent check

The sequence is deliberately uncapped: the raw transverse coordinates grow linearly with `t`. A row/column cap or another coordinate-amplitude restriction can exclude it. The result therefore identifies a necessary ingredient in a sparse-graph scheme: graph combinatorics and root gaps alone cannot pay for an independently retained projected slow quartic on all states. A capped estimate or a coherent supersquare that retains the cancellation is not ruled out.

An independent branch checked the exact matrix identities and all coefficients in (3)–(5), the full Fock vacuum's gauge invariance, the absence of a spin-lift character, and the pointwise zero Yukawa expectation. A separate targeted check verified the residual-torus stabilizer, uniform tubular radius and normalization, local-eigenframe gluing in the ordered chamber, the measure factor, the diagonalization derivative estimate, the uniform graph margins, the support-wide potential bounds, and the conclusion (23). No numerical approximation or frozen kinetic replacement is used.

## Related Gauss coefficient check

The physical section and the cubic coefficient in equations (17)–(19) of [the main graph obstruction](live-graph-obstruction18.md) were also checked. With `S_ij=H_ij/√2`, `T_ij=−iA_ij/√2`, and anti-Hermitian input basis `iS,iT`, root `13` gives

\[
L_1=\begin{pmatrix}0&2s\\-2s&0\end{pmatrix},\qquad
(L_1^{-*})_{S_{13},T_{13}}=\frac1{2s},
\]
\[
f^{T_{13}S_{12}S_{23}}=\frac1{\sqrt2},\qquad
G_F^{T_{13}}\supset-\frac i{\sqrt2}
\sum_\beta\psi_\beta^{S_{12}}\psi_\beta^{S_{23}}.
\]

In a spin basis diagonalizing `Γ¹`, the symmetric orbital term therefore assigns

\[
\psi_\alpha^{S_{13}}
\psi_\beta^{S_{12}}
\psi_\beta^{S_{23}},\qquad\beta\ne\alpha,
\]

the coefficient `−i(Γ¹)_{αα}/[2s√(2N)]`. The anticommutator doubles this three-distinct-color product, so its factor one half is canceled exactly. The density drift is linear in fermions and cannot remove this coefficient. With `β≠α`, every other eliminated root places the distinguished spin `α` on a different color, so it cannot cancel this monomial. This confirms the stated absolute coefficient and its scope; it does not turn the finite cubic term into the amplitude obstruction by itself.

The weighted path estimate (25) in that note also passes: the complex spatial wedge satisfies `||v_ik∧v_kj||²≤a_ik a_kj`; Cauchy–Schwarz over paths supplies `n_ij`, and `2Σ_{i<j}a_ik a_kj≤w_k²` yields the second bound. Its amplitude weights are essential.
