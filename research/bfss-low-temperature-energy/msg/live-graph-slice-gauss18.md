# Partial slice Gauss and measure interface

## Result and scope

This note addresses [the physical slice task](live-graph-slice-task18.md), after reading the complete [entry](../ENTRY.md) and [problem](../input/problem.md). It treats the [frozen heat theorem](../work/sparse-root-graph-frozen-heat.md) and the earlier graph and translation sources as frozen inputs. The existence and quantitative injectivity of the proposed coordinate chart belong to the separate geometric calculation. Here the chart is assumed injective on its stated domain, and every assertion below specifies the resulting physical measure and constraint.

The partial fast orbit coordinates support an exact full-singlet isometry after localization by a full-group Haar average. The image carries a unitary local cocycle, including all stabilizer and orbit-return constraints; it is not a quotient by a graph subgroup. Orthogonal projection of the physical gradient onto the slice gives an actual physical kinetic lower bound with fast coefficient exactly one and slow coefficient at least `(1+4τ²/r²)⁻¹`. A closed weighted comparator therefore permits relaxation of the residual constraints by min–max.

This yields a local physical form comparison and an extended heat-trace inequality. A finite heat bound with the desired normalized allowance is not obtained: the induced weight depends on a full-group orbit average, and its fast-coordinate drift is not controlled by the local Jacobian estimate alone. The earlier frozen flat-measure heat theorem cannot yet be substituted for this weighted comparator.

## Chart and volume

Let `m=N²−1`, let `d_F=dim F`, and write `q=(B,Y)` for a local coordinate on the diagonal-normal bundle

\[
X(q)=B+Y,\qquad B=D+A\in S^9,
\qquad FY=Y,\qquad d_{ij}\cdot Y_{ij}=0.
\tag{1}
\]

Use physical Hilbert–Schmidt orthonormal coordinates on `S⁹` and a smooth orthonormal local frame of the real normal fibers. Thus `dq=dB\,dy` denotes their product coordinate measure. Assume

\[
\Phi:\mathcal K\times\mathcal Q\longrightarrow U,
\qquad
\Phi(K,q)=\operatorname{Ad}_{g(K)}X(q),
\qquad g(K)=e^{iK},\quad K\in F,
\tag{2}
\]

is a diffeomorphism onto an open ambient set, with `0∈mathcal K`. The full Euclidean volume is exactly

\[
dX=j(K,q)\,dK\,dq,
\qquad
j=|\det D\Phi|=\sqrt{\det G},
\qquad G=(D\Phi)^*D\Phi.
\tag{3}
\]

The determinant includes the moving normal frame and the full exponential differential. It is not a Haar measure for a supposed fast subgroup. At a diagonal point with `A=Y=0`, the slow and normal columns are orthonormal, while the two real fast orbit columns of an unordered pair both have length `ω_ij`. Therefore

\[
j(0,D,0)=\prod_{ij\in F,\ i<j}\omega_{ij}^{2}.
\tag{4}
\]

No quotient or Weyl multiplicity is inferred from this local Jacobian.

## Full Gauss action

For a Hermitian color generator `H`, define the fermionic charge `C(H)` by linearity from

\[
C(t^a)=-\frac i2f^{abc}\sum_{\alpha=1}^{16}
\psi_\alpha^b\psi_\alpha^c,
\qquad
R(e^{it t^a})=e^{itC(t^a)}.
\tag{5}
\]

This is the actual finite-dimensional `SU(N)` representation on the complete Clifford module. With `V_aX=i[t^a,X]`, the full physical action and generator are

\[
(\mathcal U(h)\Psi)(X)=R(h)\Psi(\operatorname{Ad}_{h^{-1}}X),
\qquad
G^a=iV_a+C(t^a).
\tag{6}
\]

Indeed `V_a=−f^{abc}x^b\partial_c`, so the orbital term is exactly `f^{abc}x^bp^c`. A singlet satisfies

