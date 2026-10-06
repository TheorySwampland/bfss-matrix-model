# Sparse root graph physical slice

## Result and boundary

The proposed partial fast orbit coordinates do give a quantitative injective chart with controlled metric and ordinary volume, without any upper bound on fast gaps. The full singlet space on a nonempty invariant localization admits an exact restriction isometry into the normal slice with an explicitly identified weight. Its physical kinetic energy bounds the intrinsic slice kinetic energy below, retaining fast coefficient exactly one. This yields an actual local singlet form comparison and an extended heat inequality.

A separate direct bundle heat theorem also succeeds: under a metric-unitary base connection and an actual closed-form inclusion, the complete bundle trace is bounded by the scalar base heat diagonal times the already proved interacting fiber trace. The oscillator and Clifford eigenvectors used to compute that fiber trace need not be differentiated.

These statements do not yet give the desired finite physical local heat allowance. The true restriction weight contains a full-group Haar average, not only the controlled ordinary coordinate Jacobian. Its derivative terms, the transported coherent graph comparison, and the passage from the weighted chart domain to the frozen Dirichlet fiber domain remain to be supplied. The distinction is explicit below.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [task](../msg/live-graph-slice-task18.md) govern this work. The accepted [frozen heat theorem](sparse-root-graph-frozen-heat.md), graph form, and graph shift remain unchanged. Full proofs are in the independently checked [coordinate theorem](../msg/live-graph-slice-coordinate18.md), [Gauss and measure interface](../msg/live-graph-slice-gauss18.md), and [direct bundle heat theorem](../msg/live-graph-slice-bundle-heat18.md).

This source promotes the [reviewed assembly](../msg/live-graph-slice-response18.md), preserving all 25 numbered displays and their stated scope. The [independent assembly review](sparse-root-graph-slice-review.md) and [root readback](../msg/live-graph-slice-root-read18.md) record the completed checks.

## Quantitative coordinate

Fix the slow graph, with degree at most \(\Delta\), slow real color space \(S\), and fast complement \(F\). Write \(d_S=\dim S\), \(d_F=\dim F\), so \(d_S+d_F=N^2-1\). Fix a diagonal reference \(D^0\) whose fast differences have lengths \(\omega^0_{ij}\ge r_0>0\), and let \(\Omega_0\) be the corresponding fast color frequency matrix. Take \(\sigma,\tau_0>0\), omit conditions on zero-dimensional factors, put \(q=\Omega_0K\), and choose
\[
0<\kappa_0\le\frac1{40},\qquad
\sqrt\Delta\,\sigma+\tau_0\le\kappa_0r_0.
\tag{1}
\]
The parameter domain is the convex product
\[
\|q\|,\|H\|<\kappa_0r_0,\qquad
\sum_{I,j}|(A_I)_{ij}|^2<\sigma^2\quad\hbox{for every }i,
\qquad
Z\in\mathcal Y_{D^0},\quad \rho(Z)<\tau_0.
\tag{2}
\]
Here \(H\) is a traceless diagonal nine-tuple, \(A\) is slow off diagonal, and \(\mathcal Y_{D^0}\) is the real fast normal fiber. All Hilbert–Schmidt norms are physical real norms. The whole row and Gram caps are allowed; there is no rank-independent Hilbert–Schmidt bound imposed on \(A\) or \(Z\).

With \(D=D^0+H\), \(B=D+A\), and \(P_d=I-dd^{\mathsf T}/|d|^2\), set
\[
Y_{ij}=P_{d_{ij}}Z_{ij},\qquad
\Phi(q,H,A,Z)
=\operatorname{Ad}_{e^{i\Omega_0^{-1}q}}(B+Y).
\tag{3}
\]
The actual gap and cap satisfy
\[
\omega_{ij}\ge r_{\rm a}:=(1-\sqrt2\kappa_0)r_0,\qquad
\rho(Y)\le\tau_{\rm a}:=(1+4\kappa_0)\tau_0.
\tag{4}
\]
The fiber projection is invertible. Its image contains the actual normal Gram cap of radius \(\tau_0/(1+4\kappa_0)\). Thus the parameter cap can be reduced explicitly if a prescribed actual cap is required. The constants \(r_{\rm a},\tau_{\rm a}\) in all subsequent integrated estimates are these uniform bounds; pointwise values may sharpen a purely pointwise inequality.

