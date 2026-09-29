# Physical two-block correction

For the physical \(SU(2)\) model, the frozen unitary fast correction cancels the complete leading scalar potential in a regular commuting tube. The surviving leading form is the free relative-coordinate kinetic energy on all 256 slow fermion components. This note proves the statement for compact slow envelopes dilated to large separation, with an \(O(L^{-5})\) form remainder at fixed rank. It does not extend that remainder to two macroscopic blocks.

The [entry](../ENTRY.md), [problem](../input/problem.md), [exact tube metric](normal-tube-metric-review.md), [frozen correction](unitary-fast-correction.md), and its [independent review](unitary-fast-correction-review.md) fix the conventions. The massless Hamiltonian is used throughout, with \(N=2\) in its kinetic coefficient \(1/(2N)\). Factors of \(N\) are retained in geometric formulas to make their origin visible. The complete source passed [independent review](physical-two-block-correction-review.md).

## Actual trial statement

Let \(\mathcal H_{\mathrm s}\cong\mathbb C^{256}\) be the Clifford module of the sixteen relative Cartan fermions. Choose a compact set \(K\) in an open angular patch of \(\mathbb R^9\setminus\{0\}\), with \(K\cap(-K)=\varnothing\). For

\[
f\in C_c^\infty(K;\mathcal H_{\mathrm s}),\qquad
f_L(\mathbf r)=L^{-9/2}f(\mathbf r/L),
\tag{1}
\]

there is an exactly isometric linear map \(f_L\mapsto\Psi_L[f]\) into the physical singlet form domain such that

\[
\boxed{
q_{H_2}[\Psi_L[f]]
=\frac1{NL^2}\int_{\mathbb R^9}|\nabla f(x)|^2\,dx
+O_{K,f}(L^{-5}),\qquad N=2.
}
\tag{2}
\]

The error is a two-sided form estimate. On a fixed \(K\), it is bounded by \(C_KL^{-5}\|f\|_{H^1}^2\). The construction retains arbitrary dependence of the slow fermion components on the slow coordinate. In particular the leading kinetic term is not discarded by using a formal constant slow state. The angular patch avoids the discrete Weyl identification; a Weyl-related second patch gives the same construction if desired.

## Exact rank-one chart

Take the orthonormal color basis \(t_a=\sigma_a/\sqrt2\), and identify the nine matrix coordinates with a real \(9\times3\) matrix. A nonzero commuting tuple has the form

\[
D=R u^{\mathsf T},\qquad R\in\mathbb R^9\setminus\{0\},
\quad u\in S^2,
\qquad \mathbf r=\sqrt2R.
\tag{3}
\]

The pair \((R,u)\) and its simultaneous negative describe the same tuple. The patch in (1) fixes this ambiguity. The base metric and volume are

\[
ds_M^2=|dR|^2+|R|^2|du|^2,
\qquad
d\operatorname{vol}_M=|R|^2\,dR\,d\Omega(u).
\tag{4}
\]

A normal vector \(Y\) satisfies \(Y u=0\) and \(R^{\mathsf T}Y=0\). In an orthonormal frame of \(u^\perp\), it is a real \(9\times2\) matrix with columns in \(R^\perp\), giving sixteen real coordinates. Write \(F(D,Y)=D+Y\).

This is an injective normal chart, modulo the stated sign, whenever \(\|Y\|_{\mathrm{op}}<|R|\). Indeed the rank-one term and \(Y\) have mutually orthogonal left and right spaces. The largest singular value of \(D+Y\) is then the simple value \(|R|\); its rank-one singular component uniquely recovers \(D\), and subtraction recovers \(Y\). This also identifies \(D\) as the unique nearest rank-one point.

The radial tangent direction has zero shape operator. On the transverse slow directions and the two unit orbit directions, the shape operator has mixed blocks \(Y/|R|\) and its transpose, up to the immaterial simultaneous sign convention. Therefore its determinant is exactly

\[
J(R,Y)=\det(1-S_Y)
=\det\left(1_2-\frac{Y^{\mathsf T}Y}{|R|^2}\right).
\tag{5}
\]

In particular \(J>0\) on the chart. For each unit normal coordinate, the shape operator has two entries of magnitude \(1/|R|\). Thus the commuting manifold is minimal and

