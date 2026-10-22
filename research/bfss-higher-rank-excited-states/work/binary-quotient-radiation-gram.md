# Binary quotient radiation Gram

Date: 2026-10-23. Batch: 079. Status: exact spectral and radiation identities for the newly approved complete physical Hermite quotient family. The mandatory range nullity is an on-shell statement. A bounded integrated radiation Gram gives a capture-based point-multiplicity test, with a finite approximation budget. No radiation Gram, numerical capture fraction or strict exclusion margin is evaluated here.

The unit [ENTRY](../ENTRY.md) was read in full. This source family is explicitly different from the original Gaussian contact source and its Cook detector. Its physical capture input is the complete frame of [physical core to Hermite capture](physical-core-hermite-capture.md) and [first moment Hermite capture](first-moment-hermite-capture.md), with the physical core estimate of [charge-orbit capture](charge-orbit-finite-propagation-capture.md). No old coefficient or moment certificate was rerun.

## Changed physical source

Use the full rank-three physical Hamiltonian in the unscaled normalization

$$
H_3=-\frac12\Delta_X+V_4(X)+V_F(X),\qquad
V_4=\frac12\sum_{i<j}\|[X_i,X_j]_{\mathbb R}\|_{\mathrm{HS}}^2,
\qquad X\in\mathbb R^{72}.
\tag{1}
$$

All 128 Majorana generators and the complete physical fermion module remain. No fixed ordinary type or fast-vacuum restriction is inherited from the original source.

For width \(\omega>0\), take the physical gauge-invariant span of all polynomial-Gaussian vectors

$$
p(X)e^{-\omega|X|^2/2},
\qquad \deg p\le L,
\tag{2}
$$

with every physical fermionic component. Choose an orthonormal basis and write

$$
A_L=A_L^\omega:\mathbb C^{d_L}\longrightarrow\mathscr H_{\mathrm{phys}},
\qquad A_L^*A_L=I_{d_L}.
\tag{3}
$$

Equivalently, start with the normalized product Hermite functions and complete fermion basis, apply the physical gauge projector, remove its zero vectors and orthonormalize its actual Gram. Gauge projection commutes with the isotropic oscillator cutoff. Any additional symmetry-sector restriction must be declared and must also be imposed on the capture hypothesis.

For \(L\ge4\), let \(J:\mathbb C^{d_{L-4}}\to\mathbb C^{d_L}\) be the isometric inclusion satisfying \(A_{L-4}=A_LJ\). Define the exact range column

$$
C_L(E)=A_L^*(H_3-E)A_{L-4},
\qquad
A_LC_L(E)=(H_3-E)A_{L-4}.
\tag{4}
$$

The second equality is exact because the output polynomial degree is at most \(L\). The quartic top degree proves that \(C_L(E)\) has full column rank for every real \(E\): if the input has nonzero top homogeneous polynomial \(p_m\), the unique degree-\(m+4\) output is \(V_4p_m\), which cannot vanish. The scalar polynomial \(V_4\) is nonzero, and multiplication by it is injective componentwise. The kinetic, linear fermionic and energy terms have smaller degree.

Put

$$
\begin{aligned}
\Pi_{\mathrm{ran}}(E)
&=C_L(E)[C_L(E)^*C_L(E)]^{-1}C_L(E)^*,\\
Q_L(E)&=I-\Pi_{\mathrm{ran}}(E),\\
U_L(E)^*U_L(E)&=I_r,\qquad
U_L(E)U_L(E)^*=Q_L(E),\\
r&=d_L-d_{L-4},\qquad
B_L(E)=A_LU_L(E).
\end{aligned}
\tag{5}
$$

Thus \(B_L(E)^*B_L(E)=I_r\). This is the approved changed source family. It is the physical orthogonal representative of the finite quotient by the exact range \((H_3-E)\operatorname{Ran}A_{L-4}\), not an inverse of \(H_3-E\).

If \(a_\alpha^\omega(X)\) are the physical columns in (3), its source coefficients are explicitly

$$
\begin{aligned}
[C_L(E)]_{\alpha\beta}
&=\int
[a_\alpha^\omega(X)]^*
(H_3-E)a_\beta^\omega(X)\,dX,\\
[B_L(E)c](X)
&=\sum_{\alpha=1}^{d_L}
a_\alpha^\omega(X)[U_L(E)c]_\alpha.
\end{aligned}
\tag{6}
$$

