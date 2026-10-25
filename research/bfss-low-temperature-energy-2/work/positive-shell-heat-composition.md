# Positive shell heat composition

A positive physical Dirichlet Hamiltonian can be warmed before an isometric chart localization, even when the localized comparison operators have negative spectrum. At the time \(\tau=b/D\), the complete Yukawa floor on a shell of radius \(D\), the original finite fermion dimension, and any inner chart debt of order \(N^2D\) cost only \(\exp(CN^2)\). The exact moving metric can then be replaced by a uniformly smaller scalar kinetic form for the scalar heat estimate.

This note records the order of the comparisons and their domain requirements. The scalar nonlinear potential integral is already proved in [dense partial bosonic heat](dense-partial-bosonic-heat.md); the geometric density input is [graph metric density reduction](graph-metric-density-reduction.md). The convolved atlas below constructs the isometric chart embedding and its inner localization budget, and the direct grid-profile count supplies the finite chart count. The conclusion concerns the region covered by the stated dense raw-target family; it does not assert coverage of every shell.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The new composition has not undergone independent review.

## Isometric comparison

Let \(H\) be a nonnegative self-adjoint operator on a Hilbert space \(\mathcal H\). Let \(K_j\) be semibounded self-adjoint operators on \(\mathcal K_j\), and write \(K=\bigoplus_jK_j\). Suppose that \(T:\mathcal H\to\bigoplus_j\mathcal K_j\) is an isometry, maps the form domain of \(H\) into the form domain of \(K\), and obeys

\[
q_H[\psi]\ge\sum_jq_{K_j}[(T\psi)_j]-\Lambda\|\psi\|^2.
\tag{1}
\]

For the application the sum is finite, all domains are bounded Dirichlet chart domains, and all heat traces below are finite. The same argument applies whenever the direct sum has the required finite heat trace.

For \(0<\tau\le\beta\), positivity gives the exact form inequality

\[
\begin{aligned}
\beta q_H[\psi]-\tau q_K[T\psi]
&=(\beta-\tau)q_H[\psi]
+\tau\bigl(q_H[\psi]-q_K[T\psi]\bigr)\\
&\ge-\tau\Lambda\|\psi\|^2.
\end{aligned}
\tag{2}
\]

Min–max therefore gives

\[
\beta\lambda_k(H)\ge\tau\lambda_k(K)-\tau\Lambda.
\tag{3}
\]

To see the direction, the image under \(T\) of each \(k\)-dimensional trial subspace is still \(k\)-dimensional. Taking the infimum over these images can only be larger than taking it over all \(k\)-dimensional subspaces of the target. No surjectivity of \(T\) is required.

Exponentiating the numerical eigenvalue inequalities and summing proves

\[
\boxed{
Z_H(\beta)
\le e^{\tau\Lambda}\sum_jZ_{K_j}(\tau),
\qquad 0<\tau\le\beta.}
\tag{4}
\]

Equivalently, one may first use \(Z_H(\beta)\le Z_H(\tau)\), and then apply localization at time \(\tau\). Neither proof requires any \(K_j\) to be nonnegative. It also does not use operator monotonicity of the exponential.

Chart-dependent constant errors can be kept separate. If

\[
q_H[\psi]\ge
\sum_j\left(q_{L_j}[(T\psi)_j]
-E_j\|(T\psi)_j\|^2\right)
-\Lambda\|\psi\|^2,
\tag{5}
\]

then

\[
\boxed{
Z_H(\beta)\le
e^{\tau\Lambda}\sum_je^{\tau E_j}Z_{L_j}(\tau).}
\tag{6}
\]

The temperature change uses the original positive source operator. One must not replace that positivity by an unsupported claim about a chart operator after a density correction, a fermion floor, a domain enlargement, or removal of a positive Gauss term.

For reference, if only \(H\ge-m\) is known, the same proof gives

\[
Z_H(\beta)\le
e^{\tau\Lambda+(\beta-\tau)m}\sum_jZ_{K_j}(\tau).
\tag{7}
\]