\[
\Psi(\operatorname{Ad}_hX)=R(h)\Psi(X).
\tag{7}
\]

The rotated chart pullback and its flat-measure version are

\[
\chi(K,q)=R(g(K))^*\Psi(\Phi(K,q)),
\qquad
\widehat\chi(K,q)=j(K,q)^{1/2}\chi(K,q).
\tag{8}
\]

For a singlet, `χ(K,q)=f(q)` is independent of `K`. The unitary half-density `widehat χ` is generally not independent of `K`; it obeys `(∂_K−(∂_K log j)/2)widehat χ=0`.

The exact orbital fermion connection is

\[
\mathcal A=R(g)^*dR(g)=iC(\kappa),
\qquad
\kappa=-ig^{-1}dg
=\int_0^1\operatorname{Ad}_{e^{-itK}}(dK)\,dt.
\tag{9}
\]

Although `K,dK∈F`, `kappa` need not lie in `F`. Its commutator terms must use the full color algebra. The contribution to the kinetic form from the ambient chart `U` is exactly

\[
q_T[\Psi;U]
=\frac1{2N}\int j\,G^{AB}
\left\langle(\partial_A+\mathcal A_A)\chi,
(\partial_B+\mathcal A_B)\chi\right\rangle\,dK\,dq.
\tag{10}
\]

For a singlet, the vertical derivative in (10) is `mathcal A_K f`, not zero. Thus independence of the rotated wavefunction from `K` does not justify deleting vertical kinetic energy in an exact identity.

The full physical kinetic identity on the invariant domain constructed below instead uses the weight `eta/bar eta` in this chart integral, as in (15); no equality between an unweighted chart contribution and the full invariant-domain form is intended.

Let `v_a=(DΦ)⁻¹V_a` be the pulled vector field and put `zeta_a=Ad_{g⁻¹}t^a−kappa(v_a)`. On flat half-densities the complete transported generator is

\[
\boxed{
\widehat G^a
=iv_a-\frac i2v_a(\log j)+C(\zeta_a).
}
\tag{11}
\]

Since `div_j(v_a)=0`, its differential part is also `i(v_a+(div v_a)/2)`. Its base component satisfies `dX(v_a^q)=i[zeta_a,X]`. All generators `a=1,...,m` remain present, with the original structure tensor.

## Exact local cocycle

Whenever `Ad_h Φ(u)` remains in the chart, set