The first line contains finite Gaussian polynomial integrals with the complete Clifford and gauge factors. The Hamiltonian output in (4) is kept before taking the Gram; no unrecorded degree tail or truncated Hamiltonian square is used.

## Exact spectral matrix

Distinguish the target/source parameter \(E\) from the spectral integration variable \(e\). Let \(\mathsf P_H\) be the full spectral measure of \(H_3\), and define

$$
d\mu_L(e)=A_L^*\mathsf P_H(de)A_L,
\qquad
d\mu_{B,E}(e)=U_L(E)^*d\mu_L(e)U_L(E).
\tag{7}
$$

These are positive matrix measures of total masses \(I_{d_L}\) and \(I_r\). They retain every point atom, singular continuous component, absolutely continuous component and threshold.

The range relation (4) gives the exact measure identities

$$
\begin{aligned}
d\mu_L(e)C_L(E)&=(e-E)d\mu_L(e)J,\\
C_L(E)^*d\mu_L(e)C_L(E)
&=(e-E)^2J^*d\mu_L(e)J.
\end{aligned}
\tag{8}
$$

For a point atom at \(e=E\), the right side vanishes. At other energies its weight remains \((e-E)^2\). In particular a range column is not generally nonradiating after integration over the full spectrum.

## Known radiation coefficient

Let \(P_{\mathrm{rad}}\) be a known reducing physical channel projection with

$$
P_{\mathrm{rad}}\le P_{\mathrm{ac}}(H_3).
\tag{9}
$$

It may be the range projection of the constructed binary wave operator or another actually constructed orthogonal channel realization. No equality with the full absolutely continuous projection is assumed.

Choose its unitary coarea spectral normalization. Thus the known channel map has the form

$$
\Gamma_{\mathrm{rad}}=\mathcal F_KW^*:
\mathscr H_{\mathrm{phys}}\longrightarrow
\int^\oplus\mathscr C_e\,de,\qquad
\Gamma_{\mathrm{rad}}^*\Gamma_{\mathrm{rad}}=P_{\mathrm{rad}}.
\tag{10}
$$

The fibers retain the actual open child channels and their thresholds. This is the unitary spectral coefficient, without importing a cap-current normalization factor from the original source.

For the changed family its actual radiation coefficient is

$$
\boxed{
\mathcal T(e;E)c
=[\Gamma_{\mathrm{rad}}B_L(E)c](e)
=\sum_{\alpha=1}^{d_L}
[\Gamma_{\mathrm{rad}}a_\alpha^\omega](e)
[U_L(E)c]_\alpha.
}
\tag{11}
$$

Equation (11) defines an \(L^2(de)\) coefficient. Pointwise representatives are used only at energies where the actual stationary channel trace is defined. Evaluation at one energy is not a bounded map on the physical \(L^2\) space.

At such an on-shell energy, exact intertwining gives

$$
\Gamma_{\mathrm{rad}}(e)A_LC_L(E)
=(e-E)\Gamma_{\mathrm{rad}}(e)A_{L-4}.
\tag{12}
$$

Hence the raw on-shell row and Gram

$$
R_L(E)=\Gamma_{\mathrm{rad}}(E)A_L,\qquad
G_{\mathrm{on},L}(E)=R_L(E)^*R_L(E)
\tag{13}
$$

have the mandatory nullity

$$
\boxed{
\operatorname{Ran}C_L(E)\subset\ker R_L(E),\qquad
\dim\ker R_L(E)\ge d_{L-4}.
}
\tag{14}
$$

After the quotient,

$$
\begin{aligned}
R_{B}(E)&=R_L(E)U_L(E),\\
G_{\mathrm{on},B}(E)&=U_L(E)^*G_{\mathrm{on},L}(E)U_L(E),\\
\ker R_L(E)
&=\operatorname{Ran}C_L(E)
\ \mathbin{\oplus}\ U_L(E)\ker R_B(E).
\end{aligned}
\tag{15}
$$

Thus the quotient removes exactly the known \(d_{L-4}\)-dimensional range subspace. Additional on-shell nullity remains possible. Neither injectivity of \(R_B(E)\) nor a bound \(G_{\mathrm{on},B}(E)\le I\) follows.

## Threshold-safe regularization

The mandatory nullity has a spectral formulation even when no canonical pointwise trace has been established. For \(\eta>0\), put