Thus a lower bound of order \(-N^2D\) is not a substitute for physical positivity at fixed \(\beta\): it introduces a cost proportional to \(\beta N^2D\).

An original regulator floor can be retained at the original inverse temperature. Suppose, on the same physical Dirichlet source domain,

\[
H_\mu=H_0+M_\mu,\qquad H_0\ge0,\qquad M_\mu\ge m_D,
\qquad
q_{H_0}[\psi]\ge q_K[T\psi]-E\|\psi\|^2.
\tag{7a}
\]

Then

\[
\begin{aligned}
\beta q_{H_\mu}[\psi]
&=\beta q_{H_0}[\psi]+\beta q_{M_\mu}[\psi]\\
&\ge\tau q_{H_0}[\psi]+\beta m_D\|\psi\|^2\\
&\ge\tau q_K[T\psi]
+(\beta m_D-\tau E)\|\psi\|^2.
\end{aligned}
\tag{7b}
\]

The same isometric min–max argument gives

\[
\boxed{
Z_{H_\mu}(\beta)
\le e^{-\beta m_D+\tau E}\sum_jZ_{K_j}(\tau).}
\tag{7c}
\]

This is a lower-form comparison using the actual regulator on the actual source region. It neither changes the original energy zero nor warms the regulator floor to \(\tau m_D\). Its shell suppression remains \(e^{-\beta m_D}\), as needed before a radial sum.

## Positive source domain

Let \(\Omega\) be a gauge-invariant open subset of the original Cartesian configuration space. Define \(H_{\mathrm{phys}}^{\Omega,D}\) by restricting the closed nonnegative physical BFSS form to the closure of physical spinors compactly supported in \(\Omega\). Then

\[
H_{\mathrm{phys}}^{\Omega,D}\ge0.
\tag{8}
\]

This is a restriction of the physical supercharge-square form, with the original energy zero. It is not a new boundary condition on a previously modified chart Hamiltonian. Gauge invariance of \(\Omega\) makes the simultaneous physical singlet subspace an ordinary closed Hilbert subspace on which this restriction is defined.

For a bounded shell, the original multiplication coefficients are bounded and the kinetic form controls the ordinary Dirichlet gradient up to a bounded scalar shift. Rellich compactness gives compact resolvent; restriction to the closed physical subspace preserves that property. Smoothness of the shell boundary is not needed for this form statement.

The angular operator obtained by freezing the polar radius is different: it need not be nonnegative. The established [angular shell transfer](angular-shell-heat-transfer.md) gives an angular-to-Cartesian comparison of the form

\[
Z_{B^{\Omega,D}(y)}(\beta)
\le e^{C\beta N^2}
Z_{H_{\mathrm{phys}}^{\mathcal A_{y,\Omega},D}}(\beta/2).
\tag{9}
\]

The operator on the right is the genuine positive Cartesian shell restriction. It is that operator to which (4) is applied. For \(\beta\) in a compact interval \([\beta_0,\beta_1]\), the choice

\[
0<b\le\min\{1,\beta_0/2\},
\qquad D\ge1,
\qquad \tau=b/D
\tag{10}
\]

ensures that the warm time is allowed after (9). The prefactor in (9) already has the admissible \(\exp(C_{\beta_1}N^2)\) size.

## Coarse and inner localization

The time at which an IMS error is paid must remain explicit. Suppose a coarse localization of a global physical operator has already given

\[
Z_{H_{\mathrm{global}}}(\beta)
\le e^{\beta\Lambda_{\mathrm{coarse}}}
\sum_s Z_{H_s}(\beta),
\tag{11}
\]

where each \(H_s\) is a genuine positive physical Dirichlet shell operator. One may choose a different warm time \(\tau_s=b/D_s\le\beta\) in each shell and then apply (4) to its inner chart localization:

\[
\boxed{
Z_{H_{\mathrm{global}}}(\beta)
\le e^{\beta\Lambda_{\mathrm{coarse}}}
\sum_s e^{\tau_s\Lambda_{\mathrm{inner},s}}
\sum_j Z_{K_{s,j}}(\tau_s).}
\tag{12}
\]