\[
|\mathrm{II}|^2=\frac{32}{|R|^2}=\frac{64}{r^2},
\qquad
V_J(R,0)=-\frac{|\mathrm{II}|^2}{4N}
=-\frac{16}{Nr^2},\qquad r=|\mathbf r|.
\tag{6}
\]

Here \(V_J=(4N)^{-1}\Delta_Y\log J+(8N)^{-1}|\nabla_Y\log J|^2\) is the exact scalar potential after multiplication by \(J^{1/2}\), as in the tube metric source. Equation (5) also shows that \(V_J\) is even in \(Y\).

## Vacuum section and unitary dressing

In the color frame with \(u=e_3\), let

\[
\phi_r(Y)=\left(\frac{Nr}{\pi}\right)^4
e^{-Nr|Y|^2/2},\qquad
P_-(n)=\frac{1-n\cdot\Gamma}{2},\qquad n=\mathbf r/r.
\tag{7}
\]

The fast fermion sea \(F(n)\) fills the eight negative modes of \(P_-(n)\). Its determinant line has a real normalized section: the real rank-eight eigenspace bundle is orientable on \(S^8\), so its determinant is a trivial real line. In this choice \(\langle F,dF\rangle=0\). Equivalently its Berry curvature vanishes by the gamma trace identities. The remaining sixteen slow Majoranas use a fixed Cartesian spin frame; no spatial rotation of their basis is imposed.

The sea is invariant under the residual color \(U(1)\), including the normal-ordering shift. Let \(F_0\) be its center fermion Hamiltonian and \(F_1(Y)\) the full cross Yukawa perturbation, retaining every slow fermion. Use exactly the previously reviewed dressing

\[
S(R,Y)=-\frac{[F_0,F_1(Y)]}{2r^2},
\qquad
v(R,Y)=\phi_r(Y)e^{S(R,Y)}\bigl(F(n)\otimes f_L(\mathbf r)\bigr).
\tag{8}
\]

It is anti-Hermitian, linear in \(Y\), and equivariant under the residual group. The fast first correction is \(SP_F=-F_1P_F/(2r)\). Scalar multiplication expectations are unchanged by the exponential.

Choose a fixed smooth real cutoff equal to one when \(\|Y\|_{\mathrm{HS}}\le c|R|/2\) and zero when \(\|Y\|_{\mathrm{HS}}\ge c|R|\), where \(0<c<1/2\). It may be chosen as a smooth function of \(|Y|^2/|R|^2\). Multiply (8) by that cutoff and normalize its conditional Gaussian norm, which is independent of the slow fermion vector. Lift the resulting section equivariantly to the orbit and multiply by

\[
C\,r^{-1}J(R,Y)^{-1/2}.
\tag{9}
\]

The constant \(C\) accounts only for the orbit volume and the fixed linear change \(R=\mathbf r/\sqrt2\). Equations (4)–(5), conditional normalization, and pointwise unitarity prove the exact isometry. The support lies strictly inside the injective tube. With \(f\) smooth and compactly supported, this gives a smooth compactly supported invariant vector in the original Cartesian coordinates, extended by zero outside the chart. Thus the physical core, not merely a frozen fiber, supplies the domain.

## Leading physical coefficient

There are five geometric or conditional-vacuum contributions in addition to the frozen fiber. All are evaluated before taking the large-separation limit.

First, the orbit volume in (4) is proportional to \(r^2\). Before its flattening, the slow radial differential expression is

\[
-\frac1N\left(\Delta_{\mathbf r}
+\frac2r\partial_r\right).
\]

Conjugation by \(r^{-1}\) gives the ordinary slow Laplacian plus

\[
r\left[-\frac1N\left(\Delta_{\mathbf r}
+\frac2r\partial_r\right)\right]r^{-1}
=-\frac1N\Delta_{\mathbf r}+\frac8{Nr^2}.
\tag{10}
\]

Second, normalized Gaussian differentiation gives

\[
\langle\phi_r,\partial_r\phi_r\rangle=0,
\qquad
\|\partial_r\phi_r\|^2=\frac2{r^2}.
\tag{11}
\]

The normal connection is orthogonal and preserves \(|Y|^2\), so it annihilates this isotropic Gaussian. Its conditional kinetic contribution is \(2/(Nr^2)\).

Third, the Slater metric is

\[
\|dF\|^2
=\frac12\operatorname{tr}(dP_-\,dP_-)
=2|dn|^2,
\qquad
\sum_{i=1}^9\|\partial_{r_i}F\|^2=\frac{16}{r^2}.
\tag{12}
\]

