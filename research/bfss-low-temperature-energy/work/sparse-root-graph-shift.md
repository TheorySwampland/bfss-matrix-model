# Sparse root graph shift

## Result and boundary

The proposed fast translation is correct, with its stated sign and no additional real-coordinate factor. Sparse path bounds control both its actual matrix Gram norm and its full physical derivative independently of rank. The derivative also admits an inverse-frequency form estimate, which avoids assuming an upper bound on the diagonal gaps when accounting for a possible oscillator zero-point cost.

The translation is an exact unitary on the full fixed-graph coordinate space. Its slow derivative connection remains present. A positive reference defined from the complete translated supercharge gives a coherent comparison with an explicit weighted fast kinetic penalty. This reference retains the original half-Yukawa coupling, a further chain-rule fermionic term, the A-dependent fast curl, the slow-output quadratic curvature, and the perpendicular leakage. It is not a closed heat comparator. Neither the physical moving chart nor the full longitudinal Gauss reduction is supplied by this fixed-graph transport. The massive physical closure statement is conditional on an actual admissible physical Dirichlet domain satisfying the hypotheses; it does not construct a nonempty invariant cap.

The [task](../msg/live-graph-shift-task18.md) uses the frozen [sparse root graph form](sparse-root-graph-form.md) as an input. Its established algebra is not re-audited here. New independent work is recorded in the [shift bound](../msg/live-graph-shift-bound18.md), [translated form](../msg/live-graph-shift-form18.md), and [direct shift check](../msg/live-graph-shift-check18.md). All 25 numbered displays and their domain scope passed the [independent review](sparse-root-graph-shift-review.md). The linked messages preserve the derivation record; earlier completed sources remain unchanged.

## Variable and real metric

Keep the fixed slow graph `E` and its color projections `S,F`. Every traceless diagonal color is slow. Only the graph is frozen; all diagonal and slow root coordinates remain dynamical. Write

\[
X=B+Y=D+A+Y,\qquad D_I=\operatorname{diag}X_I,
\quad SA=A,\quad A_{I,ii}=0,\quad FY=Y,
\]
\[
d_{ij}=((D_I)_{ii}-(D_I)_{jj})_{I=1}^9,
\quad \omega_{ij}=|d_{ij}|\ge r>0\quad(ij\text{ fast}),
\quad s_i^A=\sum_{I,j}|(A_I)_{ij}|^2\le\sigma^2.
\tag{1}
\]

Let `Δ` be the maximum slow degree and `μ` the maximum number of common slow neighbors of a fast pair, as in the frozen source. Let

\[
L_{IJ}=F(-i[B_I,B_J])=F(-i[A_I,A_J]),\qquad I<J,
\quad L_{JI}=-L_{IJ}.
\tag{2}
\]

The array norm sums over `I<J`. Physical vector norms are the full Hermitian Hilbert–Schmidt norms, equivalent to Euclidean norms in the real orthonormal color basis. Each unordered root contributes both ordered matrix entries; this already includes the factor of two associated with its real and imaginary coordinates.

For a real vector `d` and complex spatial two-form `l`, define

\[
(\iota_d l)_J=\sum_I d_I l_{IJ},
\qquad (d\wedge y)_{IJ}=d_Iy_J-d_Jy_I,
\qquad T_dy=-i\,d\wedge y.
\tag{3}
\]

In this metric `T_d^*=i iota_d`, `T_d^*T_d=|d|² P_{d^perp}`, and

\[
P_d=\frac{d\wedge\iota_d}{|d|^2}
\tag{4}
\]

is the orthogonal projection of two-forms onto the range of `d wedge`. The formulas hold on both complex root orientations and hence on the physical real subspace.

## Exact shift

Define the fast Hermitian tuple `s(B)=Y_0(B)` by

\[
\boxed{
 s_{ij}=i\,\frac{\iota_{d_{ij}}L_{ij}}{\omega_{ij}^2}
 \quad(ij\text{ fast}),\qquad s_{ij}=0\quad(ij\text{ slow or }i=j).
}
\tag{5}
\]

Here `L_ij` denotes the full spatial two-form at matrix entry `ij`. Antisymmetry gives `d_ij·s_ij=0`. Since `d_ji=−d_ij` and `L_ji=overline(L_ij)`, equation (5) gives `s_ji=overline(s_ij)`. Thus the shift has the required Hermitian real structure. Moreover `T_d s=P_d L`, so the correct new coordinate is

\[
Z=Y+s(B),\qquad Y=Z-s(B).
\]
\[
\boxed{
\|T_dY+L\|^2
=\|T_dZ\|^2+\|(I-P_d)L\|^2.
}
\tag{6}
\]

