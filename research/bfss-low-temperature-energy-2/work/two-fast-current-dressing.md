# Two-fast current dressing

Status: an exact physical inverse for the pure pair-creation current on an arbitrary separated two-block chart, a full fermion-operator norm with the correct rank scale, and a pointwise bound on its actual transverse Yukawa commutator. The inverse includes the internal longitudinal fermion frequencies; it is not restricted to a constant-gap configuration. The remaining Cartesian kinetic derivative moment is not bounded here. These results do not yet control the whole center current or its actual Gibbs mass response.

The [entry](../ENTRY.md) was reread in full. The source is the two-block pair channel in [occupation-current obstruction](occupation-current-obstruction.md#two-block-pair-appendix), with the complete Hermitian angular reduction from [spectral angular cancellation](spectral-angular-cancellation.md). The norm argument below applies on the entire original fermion module, including arbitrary slow–fast correlations. Its auxiliary contraction map is used only to prove an operator norm; it does not reset an actual state.

## Actual pair source

Let the upper and lower spectral groups of \(X_1\) have ranks \(a,b\), with \(a+b=N\) and \(m=ab\). Their spectra are separated and ordered. On the complex rectangle

\[
\mathcal M=\operatorname{Hom}(\mathbb C^b,\mathbb C^a)
\]

define the positive Sylvester operator and its inverse by

\[
\mathcal R Z=X_AZ-ZX_B,
\qquad W=\mathcal R^{-1},
\qquad g=\min\operatorname{spec}\mathcal R>0.
\tag{1}
\]

In an eigenframe, rectangle indices \(k=(i,j)\) have gaps \(r_k=\lambda_i-\lambda_j>0\), and \(W_{kk}=r_k^{-1}\). The inverse Sylvester operator is smooth throughout the separated chart, including at eigenvalue collisions within either group.

Take a block-central probe \(v\) of jump \(q=v_A-v_B\). Thus

\[
v=q\sqrt{\frac mN}\,H_0,
\qquad
H_0=\operatorname{diag}
\left(\sqrt{\frac b{aN}}I_a,-\sqrt{\frac a{bN}}I_b\right),
\qquad
\|v\|^2=\frac{q^2m}{N}.
\tag{2}
\]

The arithmetic block-center probe is one example. Let \(t_u\) be an orthonormal basis of the slow color algebra \(\mathfrak h=\mathfrak s(\mathfrak u(a)\oplus\mathfrak u(b))\), with \(t_0=H_0\), and let

\[
T_uZ=(t_u)_AZ-Z(t_u)_B
\tag{3}
\]

be its Hermitian rectangle representation. Write \(\zeta_\alpha=v\cdot\psi^{\rm slow}_\alpha\). In a \(\Gamma^1\) eigenbasis, let \(\mu\) run over its eight positive eigenvalues and \(\nu\) over its eight negative eigenvalues. For the upper/lower orientation in (1), the original complex root fermions \(c_{\mu k}\) are empty and \(c_{\nu k}\) are filled in the balanced fast vacuum. Accordingly,

\[
Q_{\mu\nu}^{\dagger}(M)
=\sum_{k,l}M_{kl}c_{\mu k}^{\dagger}c_{\nu l}
\tag{4}
\]

is pure creation of two fast quasiparticles. The dagger in this notation refers to quasiparticle creation; \(Q_{\mu\nu}(M)=Q_{\mu\nu}^{\dagger}(M)^\dagger\) when \(M\) is Hermitian.

Normal ordering the complete Hermitian cross-angular expression, with its moving-frame term retained, gives the actual pair source

\[
\boxed{
Z_2=-\frac18\sum_{\mu,\nu,u,k,l}(T_u)_{kl}
c_{\mu k}^{\dagger}c_{\nu l}
\left(r_k^{-1}\zeta_\mu\psi_{\nu u}
-r_l^{-1}\zeta_\nu\psi_{\mu u}\right).
}
\tag{5}
\]

This contains the actual eigenvalue gaps. It is not the constant-gap source with a reference gap substituted. The normal-ordering formula before taking its opposite-polarization part is

\[
\mathcal E_{\mathfrak m}^{F}
=\frac1{16}\sum_{k,l,\alpha,\gamma,u}(T_u)_{kl}
\left(r_l^{-1}[\zeta_\gamma,\psi_{\alpha u}]
-r_k^{-1}[\zeta_\alpha,\psi_{\gamma u}]\right)
c_{\alpha k}^{\dagger}c_{\gamma l}.
\tag{6}
\]

Its scalar normal-ordering term has cancelled the cross contact. Since \(\mu\ne\nu\), the two commutators in the pair part of (6) are twice their ordered products, proving (5). The Hermitian source \(\mathcal A_2=Z_2+Z_2^\dagger\) is a component of the complete current. The terms conserving fast excitation number and the other angular, kinetic, and potential terms remain separate.

## Physical inverse

The internal longitudinal Yukawa action must be included when inverting (5). Put

\[
\mathcal P_\alpha=\sum_uT_u\psi_{\alpha u}.
\]

The original longitudinal operator \(F_1=F(X_1,0,\ldots,0)\) satisfies

\[
[F_1,\mathcal P_\alpha]
=(\Gamma^1)_{\alpha\alpha}[\mathcal R,\mathcal P_\alpha],
\qquad [F_1,\zeta_\alpha]=0.
\tag{7}
\]

For a nonzero matrix coefficient \((T_u)_{kl}\psi_{\alpha u}\), this is the internal frequency \(\pm(r_k-r_l)\). The fast particle and hole together have frequency \(r_k+r_l\). Consequently the two monomials in (5) have frequencies

\[
\begin{aligned}
c_{\mu k}^{\dagger}c_{\nu l}\zeta_\mu
(\mathcal P_\nu)_{kl}&:\quad 2r_l,\\
c_{\mu k}^{\dagger}c_{\nu l}\zeta_\nu
(\mathcal P_\mu)_{kl}&:\quad 2r_k.
\end{aligned}
\tag{8}
\]

This statement is applied to the displayed matrix coefficients, or equivalently to their matrix form in (7). Ignoring the internal frequency would incorrectly replace these denominators by \(r_k+r_l\).

Set

\[
C_{\mu\nu,u}
=\zeta_\mu\psi_{\nu u}-\zeta_\nu\psi_{\mu u},
\qquad C_{\mu\nu,u}^\dagger=-C_{\mu\nu,u},
\]

\[
\boxed{
\begin{aligned}
W_2&=-\frac1{16}\sum_{\mu,\nu,u}
Q_{\mu\nu}^{\dagger}(WT_uW)C_{\mu\nu,u},\\
D_2&=W_2-W_2^\dagger\\
&=-\frac1{16}\sum_{\mu,\nu,u}
\bigl(Q_{\mu\nu}^{\dagger}(WT_uW)
+Q_{\mu\nu}(WT_uW)\bigr)C_{\mu\nu,u}.
\end{aligned}
}
\tag{9}
\]

Equations (5) and (8) prove

\[
\boxed{D_2^\dagger=-D_2,\qquad [F_1,D_2]=\mathcal A_2.}
\tag{10}
\]

At a common gap \(g\), this reduces to \(D_2=(Z_2-Z_2^\dagger)/(2g)\). Formula (9), rather than that constant-gap shorthand, defines the inverse on the whole chart. It is even and gauge equivariant. All rectangle and slow-color indices are contracted; functional calculus for (1) makes its extension through internal degeneracies smooth. There is no global vacuum projection in its definition.

## Exact Casimir square

First take unit weights \(W=I\). For one complex fast flavor on \(\Lambda(\mathbb C^a\otimes\mathbb C^{b*})\), define the centered generators

\[
J_u=d\Gamma(T_u)-\frac12\operatorname{tr}T_u.
\]

They obey the exact identity

\[
\boxed{\sum_uJ_u^2=\frac{Nm}{4}I.}
\tag{11}
\]

Here is an elementary CAR proof. Let \(n\) be the flavor occupation. The row \(U(a)\) and column \(U(b)\) Casimir squares sum to \(Nn\): their quartic CAR terms have opposite signs and cancel. Removing their scalar directions leaves the internal \(SU(a)\times SU(b)\) Casimir

\[
Nn-\left(\frac1a+\frac1b\right)n^2
=Nn-\frac Nm n^2.
\]

The remaining normalized center generator is \(J_0=\sqrt{N/m}(n-m/2)\). Adding its square proves (11) on every occupation sector.

For a fixed pair of opposite spin labels, a flavor rotation turns the real transfer quadrature \(Q_u+Q_u^\dagger\) into

\[
R_u=J_u^+-J_u^-,\qquad L_u=J_u^++J_u^-,
\]

where \(J^+,J^-\) are two commuting copies of (11). For any one slow Majorana flavor set

\[
\mathcal C=\sum_u\psi_uR_u,
\qquad
S_u=-\frac i2\sum_{v,w}f_{uvw}\psi_v\psi_w.
\]

Clifford multiplication and the Lie commutator give

\[
\mathcal C^2=\frac12\sum_uR_u^2-S\cdot L.
\tag{12}
\]

The slow adjoint Clifford Casimir is a scalar:

\[
\sum_uS_u^2
=C_SI,
\qquad
C_S=\frac{a(a^2-1)+b(b^2-1)}4.
\tag{13}
\]

In (13), the fourth Clifford grade cancels by the Jacobi identity, while the scalar contraction is one eighth of the squared structure constants. The central slow direction has zero adjoint generator. Since (11) also gives \(\sum_u(R_u^2+L_u^2)=NmI\), (12) becomes the exact square

\[
\boxed{
\mathcal C^2
=\frac{Nm+C_S}{2}I
-\frac12\sum_u(L_u+S_u)^2.
}
\tag{14}
\]

All generators in the final sum are Hermitian. Thus

\[
\|\mathcal C\|^2
\le\frac{N^3+Nm-N}{8}.
\tag{15}
\]

This bound is on the complete fast and slow fermion module. It does not project the fast representation to its singlet subspace.

For each of the 64 spin pairs in (9), factor its slow coefficient into the two terms containing \(\zeta_\mu\) and \(\zeta_\nu\). Their norms are \(\|v\|/\sqrt2\). Applying (15), then summing the fixed number of spin pairs, proves the unit-weight bound

\[
\|D_2\|_{W=I}
\le2\|v\|\sqrt{N^3+Nm-N}.
\tag{16}
\]

## Variable weight contraction

The two-sided weight in (9) preserves the rank scale in (16). Put \(K=gW\), so \(0\le K\le I\). Mix each original complex fast fermion with an empty ancillary fermion by the CAR transformation

\[
c\longmapsto Kc+\sqrt{I-K^2}\,b,
\]

and take the ancillary vacuum expectation. The resulting unital completely positive map \(\Phi_K\) contracts the operator norm. It acts trivially on the slow module and gives

\[
\Phi_K\bigl(Q_{\mu\nu}^{\dagger}(T_u)
+Q_{\mu\nu}(T_u)\bigr)
=Q_{\mu\nu}^{\dagger}(KT_uK)
+Q_{\mu\nu}(KT_uK).
\tag{17}
\]

There is no scalar contraction between the distinct spin labels \(\mu,\nu\). This construction is an auxiliary norm proof, not a channel applied to the BFSS state; it need not preserve the balanced fast vacuum or the physical charge of that state.

Equations (16)–(17) prove throughout the separated chart

\[
\boxed{
\|D_2\|
\le\frac{2\|v\|}{g^2}\sqrt{N^3+Nm-N}
\le\sqrt5\,\frac{\|v\|N^{3/2}}{g^2}.
}
\tag{18}
\]

In particular, if \(\Lambda=|q|/g\), then (2) and \(m\le N^2/4\) imply

\[
\boxed{\frac{\|D_2\|}{N^2}\le\frac{\sqrt5}{2}\frac{\Lambda}{g}.}
\tag{19}
\]

This is the gained inverse-gap estimate for the full primitive, not merely for its vacuum column.

## Transverse Yukawa bound

A quadratic fermion Hamiltonian \(F\) with Hermitian one-particle matrix \(\mathsf K_F\) acts on Clifford polynomials of degree at most four with frequencies bounded by \(4\|\mathsf K_F\|\). The orbit \(e^{itF}De^{-itF}\) has constant operator norm for real \(t\). The scalar Bernstein inequality applied to all matrix elements therefore gives

\[
\boxed{\|[F,D]\|\le4\|\mathsf K_F\|\,\|D\|.}
\tag{20}
\]

For completeness, this bound does not require an estimate on the extensive norm of \(F\). A bounded exponential polynomial with frequencies in \([-\sigma,\sigma]\) satisfies the interpolation identity

\[
A'(0)=\frac{4\sigma}{\pi^2}
\sum_{k\in\mathbb Z}\frac{(-1)^k}{(2k+1)^2}
A\!\left(\frac{(2k+1)\pi}{2\sigma}\right).
\]

It follows first on each exponential from the Fourier series of the linear function, and then by linearity. The absolute sum of its coefficients is \(\sigma\). Applying it to the conjugation orbit proves (20), including for an anti-Hermitian \(D\). The primitive (9) has degree four, so (20) applies without any state assumption.

For the actual transverse Yukawa term, define

\[
F_\perp=\sum_{i=2}^9F(0,\ldots,X_i,\ldots,0),
\qquad
A(X)^2=\left\|\sum_{i=2}^9X_i^2\right\|_{\rm op}.
\]

Left and right multiplication on color matrices, followed by Cauchy–Schwarz in the eight spatial directions, give

\[
\left\|\sum_{i=2}^9\Gamma^i\otimes\operatorname{ad}_{X_i}\right\|
\le2\sqrt8\,A(X).
\tag{21}
\]

Combining (19)–(21) proves the pointwise full-module estimate

\[
\boxed{
\frac{[F_\perp,D_2]^2}{N^4}
\le640\,\frac{\Lambda^2A(X)^2}{g^2}\,I.
}
\tag{22}
\]

The commutator is Hermitian, since \(F_\perp\) is Hermitian and \(D_2\) is anti-Hermitian. Equation (22) allows both internal and cross-block transverse coordinates. It does not require a conditional Gaussian state, low fast occupation, or independence of any fermion sectors.

## Actual Gibbs identity

Let \(\chi(X_1)\) be a smooth real gauge-invariant cutoff supported inside the separated chart, with \(B_2=\chi^2D_2\) extended by zero. A compact cutoff may be used first. All scalar bosonic multiplication potentials commute with \(B_2\), and (10) gives the actual ordinary-Gibbs relation

\[
\boxed{
\langle\chi^2\mathcal A_2\rangle_{\beta,s}
=-\langle[T,B_2]\rangle_{\beta,s}
-\langle\chi^2[F_\perp,D_2]\rangle_{\beta,s}.
}
\tag{23}
\]

The established positive-mass Gibbs moment and core arguments justify the compactly cut off trace identity. Its Cartesian kinetic term is

\[
[T,B_2]=-\frac i{2N}\sum_a
\{P_1^a,\partial_{1a}B_2\}.
\tag{24}
\]

These derivatives include the spectral projectors, fermion frame, probe, and the inverse Sylvester operator. No reduced radial derivative is substituted for them.

Put \(t_N=\langle T\rangle/N^2\) and

\[
g_{2,N}=\frac1{N^3}\left\langle
\sum_a(\partial_{1a}B_2)^\dagger(\partial_{1a}B_2)
\right\rangle.
\]

On a chart where \(|q|/g\le\Lambda_0\), thermal Cauchy–Schwarz and (22) give

\[
\boxed{
\frac{|\langle\chi^2\mathcal A_2\rangle|}{N^2}
\le\sqrt{2t_Ng_{2,N}}
+8\sqrt{10}\,\Lambda_0
\sqrt{\left\langle\chi^4\frac{A(X)^2}{g^2}\right\rangle}.
}
\tag{25}
\]

In particular, the Yukawa term is small on an operator-norm tube with \(A/g\) small, uniformly in rank and in the actual correlated state. The kinetic derivative moment \(g_{2,N}\), geometric coverage of such tubes, and the other current components remain to be controlled. Equation (25) does not by itself prove the infrared estimate or the original low-temperature proposition.
