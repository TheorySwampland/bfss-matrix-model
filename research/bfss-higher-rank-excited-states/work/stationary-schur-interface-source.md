# Stationary Schur interface source

Date: 2026-10-14. Batch: 043. Status: an exact form-level decomposition of the actual coercive high-fast inverse across a slow section, its coupled boundary condition, and the frozen principal size of the induced return. The source convention is the complete physical Cauchy pair. The unit [ENTRY](../ENTRY.md) was read in full. No previously settled contact coefficient is recalculated.

The [local Schur correction](local-stationary-schur-correction.md) makes the batch-042 field exactly stationary in an interior neighborhood, with a controlled change of both boundary rows. An exact normalization of an incoming coefficient is a different operation from fixing those two rows. The interface identity below specifies the additional high-fast compatibility.

## Actual form and cut

Use the exact finite-band decomposition of the actual tubular operator,

$$
\mathbb H_h-E=
\begin{pmatrix}A-E&C^*\\ C&D-E\end{pmatrix},
\qquad
D\ge d>E,\qquad
C:\mathcal V_A\longrightarrow\mathcal V_D^*,
\quad \|C\|\le Ch.
\tag{1}
$$

Here \(\mathcal V_A\) and \(\mathcal V_D\) are the complete retained and complementary form domains. In particular \(C\) is not assumed to be a bounded multiplier on unfiltered \(L^2\). The actual complementary inverse is

$$
R_D(E)=(D-E)^{-1}:\mathcal V_D^*\longrightarrow\mathcal V_D.
\tag{2}
$$

Let a smooth interior slow section \(\Sigma\) divide the tube into \(\Omega_-\) and \(\Omega_+\). Keep the original outer Dirichlet realization. The high-fast bundle and its connection are retained on both sides. Write \(d_E\) for the coercive complementary form, \(\gamma\) for the common interface value, and

$$
\mathcal V_0=\{w\in\mathcal V_D:\gamma w=0\},\qquad
\mathcal T=\gamma\mathcal V_D
\tag{3}
$$

with the natural trace quotient norm. The half-domain Dirichlet inverses \(R_\pm\) act on the corresponding zero-interface form spaces.

For \(\phi\in\mathcal T\), let \(K_\pm\phi\) solve the homogeneous complementary equation on \(\Omega_\pm\), with trace \(\phi\) and zero outer trace. Put \(K\phi=(K_-\phi,K_+\phi)\). Every complementary field has the unique energy-orthogonal decomposition

$$
w=w_0+K\phi,\qquad w_0\in\mathcal V_0.
\tag{4}
$$

Define the interface operator by

$$
\langle\psi,M\phi\rangle=d_E(K\psi,K\phi),
\qquad M=M_-+M_+.
\tag{5}
$$

The sum \(M\) is positive and coercive on the trace quotient. Individual positivity of \(M_\pm\) is not needed. For smooth fields, \(M_\pm\) are the outward Dirichlet-to-Neumann maps, using the real Green conormal. In a mass-normalized scalar normal coordinate this conormal is \(N_D^\pm=(h^2/2)\partial_{n_\pm}\). The complete physical scaled momentum row is \(2N/(ih)\).

## Exact inverse decomposition

Set \(R_0=R_-\oplus R_+\). Test the equation \((D-E)w=f\) first against \(\mathcal V_0\), then against \(K\psi\). The two components of (4) satisfy

$$
w_0=R_0f,\qquad M\phi=K^*f.
$$

Consequently

$$
\boxed{R_D(E)=R_0+K M^{-1}K^*.}
\tag{6}
$$

This is an identity between the actual form spaces, with the actual untruncated high-fast sector. It uses neither a formal symbol inverse nor an inverse of a contact transition matrix. The cross-side inverse is explicitly

$$
(R_D)_{+-}=K_+M^{-1}K_-^*.
\tag{7}
$$

For \(L^2\) sources, Green's identity fixes the sign

$$
N_D^\pm R_\pm=-K_\pm^*.
\tag{8}
$$

Also \(R_D-R_0\ge0\). The boundary-mediated contribution to the exact retained Schur operator is therefore

$$
\Sigma_\Sigma=C^*KM^{-1}K^*C,\qquad
A-E-C^*R_DC=A-E-C^*R_0C-\Sigma_\Sigma.
\tag{9}
$$

Since \(0\le R_D-R_0\le R_D\), the established mixed form estimate gives

$$
\boxed{\|\Sigma_\Sigma\|_{\mathcal V_A\to\mathcal V_A^*}\le Ch^2.}
\tag{10}
$$

Equation (10) is a form-operator bound. It is not an \(O(h^2)\) bound for arbitrary high-fast Cauchy data or for an unbounded global scattering map.

## Mixed conormal

The actual \(C\) contains slow derivatives. Its half-domain boundary term must therefore remain in the interface equation. Let \(c_\pm(z,u)\) denote the mixed form, antilinear in the high-fast test \(z\). Define

