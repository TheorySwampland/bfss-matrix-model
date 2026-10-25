# Dense partial bosonic heat

The actual nonlinear bosonic potential has a useful heat-integral bound on a dense selected-root tube. A projected bracket map is an injective perturbation of the identity on the fast operator-norm ball. Changing variables in this finite-dimensional integral keeps every constant background commutator, allows arbitrary buffer fields, and gives the determinant of the selected root lengths. At the warm time \(\tau=b/D\), a density bound on the centers controls this determinant cost by \(O(N^2)\).

Combined with the full Yukawa floor and positivity of the actual physical Hamiltonian before localization, this supplies a heat comparison with exponent \(CN^2+Cf\log(\mathrm e+D)\), conditional on the separate physical slice embedding and its chart budget. The fast potential is the genuine quartic potential. No favorable spinor, independent weak Laplacian inside a selected Dirac square, or freezing of the retained background is required for the potential estimate.

This is specific to a region with only \(f\) retained colors and the density hypothesis below. It does not repair the large-collision obstruction to the unrestricted warm bosonic route. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The calculation is new and has not undergone independent review. The prior [warm bosonic shell transfer](warm-bosonic-shell-transfer.md) supplies the physical positivity and Yukawa comparison; [partial root Coulomb slice](partial-root-coulomb-slice.md) describes the separate chart embedding.

## Fixed partial slice

Let \(g=N^2-1\), and use the real Hermitian color bracket \([X,Y]_R=-i[X,Y]\) with the trace metric. Fix a commuting tuple \(C\), and select any union \(E\) of its real root planes with lengths \(r_e\ge\rho>0\). Put

\[
m=\dim E=2\sum_e w_e,\qquad
F=E^\perp,\qquad f=\dim F=g-m,
\]
\[
H=E^9\cap\ker\mathcal G_C^*,\qquad
S=H\oplus F^9,\qquad
d_h=\dim H=8m,\quad d_w=9f.
\tag{1}
\]

No closure under brackets is assumed for \(E\) or \(F\). The fixed partial slice contains \(C\), and every point in it has a unique orthogonal decomposition

\[
X=A+Y,\qquad A\in F^9,\quad Y\in H.
\tag{2}
\]

Let \(P\) commute with all \(C_I\) and contain every selected root in its core \(P\mathbb C^N\). On the domain under consideration assume

\[
\max_I\|P(A_I-C_I)P\|_{\rm op}\le K_0,\qquad
\max_I\|Y_I\|_{\rm op}<K_1,
\]
\[
\boxed{\delta:=8(K_0+K_1)/\rho<1.}
\tag{3}
\]

The blocks \(A_{PQ},A_{QP},A_{QQ}\), with \(Q=1-P\), may be arbitrarily large subject to any separately imposed ambient radius bound. They belong to retained colors. A fixed sufficiently small ratio in (3) is enough; no logarithmic shrinking condition on that ratio is needed.

## Bracket projection

Let \(\mathcal W=\bigwedge^2\mathbb R^9\otimes\mathfrak g\), with norm obtained by summing over \(I<J\). Define

\[
\mathcal K(X)_{IJ}=[X_I,X_J]_R,\qquad
V_N(X)=\frac N2\|\mathcal K(X)\|^2,
\]
\[
(\mathcal L_CY)_{IJ}
=[C_I,Y_J]_R+[Y_I,C_J]_R.
\tag{4}
\]

This convention agrees with \(N/4\) times the sum over all ordered \(I,J\). On one selected real root plane, the commuting adjoint matrices are the root components times a fixed orthogonal complex structure. The wedge identity gives

\[
\|\mathcal L_CY\|^2
=r_e^2\sum_I\|Y_I\|^2
-\left\|\sum_I(c_a^I-c_b^I)Y_I\right\|^2.
\]

The last term vanishes on \(H\). Consequently, with \(\mathsf R_h\) equal to \(r_e\) on the corresponding fast coordinates,

\[
\boxed{
\mathcal L_C^*\mathcal L_C|_H=\mathsf R_h^2,\qquad
U_0:=\mathcal L_C|_H\mathsf R_h^{-1}
\text{ is an isometry}.
}
\tag{5}
\]