The coarse cost in (11) stays multiplied by \(\beta\). Warming the positive shell after (11) does not retroactively replace this cost by \(\tau_s\Lambda_{\mathrm{coarse}}\). In particular, a uniform coarse debt \(\Lambda_{\mathrm{coarse}}\le CN^2\) is sufficient at fixed positive \(\beta\), while the inner debt can have the larger allowed scale \(CN^2D_s\).

This distinction is unnecessary if the requested statement starts with one already specified physical shell. In that local statement, (4) applies directly and all subsequent chart IMS errors are paid at its warm time.

## Complete Yukawa floor

Assume that the actual chart image is contained in

\[
|X|^2\le C_0ND^2.
\tag{13}
\]

There is no separate operator-norm restriction on the buffer field. In the original fermion normalization, the complete Yukawa operator satisfies

\[
\begin{aligned}
\|F_N(X)\|
&\le4\sum_{I=1}^9
\operatorname{Tr}_{\mathrm{ad}}|\operatorname{ad}X_I|\\
&\le8N\sum_{I=1}^9\operatorname{Tr}|X_I|\\
&\le24N^{3/2}|X|\\
&\le24\sqrt{C_0}\,N^2D.
\end{aligned}
\tag{14}
\]

The first line is the finite Majorana quadratic-operator bound, with all sixteen spinor components retained. For the second line, diagonalize \(X_I\): its adjoint eigenvalues are the differences \(x_a-x_b\), and
\(\sum_{a,b}|x_a-x_b|\le2N\sum_a|x_a|\).
The third line uses \(\operatorname{Tr}|X_I|\le\sqrt N\|X_I\|_{\mathrm{HS}}\) and Cauchy–Schwarz over the nine spatial indices.

Thus on the actual chart domain,

\[
F_N(X)\succeq-E_Y1,
\qquad E_Y=24\sqrt{C_0}\,N^2D.
\tag{15}
\]

This includes every charged fermion and its coupling to the buffer. The original finite fermion dimension is

\[
D_F=2^{8(N^2-1)}.
\tag{16}
\]

It is counted once, after comparison with a scalar operator on the enlarged chart space. No independently neutral fermion or boson sector is inserted. An additional auxiliary representation would require its own explicit dimension bound; (16) refers to the original BFSS module.

At time \(\tau=b/D\), the two costs obey

\[
\log D_F+\tau E_Y
\le\bigl(8\log2+24b\sqrt{C_0}\bigr)N^2.
\tag{17}
\]

## Scalar metric comparison

In one moving chart let \(q=1+J^*J\), and suppose the exact density change has already supplied the lower kinetic form

\[
\frac1{2N}\int
\langle\nabla\psi,q^{-1}\nabla\psi\rangle\,dx
-E_{\mathrm{dens}}\|\psi\|^2.
\tag{18}
\]

The full physical normal momentum is a positive square before this inequality. It may be dropped as one whole square, with all its near, buffer, fermion, and auxiliary charges retained inside it until that step.

If \(\|J\|\le\alpha_0\), then

\[
q^{-1}\ge\kappa 1,
\qquad \kappa=(1+\alpha_0^2)^{-1}>0.
\tag{19}
\]

Write \(\iota_j(x)\) for the original tuple represented by the graph slice. Consequently, on the same bounded chart domain \(\Omega_j\),

\[
q_{\mathrm{chart},j}[\psi]
\ge q_{K_j\otimes1_{\mathcal F_N}}[\psi]
-(E_{Y,j}+E_{\mathrm{dens},j})\|\psi\|^2,
\tag{20}
\]

\[
K_j=-\frac{\kappa}{2N}\Delta_{\Omega_j,D}
+V_N(\iota_j(x)).
\tag{21}
\]

No derivative of \(q^{-1}\) is taken in (19)–(20). All derivatives needed for the density correction were already included in (18). Since the comparison is used at the warm time and the full scalar potential integral is controlled at that same time, (19) requires no separate cancellation of fermion and boson ground energies.

