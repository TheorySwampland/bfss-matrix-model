# Quantum horizontal covariance

The complete complementary current admits an exact expression in terms of the actual matrix density kernel. Its first-order part is a matrix momentum covariance, and its potential part is a conditional fermion expectation. Together they define a vector independent of the probe. A tensor integration-by-parts identity for that vector gives a sufficient condition under which a small positive horizontal contact controls the entire complementary current.

The sufficient condition is additional thermal information. No bound on a momentum-weighted Hessian square is inferred from a small trace. The [entry](../ENTRY.md) was reread in full. The current is the complete residual in [full inertia fermionic current](full-inertia-fermionic-current.md), with the interpretation in [gauge current and supercharge bridge](gauge-current-supercharge-bridge.md). The candidate geometric contact estimate is [regular branch horizontal contact](regular-branch-horizontal-contact.md); the distinct local commutator estimate is [frozen-orbit supercharge current](frozen-orbit-supercharge-current.md).

## Exact matrix integration by parts

Extend the normalized physical Gibbs density by zero to the Cartesian bosonic Hilbert space tensored with the finite fermion module. Write its matrix kernel as \(\rho(X,Y)\), and define

\[
\begin{aligned}
\mathsf R(X)&=\rho(X,X),
&r(X)&=\operatorname{tr}_{\rm F}\mathsf R(X),\\
\mathsf j_\mu(X)
&=\left.\frac{\partial_{X_\mu}-\partial_{Y_\mu}}{2i}
\rho(X,Y)\right|_{Y=X}.
\end{aligned}
\tag{1}
\]

Here \(\mu=(I,a)\) ranges over the \(9(N^2-1)\) Cartesian coordinates. The scalar \(r\) is the actual position probability density, and \(\mathsf j_\mu\) is Hermitian. Neither object is a conditional free density.

For every smooth compactly supported Hermitian matrix multiplier \(A_\mu(X)\), direct differentiation of the kernel and ordinary integration by parts give

\[
\boxed{
\begin{aligned}
\left\langle\frac12\{A_\mu,p_\mu\}\right\rangle
&=\int\operatorname{tr}_{\rm F}(A_\mu\mathsf j_\mu)\,dX,\\
\langle A_\mu p_\mu\rangle
&=\int\operatorname{tr}_{\rm F}(A_\mu\mathsf j_\mu)\,dX
+\frac i2\int\operatorname{tr}_{\rm F}
((\partial_\mu A_\mu)\mathsf R)\,dX.
\end{aligned}
}
\tag{2}
\]

Repeated coordinate indices in (2) may be summed. The second line retains the ordering contact. For example, the scalar centered oscillator has \(\langle xp\rangle=i/2\), consistently with (2). The first line is the complete expectation of the Hermitian first-order operator; no derivative of \(A_\mu\) remains outside it.

These identities apply to the singlet density because they are identities of its Cartesian kernel. They do not use a KMS step with a single gauge-variant coordinate or momentum. The established fixed-mass form bounds permit the usual cutoff limits for the current coefficients below.

For comparison, the stationary kernel equation for \(H_s=p^2/(2N)+U_s(X)\) gives

\[
\boxed{
\sum_\mu\partial_\mu\mathsf j_\mu
=-iN[U_s,\mathsf R].
}
\tag{3}
\]

The scalar bosonic parts of \(U_s\) commute with \(\mathsf R\). Equation (3) constrains only the divergence of the matrix current. It does not determine its contractions with the Clifford coefficients in (2).

## Full complementary coefficient

Fix the soft horizontal filter \(Q_a(X)\) from the full-inertia construction. Let \(B\) be a smooth gauge-invariant gradient field, \(H=DB\), and set

\[
c_{\alpha,\mu}=\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad
\zeta_\alpha=B_\nu c_{\alpha,\nu},
\qquad
\mathscr L_{\alpha,\mu}
=-\frac i2[c_{\alpha,\mu},\zeta_\alpha].
\tag{4}
\]

The complete complementary operator is

\[
\mathcal J_{h,a}(B)
=\frac12\operatorname{Tr}(Q_aH)
-\frac1{16}\sum_{\alpha,\mu}
\{(Q_a\mathscr L_\alpha)_\mu,p_\mu\}
+\mathcal J_{L,B}.
\tag{5}
\]

All derivatives of the filter are included by the anticommutator. Write the entire multiplication current as

\[
\mathcal J_{L,B}=\sum_\nu B_\nu\mathsf M_\nu(X),
\qquad
\mathsf M_\nu=\frac{i\sqrt N}{16}
\sum_{\alpha=1}^{16}[L_\alpha,c_{\alpha,\nu}],
\tag{6}
\]

