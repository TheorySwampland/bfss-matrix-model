# Embedded-state spectral response

Date: 2026-10-12. Status: an exact coupling-covariance and spectral-response identity for the actual BFSS operator, with a domain proof under a third spatial moment. The established SU(3) high-superspin moment theorem supplies that premise even at admitted internal thresholds. The result rules out a coupling-based radiation-positivity argument; it constructs no positive eigenvector and proves no absence theorem. This deduction has not been independently reviewed.

## Result

Write the physical operator as $H=T+V_4+V_F$, with $T=-\Delta/2$, and let $d=9(N^2-1)$. The actual supersymmetric coupling family is

$$
H_g=T+g^2V_4+gV_F,\qquad g>0.
$$

Define the self-adjoint dilation generator and its associated unitary by

$$
D=\frac12(X\cdot p+p\cdot X),\qquad
U_g=e^{i(\log g)D/3},\qquad
(U_gu)(X)=g^{d/6}u(g^{1/3}X).
$$

Then the exact closed-operator identity is

$$
\boxed{H_g=g^{2/3}U_gHU_g^*.}
\tag{1}
$$

Consequently every putative eigenpair persists as

$$
H_g\psi_g=E_g\psi_g,\qquad
\psi_g=U_g\psi,\qquad E_g=g^{2/3}E.
\tag{2}
$$

No isolated-eigenvalue hypothesis is used. All essential thresholds scale by the same factor, so an embedded eigenpair remains embedded throughout this family.

Suppose in addition that $H\psi=E\psi$ and

$$
\int\langle X\rangle^3|\psi(X)|^2\,dX<\infty.
\tag{3}
$$

Let $P_E=\mathbf1_{\{E\}}(H)$ be the full physical energy projection, $\overline P_E=1-P_E$, and $W=\partial_gH_g|_{g=1}=2V_4+V_F$. The domain proof below establishes $D\psi\in D(H)$ and $W\psi\in L^2$, so that

$$
\boxed{
P_EW\psi=\frac{2E}{3}\psi,\qquad
f:=\overline P_EW\psi=-\frac i3(H-E)\overline P_ED\psi.
}
\tag{4}
$$

In particular the nonnegative regularized on-shell form obeys

$$
\boxed{
0\le\Gamma_\varepsilon(\psi)
:=\left\langle f,\frac{\varepsilon}{(H-E)^2+\varepsilon^2}f\right\rangle
\le\frac{\varepsilon}{9}\|\overline P_ED\psi\|^2
\longrightarrow0.
}
\tag{5}
$$

This is the imaginary-resolvent form used in a Fermi golden rule, up to a conventional constant. Its vanishing here requires neither a limiting absorption theorem nor a nonthreshold assumption. It is an exact range identity for this particular perturbation. Whenever a stronger scattering representation identifies an on-shell transition amplitude with (5), that amplitude vanishes as well.

The existing [threshold channel decay theorem](threshold-channel-decay.md) and [internal valley coercivity](internal-valley-coercivity.md) give (3) for every positive SU(3) eigenvector in an exact superspin sector $\kappa_3>6$, with either color-conjugation sign, including admitted internal thresholds. Thus (4)–(5) apply to every such possible eigenvector. At other ranks and labels, the unconditional covariance (1)–(2) remains valid; the differential statement (4)–(5) is asserted under (3).

## Actual coupling covariance

For a real unit spinor $v$, write the supplied physical charge as $Q_v=K_v+B_v$. The accepted [charge algebra and domain theorem](../input/openai/threshold-bound-state/sections/02-algebra.tex), `prop:square` and `lem:domains`, gives

$$
H_g=(K_v+gB_v)^2
$$

on the physical space, with the common massless charge form domain at each coupling. The source retains the authority specified in [input/README.md](../input/README.md).

Since $K_v$ has differential degree one and $B_v(X)$ is homogeneous of degree two,

$$
K_v+gB_v=g^{1/3}U_gQ_vU_g^*.
\tag{6}
$$

This first holds on the gauge-invariant smooth compactly supported core. Unitary transport and the maximal charge domain extend it to the closed charges, and squaring proves (1). In particular (1) does not rely on a common domain for the separately unbounded forms $T$, $V_4$, and $V_F$.