$$
C_{D,\pm}u=c_\pm(\,\cdot\,,u)\big|_{\gamma z=0},
\qquad
\langle\psi,\Lambda_\pm u\rangle=c_\pm(K_\pm\psi,u).
\tag{11}
$$

For smooth coefficients and data this means

$$
\Lambda_\pm u=K_\pm^*C_{\mathrm{int},\pm}u+N_C^\pm u,
\tag{12}
$$

where \(N_C^\pm u\) is the off-diagonal high-row conormal. It includes the mixed kinetic coefficient and frame derivative; replacing \(\Lambda_\pm\) by \(K_\pm^*C_{\mathrm{int},\pm}\) would discard it.

For a homogeneous exact coupled field, the high component is

$$
\begin{aligned}
w_\pm&=-R_\pm C_{D,\pm}u_\pm+K_\pm\phi,\\
\phi&=-M^{-1}(\Lambda_-u_-+\Lambda_+u_+).
\end{aligned}
\tag{13}
$$

Equivalently, its future boundary condition is

$$
\boxed{
N_D^+w_++N_C^+u_++M_-\phi=-\Lambda_-u_-.
}
\tag{14}
$$

The right side is determined by the past retained field. Thus the eliminated sector has an inhomogeneous boundary relation involving both sides of the cut. It cannot be replaced by an independently chosen future high Dirichlet or Neumann value.

For future interior tests, substituting (13) gives the explicit retained equation

$$
\begin{aligned}
\bigl[A_+-E
-C_{\mathrm{int},+}^*R_+C_{D,+}
-C_{\mathrm{int},+}^*K_+M^{-1}\Lambda_+\bigr]u_+
=C_{\mathrm{int},+}^*K_+M^{-1}\Lambda_-u_- .
\end{aligned}
\tag{15}
$$

The retained boundary condition is also coupled:

$$
\gamma u_+=\gamma u_-,
\qquad
\sum_{\pm}\bigl(N_A^\pm u_\pm+N_{C^*}^\pm w_\pm\bigr)=0.
\tag{16}
$$

The two sides of (15) are the exact future Schur operator and its past source. Equations (13) and (16), rather than a scalar normal root alone, determine the complete boundary graph.

## Source required by a prescribed pair

Suppose the retained field and a desired common high value \(\phi_{\rm old}\) are specified. The surface high source needed to keep that value after solving both half-domain equations is

$$
\boxed{
j_Q=M\phi_{\rm old}+\Lambda_-u_-+\Lambda_+u_+.
}
\tag{17}
$$

Its source-free compatibility is \(j_Q=0\). More locally, if the desired future full high conormal is \(g_{Q,\rm old}^+=N_D^+w_++N_C^+u_+\), the past-to-future boundary residual is

$$
j_Q=g_{Q,\rm old}^++M_-\phi_{\rm old}+\Lambda_-u_-.
\tag{18}
$$

When the future half equation and its desired pair are compatible, (17) and (18) agree. The analogous retained source is the conormal sum in (16). These formulas do not make an arbitrary prescribed future Dirichlet/Neumann pair solve its half-domain equation; they identify the remaining interface source after those half equations have been solved.

If values also jump, a double-layer source is required. In a mass-normalized full physical frame, for a piecewise exact field with jumps \([f]\) and \([\partial_su]\),

$$
(\mathbb H_h-E)u
=-\frac{h^2}{2}[f]\,\delta_\Sigma'
-\frac{h^2}{2}[\partial_su]\,\delta_\Sigma.
\tag{19}
$$

The covariant version is the adjoint Green trace applied to both jumps, including all mixed conormal terms. Keeping only the first row of the old preparation cannot determine this source.

An exact incoming-coordinate construction must impose the original full physical incoming extractor \(\mathcal I_{E,h}\) after (13) is substituted:

$$
\mathcal I_{E,h}
\binom{\gamma(Iu+w)}{\,2N_{\rm full}(Iu+w)/(ih)\,}=a.
\tag{20}
$$

It may allow the complementary outgoing coordinate and the high-fast traces to adjust. Preserving the entire old Cauchy pair imposes additional equations (17)--(19). The generic local right inverse does not enforce them.

## Frozen principal return

The size distinction is explicit in the frozen principal problem at a regular nonglancing point. Take a retained mode of momentum \(\nu>0\), a coercive high operator \(\Omega^2/2\ge d_0>0\), and a bounded finite-source mixed coefficient \(c\):

$$
P=-\frac{h^2}{2}\partial_s^2-\frac{\nu^2}{2},
\qquad
Q=-\frac{h^2}{2}\partial_s^2+\frac{\Omega^2}{2},
\qquad C=hc.
\tag{21}
$$

This calculation evaluates the multiplier part of the actual frozen mixed symbol. Normal-momentum-dependent mixed terms require their full conormal in (12); no universal reflection coefficient for those terms is inferred from (21).