The original physical range of each chart is a subspace of the target chart form domain. Enlarging that target to the full Dirichlet space of vector-valued functions is allowed in min–max: it can only lower the target eigenvalues. The resulting scalar target has heat trace exactly \(D_FZ_{K_j}(\tau)\).

Golden–Thompson followed by the free Dirichlet heat-kernel bound gives, in chart dimension \(M_j\),

\[
Z_{K_j}(\tau)
\le
\left(\frac{N}{2\pi\kappa\tau}\right)^{M_j/2}
\int_{\Omega_j}e^{-\tau V_N(\iota_j(x))}\,dx.
\tag{22}
\]

The domain need not be a Cartesian product. A nonnegative unbounded scalar potential can first be truncated and then restored by monotone form convergence. In the present bounded chart domain the original polynomial potential is already bounded.

The floor (15) is taken before any enlargement of a fast Gaussian integration image in (22). Such an integral enlargement is only an estimate for a scalar integral; it does not extend the Yukawa multiplication operator to an unbounded region on which (13) would fail.

## Convolved chart localization

The isometry in (1) can be constructed from ordinary chart images using [convolved gauge chart partition](convolved-gauge-chart-partition.md) and [chart fiber compression](chart-fiber-compression.md). The required geometric premises are two different neighborhood inclusions.

Let \(\mathcal D\) be the gauge-invariant open physical target, and let \(U_j\) be finitely many inner ordinary images with injective outer chart images \(V_j\). Let \(\mathcal B_k\) be the gauge-invariant symmetric tuple operator-norm ball of radius \(k\). Assume

\[
\overline{U_j}+\mathcal B_k\subset V_j,
\qquad
\mathcal D+\mathcal B_k\subset\mathcal O,
\qquad
\mathcal O=\bigcup_jG U_j.
\tag{A1}
\]

The first inclusion is into the ordinary image \(V_j\), not merely its gauge saturation. The second is the separate margin for the target coverage. Assume also that the relevant outer images lie in \(|X|\le C\sqrt N D\), that their chart metrics and geometric density bounds are uniform, and that there is an even gauge-invariant compactly supported probability kernel \(\gamma\) with

\[
\operatorname{supp}\gamma\subset\mathcal B_k,
\qquad
I_\gamma:=\int\frac{|\nabla\gamma|^2}{\gamma}\,dX
\le C\frac{N^3}{k^2}.
\tag{A2}
\]

Haar measure on \(G=SU(N)\) is normalized to one. Define

\[
A_0(X)=\sum_j\int_G1_{U_j}(gX)\,dg,
\qquad
p_j(X)=
\begin{cases}
1_{U_j}(X)/A_0(X),&X\in\mathcal O,\\
0,&X\notin\mathcal O,
\end{cases}
\qquad
p_0=1_{\mathcal O^c}.
\tag{A3}
\]

Although \(A_0\) need not have a quantitative lower bound, the \(p_j\) are locally integrable. On an invariant compact set \(K\), orbit averaging gives
\(\int_K\sum_jp_j\,dX=|K\cap\mathcal O|\).
Every compact set is contained in an invariant compact set, which proves the claim.

Set

\[
a_j=\gamma*p_j,\qquad \chi_j=\sqrt{a_j},
\qquad j=0,1,\ldots,L.
\tag{A4}
\]

Convolution commutes with the gauge action. Since
\(\sum_{j=0}^L\int_Gp_j(gX)\,dg=1\), one obtains the exact global identity

\[
\boxed{\sum_{j=0}^L\int_G\chi_j(gX)^2\,dg=1.}
\tag{A5}
\]

By (A1), \(\chi_0\) vanishes on \(\mathcal D\), while \(\chi_j\) is supported inside \(V_j\) for \(j\ge1\). Thus no zeroth target chart remains for a Dirichlet source supported in \(\mathcal D\).

The Fisher estimate follows directly from weighted Cauchy–Schwarz:

\[
4|\nabla\chi_j|^2
\le
\left(\frac{|\nabla\gamma|^2}{\gamma}*p_j\right).
\tag{A6}
\]

Orbit averaging, summing over \(j\), and using the seed identity preceding (A5) prove

\[
\boxed{
\sum_{j=0}^L\int_G
|\nabla(\chi_j\circ g)(X)|^2\,dg
\le\frac{I_\gamma}{4}.}
\tag{A7}
\]

The square roots in (A4) are admissible form cutoffs; the identities may first be used on smooth chart cores and then extended by the usual approximation and Dirichlet form closure. The bound (A7) does not contain \(A_0^{-1}\) or a chart-overlap multiplicity.

The exact orbit-averaged IMS identity now costs

\[
\boxed{
\Lambda_{\mathrm{inner}}\le\frac{I_\gamma}{8N}
\le C\frac{N^2}{k^2}.}
\tag{A8}
\]

For a physical source, gauge covariance makes the norm, the full multiplication energy density, and the kinetic energy density invariant. Therefore integrating the continuous family \(\chi_j\circ g\) over \(g\) is equivalent, in the norm and energy identities, to summing the ordinary localized vectors \(\chi_j\Psi\). These localized vectors need not themselves satisfy a separate Gauss condition. The positivity used for warming is still that of the unlocalized physical Dirichlet source.

Here is why the nonproduct cutoffs in (A4) cause no additional negative density term. Write an outer chart as

\[
\Phi_j(w,x)=\operatorname{Ad}(e^{iw})\iota_j(x),
\qquad
\mathcal J_{j,w}(x)>0,
\qquad Q_j(x)=q_j(x)^{-1}.
\tag{A9}
\]

For a physical vector,
\(\Psi(\Phi_j(w,x))=\rho(e^{iw})f_j(x)\)
in the original fixed fermion module. Put

\[
c_j(w,x)=\chi_j(\Phi_j(w,x)),
\qquad
r_j(x)=\int c_j(w,x)^2\mathcal J_{j,w}(x)\,dw,
\]
\[
\psi_j(x)=\sqrt{r_j(x)}f_j(x),
\qquad
\omega_{j,x}(w)=
\frac{c_j(w,x)\sqrt{\mathcal J_{j,w}(x)}}{\sqrt{r_j(x)}}.
\tag{A10}
\]

The last formula is used where \(r_j>0\). It is a real normalized vector in \(L^2(dw)\). Ordinary change of variables and (A5) give

\[
\boxed{\sum_{j=1}^L\|\psi_j\|_{L^2(dx;\mathcal F_N)}^2
=\|\Psi\|_{\mathrm{phys}}^2.}
\tag{A11}
\]

For each fixed \(w\), define the geometric scalar correction with its physical kinetic coefficient,

\[
\mathcal V_{j,w}(x)=
\frac1{2N\sqrt{\mathcal J_{j,w}(x)}}
\operatorname{div}_x
\left(Q_j(x)\nabla_x\sqrt{\mathcal J_{j,w}(x)}\right).
\tag{A12}
\]

Conjugate this geometric density before compressing the \(w\) fiber. Since \(Q_j\) is independent of \(w\), differentiation of
\(\int\omega_{j,x}(w)^2dw=1\)
removes the cross term and gives

\[
\begin{aligned}
\frac1{2N}\int dw\,dx\,\mathcal J_{j,w}
|\nabla_x(c_jf_j)|_{Q_j}^2
={}&
\frac1{2N}\int dx\,|\nabla\psi_j|_{Q_j}^2\\
&+\int dx\,\left[
\int\omega_{j,x}(w)^2\mathcal V_{j,w}(x)\,dw
+\frac1{2N}\int|\nabla_x\omega_{j,x}(w)|_{Q_j}^2dw
\right]|\psi_j(x)|^2.
\end{aligned}
\tag{A13}
\]

The last term is the nonnegative derivative energy of the normalized one-dimensional fiber. The uniform fixed-\(w\) density theorem gives
\(\mathcal V_{j,w}\ge-E_{\mathrm{dens},j}\).
Consequently (A13) retains the actual metric and loses only that already established geometric debt. One does not need a new bound for derivatives of \(\log r_j\), whose cutoff weight depends on \(x\).