\[
u' =T_hu:=\Phi^{-1}(\operatorname{Ad}_h\Phi(u)),
\qquad
c(h,u)=g(u')^{-1}h g(u),
\qquad u=(K,q).
\tag{12}
\]

Then `X(q')=Ad_{c(h,u)}X(q)`, and the cocycle identities are exactly

\[
\chi(T_hu)=R(c(h,u))\chi(u),
\qquad
c(h_2h_1,u)=c(h_2,T_{h_1}u)c(h_1,u).
\tag{13}
\]

For half-densities an additional factor `sqrt(j(T_hu)/j(u))=|det DT_h(u)|⁻¹/²` appears in the first equation. The equality of determinants follows from preservation of ambient volume by `Ad_h`.

For a singlet, (13) becomes a compatibility condition on `f(q)`, for every chart return and every stabilizer. In particular, `hX(q)=X(q)` requires `f(q)=R(h)f(q)`. These are the exact residual constraints. The transformations obtained by resetting `K` to zero after an arbitrary group action do not form an action of a fixed slow subgroup. Their correct composition is the chart cocycle (13), or equivalently the groupoid of arrows `(q',h,q)` with `X(q')=Ad_hX(q)`. On strata where orbit rank changes, no constant-rank quotient-bundle assertion is made.

A proper bounded `K` window with Dirichlet boundary cannot be used as a physical gauge reduction: a `K`-independent rotated singlet satisfying zero boundary trace there is zero. Restricting a singlet to a local chart and taking singlets of the chart's Dirichlet realization are different operations.

## Actual physical isometry

Choose a nonzero nonnegative `η∈C_c^∞(U)`, extended by zero to the ambient space, and normalize Haar measure on the full compact group `G=SU(N)` to mass one. Define

\[
\bar\eta(X)=\int_G\eta(\operatorname{Ad}_hX)\,dh,
\qquad
\Omega=\{X:\bar\eta(X)>0\}.
\tag{14}
\]

This is a nonempty bounded invariant open set. For every integrable invariant density `a(X)`, Haar invariance gives

\[
\int_\Omega a(X)\,dX
=\int_\Omega\frac{\eta(X)}{\bar\eta(X)}a(X)\,dX.
\tag{15}
\]

This identity does not multiply the wavefunction by a cutoff. In particular, it introduces no IMS derivative term.

Define the numerator, its positive set, and the weight by

\[
J_\eta(q)=\int_{\mathcal K}
\eta(\Phi(K,q))j(K,q)\,dK,
\qquad
\mathcal Q_+=\{q:J_\eta(q)>0\},
\]
\[
\boxed{
W(q)=\frac{J_\eta(q)}{\bar\eta(X(q))},
\qquad
\|\Psi\|_{L^2(\Omega)}^2
=\int_{\mathcal Q_+}W(q)\|f(q)\|_{\mathcal F}^2\,dq.
}
\tag{16}
\]

The denominator is positive on `mathcal Q_+`; the weight is smooth and strictly positive there. Equation (16) first holds for smooth equivariant wavefunctions and extends to an isometry of the complete physical `L²` space onto a closed subspace `mathcal M` of `L²(mathcal Q_+,W dq;mathcal F)`. For rough states, `f` means equivariant disintegration, not an ordinary codimension trace of an arbitrary `L²` function.

Applying (15) to the invariant density one also gives `int_{Q_+} W dq=vol(Omega)<infinity`. Finite total measure alone supplies no uniform derivative or heat-kernel bound.

The image enforces all the cocycle and stabilizer conditions, including orbit returns that are not represented by a single small group element inside the chart. The Hilbert space outside that image is only a comparison space. No physical degree of freedom is removed by omitting the `K` integral: it has been evaluated exactly through (15)–(16).

There are nonzero physical states in the invariant domain. Pair the sixteen spinor Majoranas into eight complex adjoint annihilation species. Their common Fock vacuum is annihilated by every `C(t^a)`, because these charges are number-preserving traceless adjoint bilinears. Multiplying this invariant vacuum by any nonzero smooth function of `bar η` supported in `{bar η>δ}` for a suitable `δ>0` gives a nonzero invariant compactly supported smooth state in `Ω`.

## Kinetic projection with exact fast coefficient

The squared gradient of an equivariant wavefunction is itself invariant. Thus (15) applies to it as well. At fixed `K`,

\[
D\Psi_{\Phi(K,q)}[\operatorname{Ad}_{g(K)}dX_q h]
=R(g(K))\,df_q[h].
\tag{17}
\]

Projection of the ambient gradient onto `Ad_g T_qX(mathcal Q)` therefore gives

\[
\|\nabla\Psi(\Phi(K,q))\|^2
\ge g_{\rm sl}^{-1}(df,df),
\qquad g_{\rm sl}=(dX)^*dX.
\tag{18}
\]

This lower bound does not require deleting the connection from (10). It bounds the full gradient below by one orthogonal component; the exact orbital fermion action remains in the discarded nonnegative complementary component.

Use the metric normal-bundle connection to split a tangent vector into a slow variation `h`, a normal vertical variation `v`, and the forced longitudinal change. Differentiating `d_ij dot Y_ij=0` gives

\[
dX(h,v)=h+v+L_Yh_D,
\qquad
(L_Yh_D)_{ij}
=-\frac{d_{ij}\big((h_i-h_j)\cdot Y_{ij}\big)}{\omega_{ij}^2}.
\tag{19}
\]

The three summands are orthogonal in the physical real metric. The last term depends only on the diagonal part `h_D`. The cap `rho(Y)≤tau` implies `sum_j|Y_ij|²≤tau²`, so

\[
\|L_Yh_D\|^2
\le\frac1{r^2}\sum_{i,j}|Y_{ij}|^2|h_i-h_j|^2
\le\frac{4\tau^2}{r^2}\|h_D\|^2.
\tag{20}
\]

Consequently, in this horizontal–vertical splitting,

\[
g_{\rm sl}=\operatorname{diag}(I+L_Y^*L_Y,I),
\qquad
a_0:=\frac1{1+4\tau^2/r^2},
\]
\[
\boxed{
q_T[\Psi]\ge\frac1{2N}\int_{\mathcal Q_+}W(q)
\left(a_0|\nabla_B^{\rm nor}f|^2+|\nabla_Yf|^2\right)dq.
}
\tag{21}
\]

The horizontal derivative `nabla_B^nor` includes the moving normal-bundle connection. The splitting need not arise from product coordinates, and that derivative cannot be replaced by `∂_B` without further work. The fast kinetic coefficient is exactly one, avoiding a uniform kinetic loss multiplied by the unrestricted sum of fast frequencies. With `tau=L/sqrt(r)`, the only displayed metric loss is `1−a_0≤4L²/r³`.

## Constraint relaxation and local heat inequality

Let `mathcal V_m(X)` denote the full physical matrix-valued multiplication potential, including the complete Yukawa and, if retained, the regulator. It is gauge covariant, so (15) also gives its exact physical expectation as `int W <f,mathcal V_m(X(q))f> dq`. Combining this with (21) proves

\[
\boxed{
q_{H_{N,m},\Omega}^{\rm sing}[\Psi]\ge q_{A_W}[f],
\qquad
q_{A_W}[f]=\int_{\mathcal Q_+}W\left[
\frac{a_0|\nabla_B^{\rm nor}f|^2+|\nabla_Yf|^2}{2N}
+\langle f,\mathcal V_m(X(q))f\rangle\right]dq.
}
\tag{22}
\]

Here the physical operator is the invariant Dirichlet realization on `Ω`. For the comparison form use the maximal weighted weak-Sobolev domain, with no artificial Dirichlet condition on the chart cutoff boundary. The connection and coordinate metric are smooth on the open chart, `W>0` there, and the vector fields span the tangent space. The maximal derivative form is closed by local graph convergence. The potential is bounded on the relevant set: every `X(q)` with `J_eta(q)>0` is unitarily conjugate to a point in the compact support of `η`. Thus `A_W` is a densely defined closed semibounded form, and (22) extends from the physical smooth core by form closure. Its domain contains the isometric image of the physical form domain.

Min–max now permits enlargement from the closed physical image `mathcal M` to the entire weighted comparison space, even though `A_W` need not preserve `mathcal M`. In extended positive traces,

\[
\boxed{
\operatorname{Tr}_{\rm sing,\Omega}e^{-\beta H_{N,m}}
\le
\operatorname{Tr}_{L^2(\mathcal Q_+,W\,dq;\mathcal F)}
e^{-\beta A_W},\qquad \beta>0.
}
\tag{23}
\]

If the right-hand side is finite, ordinary eigenvalue min–max proves this inequality; otherwise it is an extended inequality. There is no trace over a supposed slow subgroup, no rootwise singlet projection, and no replacement of a fermion norm by a one-particle norm. Relaxation is justified by the actual physical isometry and form-domain inclusion, not by deleting a gauge coordinate from a formal integral.

## Remaining measure obstruction

The weight in (16) contains the orbit average `bar η`. Local quantitative control of `j(K,q)` does not by itself control that denominator or the shape of `J_eta(q)`. The weight can vanish at the comparison boundary and can depend on `Y`. The present argument therefore does not prove a finite or uniform upper bound for the right-hand side of (23).

In particular, flattening the fast-coordinate measure by `u=W^{1/2}f` transforms the fast kinetic form exactly into

\[
\frac1{2N}\int W|\nabla_Yf|^2
=\frac1{2N}\int
\left|\nabla_Yu-\frac12(\nabla_Y\log W)u\right|^2.
\tag{24}
\]

On compactly supported smooth functions its scalar drift is

\[
V_W^Y=\frac1{2N}\left(
\frac14|\nabla_Y\log W|^2
+\frac12\Delta_Y\log W\right).
\tag{25}
\]

A suitable lower bound on this drift, or a direct weighted-fiber trace estimate with the actual measure, is required before using the frozen flat-measure heat theorem. The base measure and connection need corresponding control for a bundle heat estimate. An ordinary comparison of total densities that degrades the fast kinetic coefficient by a constant would reintroduce an unbounded-frequency zero-point issue.

Likewise, the coherent graph comparison is a differential form inequality, not a pointwise lower bound for the multiplication potential in (22). Inserting it into the weighted reduced problem requires its actual transported derivative form and any localization terms. The identity (15) itself has no IMS cost; this does not automatically turn every earlier unweighted supercharge comparison into a weighted one.

Finally, the physical cap and normal bundle move with `B`. Translating `Y` by the completed shift must also transport `W`, the normal connection, and its domain. A base heat-kernel domination theorem must be applied to the resulting closed operator; formal skew-adjointness of an unbounded fiber connection is not enough. These measure and operator-domain questions remain after the exact full-Gauss interface above.

## Slice-center Jacobian

The moving-normal correction to the local Jacobian at `K=0` can nevertheless be identified exactly. For a fast color generator set `O_X K=i[K,X]`, let `Omega` act on its two real root colors by `omega_ij`, and write `R_D=O_D Omega⁻¹`. This is an isometry from the fast generator space to the fast longitudinal tuple space. Define

\[
C_Y=\Pi_{\rm diag}O_Y\Omega^{-1}.
\]

The physical inner product gives the positive-sign identity

\[
L_Y^*O_D=\Pi_{\rm diag}O_Y,
\qquad L_Y^*R_D=C_Y.
\tag{26}
\]

The diagonal output of `O_A` is zero because the fast generator and the slow off-diagonal tuple have disjoint root supports. In the ambient decomposition into slow, fast normal, and fast longitudinal directions, eliminate the slow and normal columns of `DΦ(0,q)`. The horizontal normal-frame correction is removed by a determinant-one triangular change. The remaining fast longitudinal matrix is exactly

\[
\boxed{
j(0,q)=\det\Omega\,
\left|\det\left(
I+R_D^*O_{A+Y}\Omega^{-1}-C_Y^*C_Y
\right)\right|,
\qquad
\|C_Y\|\le\frac{2\tau}{r},
\quad \operatorname{rank}C_Y\le9(N-1).
}
\tag{27}
\]

The negative Schur correction in (27) is therefore quadratic in the fast amplitude and has only diagonal-output rank. This identifies a useful local determinant structure; it does not evaluate the Haar denominator in (16), the Jacobian at nonzero `K`, or the drift in (25).

## Independent check

An independent checker verified the fermion representation sign, the full transported generator and half-density sign, the finite cocycle, the Haar-averaged isometry, the gradient projection, and the constant `2tau/r` in (20). The Gauss signs also received a second independent check. The final check passed the invariant vacuum, maximal weighted form closure and domain inclusion, min–max trace comparison, and exact Jacobian (26)–(27). The distinction between the exact orbital spin connection and the simpler kinetic lower bound, the complete stabilizer constraint, the maximal comparison domain, and the unresolved weight drift are retained explicitly. No frozen source, status, journal, or commit was changed.