The high Poisson and interface maps are

$$
K_\pm\phi=e^{-\Omega|s|/h}\phi,\qquad
M_\pm=\frac h2\Omega,\qquad M=h\Omega.
\tag{22}
$$

The full high Green kernel is \((h\Omega)^{-1}e^{-\Omega|s-t|/h}\). On either half-line the Dirichlet kernel subtracts its reflected image. Since \(K^*K=h\Omega^{-1}\),

$$
\|KM^{-1}K^*\|\le\frac1{2d_0},
\qquad
\|\Sigma_\Sigma\|_{L^2\to L^2}
\le\frac{h^2\|c\|^2}{2d_0}.
\tag{23}
$$

For the fixed-frequency incoming carrier \(u_0=e^{i\nu s/h}a\), the full forced high field is

$$
w_{\rm full}(s)
=-2h(\Omega^2+\nu^2)^{-1}c\,e^{i\nu s/h}a.
\tag{24}
$$

Thus its high value and \(h\partial_s\) value are \(O(h)\), while its unscaled derivative is \(O(1)\) and its real physical conormal is \(O(h^2)\). These trace orders refer to this fixed carrier class, not to arbitrary data covered only by (10).

The compatible future high row is

$$
-h\partial_sw_+(0)+\Omega w_+(0)
=-2h(\Omega+i\nu)^{-1}ca.
\tag{25}
$$

Forcing a zero high trace at the cut removes the layer
\(w_\Sigma(s)=w_{\rm full}(0)e^{-\Omega|s|/h}\).
Restoring this layer changes the retained equation by a source of size \(h^2\), supported on the normal scale \(h\). With outgoing retained Green kernel \(i(h\nu)^{-1}e^{i\nu|s-t|/h}\), its reflected coefficient is

$$
\boxed{
\Delta r\,a=
\frac{4ih^2}{\nu}\,
c^*\Omega(\Omega^2+\nu^2)^{-2}c\,a.
}
\tag{26}
$$

It cancels the opposite artificial reflection caused by half-Dirichlet elimination. The constant full coupled system has no reflection in its exact translation-invariant modes. Its incoming mode instead obeys

$$
w=-2h(\Omega^2+p^2)^{-1}cu,\qquad
\left[\frac{p^2-\nu^2}{2}
-2h^2c^*(\Omega^2+p^2)^{-1}c\right]u=0.
\tag{27}
$$

The retained momentum shift is \(O(h^2)\). In the actual frozen oscillator symbol, \(\Omega^2+\nu^2\) is twice the high-minus-retained fast gap; (24) is therefore the first virtual component already present in the physical reconstruction. Its \(O(h)\) boundary size must not be discarded.

The \(O(h^2)\) interface reflection in (26) is smaller than the \(h^{4/3}\) contact signal. This is distinct from the bulk virtual Hamiltonian coefficient, also of order \(h^2\), whose propagation over length \(\rho\) can cost \(h\rho\) and is already retained in the second-order passage operator.

## Stable graph and exact input

The frozen high principal equation also quantifies why a small error in the complete pair is insufficient to preserve it exactly. Subtract a forced particular solution and use the common \(+s\) derivative. The homogeneous future field has coefficients

$$
w_{\rm hom}(s)=e^{-\Omega s/h}a_{\rm dec}
+e^{\Omega s/h}a_{\rm grow},
\qquad
a_{\rm grow}=\frac12\left(\phi+\Omega^{-1}h\partial_sw(0)\right).
\tag{28}
$$

Existence with controlled norm through length \(\ell\) requires
\(a_{\rm grow}\in D(e^{\ell\Omega/h})\), with the corresponding exponential norm controlled. At \(\ell=\rho=h^{5/16}\), even the lowest high mode amplifies a growing mismatch by \(e^{c h^{-11/16}}\). Polynomial smallness in ordinary Cauchy or semiclassical Sobolev norms does not imply this condition. The exact inhomogeneous DtN relation removes the unwanted growing component instead of estimating it by its initial norm.

For large tangential frequency the condition in (28) requires exponential Fourier decay of the growing component, rather than a generic Gevrey class of order greater than one. The exact relation (14) remains meaningful for smooth data without imposing analyticity on an arbitrary Dirichlet value, because it completes that value with its admissible derivative. The frozen statement (28) describes the actual high principal branch; the variable-coefficient compatibility is (13)--(16).

The [incoming coefficient normalization](incoming-coefficient-schur-normalization.md) may restore a chosen incoming coordinate by a convergent operator normalization while leaving a small transverse Cauchy defect. The separate [complete-pair obstruction](stationary-cauchy-pair-obstruction.md) addresses why the compact-fast old pair cannot generally be retained literally. The present result supplies the concrete complementary graph and the surface source that such a literal prescription would require.

No exterior outgoing resolvent or global radiation bound follows from (10) or (26). Those require the full exterior Poisson/DtN map acting on the complete physical pair, including poles and thresholds.