$$
G_{\mathrm{on},\eta,L}^{\mathrm{rad}}(E)
=\frac1\pi
A_L^*P_{\mathrm{rad}}
\frac{\eta}{(H_3-E)^2+\eta^2}A_L.
\tag{16}
$$

It obeys \(0\le G_{\mathrm{on},\eta,L}^{\mathrm{rad}}\le(\pi\eta)^{-1}I\). Using (8) gives

$$
\boxed{
C_L(E)^*G_{\mathrm{on},\eta,L}^{\mathrm{rad}}(E)C_L(E)
\le\frac{\eta}{\pi}I_{d_{L-4}}.
}
\tag{17}
$$

If \(\gamma_L(E)=\sigma_{\min}(C_L(E))>0\), the orthonormal range block is at most \(\eta/(\pi\gamma_L(E)^2)\). Therefore at least \(d_{L-4}\) eigenvalues of the regularized raw Gram have that upper bound. This does not require excluding a physical threshold or a positive point energy.

The same range bound holds for the full spectral regularization obtained by replacing \(P_{\mathrm{rad}}\) with \(I\). Its quotient block, however, contains the actual point contribution

$$
\frac1{\pi\eta}B_L(E)^*P_EB_L(E),
\qquad P_E=\mathbf1_{\{E\}}(H_3).
\tag{18}
$$

That term must not be called radiation. It is absent from (16) because the known radiation projection is orthogonal to the point subspace, while it remains explicitly in the full measure (7).

## Bounded integrated Gram

Hold the source parameter \(E\) fixed throughout the integral. The bounded radiation Gram is

$$
\boxed{
G_{\mathrm{rad}}(E)
=B_L(E)^*P_{\mathrm{rad}}B_L(E)
=\int_{\mathbb R}\mathcal T(e;E)^*\mathcal T(e;E)\,de,
\qquad 0\le G_{\mathrm{rad}}(E)\le I_r.
}
\tag{19}
$$

This matrix exists at every target \(E\), including thresholds and point energies. It is distinct from the on-shell matrix (15). In particular one must not replace \(B_L(E)\) in the integrand by the energy-dependent diagonal \(B_L(e)\) and retain the contraction bound in (19).

For the unquotiented integrated Gram \(G_{\mathrm{rad},L}=A_L^*P_{\mathrm{rad}}A_L\), the exact range block is

$$
C_L(E)^*G_{\mathrm{rad},L}C_L(E)
=\int(e-E)^2
[\Gamma_{\mathrm{rad}}A_{L-4}](e)^*
[\Gamma_{\mathrm{rad}}A_{L-4}](e)\,de.
\tag{20}
$$

It need not vanish. The quotient compression of this integrated Gram is not merely deletion of a pre-existing zero block.

The full mass decomposition is

$$
I_r-G_{\mathrm{rad}}(E)
=B_L(E)^*(I-P_{\mathrm{rad}})B_L(E).
\tag{21}
$$

Its right side includes the target point atom, every other point atom, any singular continuous component and any absolutely continuous component not contained in the known radiation projection. A deficit therefore is not by itself evidence for a point state.

## Point capture and multiplicity

The quantitative input is a certified complete Hermite capture inequality

$$
P_EA_LA_L^*P_E\ge\kappa P_E,\qquad \kappa>0.
\tag{22}
$$

Here \(\kappa\) is the direct frame-capture fraction. In the current physical core conversion it would be \(\kappa_{\mathrm{orb}}/8\) once the core and degree conditions are verified; it is not set equal to \(\kappa_{\mathrm{orb}}\). No complete numerical value is asserted here.

Self-adjointness and (4) give \(P_EA_LC_L(E)=0\). Hence quotienting loses no point capture:

$$
\boxed{
P_EB_L(E)B_L(E)^*P_E
=P_EA_LA_L^*P_E
\ge\kappa P_E.
}
\tag{23}
$$

In particular the point eigenspace is finite dimensional. Let \(m=\dim\operatorname{Ran}P_E\). The finite matrix

$$
D_E=B_L(E)^*P_EB_L(E)
\tag{24}
$$

has \(m\) positive eigenvalues, each at least \(\kappa\). Since \(P_{\mathrm{rad}}\perp P_E\),

$$
G_{\mathrm{rad}}(E)\le I_r-D_E.
\tag{25}
$$

The min-max principle proves the exact necessary condition