where \(L_\alpha\) is the multiplication part of the original massless supercharge. In the stated BFSS convention this is explicitly

\[
\boxed{
\mathsf M_{K,d}
=-\frac{iN}{32}
\sum_{I,J,a,\beta,\gamma}
F_{IJ}^a(\Gamma^{IJ}\Gamma^K)_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^d],
\qquad F_{IJ}=-i[X_I,X_J].
}
\tag{7}
\]

In particular, (7) includes every spin channel of the potential current.

Define a real vector \(s_a(X)\), depending on the state and the fixed filter but not on \(B\), by

\[
\boxed{
\begin{aligned}
r(s_a)_\nu
={}&\frac i{16}\sum_{\alpha,\mu,\kappa}
(Q_a)_{\mu\kappa}
\operatorname{tr}_{\rm F}
\bigl([c_{\alpha,\kappa},c_{\alpha,\nu}]
\mathsf j_\mu\bigr)\\
&+\operatorname{tr}_{\rm F}(\mathsf M_\nu\mathsf R).
\end{aligned}
}
\tag{8}
\]

The vector may be defined arbitrarily where \(r=0\); only its weighted version occurs. Hermiticity makes both terms on the right real. The first is the conditional matrix momentum covariance of the spin coefficient; the second is the full conditional potential contribution.

Apply (2) to (5). The factor \(-1/16\) in front of the anticommutator becomes \(-1/8\) in the kernel pairing, while (4) supplies \(-i/2\). Thus the exact result is

\[
\boxed{
\langle\mathcal J_{h,a}(B)\rangle
=\frac12\int r\operatorname{Tr}(Q_aH)\,dX
+\int r B\cdot s_a\,dX.
}
\tag{9}
\]

This identity keeps the scalar contact, complementary spin current, and full potential current together. A second ordinary integration by parts also gives

\[
\langle\mathcal J_{h,a}(B)\rangle
=\int B_\nu\left[
r(s_a)_\nu
-\frac12\sum_\mu\partial_\mu
\bigl(r(Q_a)_{\mu\nu}\bigr)
\right]dX.
\tag{10}
\]

Equation (10) is an exact source covariance defect, including derivatives of the filter. No estimate on that defect follows merely from a bound on \(\operatorname{Tr}(Q_aH)\).

## Sufficient tensor identity

Suppose a real tensor \(\tau_a(X)\), independent of \(B\), satisfies the distributional identity

\[
\boxed{
-\sum_\mu\partial_\mu\bigl(r(\tau_a)_{\mu\nu}\bigr)
=r(s_a)_\nu.
}
\tag{11}
\]

Equivalently, for admissible test fields \(f\),

\[
\int r f\cdot s_a\,dX
=\int r\sum_{\mu,\nu}
(\partial_\mu f_\nu)(\tau_a)_{\mu\nu}\,dX.
\tag{12}
\]

This is a Stein integration-by-parts representation of the actual combined covariance in (8). Existence of a tensor with the bounds below is not asserted. In particular, (3) does not supply such a tensor.

Since \(H\) is symmetric, only \(\operatorname{Sym}\tau_a\) contributes when \(f=B\). Equations (9) and (12) become

\[
\boxed{
\langle\mathcal J_{h,a}(B)\rangle
=\int r\operatorname{Tr}
\left[H\left(\frac12Q_a+\operatorname{Sym}\tau_a\right)\right]dX.
}
\tag{13}
\]

Consequently, if \(H\ge0\) and for some constant \(c\ge0\),

\[
\boxed{
-cQ_a\preceq\operatorname{Sym}\tau_a\preceq cQ_a
\quad\text{almost everywhere},
}
\tag{14}
\]

then positivity of \(H\) proves the complete-current estimate

\[
\boxed{
\frac{|\langle\mathcal J_{h,a}(B)\rangle|}{N^2}
\le\left(\frac12+c\right)
\frac{\langle\operatorname{Tr}(Q_aH)\rangle}{N^2}.
}
\tag{15}
\]

If \(c\) is uniform in rank and on the required mass and temperature range, a mass-integrable contact bound transfers directly to the entire complementary current. This implication uses no momentum-weighted \(H^2\) estimate. It is a sufficient covariance condition on the actual density, not a consequence of the geometric contact calculation.

There is an explicit approximate version. If instead

\[
-\operatorname{div}(r\tau_a)=r(s_a-e_a),
\]

and (14) holds, the right side of (15) has the additional term

