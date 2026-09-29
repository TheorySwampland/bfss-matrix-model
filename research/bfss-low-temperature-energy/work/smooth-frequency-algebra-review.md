# Smooth-frequency algebra review

Independent review of [smooth-frequency trial](smooth-frequency-trial.md), using the Hamiltonian in the [complete problem](../input/problem.md) and the covariance convention in [single-matrix algebra](single-matrix-algebra.md). The state, all five algebraic identities below, and its singlet form-domain membership pass review. This audit does not address the large-rank matrix averages or any thermal limit.

## Convention

Write \(d=N^2-1\), \(V=\operatorname{Herm}_0(N)\), \(C_X(Z)=i[X,Z]\), \(D_X=iC_X\), \(\Omega_X=(D_X^2+a^2)^{1/2}\), and \(R_X=\Omega_X^{-1}\), with \(a,L>0\). The distinguished matrix has density proportional to \(e^{-N\operatorname{Tr}X^2/L^2}\); its expectation is \(\mathbb E_L\). Each transverse wavefunction has amplitude

\[
b_X(Y)=\det_V(N\Omega_X/\pi)^{1/4}
e^{-N\langle Y,\Omega_XY\rangle/2}.
\]

Thus its probability covariance is \(R_X/(2N)\). This factor is essential: interpreting \(N\Omega_X\) as the inverse probability covariance would change the quartic coefficient by a factor of four.

For eigenvalues \(\lambda_i\) of \(X\), let

\[
r_{ij}=\bigl((\lambda_i-\lambda_j)^2+a^2\bigr)^{-1/2},\qquad
s_i=\sum_jr_{ij},\qquad
\mathcal B=\sum_i s_i^2-N/a^2.
\]

The trace is \(\operatorname{Tr}_V R_X=\sum_i s_i-1/a\); in particular the center mode is removed exactly once.

## Global fermion vector

An independent construction verifies the globally defined vector in the source note. Choose the eight complex spin copies associated with \(J=\Gamma^1\Gamma^2\), and put

\[
Z_X=-iC_X(a+\Omega_X)^{-1},\qquad
u_X=\det_V(1+Z_X^\dagger Z_X)^{-2}
\exp\left(\frac12\sum_{k=1}^{8}
c_k^{\dagger\mathsf T}Z_Xc_k^\dagger\right)|0_J\rangle.
\]

The matrix \(Z_X\) is purely imaginary and antisymmetric, and

\[
1+Z_X^\dagger Z_X=2\Omega_X(\Omega_X+a)^{-1}.
\]

The usual finite Fock-space pairing expansion gives squared norm \(\det_V(1+Z_X^\dagger Z_X)^{1/2}\) for one unnormalized copy, proving the displayed eight-copy normalization. On a color root block of gap \(\Delta\), the normalized copy is

\[
\sqrt{\frac{\sqrt{\Delta^2+a^2}+a}{2\sqrt{\Delta^2+a^2}}}
\left(|0\rangle-
\frac{i\Delta}{\sqrt{\Delta^2+a^2}+a}|12\rangle\right).
\]

This is the source note's \(\operatorname{arsinh}(D_X/a)\) construction with positive vacuum overlap. It gives exactly

\[
Q_X=iJ\otimes aR_X-\Gamma^1\otimes D_XR_X.
\]

For fixed \(a>0\), all matrix functions are smooth even at coincident eigenvalues. The pairing construction transforms covariantly under the adjoint action and starts from an invariant vacuum, so it defines the required gauge-equivariant fermion vector. Together with the scalar factors it gives a genuine gauge singlet. The positive vacuum coefficient fixes the phase globally. Coefficients with \(2k\) particles have phase \((-i)^k\) times a real function; the resulting fixed antiunitary makes \(\langle u_X,\partial_Yu_X\rangle=0\). No eigenvector chart or phase patch is required.

## Algebraic identity

The first identity follows from the separate conditional expectations

\[
\langle T_\perp\rangle_X=2\operatorname{Tr}_V\Omega_X,\qquad
\langle V_{X\perp}\rangle_X=2\operatorname{Tr}_V(D_X^2R_X),\qquad
\langle V_{F,1}\rangle_X=-4\operatorname{Tr}_V(D_X^2R_X).
\]

The other Yukawa expectations vanish pointwise by the spin traces. Hence

\[
\boxed{\langle T_\perp+V_{X\perp}+V_F\rangle_X
=2a^2\operatorname{Tr}_V R_X.}
\tag{1}
\]

For the second identity, let \(\kappa=(2N)^{-1}\), \(c=(Na)^{-1}\), and \(S=\sum_i s_i\). The traceless covariance is