This identity is rootwise and therefore also holds after summing the physical orientations. It is a diagonal-curl completion only. Its perpendicular term is not automatically orthogonal to the A-dependent curl retained below.

## Sparse value and derivative

Put `l_ij=|L_ij|` in the spatial two-form norm. Slow path expansion and the vertex cap imply

\[
\sum_j l_{ij}\le\Delta\sigma^2,
\qquad
\sum_j l_{ij}^2\le\mu\sigma^2s_i^A\le\mu\sigma^4.
\tag{7}
\]

Indeed `l_ij≤sum_k |A_ik| |A_kj|`, and the first inequality follows from Cauchy–Schwarz in each slow row. The second uses Cauchy–Schwarz over common neighbors before summing the final vertex.

For a Hermitian tuple set `rho(Y)=||sum_I Y_I²||op^{1/2}`. Applying the operator-valued matrix Schur estimate to the entry vectors in (5) gives

\[
\boxed{
\rho(s)\le\frac{\Delta\sigma^2}{r},\qquad
\sum_{I,j}|s_{I,ij}|^2\le\frac{\mu\sigma^4}{r^2}.
}
\tag{8}
\]

No general endpoint Schur-multiplier estimate is being inferred; the bound uses the explicit sparse path majorant.

Let `H_A,H_D` be arbitrary physical slow off-diagonal and diagonal variations, respectively. The slow off-diagonal derivative satisfies

\[
\|D_A L[H_A]\|^2
\le4\mu\sum_i s_i^A s_i^{H_A}
\le4\mu\sigma^2\|H_A\|_{\rm phys}^2.
\tag{9}
\]

For the diagonal derivative, `g(d)=d/|d|²` has differential

\[
Dg(d)[h]=\frac{(I-2uu^{\mathsf T})h}{|d|^2},\qquad u=d/|d|.
\tag{10}
\]

The numerator is an orthogonal reflection. The weighted graph-Laplacian bound using the second inequality in (7) then gives

\[
\boxed{
\|D_A s[H_A]\|_{\rm phys}\le\frac{2\sqrt\mu\,\sigma}{r}\|H_A\|_{\rm phys},
\qquad
\|D_D s[H_D]\|_{\rm phys}\le\frac{2\sqrt\mu\,\sigma^2}{r^2}\|H_D\|_{\rm phys}.
}
\tag{11}
\]

Both are ambient derivatives; the variation need not preserve either cap or the lower-gap restriction. They include all nine output directions. In particular, differentiating transversality gives `d·D_Ds[h]=−h·s`; the derivative is not generally transverse and must not be projected away.

Let `J=D_Bs` in physical real orthonormal coordinates. Let `Omega` multiply every fast root component, in all nine spatial directions, by `omega_ij`. Applying the same estimates with one factor `omega_ij^{1/2}` on the output gives

\[
\boxed{
\|J\|^2\le c_0^2:=4\mu\left(\frac{\sigma^2}{r^2}+\frac{\sigma^4}{r^4}\right),
\qquad
\|\Omega^{1/2}J\|^2\le c_\omega^2:=4\mu\left(\frac{\sigma^2}{r}+\frac{\sigma^4}{r^3}\right).
}
\tag{12}
\]

These bounds are uniform in both ranks and in the upper diagonal spread. The second follows from the separate derivative bounds with denominators `sqrt(r)` and `r^{3/2}`, followed by Cauchy–Schwarz in the orthogonal input sectors.

## Unitary and actual cap

On the full flat fixed-graph coordinate space, define

\[
(Uf)(B,Z)=f(B,Z-s(B)).
\tag{13}
\]

The coordinate Jacobian is triangular with diagonal blocks equal to the identity, so its real determinant is one. There is no half-density factor. On the compact smooth core,

\[
\boxed{
UP_BU^*=P_B+J^*P_Z,\qquad UP_YU^*=P_Z.
}
\tag{14}
\]

The coefficients of `J` depend only on `B` and commute with the fast derivatives. The cap and mass are transported exactly:

\[
\rho(Z-s(B))\le\tau,\qquad
M_m(B,Y)\longmapsto\frac{Nm^2}{2}\left(|B|^2+|Z-s(B)|^2\right).
\tag{15}
\]

One may subsequently enlarge the transported cap to `rho(Z)≤tau+Delta sigma²/r`, but these are different domains. Every operator comparison here is first proved on the actual transported domain. No quotient-density statement follows from the determinant-one calculation in ambient flat coordinates.

## Surviving reference operator