The full multiplication potential and Yukawa operator are independent of \(w\) after the displayed unitary pullback, so (A10) preserves their complete matrix expectations. The remaining normal momentum contribution is a nonnegative square, including the group-coordinate cutoff derivatives and all original Gauss charges. Dropping it does not require an independently neutral fast sector.

Thus (A8), (A11), and (A13) construct the isometric comparison (23) under the neighborhood, chart, and scalar-domain hypotheses above. There is one slice target for each \(j\); the continuous parameter \(w\) supplies no additional independent heat multiplicity. The only cutoff cost is the ambient IMS debt in (A8), which has not been canceled by the positive fiber term.

For the moving-core construction, the neighborhood premises have the following explicit sufficient condition, proved in [convolved gauge chart partition](convolved-gauge-chart-partition.md). Use a common far threshold \(\rho\), include every far core pair required by the injectivity theorem, and let \(m_{\mathrm{cell}}\ge1\) bound the number of core cells in each member of the finite family. This cell count is different from the selected color dimension \(\dim E\).

Let the raw target set \(T_j\) for each profile satisfy

\[
\max_{p,I}\|B_{p,I}\|\le\rho/768,
\qquad
\|U_{\mathrm{off}}\|_*\le\rho/80000,
\qquad
|X|\le\sqrt N D,
\tag{A14}
\]

and suppose the invariant physical region obeys
\(\mathcal D\subset\bigcup_jG T_j\).
Take the open ordinary seed and the common smoothing radius

\[
U_j:\quad
\max_{p,I}\|B_{p,I}\|<\rho/384,\quad
\|U_{\mathrm{off}}\|_*<\rho/40000,\quad
|X|<\tfrac32\sqrt N D,
\]
\[
k=\min\left\{\frac{\rho}{400000\sqrt{m_{\mathrm{cell}}}},\frac D{12}\right\}.
\tag{A15}
\]

A perturbation in \(\mathcal B_k\) changes the diagonal block width by at most \(k\), the offcell row norm by at most \(3\sqrt{m_{\mathrm{cell}}}\,k\), and the Hilbert–Schmidt norm by at most \(3\sqrt N k\). Hence \(T_j+\mathcal B_k\subset U_j\), while \(\overline{U_j}+\mathcal B_k\) lies strictly inside the established raw solver region with widths \(\rho/96,\rho/10000\) and radius \(2\sqrt N D\). The one-exponential theorem places this enlarged seed inside its ordinary injective image. This proves both inclusions in (A1) for the covered target; ordinary-image thickness is not an additional unproved premise for these nested raw tubes.

The resulting outer moving slice satisfies

\[
\max_{p,I}\|B_{p,I}\|\le\rho/48,
\qquad \|U_{\mathrm{off}}\|_*<\rho/1000,
\qquad |X|<2\sqrt N D.
\tag{A16}
\]

These bounds also supply the tube hypotheses of the scalar potential estimate. In its notation \(A=b+V_{\mathrm{near}}+\beta\), \(Y=Y_E\), and \(Y=T_Ah\), row-mask contraction gives

\[
K_0\le(1/48+1/1000)\rho,
\qquad K_1\le\rho/1000,
\qquad
\|T_A\|\le\sqrt{1+\alpha^2}<1.011,
\]
\[
\alpha^2\le(1/7)^2+(0.006/0.875)^2,
\qquad
\delta_{\mathrm{graph}}=\frac{8\|T_A\|(K_0+K_1)}{\rho}<0.19.
\tag{A17}
\]

Thus the projected nonlinear bracket map used in the dense scalar heat integral is an injective perturbation of the identity on each fast fiber. This implication includes arbitrary buffer blocks; their contribution to that projected derivative vanishes as established in the scalar potential lemma.