Let \(\mathcal L_0(q,H,A,Z)=i[\Omega_0^{-1}q,D^0]+H+A+Z\). It is a fixed orthogonal map onto the full ambient configuration space. The complete differential obeys
\[
\|D\Phi-\mathcal L_0\|\le\delta_0:=10\kappa_0\le\frac14,
\qquad
(1-\delta_0)\|u-v\|
\le\|\Phi(u)-\Phi(v)\|
\le(1+\delta_0)\|u-v\|.
\tag{5}
\]
The second assertion follows by integrating the first on the convex parameter segment. Hence this is an injective diffeomorphism onto an open ambient set, with an explicit neighborhood, not merely an inverse-function statement. A parameter ball of radius \(R\) compactly contained in (2) maps onto a set containing the ambient ball of radius \((1-\delta_0)R\) about its center image.

The estimate avoids a largest frequency by differentiating
\[
\operatorname{Ad}_{e^{iK}}D^0-D^0
=\int_0^1\operatorname{Ad}_{e^{itK}}i[K,D^0]\,dt,
\qquad
\|i[K,D^0]\|=\|q\|,\quad \|K\|_{\rm op}\le\|q\|/r_0.
\]
The coordinate proof gives each block bound. It also exhibits an \(SU(3)\) ordinary-angle example whose metric ratio diverges with a third eigenvalue. That example concerns a uniform metric estimate, not failure of every unweighted local chart.

Let \(J_q=|\det D\Phi|\), let \(d_{\rm amb}=9(N^2-1)\), and put
\(c_{ij}=(d^0_{ij}/\omega^0_{ij})\cdot(d_{ij}/\omega_{ij})\).
The exact volume and uniform bounds are
\[
\begin{gathered}
(1-\delta_0)^{d_{\rm amb}}\le J_q\le(1+\delta_0)^{d_{\rm amb}},
\qquad
j_P(D)=\prod_{ij\ {\rm fast},\,i<j}c_{ij}^2,\\
(1-2\kappa_0^2)^{d_F/2}\le j_P\le1,\qquad
dX=\det_{\mathbb R}\Omega_0\,
\frac{J_q}{j_P(D)}\,dK\,dB\,dY_D .
\end{gathered}
\tag{6}
\]
The measure \(dB\,dY_D\) is base Lebesgue measure followed by Euclidean measure on the moving normal fiber. It is not induced surface measure on the entire bundle and is not a quotient by a graph subgroup. With \(\tau_0=L_0/\sqrt{r_0}\), one may take \(\kappa_0=r_0^{-1/2}\) for sufficiently large \(r_0\); then \(|\log(J_q/j_P)|/N^2\to0\), with the leading factor \(\det\Omega_0\) kept explicit.

## Intrinsic kinetic and local determinant

Use the metric normal connection to write a slice tangent as a slow variation \(h\), a normal vertical vector \(v\), and the forced longitudinal term:
\[
dX(h,v)=h+v+L_Yh_D,\qquad
(L_Yh_D)_{ij}
=-\frac{d_{ij}((h_i-h_j)\cdot Y_{ij})}{\omega_{ij}^2},
\qquad
\|L_Y\|\le\frac{2\tau_{\rm a}}{r_{\rm a}}.
\tag{7}
\]
These three summands are orthogonal. For every ambient covector, including arbitrary orbital components, orthogonal gradient projection therefore gives
\[
|\xi|^2\ge |p_Y|^2+
\langle p_B,(I+L_Y^*L_Y)^{-1}p_B\rangle
\ge |p_Y|^2+a_0|p_B|^2,
\quad
a_0=\left(1+\frac{4\tau_{\rm a}^2}{r_{\rm a}^2}\right)^{-1}.
\tag{8}
\]
Here \(p_B\) is the intrinsic normal-connection derivative, not an uncorrected derivative of frame coordinates. Equation (8) holds at finite \(K\) by unitary conjugation. The fast coefficient is exactly one. For \(\tau_{\rm a}=L/\sqrt{r_{\rm a}}\), the slow metric loss is at most \(4L^2/r_{\rm a}^3\).