It contributes \(16/(Nr^2)\). Its first derivative is orthogonal to the sea, so there is no cross term with derivatives of any component of \(f_L\). The Gaussian and sea derivatives are likewise orthogonal to each other. These statements hold in the fixed slow spin frame for arbitrary vector-valued \(f_L\).

Fourth, the two normalized orbit generators have the coefficient \(1/r\) in the ambient orthonormal frame. With \(\theta=\psi^3\), their fermion generators can be written, up to consistent signs,

\[
Q_1=-i\sqrt2\sum_\alpha\psi^2_\alpha\theta_\alpha,
\qquad
Q_2=i\sqrt2\sum_\alpha\psi^1_\alpha\theta_\alpha.
\tag{13}
\]

The fast covariance within either real color species is \(\delta_{\alpha\beta}/2\), so each compressed square is (8), independently of the slow fermion state. Thus

\[
P_F(Q_1^2+Q_2^2)P_F=16P_F,
\qquad
T_{\mathrm{orbit}}=\frac8{Nr^2}.
\tag{14}
\]

At a given orbit point choose the color frame parallel on \(S^2\). Its derivatives send fast color directions into the slow color direction and have zero normal projection. Thus no additional normal-connection generator contributes to (14). Changing to another frame leaves the combined equivariant derivative unchanged.

Fifth, the fiber-Jacobian potential is (6). Summing (6), (10)–(12), and (14) gives

\[
\boxed{
V_{\mathrm{physical}\setminus\mathrm{frozen}}^{(2)}
=\frac{8+2+16+8-16}{Nr^2}
=\frac{18}{Nr^2}.
}
\tag{15}
\]

The frozen exponential compression from the unitary correction note is \(-9/r^2+O(r^{-5})\) for \(n_1=n_2=1\). Since \(N=2\), the leading scalar terms cancel:

\[
-\frac9{r^2}+\frac{18}{Nr^2}=0.
\tag{16}
\]

Equivalently, the actual undressed Gaussian has direct scalar coefficient \(7/r^2+9/r^2=16/r^2\), and its first Yukawa Schur contribution is \(-16/r^2\). No gauge or measure term is being subtracted from the physical Hamiltonian.

## Remainder on the compact core

Here the parity and scaling argument also controls the physical remainder, rather than only identifying a formal static coefficient. Put

\[
\mathbf r=Lx,\qquad Y=L^{-1/2}z,
\qquad\varepsilon=L^{-3/2}.
\tag{17}
\]

On the compact \(x\)-patch, the normalized rescaled Gaussian and the sea are independent of \(L\). The dressing has the form \(S=\varepsilon s(x,z)\), with \(s\) anti-Hermitian and linear in \(z\). The shape operator has the form \(S_Y=\varepsilon\mathcal S(x,z)\), also linear in \(z\), and

\[
J=\det\left(1_2-
\frac{2\varepsilon^2z^{\mathsf T}z}{|x|^2}\right).
\tag{18}
\]

The exact flattened kinetic form is the vertical flat form plus the scalar potential \(V_J\) and the horizontal square with coefficient \((1-S_Y)^{-2}\). The horizontal square retains the full normal connection and the derivative of \(\log J\). After (17) and orbit-volume flattening, the latter two terms together have the form

\[
L^{-2}\mathcal G(\varepsilon;f).
\tag{19}
\]

The value at zero is the free slow form plus (15). In particular all conditional derivatives of the fast vacuum and all derivatives of the slow envelope remain in \(\mathcal G(0;f)\).

The complete integrand defining \(\mathcal G\) is unchanged by \((\varepsilon,z)\mapsto(-\varepsilon,-z)\). The normal connection differentiates \(z\) by linear orthogonal vector fields and commutes with this parity. The cutoff is a function of \(\varepsilon^2|z|^2/|x|^2\), and its conditional normalization is even. Therefore \(\mathcal G\) is even in \(\varepsilon\).

For the curvature term this includes the removable factor

\[
L^2V_J
=\frac1{4N\varepsilon^2}\Delta_z\log J
+\frac1{8N\varepsilon^2}|\nabla_z\log J|^2.
\]