The common outer radius in (A16) gives \(C_0=4\) in (13), hence the full Yukawa floor \(E_Y\le48N^2D\). It also gives the retained-coordinate radius \(|A|\le2\sqrt N D\), since \(A\) is an orthogonal color projection of the original tuple. Both estimates hold on the entire outer chart domain used for the scalar comparison.

Finally, (A8) and (A15) give the explicit physical inner cost

\[
\boxed{
\Lambda_{\mathrm{inner}}\le
CN^2\left(\frac{m_{\mathrm{cell}}}{\rho^2}+\frac1{D^2}\right).}
\tag{A18}
\]

The smoothing and compression therefore establish the isometry and its quantitative cost once the finite raw target family in (A14) covers the physical region. They make no assertion that every shell admits such a dense profile family.

## Warm debt budget

Suppose the physical shell has an exact isometric localization into \(L\) such charts and

\[
q_{H_{\mathrm{phys}}^{\Omega,D}}[\Psi]
\ge\sum_{j=1}^L
q_{K_j\otimes1_{\mathcal F_N}}[(T\Psi)_j]
-(E_Y+E_{\mathrm{dens}}+\Lambda_{\mathrm{inner}})\|\Psi\|^2.
\tag{23}
\]

The isometry includes any orbit averaging and chart normalization. Pointwise chart coverage or a determinant formula alone is not a replacement for this norm identity and form comparison.

Combining (4), (16), and (23) gives the precise local composition

\[
\boxed{
Z_{H_{\mathrm{phys}}^{\Omega,D}}(\beta)
\le
D_F\exp\!\left[
\frac bD(E_Y+E_{\mathrm{dens}}+\Lambda_{\mathrm{inner}})
\right]
\sum_{j=1}^L Z_{K_j}(b/D).}
\tag{24}
\]

In the dense selected-root region, [dense partial bosonic heat](dense-partial-bosonic-heat.md) proves

\[
\log Z_{K_j}(b/D)
\le C N^2+C f_j\log(\mathrm e+D)
\tag{25}
\]

under its explicit tube, center-density, retained-radius, and fixed ellipticity hypotheses. The center-density estimate is applied to the complete product of selected root lengths; replacing every length by the minimum gap would lose its conclusion.

If

\[
\log L\le C N^2,\qquad
E_{\mathrm{dens}}+\Lambda_{\mathrm{inner}}\le CN^2D,
\qquad
f_j\le f_*,
\tag{26}
\]

then (17), (24), and (25) give

\[
\boxed{
\log Z_{H_{\mathrm{phys}}^{\Omega,D}}(\beta)
\le CN^2+C f_*\log(\mathrm e+D).}
\tag{27}
\]

In particular, \(f_*\le C_1N^2/\log(\mathrm e+D)+C_2N\) gives the desired local scale \(CN^2+CN\log(\mathrm e+D)\). Constants can be uniform for \(\beta\) in a fixed compact positive interval by (10).

One can also allow \(\log L\le CN^2+CN\log(\mathrm e+D)\). The extra term is explicit; when the retained space includes the Cartan directions, \(f_*\ge N-1\), it is absorbed into the \(Cf_*\log(\mathrm e+D)\) term for \(N\ge2\).

The moving density contribution already proved in the linked graph notes is

\[
E_{\mathrm{dens}}\le C\frac{n\,\dim E}{N\rho^2},
\tag{28}
\]

with \(n\le N\). Its contribution to the logarithm in (24) is \(Cb\,n\dim E/(ND\rho^2)\); this quantity, together with the actual inner IMS cost, is what must be checked against (26).

For example, suppose the finite covered family has fixed-exponent bounds

\[
m_{\mathrm{cell}}(D)\le C\log(\mathrm e+D)^a,
\qquad
\rho(D)\ge c\,D/\log(\mathrm e+D)^s,
\qquad D\ge1.
\tag{29}
\]

Then (A18) and (28), with \(\dim E\le N^2\), give