There is a sharper ordinary Jacobian formula at zero angle. Let \(\Omega\) be the root-frequency matrix of the actual diagonal \(D\), distinct from \(\Omega_0\), and define
\[
O_Xk=i[k,X],\qquad R=O_D\Omega^{-1},\qquad
C_Y=P_{\rm diag}O_Y\Omega^{-1},\qquad
V=I+R^*O_{A+Y}\Omega^{-1}-C_Y^*C_Y.
\]
The identities \(L_Y^*O_D=P_{\rm diag}O_Y\) and
\(P_{\rm diag}O_A=0\) fix the sign of the Schur correction. Thus
\[
j_{\rm prod}(0,B,Y)
=j_0(D)\det_{\mathbb R}V,\qquad
j_0(D)=\prod_{ij\ {\rm fast},\,i<j}\omega_{ij}^2,
\qquad
\operatorname{Tr}C_Y^*C_Y
=2\sum_{ij\ {\rm fast,\ ordered}}\frac{|Y_{ij}|^2}{\omega_{ij}^2}
\le\frac{2N\tau_{\rm a}^2}{r_{\rm a}^2}.
\tag{9}
\]
The determinant is positive in the small neighborhood under consideration. Relative to induced surface measure, one must additionally divide by \(\det(I+L_Y^*L_Y)^{1/2}\). The linear term \(R^*O_{A+Y}\Omega^{-1}\) has trace zero; its logarithmic determinant remainder has a quadratic bound. The [metric proof](../msg/live-graph-slice-metric18.md) makes its normalized \(O(r_{\rm a}^{-2})\) scale explicit.

The local determinant's fast derivatives can also be controlled. This is stronger than a determinant-ratio estimate, but remains a statement about (9). At fixed \(D,A\), let \(\ell=\log\det V\), \(c=\|C_Y\|\le2\tau_{\rm a}/r_{\rm a}\), and \(C=\|V^{-1}\|\). The independently checked [Schur calculation](../msg/live-graph-density-schur-check18.md), extending the [linear Casimir calculation](../msg/live-graph-density-casimir18.md), gives
\[
\begin{aligned}
|\nabla_Y\ell|^2
&\le \frac{2Nd_F}{r_{\rm a}^2}C^2(1+4c^2),\\
\sum_a|\partial_a^2\ell|
&\le \frac{d_F}{r_{\rm a}^2}
\left[36C+C^2\left(\sqrt{2N}+2c\sqrt{18}\right)^2\right]
=:H_{\rm loc}.
\end{aligned}
\tag{10}
\]
The sum may use any fixed orthonormal normal-fiber basis. The proof uses the adjoint Casimir, not a separate trace-norm bound for every coordinate. In particular, the corresponding flat fast half-density potential is at least \(-H_{\rm loc}/(4N)\), an \(O(N^2/r_{\rm a}^2)\) allowance. This does not control finite-angle averaging, cutoff derivatives, or the Haar normalization below.

The ordinary determinant also has the required slow first-derivative scale. Put
\(a=2(\sqrt\Delta\,\sigma+\tau_{\rm a})/r_{\rm a}\) and
\(\varepsilon_Y=2\tau_{\rm a}/r_{\rm a}\). The independently checked [horizontal calculation](../msg/live-graph-density-slow-check18.md) proves
\[
|\nabla_B^{\rm nor}\ell|^2
\le\frac{2Nd_FC^2}{r_{\rm a}^2}
\left\{1+
\left[\varepsilon_Y\sqrt{1+4\varepsilon_Y^2}
+2(a+\varepsilon_Y^2)\right]^2\right\}.
\tag{11}
\]
It includes the forced longitudinal change of \(Y\), the normal frame, and both inverse-frequency derivatives of the quadratic Schur term. Taking traces on each two-dimensional real root block before applying the incidence norm bound \(\|\mathrm{incidence}\|^2\le N\) avoids a spurious extra color dimension. Equations (10)–(11) therefore control both contracted quantities needed for the ordinary zero-angle residual determinant. Neither estimates the Haar or localization factor.

## Complete Gauss transport

Let \(C(t^a)=-\tfrac i2 f^{abc}\sum_\alpha\psi_\alpha^b\psi_\alpha^c\) be the fermionic charge on the complete Clifford module, and let \(R_{\mathcal F}(e^{it t^a})=e^{itC(t^a)}\). A physical singlet satisfies
\[
\Psi(\operatorname{Ad}_gX)=R_{\mathcal F}(g)\Psi(X).
\tag{12}
\]
The full generator is \(G^a=iV_a+C(t^a)\), where \(V_aX=i[t^a,X]\). None of the original \(N^2-1\) constraints is removed.