Its range lies in two-form components with color in \(E\). Each selected root pair contributes \(16w_e\) real fast coordinates, so

\[
\det\mathsf R_h=\prod_e r_e^{16w_e}.
\tag{6}
\]

## Nonlinear coordinate map

Fix any retained background \(A\) satisfying (3). On the convex open fast ball

\[
\mathcal B=\{Y\in H:\max_I\|Y_I\|_{\rm op}<K_1\}
\]

define

\[
\boxed{
\Phi_A(Y)=\mathsf R_h^{-1}U_0^*\mathcal K(A+Y)\in H.
}
\tag{7}
\]

The constant \(\Phi_A(0)\) is unrestricted. Differentiation in \(h\in H\) gives

\[
D\Phi_A(Y)h
=h+\mathsf R_h^{-1}U_0^*
\bigl(\mathcal L_{A-C}h+\mathcal L_Yh\bigr).
\tag{8}
\]

Because \(h\) is supported in the core and \(U_0\) has color in \(E\), every contribution involving an offcore block of \(A-C\) vanishes under \(U_0^*\). Only \(P(A-C)P\) is present in the error in (8).

For a tuple \(Z\) with \(\max_I\|Z_I\|_{\rm op}\le K\), the commutator inequality gives

\[
\begin{aligned}
\|\mathcal L_Zh\|^2
&\le8K^2\sum_{I<J}
\bigl(\|h_I\|_{\rm HS}^2+\|h_J\|_{\rm HS}^2\bigr)\\
&=64K^2\|h\|^2.
\end{aligned}
\tag{9}
\]

Each spatial component appears in eight pairs. Equations (3), (8), (9) imply

\[
\boxed{
\sup_{Y\in\mathcal B}\|D\Phi_A(Y)-1_H\|\le\delta<1.
}
\tag{10}
\]

Integrating along the line segment between two points of this convex ball gives