Equation (18) gives \(\log J=O(\varepsilon^2)\), and differentiating its log determinant shows that this expression is smooth and even at \(\varepsilon=0\). Its value there is \(-16/(N|x|^2)\), as required by (6).

Its first two \(\varepsilon\) derivatives are uniformly integrable near zero. To see this, on the cutoff support \(\|S_Y\|\le c<1/2\), so every needed inverse metric is uniformly bounded. Its first two derivatives have polynomial bounds in \(z\). Duhamel formulas give polynomial bounds in \(z\) for derivatives of the finite-dimensional unitary and its first slow derivatives. The Gaussian and its slow derivatives are bounded by a polynomial in \(z\) times \(e^{-c_K|z|^2}\). The same bounds apply to the smooth cutoff derivatives; their nonconstant part is confined to \(|z|\ge c_K/|\varepsilon|\), where the Gaussian is exponentially small. Conditional normalization stays bounded away from zero and has the same derivative control.

Consequently, dominated differentiation and Taylor's theorem give

\[
\left|\mathcal G(\varepsilon;f)-\mathcal G(0;f)\right|
\le C_K\varepsilon^2\|f\|_{H^1}^2.
\tag{20}
\]

The frozen part has the already reviewed \(O(r^{-5})\) two-sided bound, uniformly over all slow labels at each \(r\). Its cutoff error is exponentially small in \(L^3\), with at most polynomial prefactors, and hence is smaller than \(L^{-5}\). Combining (15)–(20) proves (2). Polarization gives the corresponding statement for pairs of slow envelopes.

This argument is at fixed \(N=2\). It uses bounded matrix dimensions and a fixed compact slow patch in controlling derivatives. It does not estimate their growth for macroscopic blocks or for a number of separated centers increasing with rank.

## Comparison with the printed first corrector

The coefficient \(-5/8\) in [Lin–Yin, equation (4.7)](https://arxiv.org/html/1402.0055v2#S4.SS2) multiplies a wavefunction correction, not an energy term. Direct comparison requires reconciling its printed oscillator normalization. Their stated Hamiltonian (1.1) and generator normalization give, for one transverse complex entry \(z=q_{12}=(x_1+ix_2)/\sqrt2\) at coupling one,

\[
H_{\mathrm b}=-\partial_z\partial_{\bar z}+r^2|z|^2,
\qquad
\phi\propto e^{-r|z|^2}.
\tag{21}
\]

With their \(y_{ab}=\sqrt r\,q_{ab}\), the full Gaussian is \(\exp[-\frac12\sum_{a\ne b}|y_{ab}|^2]\). Their displayed equations (2.15)–(2.16), in both PDF and HTML, instead give the half-frequency Gaussian \(\exp[-\frac14\sum_{a\ne b}|y_{ab}|^2]\). This scalar discrepancy is independent of the convention for \(\Gamma^{ij}\). Accordingly the printed \(-5/8\) cannot be used here without further normalization reconciliation.

For the Hamiltonian fixed in this research unit, direct matrix expansion gives

\[
F_1=\sum_{a\ne b}q_{ab}^i(\Theta_{ba}\Gamma^i(\theta_a-\theta_b)),
\qquad
-H_0^{-1}F_1P=-\frac1{2r}F_1P
\tag{22}
\]

in the two-singleton case. The second identity follows from the one-boson plus one-fast-fermion excitation energy \(2r\); it is independently checked in the frozen correction source. Coupling rescaling does not alter its dimensionless coefficient. The physical form proof above uses the problem's Hamiltonian and this exact identity, and does not infer its coefficient from the literature.

## Relation to the block estimate

For two larger blocks the internal bosons are genuine slow coordinates. Their kinetic energy and interacting block Hamiltonians must remain in the base operator. The rank-one chart (3), its shape determinant (5), and its sixteen-dimensional normal Gaussian do not describe that problem. The \(SU(2)\) cancellation therefore supplies a physical normalization check and an actual fixed-rank corrected trial, but no macroscopic-block theorem, planar vacuum improvement, or extensive low-energy entropy bound.

The separate [physical block dressing](physical-block-dressing.md) proves a rank-uniform \(O_w(N^2/R^3)\) interface estimate for a specified Gaussian slow family in the distinguished-matrix spectral chart. Its hypotheses and coordinate construction differ from the dilated arbitrary-envelope \(SU(2)\) theorem (2). Neither statement supplies a gluing theorem for arbitrary correlated internal block states.