Write \(p=(B,Y)\), \(g(K)=e^{iK}\), and
\(\chi(K,p)=R_{\mathcal F}(g(K))^*\Psi(\Phi(K,p))\).
A singlet has \(\chi(K,p)=f(p)\), but its exact orbital derivative is the fermionic connection
\(\mathcal A=R_{\mathcal F}(g)^*dR_{\mathcal F}(g)=iC(-ig^{-1}dg)\).
The Maurer–Cartan form need not take values in \(F\). On the flat half-density \(j^{1/2}\chi\), the full transported Gauss operator is
\[
\widehat G^a
=iv_a-\frac i2v_a(\log j)+C(\zeta_a),\qquad
v_a=(D\Phi)^{-1}V_a,\qquad
\zeta_a=\operatorname{Ad}_{g^{-1}}t^a-(-ig^{-1}dg)(v_a).
\tag{13}
\]
The [Gauss proof](../msg/live-graph-slice-gauss18.md) verifies the representation sign and the exact chart kinetic identity. Independence of \(f\) from \(K\) does not set its physical orbital spin derivative to zero.

Every orbit return between slice points imposes
\(f(p')=R_{\mathcal F}(h)f(p)\) when \(X(p')=\operatorname{Ad}_hX(p)\), including stabilizer conditions. These compose as the full local gauge cocycle. The residual transformations do not form a fixed slow graph subgroup. A Dirichlet boundary on a proper angle window would force a \(K\)-independent rotated singlet to vanish; it is not a physical gauge reduction.

## Exact physical restriction

Choose a nonzero nonnegative \(\eta\in C_c^\infty(U)\) inside the injective ambient chart \(U\), extended by zero. Normalize Haar measure on the full compact group \(SU(N)\) to one, and define
\[
\bar\eta(X)=\int_{SU(N)}\eta(\operatorname{Ad}_hX)\,dh,\qquad
\mathcal O=\{X:\bar\eta(X)>0\}.
\tag{14}
\]
The set \(\mathcal O\) is nonempty, bounded, open, and invariant. It supports nonzero smooth compactly supported singlets: an invariant adjoint Fock vacuum multiplied by a suitable smooth function of \(\bar\eta\) supplies one.

For every integrable invariant density \(a\),
\[
\int_{\mathcal O}a(X)\,dX
=\int_{\mathcal O}\frac{\eta(X)}{\bar\eta(X)}a(X)\,dX.
\]
This identity redistributes an invariant integral; it does not multiply the physical wavefunction by a cutoff and has no IMS cost. Put
\[
J_\eta(p)=\int\eta(\Phi(K,p))j(K,p)\,dK,\qquad
\mathcal Q_+=\{p:J_\eta(p)>0\},\qquad
W(p)=\frac{J_\eta(p)}{\bar\eta(X(p))}.
\tag{15}
\]
Full singlet equivariance evaluates the angle integral exactly:
\[
\boxed{
\|\Psi\|_{L^2(\mathcal O)}^2
=\int_{\mathcal Q_+}W(p)\|f(p)\|_{\mathcal F}^2\,dp,
\qquad
\int_{\mathcal Q_+}W(p)\,dp=\operatorname{vol}(\mathcal O)<\infty.
}
\tag{16}
\]
This extends by equivariant disintegration to an isometry onto a closed subspace of the weighted slice Hilbert space. For rough states it is not an ordinary codimension restriction of arbitrary \(L^2\) functions. Its image obeys all orbit-return and stabilizer constraints.

## Actual local physical comparison

The full physical kinetic density is invariant, so the same Haar identity applies to it. At fixed \(K\), differentiating a slice direction gives
\(D\Psi[\operatorname{Ad}_{g}dX\,h]=R_{\mathcal F}(g)\,df[h]\).
Equation (8) therefore yields the actual physical inequality
\[
q_T[\Psi]\ge
\frac1{2N}\int_{\mathcal Q_+}W
\left(a_0|\nabla_B^{\rm nor}f|^2+|\nabla_Yf|^2\right)\,dp.
\tag{17}
\]
The exact orbital fermion action belongs to a discarded nonnegative complementary gradient component. No scalar estimate of its full-Fock norm is required for (17).