\[
\boxed{
\frac bD\bigl(\Lambda_{\mathrm{inner}}+E_{\mathrm{dens}}\bigr)
\le CN^2
\left[
\frac{\log(\mathrm e+D)^{a+2s}
+\log(\mathrm e+D)^{2s}+1}{D^3}
\right]
\le C' N^2.}
\tag{30}
\]

Thus the polylogarithmic geometric losses meet the warm debt budget uniformly. Under the finite raw-seed coverage (A14), the center-density profile of the scalar heat lemma, the stated finite chart count, and \(f_*\le C_1N^2/\log(\mathrm e+D)+C_2N\), this proves the local physical bound \(CN^2+CN\log(\mathrm e+D)\) for the logarithmic heat trace.

Here is the concrete grid-family instantiation, so the chart count need not be a separate unproved estimate. The fixed grid in [raw chart thickness](raw-chart-thickness.md) has cell diameter \(a_{\mathrm{grid}}\rho\), covers the ball of radius \(RD\), and has

\[
M_{\mathrm{grid}}\le
C\left(1+\frac{RD}{a_{\mathrm{grid}}\rho}\right)^9,
\qquad
L_{\mathrm{chart}}\le
2^N(M_{\mathrm{grid}}+1)^N.
\tag{31}
\]

Here \(a_{\mathrm{grid}}>0\) is a fixed sufficiently small numerical constant. Cell occupancies and buffer-rank profiles determine the finite labels after exact cellwise unitary alignment. The raw seed contains all continuous matrix and buffer coordinates with that label; those coordinates introduce no additional net. Replacing the continuous cell means by the fixed grid centers preserves the raw-width estimate and changes the pair-density constant only by a fixed factor, as shown in the cited count.

For fixed \(\nu>0\), take

\[
\ell_D=\log(\mathrm e+D),\qquad
R=\sqrt{\ell_D},\qquad
\rho=D/\ell_D^{1/\nu}.
\]

Since \(m_{\mathrm{cell}}\le M_{\mathrm{grid}}\), equations (A15) and (31) give

\[
\boxed{
\begin{aligned}
M_{\mathrm{grid}}&\le C\ell_D^{9/2+9/\nu},\\
k^{-2}&\le C D^{-2}\ell_D^{9/2+11/\nu},\\
\log L_{\mathrm{chart}}&\le CN(1+\log\ell_D).
\end{aligned}}
\tag{32}
\]

Thus the inner IMS logarithmic cost at \(\tau=b/D\) is at most
\(CN^2D^{-3}\ell_D^{9/2+11/\nu}\le C'N^2\).
The density cost is bounded by \(CN^2D^{-3}\ell_D^{2/\nu}\le C'N^2\). The finite chart sum is also within the claimed logarithmic scale.

Consequently, consider the region covered by a family of these raw targets, restricted to profiles with
\(\mathcal M_j(t)\le A_0N^2(t/D)^\nu\) for \(\rho\le t\le D\) and
\(f_j\le C_1N^2/\ell_D+C_2N\).
With \(H_0\) the original massless physical operator, every genuine invariant physical Dirichlet region \(\Omega\) inside that covered region obeys

\[
\boxed{
\log Z_{H_0^{\Omega,D}}(\beta)
\le CN^2+CN\log(\mathrm e+D).}
\tag{33}
\]

The superscript \(D\) on an operator denotes Dirichlet realization; the scalar \(D\ge1\) is the radius and center-profile scale. Constants in (33) are uniform on compact positive \(\beta\) intervals and depend only on the fixed profile and grid constants. If the original regulated operator satisfies the source-domain floor in (7a), the same comparison gives

\[
\boxed{
\log Z_{H_\mu^{\Omega,D}}(\beta)
\le-\beta m_D+CN^2+CN\log(\mathrm e+D).}
\tag{34}
\]

All inner geometric and Yukawa debts in this last bound are paid at \(b/D\), while the regulator suppression retains the original \(\beta\). Any coarse IMS or angular-to-shell cost incurred earlier stays at its originally stated inverse temperature.

The scalar warming does not remove the large-collision obstruction when \(f_*\) is extensive. The conclusion concerns the specified finite dense family and its covered physical region. It does not assert coverage of every angular or Cartesian shell.