\[
\mathbb E_X(Y_{ij}Y_{kl})
=\kappa(r_{ij}\delta_{il}\delta_{jk}-c\delta_{ij}\delta_{kl}).
\]

For independent transverse \(Y,Z\), direct contraction gives

\[
\begin{aligned}
\mathbb E_X\operatorname{Tr}(Y^2Z^2)
&=\kappa^2\left(\sum_i s_i^2-2cS+Nc^2\right),\\
\mathbb E_X\operatorname{Tr}(YZYZ)
&=\kappa^2\left(N/a^2-2cS+Nc^2\right).
\end{aligned}
\]

The traceless subtraction cancels in their difference. Each of the 28 unordered pairs has coefficient \(N/2\), proving

\[
\boxed{\langle V_{\perp\perp}\rangle_X=7\mathcal B(X)/N.}
\tag{2}
\]

For the third identity, set \(w(s)=\sqrt{s^2+a^2}\), \(f(s)=a/w(s)\), and \(h(s)=s/w(s)\). One Gaussian contributes \(\tfrac18\operatorname{Tr}_V(R\,\mathrm dw\,R\,\mathrm dw)\), whereas the complete fermion metric is \(\operatorname{Tr}_V((\mathrm df)^2+(\mathrm dh)^2)\). The eight Gaussian factors are normalized, so their derivative cross terms vanish. For spectral arguments \(s,t\), the numerator identity

\[
(w(s)-w(t))^2+2\bigl(w(s)w(t)-a^2-st\bigr)=(s-t)^2
\]

gives, including coincident arguments by continuity,

\[
\boxed{g_B(X;Y)+g_F(X;Y)
=\operatorname{Tr}_V(R_XD_YR_XD_Y).}
\tag{3}
\]

For the fourth identity, extend \(R(E_{ij})=r_{ij}E_{ij}\) to all complex matrices. Commutators annihilate the center and preserve its complement, so this extension leaves the trace unchanged. Traceless basis completeness gives

\[
\sum_a(D_{t^a})_{ij,kl}(D_{t^a})_{kl,ij}
=\delta_{jl}+\delta_{ik}-2\delta_{ik}\delta_{jl}\delta_{ij}.
\]

Multiplication by \(r_{ij}r_{kl}\) and summation proves

\[
\boxed{\sum_a\operatorname{Tr}_V(R_XD_{t^a}R_XD_{t^a})
=2\mathcal B(X).}
\tag{4}
\]

The conditional vector has unit norm and zero Berry connection, eliminating its kinetic cross term with the real envelope. Equations (1)–(4), the envelope kinetic energy \(d/(4L^2)\), and the regulator expectations give the fifth identity:

\[
\boxed{
\langle\Psi_{L,a},H_{N,m}\Psi_{L,a}\rangle
=\frac d4(L^{-2}+m^2L^2)
+2(a^2+m^2)\mathbb E_L\operatorname{Tr}_V R_X
+\frac8N\mathbb E_L\mathcal B(X).}
\tag{5}
\]

## Form domain

At fixed \(N,a,L>0\), the state is smooth. Its absolute value is bounded by a polynomial in \(\|X\|\) times a Gaussian in \(X\) and all transverse coordinates, because \(\Omega_X\ge a\) and \(\det\Omega_X\) has polynomial growth. All polynomial potential expectations, including the absolute Yukawa expectation, are therefore finite. Transverse derivatives have finite norm by their explicit Gaussian kinetic energy. For the distinguished derivative, (3) gives

\[
0\le g_B(X;Y)+g_F(X;Y)
\le a^{-2}\operatorname{Tr}_V D_Y^2
=2Na^{-2}\operatorname{Tr}Y^2.
\]

Thus the complete kinetic form is finite as well. Multiplication by smooth invariant radial cutoffs gives compactly supported smooth singlets converging in norm, kinetic form, and the absolute potential integrals. This proves membership in the prescribed singlet form domain and justifies using (5) variationally.

## Reproducible check

The reviewed code is [check-smooth-frequency.py](check-smooth-frequency.py). It independently compares the \(\operatorname{arsinh}\) and pairing constructions in finite Fock space, evaluates the covariance and Yukawa expectation directly, checks the derivative metric by centered differentiation, and verifies the Wick and color contractions in complete traceless bases for \(N=2,3,4\).

Run from the repository root:

```sh
uv run research/bfss-low-temperature-energy/work/check-smooth-frequency.py
```

The review run passed every assertion. The direct covariance error was \(3.13\times10^{-15}\) or less, the combined finite-difference metric agreed within \(2.3\times10^{-11}\), and the finite color and Wick identities agreed to floating-point precision. These checks support the signs and multiplicities; the displayed contractions and scalar identity supply the proofs.