Let \(\mathcal V_m(X)\) be the complete BFSS multiplication potential, including the full Yukawa and positive regulator. Define
\[
q_{A_W}[f]=\int_{\mathcal Q_+}W
\left[
\frac{a_0|\nabla_B^{\rm nor}f|^2+|\nabla_Yf|^2}{2N}
+\langle f,\mathcal V_m(B+Y)f\rangle
\right]dp .
\tag{18}
\]
Use its maximal weighted weak-Sobolev domain. The physical slice image has no imposed zero trace on an artificial chart-cutoff boundary. The weight is smooth and positive on \(\mathcal Q_+\); the coefficients are locally smooth, and the multiplication potential is bounded on the relevant bounded set. The maximal derivative form is closed and semibounded, and the image of the physical invariant Dirichlet form domain is contained in it. Consequently
\[
\boxed{
q^{\rm sing}_{H_{N,m},\mathcal O}[\Psi]\ge q_{A_W}[f],
\qquad
\operatorname{Tr}_{\rm sing,\mathcal O}e^{-\beta H_{N,m}}
\le \operatorname{Tr}_{L^2(\mathcal Q_+,Wdp;\mathcal F)}e^{-\beta A_W}.
}
\tag{19}
\]
The trace inequality is in extended positive traces. Min–max relaxes a closed isometric image to a larger form domain; it does not require the comparator to preserve that image. Finiteness or the desired uniform estimate for its right side has not been proved.

## Why the frozen trace is not yet the right side

The exact weight (15) contains \(\bar\eta\) and a finite-angle numerator. It is not \(j_0(D)\det V(B,Y)\). Equations (9)–(10) control an ordinary zero-angle Jacobian, not these additional factors.

For any smooth positive fiber density, flattening by \(u=W^{1/2}f\) gives on the compact smooth core
\[
\frac1{2N}\int W|\nabla_Yf|^2
=\frac1{2N}\int\left|\nabla_Yu-\tfrac12\nabla_Y(\log W)u\right|^2,
\quad
V_W^Y=\frac{|\nabla_Y\log W|^2}{8N}
+\frac{\Delta_Y\log W}{4N}.
\tag{20}
\]
A pointwise ratio estimate for \(W\) does not control this drift. The [bundle geometry calculation](../msg/live-graph-bundle-geometry18.md) gives a small-amplitude oscillatory density whose vacuum-cancelled oscillator energy changes by order its amplitude times the unrestricted oscillator frequency. Thus ordinary metric or density comparability cannot replace a compatible derivative estimate.

There are also two distinct form-domain and interaction issues. The actual comparator (18) uses a maximal weighted chart domain, whereas the frozen theorem uses a flat Dirichlet cap. An inclusion after half-density transport must be proved; replacing a maximal domain by a Dirichlet one is not allowed. Moreover, the completed coherent graph comparison is a differential form inequality. It is not a pointwise lower bound on \(\mathcal V_m\), so its insertion into (18) requires the transported derivative form and any localization terms.

## Direct bundle trace theorem

These missing geometric identifications do not force one to differentiate the frozen oscillator and Clifford diagonalizers. Let \(A_\nabla\) be a closed nonnegative base connection form on a Hilbert bundle, with operator heat kernel satisfying
\[
\|K_t^\nabla(B,B')\|\le k_t(B,B').
\]
Let \(h_B\) be a measurable uniformly semibounded self-adjoint fiber family. A varying Dirichlet cap is represented by its heat semigroup extended by zero to the full normal fiber. If \(H\) is the closed sum form on the closure of the intersection domain, then
\[
\boxed{
\operatorname{Tr}e^{-\beta H}
\le\int k_\beta(B,B)\operatorname{tr}e^{-\beta h_B}\,d\mu(B).
}
\tag{21}
\]
The fiber may be infinite dimensional. The proof in the [bundle note](../msg/live-graph-slice-bundle-heat18.md) uses symmetric Trotter products, Schatten Hölder on each cyclic product, arithmetic–geometric mean, and the strong product formula for possibly nondense closed forms. Only the connection transport is unitary; no positive internal fermion path weight is assumed.

The normal connection has unitary transport on the full normal \(L^2\) fiber, even though its angular differential generators are unbounded. Its parallel transport need not preserve the Gram cap; zero-extended capped semigroups handle that fact. A physical orbital Clifford connection or the genuine affine translation connection may be included when their closed metric-unitary realizations have been supplied. No oscillator or fast Dirac eigenbasis enters this construction.