$$
\boxed{
m\le r,\qquad
\#\{\text{eigenvalues of }G_{\mathrm{rad}}(E)
\text{ at most }1-\kappa\}\ge m.
}
\tag{26}
$$

Equivalently the integrated radiation deficit has at least \(m\) eigenvalues at least \(\kappa\). Also

$$
\kappa m\le r-\operatorname{tr}G_{\mathrm{rad}}(E).
\tag{27}
$$

Thus a certified lower bound
\(\lambda_{\min}(G_{\mathrm{rad}}(E))>1-\kappa\)
would exclude a point eigenvalue at \(E\). The converse is not claimed: missing known-channel radiation can come from any of the components in (21). No analogous threshold \(1-\kappa\) is assigned to the unbounded on-shell trace.

## Finite approximation budget

Let \(J\subset\mathbb R\) be a chosen spectral integration window and define

$$
\mathcal T_J=\mathbf1_J\Gamma_{\mathrm{rad}}B_L(E),
\qquad
G_J=\mathcal T_J^*\mathcal T_J\le G_{\mathrm{rad}}(E).
\tag{28}
$$

The same necessary multiplicity condition (26) holds with \(G_J\). Thus a rigorous lower radiation bound on a finite window can suffice; omitting its positive complement weakens the test and does not create a false exclusion. A tail estimate is not required for this one-sided use.

Suppose the actual integrated column map has a certified approximation

$$
\|\widetilde{\mathcal T}_J-\mathcal T_J\|\le\varepsilon_T.
\tag{29}
$$

Then, allowing an additional Hermitian finite-arithmetic or integration error \(\varepsilon_{\mathrm{mat}}\),

$$
\boxed{
\|\widetilde G_J-G_J\|
\le\varepsilon_G
:=(2+\varepsilon_T)\varepsilon_T+\varepsilon_{\mathrm{mat}}.
}
\tag{30}
$$

This uses \(\|\mathcal T_J\|\le1\), not a pointwise trace bound. If the changed source is approximated by \(\widetilde B_L(E)\), a certified source error \(\varepsilon_B\) contributes at most \(\varepsilon_B\) to \(\varepsilon_T\) because the integrated channel map is contractive. Any quotient-basis error must first be included in that source error, after its finite unitary basis alignment. Columnwise integrated errors \(\varepsilon_j\) give the sufficient operator bound \(\varepsilon_T\le(\sum_j\varepsilon_j^2)^{1/2}\).

Let \(\underline\kappa>0\) be a certified lower capture fraction and let
\(\widetilde g_1\le\cdots\le\widetilde g_r\) be the eigenvalues of the computed Hermitian \(\widetilde G_J\). Weyl's inequality and (26) give

$$
\boxed{
m\le
\#\{j:\widetilde g_j\le1-\underline\kappa+\varepsilon_G\}.
}
\tag{31}
$$

In particular the finite strict test is

$$
\boxed{
\widetilde g_1-\varepsilon_G>1-\underline\kappa
\quad\Longrightarrow\quad P_E=0.
}
\tag{32}
$$

A corresponding trace bound is

$$
m\le
\frac{r-\operatorname{tr}\widetilde G_J+r\varepsilon_G}
{\underline\kappa}.
\tag{33}
$$

For a two-sided approximation of the full Gram rather than the conservative test using \(G_J\), a certified tail norm
\(\|\mathbf1_{J^c}\Gamma_{\mathrm{rad}}B_L(E)\|\le\tau\)
adds at most \(\tau^2\) to the Gram error. All thresholds and omitted spectral regions are then covered by that actual norm, not by extrapolating a pointwise coefficient.

## Meaning and remaining calculation

The exact changed source coefficients are (6) and (11). Quotienting removes a mandatory on-shell range kernel, preserves the full point-capture fraction, and leads to the bounded integrated test (32). The original Gaussian/Cook/contact radiation amplitude and its error estimates have not been transferred to this family.

The new [numerical physical capture](su3-numerical-physical-capture.md), equations (24)--(27), now supplies explicit complete capture parameters on \([1/2,1]\). A certified integrated radiation approximation for these complete quotient columns, with a strict margin, remains required. No asymptotic completeness, pointwise bound for \(\Gamma_{\mathrm{rad}}(E)\), or numerical radiation margin is assumed. The constants retain their dependence on the physical energy range, \(L\), \(\omega\), quotient conditioning and the full channel content.