\[
\|\Phi_A(Y)-\Phi_A(Y')-(Y-Y')\|
\le\delta\|Y-Y'\|,
\]
\[
\|\Phi_A(Y)-\Phi_A(Y')\|
\ge(1-\delta)\|Y-Y'\|.
\tag{11}
\]

Thus \(\Phi_A\) is injective on the whole fast ball, and

\[
|\det D\Phi_A(Y)|\ge(1-\delta)^{d_h}.
\tag{12}
\]

This is a change of variables in a potential integral. No kinetic operator is transformed, so no differentiated Jacobian or metric is being omitted.

## Exact fast potential integral

Projection onto the range of \(U_0\) gives

\[
V_N(A+Y)
\ge\frac N2\|U_0^*\mathcal K(A+Y)\|^2
=\frac N2\|\mathsf R_h\Phi_A(Y)\|^2.
\tag{13}
\]

For any measurable fast domain \(\Omega_A\subset\mathcal B\), change variables using (11)–(12), then enlarge the image to all of \(H\). For every \(\tau>0\),

\[
\boxed{
\int_{\Omega_A}e^{-\tau V_N(A+Y)}\,dY
\le
(1-\delta)^{-d_h}
\left(\frac{2\pi}{\tau N}\right)^{d_h/2}
\frac1{\det\mathsf R_h}.
}
\tag{14}
\]

The constant background commutator is inside \(\Phi_A\); its shift of the image does not change the enlarged Gaussian integral. The estimate is uniform in \(A\), including all buffer blocks. The fibers \(\Omega_A\) need not factor or have a regular boundary. No Taylor remainder inequality for the potential or affine-background scalar debt is used.

## Linear vertical graph

The same estimate holds in fast graph coordinates \(h\in H\), with

\[
Y=T_Ah,\qquad T_A=1_H+U B_A,\qquad
U=\mathcal G_C|_E(\mathcal G_C^*\mathcal G_C|_E)^{-1/2},
\]
\[
T_A:H\longrightarrow E^9,\qquad \|T_A\|\le t_0.
\tag{15}
\]

Here \(B_A:H\to E\) is any fixed linear map for each retained background \(A\). It can vary with \(A\); no derivative in \(A\) enters the potential integral. The reference identity

\[
\mathcal L_CU=0
\tag{16}
\]

follows by differentiating the zero bracket of the commuting tuple along an infinitesimal gauge orbit. Therefore \(\mathcal L_CT_Ah=\mathcal L_Ch\) exactly.

Use \(\Phi_A(h)=\mathsf R_h^{-1}U_0^*\mathcal K(A+T_Ah)\). On the convex set \(\max_I\|(T_Ah)_I\|_{\rm op}<K_1\), its derivative differs from the identity by at most

\[
\boxed{\delta_{\rm graph}=8t_0(K_0+K_1)/\rho.}
\tag{17}
\]

When \(\delta_{\rm graph}<1\), equations (11)–(14) hold in the original \(h\) measure with this value of \(\delta\). This applies in particular to a nearby linear normal plane described as a graph over \(H\). Any kinetic metric and density in the \((A,h)\) chart must be handled separately before the scalar heat comparison below.

## Scalar Dirichlet heat

Let \(\Omega\) be a bounded open domain in the ordinary coordinates \((A,Y)\), or \((A,h)\) of (15), satisfying the preceding hypotheses. Its retained projection is contained in a measurable set \(\Omega_w\subset F^9\). Fix \(\kappa>0\), and let

\[
K_\Omega=-\frac{\kappa}{2N}\Delta_{\Omega,D}
+V_N(X(A,h)).
\tag{18}
\]

The fixed-slice case is \(h=Y\). Golden–Thompson and the free upper bound on the Dirichlet heat-kernel diagonal give

\[
\operatorname{Tr}e^{-\tau K_\Omega}
\le
\left(\frac{N}{2\pi\kappa\tau}\right)^{(d_h+d_w)/2}
\int_\Omega e^{-\tau V_N(X)}\,dA\,dh.
\tag{19}
\]

One may first truncate the nonnegative potential and use semigroup monotone convergence. Fubini and (14) yield

\[
\boxed{
\operatorname{Tr}e^{-\tau K_\Omega}
\le
(1-\delta)^{-d_h}\kappa^{-d_h/2}
\prod_e(\tau r_e)^{-16w_e}
\left(\frac{N}{2\pi\kappa\tau}\right)^{d_w/2}
|\Omega_w|.
}
\tag{20}
\]

The actual quartic potential is on the left. The right side need not be interpreted as the heat trace of a new tensor-product Hamiltonian. A fixed lower bound on \(\kappa\) costs only \(e^{CN^2}\).

## Dense center profile

Assume that, for fixed \(A_0,\nu>0\) and \(D\ge1\),

\[
\mathcal M(t):=\sum_{e:r_e\le t}w_e
\le A_0N^2(t/D)^\nu,
\qquad \rho\le t\le D.
\tag{21}
\]

This count vanishes for \(t<\rho\). If \(\rho>D\), the interval is empty and the following logarithmic cost is zero. The layer-cake identity gives

\[
\boxed{
\sum_e w_e\log_+(D/r_e)
=\int_0^D\frac{\mathcal M(t)}t\,dt
\le\frac{A_0}{\nu}N^2.
}
\tag{22}
\]

For fixed \(b>0\), choose \(\tau=b/D\). Then

\[
-16\sum_e w_e\log(\tau r_e)
\le16\sum_e w_e\log_+(D/r_e)
+16\Bigl(\sum_e w_e\Bigr)\log_+(1/b)
\le C_{A_0,\nu,b}N^2.
\tag{23}
\]

Roots longer than \(D\) improve the upper bound. No minimum-gap estimate is substituted for the whole determinant. In particular, \(\rho=D/\log(\mathrm e+D)^{1/\nu}\) is compatible with (22).

Suppose also that

\[
\Omega_w\subset\{A\in F^9:|A|^2\le C_0ND^2\}.
\tag{24}
\]

The Euclidean ball-volume bound gives

\[
\left(\frac N{2\pi\kappa\tau}\right)^{d_w/2}|\Omega_w|
\le
\left(\frac{eC_0N^2D^2}{\kappa\tau d_w}\right)^{d_w/2}.
\tag{25}
\]

For \(d_w=0\), omit the factor. Replacing its base by one plus itself and using \(d_w\log(1+N^2/d_w)\le N^2\), equations (20), (23), (25) imply

\[
\boxed{
\log\operatorname{Tr}e^{-(b/D)K_\Omega}
\le CN^2+Cf\log(\mathrm e+D).
}
\tag{26}
\]

Constants depend on \(A_0,\nu,b,C_0\), a positive lower bound on \(\kappa\), and an upper bound \(\delta\le\delta_*<1\). They are independent of \(N,D,\rho\) and the buffer operator norm. If \(f\le C_1N^2/\log(\mathrm e+D)+C_2N\), this becomes \(CN^2+CN\log(\mathrm e+D)\); the Cartan term is explicit.

## Physical warm comparison

The full fermion dimension is \(2^{8g}\), and on a normalized-radius region \(|X|^2\le CND^2\), the original Yukawa multiplication operator obeys

\[
F_N(X)\succeq-CN^2D.
\tag{27}
\]

This is the trace-norm estimate from the prior warm comparison: its one-particle adjoint matrix has Hilbert–Schmidt square at most \(CN|X|^2\) and rank \(O(N^2)\), so its trace norm is at most \(CN^2D\). No rank-independent bound on the largest matrix operator norm is used.

Let \(H_{\rm phys}\ge0\) be the actual physical Dirichlet or shell operator. This positivity is taken before removing constraints, enlarging a slice domain, or dropping a positive Gauss term. Suppose a separately established chart construction gives an isometry \(J\) from its form domain into a direct sum of ordinary chart form domains, with

\[
q_{H_{\rm phys}}[\Psi]
\ge
\sum_jq_{K_{\Omega_j}\otimes1_{\rm F}}[(J\Psi)_j]
-(CN^2D+E_{\rm geom})\|\Psi\|^2.
\tag{28}
\]

All chart domains must satisfy the preceding scalar hypotheses with uniform constants. The geometric cost includes density and IMS localization; the chart count must also be bounded.

For \(0<\tau\le\beta\), apply positivity to the actual physical operator first. Min–max after (28) gives

\[
\boxed{
\operatorname{Tr}_{\rm phys}e^{-\beta H_{\rm phys}}
\le\operatorname{Tr}_{\rm phys}e^{-\tau H_{\rm phys}}
\le
e^{\tau(CN^2D+E_{\rm geom})}
2^{8g}\sum_j\operatorname{Tr}e^{-\tau K_{\Omega_j}}.
}
\tag{29}
\]

No localized or variationally enlarged slice Hamiltonian is assumed nonnegative. It is also valid to establish the chart IMS comparison directly at the warm time; the physical monotonicity step remains prior to it.

Choose \(\tau=b/D\le\beta\), with fixed \(b>0\). If the chart count is at most \(e^{CN^2}\) and \(E_{\rm geom}\le CN^2D\), equations (26), (29) yield

\[
\boxed{
\log\operatorname{Tr}_{\rm phys}e^{-\beta H_{\rm phys}}
\le CN^2+Cf\log(\mathrm e+D).
}
\tag{30}
\]

For fixed \(\beta>0\), one may take \(b=\min\{1,\beta\}\), because \(D\ge1\). Constants then depend on \(\beta\). A geometric floor at a larger scale must be rechecked against the same warm-time budget.

## Scope

Equation (26) is an unconditional nonlinear scalar heat estimate under the explicit slice or graph, tube, density, radius and kinetic hypotheses above. The background constant, normal quartic term, root mixing and buffer field are included exactly in the potential integral. Only a fixed small core-width ratio is needed.

Equation (30) is conditional on the physical embedding (28) and its geometry budget. This note does not construct that atlas, cover every point of the desired shell, or control regions with an extensive retained color dimension. Large coincident blocks violate the small-\(f\) premise and remain consistent with the earlier [warm collision obstruction](warm-bosonic-collision-obstruction.md).

This alternative resolves the local nonlinear potential estimate without extracting an independent weak Laplacian from a shared-Clifford supercharge square. The exact limitation of that extraction is recorded in [weak kinetic Clifford obstruction](weak-kinetic-clifford-obstruction.md). The required physical connection is now constructed for the finite dense raw-target family in [positive shell heat composition](positive-shell-heat-composition.md), using the convolved gauge partition and exact moving-density bound. Coverage of regions outside that family remains separate.