For the reference base measure \(d\mu=j_0(D)dB\), using the Dirichlet/Friedrichs scalar base realization, the physical traceless Cartan metric gives
\[
\Delta_B\log j_0=28\sum_{ij\ {\rm fast},\,i<j}\omega_{ij}^{-2}\ge0,
\qquad
j_0(B)k_t^{(\kappa)}(B,B)
\le\left(\frac{N}{2\pi\kappa t}\right)^{9d_S/2}.
\tag{22}
\]
Indeed conjugating the weighted scalar Laplacian by \(j_0^{1/2}\) adds the nonnegative potential
\(\kappa\Delta\log j_0/(4N)+\kappa|\nabla\log j_0|^2/(8N)\).
No upper diagonal spread enters (22).

## Conditional physical envelope and remaining budget

Suppose the actual physical isometry, density transport, and interaction comparison establish the following closed-form lower bound on an image contained in the relevant zero-extended Dirichlet sum domain:
\[
H_{\rm phys}\ \ge\
\alpha\bigl(A_{\nabla,\kappa}+\mathscr K_{B,\lambda}\bigr)
+\frac{Nm^2}{2}|B|^2-\mathcal R_N .
\tag{23}
\]
Here \(\mathscr K_{B,\lambda}\) is precisely the accepted complete frozen operator, with its actual translated cap and its original inverse-frequency penalty included once. The connection base realization is dominated by the scalar Dirichlet realization in (22). The base regulator is not multiplied by \(\alpha\). Equation (23) is a criterion, not a conclusion of (19).

Under (23), (21)–(22) and the frozen heat theorem give
\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{\rm phys}e^{-\beta H_{\rm phys}}
\le{}&
e^{\beta\mathcal R_N+\alpha\beta(\mathcal E+\mathcal S)}
\,2^{8d_S}
(\alpha\kappa\beta^2m^2)^{-9d_S/2}\\
&\times
\left[
\frac{1+e^{-\alpha\beta(1-\eta_F)g_F}}
{1-e^{-\alpha\beta\nu_\lambda}}
\right]^{8d_F}.
\end{aligned}
}
\tag{24}
\]
The scalar \(\mathcal S\) uses only the optional slow-edge gap bound of the frozen source; \(8d_F=16\) times the number of unordered fast pairs. The Gaussian base integral cancels its powers of \(N\) exactly. Suppose \(\alpha,\kappa\) remain in fixed compact subsets of \((0,\infty)\), uniformly in \(N,r\). At bounded degree and fixed \(r,\beta,m\), the base logarithm and every slow Clifford factor are then \(O(N)\). The frozen normalized error vanishes as \(r\) subsequently grows.

For clarity, one sufficient residual-density budget is explicit. If the genuine density after the relevant coordinate and translation transport is \(j_0e^\phi\), and \(v=I-\lambda\Omega^{-1}>0\) is the surviving vertical kinetic matrix, then for \(0<\delta<1\) the geometric allowance
\[
\mathcal E_{\rm geo}
=\operatorname*{ess\,sup}
\left\{
\frac{[-\operatorname{div}_Y(v\nabla_Y\phi)]_+}{4N}
+\frac{a_0(\delta^{-1}-1)}{8N}
|\mathcal D\phi|^2
\right\},
\qquad
\kappa=a_0(1-\delta),
\tag{25}
\]
retains the fast kinetic coefficient and only reduces the base coefficient. Here \(\mathcal D_a\phi\) is the scalar multiplication function defined by \([\mathcal D_a,M_\phi]\) for the actual transported horizontal connection, including its affine translation lift when present. The exact positive vertical gradient-square contribution may improve this sufficient bound near cutoffs. Contracted derivative bounds \(O(N^3/r^2)\) give \(\mathcal E_{\rm geo}/N^2=O(r^{-2})\) for fixed \(\delta\), or \(O(r^{-1})\) for \(\delta=r^{-1}\). Equations (10)–(11) establish the required local determinant contractions, but do not identify or control the full \(\phi\). The actual domain inclusion remains necessary in addition to (25).

The new unconditional result is therefore the quantitative physical chart, full Gauss/measure isometry, kinetic floor with fast coefficient one, local determinant derivative control, and actual weighted inequality (19). The direct bundle theorem proves that moving oscillator and Clifford diagonalizers are unnecessary for the conditional heat bound. The remaining work is control of the genuine Haar/localization density, transport of the coherent retained operator, and the associated closed-form domain inclusion. No global cover, graph-label entropy estimate, mass-removal limit, physical pressure theorem, or low-temperature coefficient follows from this local result.