The dilation commutes with gauge transformations, ordinary Spin(9) rotations and color conjugation. It also intertwines the exact positive-energy superspin at different couplings. Indeed, from (1) and (6),

$$
Q_{g,\alpha}H_g^{-1/2}
=U_gQ_\alpha H^{-1/2}U_g^*
\tag{7}
$$

on positive spectral support. Hence the normalized Clifford generators and the superspin projections are transported by $U_g$. This is covariance between the corresponding superspin sectors; it does not say that the unscaled $D$ commutes with the fixed-coupling superspin projector.

For an ordinary or exact superspin sector transported in this way,

$$
\tau_g=g^{2/3}\tau_1,\qquad
\frac{E_g}{\tau_g}=\frac E{\tau_1}
\quad\text{when }\tau_1>0.
\tag{8}
$$

The same spectral scaling holds when the threshold is zero.

## Domain from a third moment

This argument is at any fixed rank and applies to any physical eigenvector satisfying (3). Put $\rho=\langle X\rangle$. The finite fermionic multiplier satisfies $\|V_F(X)\|\le C_N\rho$, and the scalar quartic polynomial satisfies $|\Delta V_4(X)|\le C_N\rho^2$.

First, the weighted eigenfunction localization identity in [eigenfunction moment](eigenfunction-moment.md#first-moment-implication), with a truncated weight $\rho$, gives

$$
\int\rho^2\left(|\nabla\psi|^2+V_4|\psi|^2\right)<\infty.
\tag{9}
$$

Explicitly, insert $a_R=\rho\chi_R$ into

$$
\frac12\|\nabla(a_R\psi)\|^2
+\int V_4a_R^2|\psi|^2
=E\|a_R\psi\|^2
-\int a_R^2\psi^\dagger V_F\psi
+\frac12\int|\nabla a_R|^2|\psi|^2.
$$

The right side is bounded uniformly in $R$ by (3), because $|\nabla a_R|$ is uniformly bounded. Fatou's lemma and the derivative of $\rho$ yield (9). Thus $D\psi\in L^2$. More formally, the maximal domain of the dilation generator agrees with its distributional domain; radial cutoffs and smoothing also give this directly here.

Next obtain the separate operator, rather than only form, domains. Let $H_B=T+V_4$ and $u_R=\chi_R\psi$. The ambient eigen-equation follows by gauge averaging tests, and local elliptic regularity makes these cutoff vectors smooth. Since $V_F\psi\in L^2$ by the second moment,

$$
H_Bu_R=\chi_R(E-V_F)\psi+[T,\chi_R]\psi
\tag{10}
$$

is uniformly bounded in $L^2$. Here $\nabla\psi\in L^2$ is already contained in (9), and the last term tends to zero. For every smooth compactly supported vector $u$, integration by parts gives

$$
\begin{aligned}
\|H_Bu\|^2
&=\|Tu\|^2+\|V_4u\|^2
  +\int V_4|\nabla u|^2
  -\frac12\int(\Delta V_4)|u|^2,\\
\|Tu\|^2+\|V_4u\|^2
&\le\|H_Bu\|^2+C_N\|\rho u\|^2.
\end{aligned}
\tag{11}
$$

Apply (11) to $u_R$ and pass to weak limits. It follows that

$$
T\psi\in L^2,\qquad V_4\psi\in L^2,\qquad W\psi\in L^2.
\tag{12}
$$

The formal homogeneous commutator now has an $L^2$ right side:

$$
i[H,D]=2T-4V_4-V_F=2H-3W,
$$

so, in distributions,

$$
(H-E)D\psi=-i(2E-3W)\psi\in L^2.
\tag{13}
$$

To justify the actual Hamiltonian domain in (13), it is enough to use the accepted first-order charge domain, rather than assume a separate essential-self-adjointness theorem for the second-order expression. If a smooth physical $u$ satisfies $u,Hu\in L^2$ distributionally, then the charge-square localization identity gives

$$
\|Q_v(\chi_Ru)\|^2
=\operatorname{Re}\langle\chi_R^2u,Hu\rangle
+\frac12\int|\nabla\chi_R|^2|u|^2.
\tag{14}
$$

The right side is uniformly bounded. Weak compactness and the distributional identity imply $Q_vu\in L^2$. The maximal-domain statement for $Q_v$ gives $u\in D(Q_v)$; applying it once more to $Q_vu$, whose distributional charge image is $Hu\in L^2$, gives $u\in D(Q_v^2)=D(H)$. Apply this to $u=D\psi$ in (13). Dilation preserves the physical constraint, and $D\psi$ is smooth locally. This proves the claimed $D\psi\in D(H)$.

Only the moments of orders two and three were used. In particular the proof does not require Schwartz regularity, a finite fourth operator moment, an analytic dilation vector, or any boundary value of the reduced resolvent.

## On-shell cancellation

Equation (13) is equivalent to

$$
W\psi=\frac{2E}{3}\psi-\frac i3(H-E)D\psi.
\tag{15}
$$

Since $D\psi\in D(H)$, the second term is orthogonal to the full energy-$E$ eigenspace. This proves (4), including possible degeneracy. For every finite-dimensional subspace of that eigenspace consisting of vectors satisfying (3), the compression of $W$ is exactly $(2E/3)I$.

Let $A=H-E$ and $z=\overline P_ED\psi$. The spectral theorem gives

$$
\Gamma_\varepsilon(\psi)
=\frac19\int_{\mathbb R}
\frac{\varepsilon t^2}{t^2+\varepsilon^2}\,
d\langle z,\mathbf1_{(-\infty,t]}(A)z\rangle
\le\frac\varepsilon9\|z\|^2.
\tag{16}
$$

Thus the full matrix of regularized on-shell forms tends to zero on any such finite-dimensional eigenspace. Removing the entire energy eigenspace in $\overline P_E$ makes the perturbative meaning explicit, although the range factor $A$ already kills its spectral atom.

Equivalently, the inhomogeneous linearized eigenvalue equation has the explicit square-integrable solution

$$
(H-E)\dot\psi=-(W-2E/3)\psi,\qquad
\dot\psi=\frac i3D\psi\in D(H).
\tag{17}
$$

This solution is the derivative of the exact branch (2) in $L^2$. No Kato perturbation theorem for an isolated eigenvalue is needed, and none is implicitly applied to an embedded eigenvalue.

## Entire homogeneous supersymmetric coefficient family

The obstruction is larger than a single coupling direction. The two positive coefficients in the homogeneous square family can be varied independently:

$$
H_{a,b}=aT+bV_4+\sqrt{ab}\,V_F
=(\sqrt a\,K_v+\sqrt b\,B_v)^2,
\qquad a,b>0.
$$

It is exactly

$$
H_{a,b}=a^{2/3}b^{1/3}\,
U_{\sqrt{b/a}}H U_{\sqrt{b/a}}^*.
\tag{18}
$$

The negative square-root sign is related by coordinate inversion. At $a=b=1$, a tangent perturbation

$$
W_{\alpha,\beta,\gamma}=\alpha T+\beta V_4+\gamma V_F
$$

preserves the supersymmetric coefficient relation to first order precisely when $2\gamma=\alpha+\beta$. In that case

$$
W_{\alpha,\beta,\gamma}
=\frac{2\alpha+\beta}{3}H
+\frac{\alpha-\beta}{6}\,i[H,D].
\tag{19}
$$

Its off-eigenspace source is again in the range of $H-E$, and its regulated on-shell form is at most

$$
\varepsilon\left(\frac{\alpha-\beta}{6}\right)^2
\|\overline P_ED\psi\|^2.
\tag{20}
$$

Thus changing any coefficients within this exact homogeneous square family cannot force radiation from a hypothetical bound state. This is a classification within the stated three-term coefficient family, not a classification of all possible supersymmetric deformations or conserved operators.

## Matching covariance

The same fact is visible in the actual [finite core radiation criterion](finite-core-radiation-matrix.md). Let its physical interface be $\Sigma=\{\widetilde r=R_0\}$, with $\widetilde r$ homogeneous, and move it to

$$
\Sigma_g=g^{-1/3}\Sigma.
$$

Equation (1) transports the interior problem, the full outgoing exterior problem and every open, threshold and closed channel. The outgoing condition is preserved because the dilation factor is positive. The angular reducing sum and conjugation sign are also transported as above.

For clarity, away from an interior Dirichlet pole put $s=g^{-1/3}$ and let $J_g:L^2(\Sigma)\to L^2(\Sigma_g)$ be the surface-measure unitary

$$
(J_gb)(X)=s^{-(d-1)/2}b(X/s).
$$

The conormal normalization in the matching note is one half the outward normal derivative. Hence both the interior and exterior Dirichlet-to-Neumann maps satisfy

$$
\Lambda_{g,\mathrm{int}/\mathrm{ext}}(E_g)
=s^{-1}J_g\Lambda_{1,\mathrm{int}/\mathrm{ext}}(E)J_g^*.
\tag{21}
$$

In particular their sum and its imaginary radiation form have the same kernel after transport. At an interior pole, the finite interior eigenspace also transports exactly; the augmented matching criterion therefore has the same kernel statement. A finite Schur reduction can be made using the transported low boundary subspace, so its reconstructed joint kernel transports as well. No particular normalization of the augmented finite coordinates is needed for this assertion.

Thus if $x$ were a nonzero joint-kernel vector at $(g,E)=(1,E)$, the transported reconstruction would give $x_g$ with

$$
A_{g,E_g}x_g=0,\qquad T_{g,E_g}x_g=0
\qquad(g>0).
\tag{22}
$$

The coupling derivative cannot turn the optical nonnegativity $T^*T\ge0$ into strict positivity on a candidate kernel. Equations (4)–(5) describe the corresponding infinitesimal range cancellation directly in the original Hilbert space.

## A transverse mass deformation

The mass-deformed charges supplied in the same [algebra source](../input/openai/threshold-bound-state/sections/02-algebra.tex), equation `eq:deformed-charge`, do introduce a parameter beyond (18). Write them as

$$
Q_{g,m,v}=K_v+gB_v+mL_v(X),
$$

where $L_v$ is linear in $X$. Their averaged square has the exact scaling

$$
\mathcal H(g,m)
=g^{2/3}U_g\mathcal H(1,mg^{-2/3})U_g^*.
\tag{23}
$$

Thus $mg^{-2/3}$ is a dimensionless transverse parameter. The supplied massive algebra differs from the massless one by its rotation term $Q_{g,m,v}^2=\mathcal H(g,m)+mJ(R(v))$. This mass family is outside the coefficient classification (18).

It also changes the channel problem at infinity. At $g=1$ the exact averaged form, with the sum over an orthonormal real spinor basis, is

$$
q_m[u]=\frac1{16}\sum_v\|(Q_v+mL_v)u\|^2,
$$

and its positive $m^2$ coefficient is

$$
\frac1{16}\sum_v\|L_vu\|^2
=\int\left(2\sum_{a=1}^3|X_a|^2
+\frac12\sum_{d=4}^9|X_d|^2\right)|u|^2
\ge\frac12\||X|u\|^2.
\tag{24}
$$

Use the actual regular commuting-channel packets $u_R$ from [complex dilation obstruction](complex-dilation-obstruction.md#saturation-in-a-separated-singleton-channel), with $\|u_R\|=1$, $q_0[u_R]=O(R^{-2})$ and $\||X|u_R\|\asymp R$. Their support and Gaussian moments also give an upper bound of order $R^2$ for (24). Cauchy–Schwarz bounds the linear-in-$m$ cross term by $C|m|$, whereas (24) gives

$$
q_m[u_R]\ge c m^2R^2-Cm
\longrightarrow\infty
\qquad(m>0\text{ fixed}).
\tag{25}
$$

Therefore this mass perturbation is not bounded as a form on the original BFSS form domain. It cannot be substituted into a fixed-domain small-perturbation radiation theorem without a new domain and channel analysis. Its positive quadratic term already confines the original commuting rays. This does not rule out a carefully controlled mass limit; it explains why that limit is not supplied by differentiating the massless optical matrix.

The remaining dynamical problem is still the actual joint kernel $\ker A_E\cap\ker T_E$ at the specified massless coupling. Homogeneous supersymmetric coefficient variation gives no nonzero decay width, while a transverse mass deformation changes the asymptotic operator and requires additional analysis.