\[
\boxed{
\frac1{N^2}
\sqrt{\langle|B|^2\rangle\langle|e_a|^2\rangle}.
}
\tag{16}
\]

Only a position moment and a covariance-defect norm occur in this remainder. Their needed uniform bounds remain separate assumptions.

## Free regulator calibration

For the unprojected free reference

\[
H_s^{\rm free}
=\frac{p^2}{2N}+\frac{Ns}{2}|X|^2,
\]

with maximally mixed fermions, the density kernel is a real scalar oscillator kernel times the identity on the fermion module. Its difference derivative on the diagonal vanishes, so

\[
\mathsf j_\mu=0.
\tag{17}
\]

Every Hermitian first-order multiplier in (2) therefore has zero expectation. For a free center current there is no potential contribution, \(Q_a=I\), and \(s_a=0\), so \(\tau_a=0\) realizes (11). The complete current is exactly \(\tfrac12\langle\operatorname{div}B\rangle\). This is a positive free-model verification of the mechanism in (15).

The factorization just used does not persist automatically after combined bosonic-fermionic singlet projection. This distinction is visible even in the free reference. Let \(R_g\) be the real orthogonal action of the gauge group on Cartesian coordinates and \(U_{\rm F}(g)\) its fermionic action. Put \(\omega=\sqrt s\) and write the scalar oscillator kernel as

\[
K_\beta(X,Y)
=C_\beta\exp\left[-A_\beta(|X|^2+|Y|^2)
+b_\beta X\cdot Y\right],
\qquad b_\beta=N\omega\operatorname{csch}(\beta\omega).
\]

The normalized projected kernel has the form

\[
\rho_{\rm phys}(X,Y)
=\frac1{Z_{\rm phys}}\int dg\,
K_\beta(X,R_gY)U_{\rm F}(g).
\tag{18}
\]

Directly differentiating (18) yields

\[
\boxed{
\mathsf j_\mu(X)
=\frac{b_\beta}{2iZ_{\rm phys}}
\int dg\,[(R_g-R_g^T)X]_\mu
K_\beta(X,R_gX)U_{\rm F}(g).
}
\tag{19}
\]

The matrix expression in (19) need not vanish. Thus neither \(\mathsf j=0\) nor a scalar Gaussian factorization is imported into the actual singlet argument. Equations (1)–(16) already use its projected kernel. A single coordinate or momentum does not preserve singlets, so ordinary coordinate KMS would likewise require a projector correction.

## Supersymmetric oscillator calibration

Take two Majoranas with \(\{\psi_i,\psi_j\}=\delta_{ij}\), set \(S=i\psi_1\psi_2\), and define the genuine supersymmetric oscillator

\[
\begin{aligned}
Q&=\frac{\psi_1p}{\sqrt N}+\sqrt N\,\omega x\psi_2,\\
H=Q^2&=\frac{p^2}{2N}+\frac{N\omega^2x^2}{2}-\omega S,
\qquad C_b=\sqrt N\,b(x)\psi_1.
\end{aligned}
\tag{20}
\]

Its full current is

\[
\boxed{i[Q,C_b]=\frac12b'(x)-2N\omega x b(x)S.}
\tag{21}
\]

The actual oscillator Gibbs state factorizes into its bosonic and fermionic factors, with

\[
\langle S\rangle=\frac12\tanh\frac{\beta\omega}{2},
\qquad
\operatorname{Var}(x)=\frac1{2N\omega}
\coth\frac{\beta\omega}{2}.
\tag{22}
\]

Its matrix momentum current is zero, while the vector in (9) is

\[
s(x)=-N\omega\tanh\frac{\beta\omega}{2}\,x
=\frac12\frac{r'(x)}{r(x)}.
\tag{23}
\]

Thus \(\tau=-1/2\) satisfies (11) exactly. Equation (13), or directly Gaussian integration by parts, proves for every admissible \(b\)

\[
\frac12\langle b'\rangle
=N\omega\tanh\frac{\beta\omega}{2}\langle xb\rangle,
\qquad
\boxed{\langle i[Q,C_b]\rangle=0.}
\tag{24}
\]

The contact cancels against the full fermionic potential contribution. Keeping only the scalar bosonic regulator and a maximally mixed fermion factor gives \(\langle S\rangle=0\), leaving the contact instead. These two exact calibrations distinguish the thermal covariance identity from a purely geometric derivative estimate.

The proposed BFSS input is therefore (11) with the domination (14), or the quantitative approximate version (16), for the actual vector (8). Neither the regular-branch contact theorem nor the frozen-orbit principal-coefficient bound currently supplies it.