For `I<J` put

\[
C_{BB,IJ}=-i[B_I,B_J],\quad
C_{AY,IJ}=-i([A_I,Y_J]+[Y_I,A_J]),\quad
C_{YY,IJ}=-i[Y_I,Y_J].
\]

The retained superpotential of the frozen source is

\[
C_{{\rm r},IJ}=C_{BB,IJ}+S C_{YY,IJ}+F C_{BY,IJ},
\qquad
F_{\rm r}=F_{\rm e}+\frac12F_{SF}(B).
\tag{16}
\]

Here `F_e` and `F_SF` are exactly the full fermionic expressions in the frozen source; none is replaced by a vacuum energy. Under `Y=Z−s`, the two output sectors of the retained potential become

\[
\begin{aligned}
S C_{\rm r}&=S C_{BB}+S C_{(Z-s)(Z-s)},\\
F C_{\rm r}&=C_{DZ}+F C_{AZ}+L_\perp-F C_{As},
\qquad L_\perp=(I-P_d)L.
\end{aligned}
\tag{17}
\]

Thus `L_perp` remains, together with the actual A-dependent curl and the slow-output quadratic curvature. The first line is also retained as a full square. Orthogonality in (6) cannot be applied to remove interference between `L_perp` and `F C_AZ`.

The independent [capped matrix witnesses](sparse-root-graph-shift-review.md#perpendicular-leakage-counterexample) make this limitation concrete. In a four-color example the shift vanishes and the A-dependent fast curl cancels nonzero perpendicular leakage; deleting that leakage would increase the fast potential. Other capped examples retain changed fast frequencies or a genuine slow-output quartic fast interaction. These disprove the corresponding dropping or exact oscillator-identification steps, while leaving further quantitative comparisons open.

The exact translated form is

\[
\boxed{
UH_{\rm r}U^*
=\frac1{2N}\left(|P_B+J^*P_Z|^2+|P_Z|^2\right)
+\frac N2\sum_{I<J}|C_{{\rm r},IJ}(B,Z-s)|^2
+F_{\rm r}(B,Z-s).
}
\tag{18}
\]

The kinetic squares are interpreted as quadratic forms. This retains their coefficient derivatives and requires no expansion that might omit a first-order or scalar term.

## Complete supercharge comparison

Let `W_r` be the retained cubic superpotential with the frozen source's normalization, and set `Wtilde_r(B,Z)=W_r(B,Z−s(B))`. In the physical real basis let `c_{alpha,i}=Gamma^I_{alpha beta} psi_beta^a` for a slow coordinate `i=(I,a)`. Define

\[
Q_{{\rm flat},\alpha}=K_{B,\alpha}+K_{Z,\alpha}+\widetilde W_{{\rm r},\alpha},
\qquad
E_\alpha=\frac1{\sqrt N}\sum_{i\ {\rm slow}}c_{\alpha,i}(J^*P_Z)_i.
\]
\[
UQ_{{\rm r},\alpha}U^*=Q_{{\rm flat},\alpha}+E_\alpha,
\qquad
H_{\rm flat}=\frac1{16}\sum_\alpha Q_{{\rm flat},\alpha}^2\ge0.
\tag{19}
\]

The reference in (19) is a complete positive supercharge form. Its fermionic multiplication is not merely the translated original Yukawa. The chain rule gives the exact additional term

\[
\Xi=\frac{i}{16\sqrt N}\sum_{\alpha,i\ {\rm slow},j\ {\rm fast}}
c_{\alpha,i}J_{ji}\,\partial_{Z_j}\widetilde W_{{\rm r},\alpha},
\]
\[
H_{\rm flat}=T_B+T_Z
+\frac N2\sum_{I<J}|C_{{\rm r},IJ}(B,Z-s)|^2
+F_{\rm r}(B,Z-s)+\Xi.
\tag{20}
\]

Products of one-gamma and two-gamma matrices occur in `Xi`; they can contain three-gamma terms. It must not be silently shortened to an ordinary one-gamma Yukawa expression or discarded.

Nor does `J=O(1/r)` alone make `Xi` small: the fast derivative of the translated superpotential contains the diagonal curl, whose coefficient can be of order `r` or larger. For example, the composition `C_D D_A s` contains the range projection of `D_A L`. The complete square in (19) retains this correction without estimating it by a vanishing scalar.

Because the fast derivative coefficients in `E_alpha` commute, the full spin and CAR trace gives exactly

\[
T_J:=\frac1{16}\sum_\alpha E_\alpha^2
=\frac1{2N}|J^*P_Z|^2
\le c_\omega^2\,T_{\Omega^{-1}},
\qquad
T_{\Omega^{-1}}=\frac1{2N}\langle P_Z,\Omega^{-1}P_Z\rangle.
\tag{21}
\]

Consequently the complete supercharge square, rather than a bare-kinetic replacement, proves

\[
\boxed{
UH_{\rm r}U^*
\ge\theta H_{\rm flat}
-\frac\theta{1-\theta}c_\omega^2 T_{\Omega^{-1}},
\qquad0<\theta<1.
}
\tag{22}
\]

Every term of the complete reference has the same retained coefficient. In contrast, a direct kinetic Young estimate alone only gives `T_B` the reduced coefficient and does not justify reducing a signed complete graph Hamiltonian.

Combining (22) with the frozen source's graph comparison, on its actual cap, gives for `0<theta_0,theta_1<1`

\[
\boxed{
\begin{aligned}
UH_{N,m}U^*\ge{}&\theta_0\theta_1 H_{\rm flat}
+\frac{Nm^2}{2}\left(|B|^2+|Z-s|^2\right)\\
&-\frac{\theta_0\theta_1}{1-\theta_1}
 c_\omega^2 T_{\Omega^{-1}}
-\frac{\theta_0}{1-\theta_0}N^2
 (2\Delta\sigma^2\tau^2+\tau^4).
\end{aligned}
}
\tag{23}
\]

Equation (22) is initially a fixed-coordinate comparison on the compact core and extends to the common form domain on which its displayed weighted kinetic term is finite. The unitary transports the original `H_r` graph closure exactly; it does not by itself identify that domain with the graph domain of `H_flat`, since `E` contains an unbounded fast derivative.

For (23), suppose an actual admissible physical Dirichlet domain satisfying the fixed-graph, gap, and cap hypotheses has been supplied. On that domain the comparison extends to the massive physical Dirichlet closure at each fixed `N` and `m>0`. This is conditional domain passage and does not construct a nonempty invariant cap or a moving chart. The completed [confinement estimate](operator-audit.md#confinement-estimate) gives `H_N,m≥T+Nm²|X|²/4−32(N²−1)/m²`, so after conjugation its form norm controls `T_Z`. The frozen graph comparison controls the `UQ_rU*` column on the actual cap. Since `Q_flat=UQ_rU*−E` and the averaged square of `E` is at most `c_0²T_Z`, that same physical massive norm controls the `Q_flat` column and the weighted kinetic term. Applying the core inequality to an approximating sequence therefore extends (23) to the transported physical massive Dirichlet form domain. No uniform equivalence as `m` tends to zero is asserted.

Equations (19)–(23) keep all fast derivatives, including longitudinal ones. A frozen normal fiber is a separate construction.

## Zero-point accounting and unresolved heat step

The frequency-weighted connection estimate resolves one specific scaling issue. With `r>1` and `theta_1=1−r^{-1/2}`, the coefficient of `T_{Omega^-1}` in (23) is at most

\[
4\mu\left(\frac{\sigma^2}{\sqrt r}
+\frac{\sigma^4}{r^{5/2}}\right).
\tag{24}
\]

For an independently justified diagonal oscillator on `n` real modes with their own frequencies `omega_j`, define the normalized annihilator `a_j=(P_j−iN omega_j Z_j)/sqrt(2N omega_j)`. Its kinetic form obeys

\[
\sum_{j=1}^n\frac{P_j^2}{2N\omega_j}
\le\sum_{j=1}^n a_j^*a_j+\frac n2.
\tag{25}
\]

Thus a valid occupation comparison on the same modes would charge only `O(N²/sqrt(r))` scalar zero-point cost for bounded `mu,sigma`, without an upper bound on the frequencies. Using merely the unweighted derivative bound and multiplying by the unrestricted largest frequency would not prove that assertion.

Equation (25) is not a physical heat theorem for (23). No diagonal-oscillator domination for `H_flat` has been proved, and its longitudinal connection components have not been eliminated using the full Gauss constraint. Its perpendicular leakage, A-dependent curl, slow-output square, chain-rule fermionic term, and original half-Yukawa remain coupled. The transport alone does not control their reference heat trace. The original physical Gauss generators are unchanged abstractly and are conjugated by `U`; they are not replaced by a graph gauge algebra.

The established endpoint is the exact shift, its rank-independent full and frequency-weighted derivative, the actual transported form, and the complete comparison (23). A heat result requires a coercive reference estimate for this surviving operator together with the physical chart and longitudinal reduction. No moving spectral chart, global cover, or thermal limit follows from the translation lemma.
