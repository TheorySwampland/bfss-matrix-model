# Yukawa curvature and cubic current

This continuation relates the complete cubic supercharge current to the one-particle Yukawa matrix. It gives three exact results:

* The squared Yukawa matrix differs from the bosonic color inertia by a curvature whose squared Hilbert–Schmidt norm is \(64V\).
* The complete cubic current, including its three-gamma term, is a rank-at-most-32 fermionic quadratic form obtained from the Yukawa matrix and the sixteen vectors defining \(C_\alpha\).
* Its actual conditional expectation differs from a signed static Gaussian expression by an explicit covariance or local relative-entropy remainder.

The curvature is **not** a relatively small correction on the sixteen directions selected by the current: its weighted contribution there equals that of the bosonic inertia exactly. This excludes treating a global curvature norm as an automatic approximation theorem for that current. No actual conditional Gaussianity is assumed.

The [entry](../ENTRY.md) was reread in full, together with the current [status](../output/status.md), [supercharge response](supercharge-mass-response.md), and [invariant current decomposition](invariant-supercharge-current.md). The AI forum is closed and no partner unit was used. The finite-dimensional entropy estimate below was developed in a focused subtask; no unchanged previous proof was re-audited.

## One-particle matrix

Complexify the traceless Hermitian color space and use its Hilbert–Schmidt inner product. On this complexification \(\operatorname{ad}_X=[X,\cdot]\) is Hermitian. Define the Hermitian, imaginary antisymmetric \(16(N^2-1)\)-dimensional matrix

\[
\mathsf D_X=\sum_{i=1}^9\Gamma^i\otimes\operatorname{ad}_{X_i},
\qquad
\mathsf B_X=1_{16}\otimes\mathcal I_X.
\tag{1}
\]

With the original Yukawa convention, and \(\psi\) regarded as a column of Majorana generators,

\[
F(X)=-O_{\mathsf D_X},
\qquad
O_A:=\frac12\psi^{\mathsf T}A\psi.
\tag{2}
\]

In particular, the sign in (2) is part of the convention used in the Gaussian formulas below.

Direct Clifford multiplication gives

\[
\boxed{
\mathsf D_X^2=\mathsf B_X+\mathsf C_X,\qquad
\mathsf C_X=
\sum_{i<j}\Gamma^{ij}\otimes
\operatorname{ad}_{[X_i,X_j]}.
}
\tag{3}
\]

The two factors in each curvature summand are anti-Hermitian, so their tensor product is Hermitian. Orthogonality of the two-gamma matrices and the adjoint Casimir identity give

\[
\begin{aligned}
\|\mathsf C_X\|_{\mathrm{HS}}^2
&=16\sum_{i<j}
\|\operatorname{ad}_{[X_i,X_j]}\|_{\mathrm{HS}}^2\\
&=32N\sum_{i<j}\|[X_i,X_j]\|_{\mathrm{HS}}^2\\
&=\boxed{64V(X)}.
\end{aligned}
\tag{4}
\]

Also \(\operatorname{Tr}_{16}\mathsf C_X=0\). Equation (4) is exact, with the physical normalization \(V=(N/2)\sum_{i<j}\|[X_i,X_j]\|^2\).

In the actual Gibbs state, the virial and Yukawa estimates already proved in the unit imply

\[
\frac{\langle V\rangle}{N^2}
\le\frac13u_N+4\sqrt{u_N/s}
\le C_I s^{-1/2}\ell(s)^{1/2},
\qquad
\ell(s)=1+\log(1/s).
\tag{5}
\]

Thus (4) supplies an actual curvature moment. Its existence alone gives no relative control on the low eigenspaces of \(\mathsf B_X\).

## Static fermion partition comparison

At a fixed configuration \(X\), the full fermionic trace is

\[
\log Z_{\rm F}(X;\beta)
=\frac12\operatorname{Tr}
\log\left(2\cosh\frac{\beta\mathsf D_X}{2}\right).
\tag{6}
\]

Define the reference expression using only the color inertia,

\[
\log Z_{\rm F}^{\rm I}(X;\beta)
=8\operatorname{Tr}_{\rm ad}
\log\left(2\cosh\frac{\beta\sqrt{\mathcal I_X}}2\right).
\]

Then

\[
\boxed{
0\le
\log Z_{\rm F}^{\rm I}(X;\beta)-\log Z_{\rm F}(X;\beta)
\le\frac{\beta^4}{6}V(X).
}
\tag{7}
\]

To prove this, set \(g_\beta(u)=\log(2\cosh(\beta\sqrt u/2))\) for \(u\ge0\). Elementary differentiation gives

\[
-\frac{\beta^4}{96}\le g_\beta''(u)\le0.
\]

For the lower bound on the second derivative, write \(x=\beta\sqrt u/2\) and use \(\tanh x-x\operatorname{sech}^2x\le2x^3/3\), which follows by differentiating its left side and using \(\tanh x\le x\). The trace Hessian formula in an eigenbasis then bounds the second derivative of \(\operatorname{Tr}g_\beta(\mathsf B_X+t\mathsf C_X)\) between \(-(\beta^4/96)\|\mathsf C_X\|_{\mathrm{HS}}^2\) and zero. The interpolation is positive because its endpoints are \(\mathsf B_X\) and \(\mathsf D_X^2\). Its first derivative at \(t=0\) vanishes:

\[
\operatorname{Tr}g_\beta'(\mathsf B_X)\mathsf C_X=0,
\]

by the spin trace of the curvature. Taylor's integral remainder, the factor \(1/2\) in (6), and (4) prove (7).

Averaging (7) under the **actual** Gibbs position measure and dividing by \(N^2\) gives a mass-integrable upper envelope by (5). This is an estimate of an explicitly defined static log-partition discrepancy. It is not a comparison of the full quantum partition functions: the fermion matrix varies with position and does not commute with the bosonic kinetic operator. Nor does differentiation of this averaged discrepancy supply the physical mass response.

## Current-selected fermion direction

Write the linear coefficients of the odd observables as

\[
C_\alpha=c_\alpha^{\mathsf T}\psi,
\qquad
L_\alpha=l_\alpha^{\mathsf T}\psi,
\]

where

\[
(c_\alpha)_{\beta a}
=\sqrt N\,x_i^a\Gamma^i_{\alpha\beta},
\qquad
(l_\alpha)_{\beta a}
=\frac{\sqrt N}{2}f_{abc}x_i^bx_j^c
\Gamma^{ij}_{\alpha\beta}.
\]

All \(c_\alpha,l_\alpha\) are real vectors. The key identity is

\[
\boxed{\mathsf D_Xc_\alpha=-2i\,l_\alpha.}
\tag{8}
\]

Indeed, writing \((A_i)_{ac}=f_{abc}x_i^b\) gives \(\operatorname{ad}_{X_i}=iA_i\). Multiplication of \(\Gamma^i\Gamma^j\), followed by antisymmetry of \(A_iX_j\), leaves the two-gamma term. Its transpose contributes the minus sign in (8).

Define

\[
\mathsf P_X=\sum_{\alpha=1}^{16}c_\alpha c_\alpha^{\mathsf T}.
\tag{9}
\]

The gamma algebra gives \(c_\alpha^{\mathsf T}c_\gamma=2W\,\delta_{\alpha\gamma}\). Thus, away from \(X=0\), \(\mathsf P_X\) is \(2W\) times a rank-sixteen orthogonal projection:

\[
\mathsf P_X^2=2W\mathsf P_X,\qquad
\operatorname{Tr}\mathsf P_X=32W.
\tag{10}
\]

Since \(L_\alpha^2=V\), the CAR give \(\|l_\alpha\|^2=2V\). Equation (8) therefore implies

\[
\boxed{
\operatorname{Tr}(\mathsf P_X\mathsf D_X^2)=128V.
}
\tag{11}
\]

The corresponding bosonic-inertia contraction is

\[
\begin{aligned}
\operatorname{Tr}(\mathsf P_X\mathsf B_X)
&=16N\sum_i\langle X_i,\mathcal I_XX_i\rangle\\
&=64V.
\end{aligned}
\tag{12}
\]

Combining (3), (11), and (12) gives the exact relative statement

\[
\boxed{
\operatorname{Tr}(\mathsf P_X\mathsf C_X)
=\operatorname{Tr}(\mathsf P_X\mathsf B_X)
=64V.
}
\tag{13}
\]

Whenever \(V>0\), curvature contributes exactly half the \(\mathsf D_X^2\) moment selected by the \(C_\alpha\) directions. This remains true along families becoming nearly commuting: both sides may become small, but their ratio is fixed. Hence a small unweighted curvature moment does not justify discarding curvature in this specific current contraction. At a commuting configuration both sides vanish.

## Complete cubic current

Let \(\overline J_L=16^{-1}\sum_\alpha i[L_\alpha,C_\alpha]\). Using (8) in the Majorana commutator gives the compact exact formula

\[
\boxed{
\overline J_L
=-\frac1{32}\psi^{\mathsf T}
\{\mathsf D_X,\mathsf P_X\}\psi
=O_{\mathsf A_X},
\qquad
\mathsf A_X=-\frac1{16}\{\mathsf D_X,\mathsf P_X\}.
}
\tag{14}
\]

This is the sum \(J_1+J_3\) in the invariant-current note, including the full three-gamma term. It is not only its one-gamma projection.

The matrix \(\mathsf A_X\) has real support dimension at most 32, contained in \(\operatorname{span}_{\mathbb R}\{c_\alpha,l_\alpha\}\). Its Hilbert–Schmidt norm obeys

\[
\boxed{\operatorname{Tr}\mathsf A_X^2\le4WV.}
\tag{15}
\]

For the constant, expand the anticommutator square:

\[
\operatorname{Tr}\{\mathsf D,\mathsf P\}^2
=2\operatorname{Tr}(\mathsf D\mathsf P\mathsf D\mathsf P)
+2\operatorname{Tr}(\mathsf D^2\mathsf P^2)
\le4\operatorname{Tr}(\mathsf D^2\mathsf P^2)
=1024WV.
\]

Here \(\operatorname{Tr}(\mathsf D\mathsf P\mathsf D\mathsf P)\le\operatorname{Tr}(\mathsf D^2\mathsf P^2)\) is Hilbert–Schmidt Cauchy–Schwarz; (10) and (11) give the last equality.

At fixed \(X\), let

\[
\gamma_X^{\,0}
=\frac{e^{\beta O_{\mathsf D_X}}}{Z_{\rm F}(X;\beta)}
=\frac{e^{-\beta F(X)}}{Z_{\rm F}(X;\beta)}.
\]

Its covariance is \(\tanh(\beta\mathsf D_X/2)\). The complete static Gaussian cubic expectation is

\[
\boxed{
j_L^0(X;\beta)
:=\operatorname{Tr}_{\rm F}(\gamma_X^{\,0}\overline J_L(X))
=-\frac1{32}\operatorname{Tr}
\left[\mathsf P_X\mathsf D_X
\tanh\left(\frac{\beta\mathsf D_X}{2}\right)\right]
\le0.
}
\tag{16}
\]

Because \(0\le x\tanh(\beta x/2)\le\min\{|x|,\beta x^2/2\}\), (10)–(11) give

\[
\boxed{
-\min\{2\beta V,\ 2\sqrt{WV}\}
\le j_L^0(X;\beta)\le0.
}
\tag{17}
\]

This sign applies to the complete cubic term in the explicitly defined conditional Gaussian state. It has not been transferred to the actual conditional fermion density.

## Conditional covariance error

At finite \(N,s,\beta>0\), the actual Gibbs density has a fermion-valued position density. Write it almost everywhere as \(p_{N,\beta,s}(X)\gamma_X\), with \(p\ge0\), \(\int p=1\), and \(\gamma_X\) a normalized fermion density. This uses the spectral wavefunction decomposition of the positive Gibbs operator; it does not posit a fermionic Gibbs factor at fixed \(X\).

Let \(K_X\) be the minimal real support of \(\mathsf A_X\). Since \(\mathsf A_X\) is imaginary antisymmetric, this support has even dimension, at most 32. Its Majorana algebra defines a fermionic subsystem of Hilbert-space dimension at most \(2^{16}\). Define

\[
\eta_X=
D\!\left((\gamma_X)_{K_X}\,\middle\|\,
(\gamma_X^{\,0})_{K_X}\right).
\tag{18}
\]

Set \(\eta_X=0\) if \(\mathsf A_X=0\). The reference restriction is faithful and Gaussian. Its effective one-particle generator is

\[
2\operatorname{artanh}
\left(P_{K_X}\tanh(\beta\mathsf D_X/2)P_{K_X}\big|_{K_X}\right),
\]

which generally differs from the compression \(\beta P_{K_X}\mathsf D_XP_{K_X}\). No such compression is substituted in (18).

The following finite-dimensional estimate is useful. If \(\gamma_A=e^{O_A}/\operatorname{Tr}e^{O_A}\) is any faithful Majorana Gaussian state and \(B\) is imaginary antisymmetric Hermitian, then

\[
\left|\operatorname{Tr}[(\gamma-\gamma_A)O_B]\right|
\le\frac12
\sqrt{D(\gamma\|\gamma_A)\operatorname{Tr}B^2}.
\tag{19}
\]

Indeed, \(\log\operatorname{Tr}e^{O_A}=\tfrac12\operatorname{Tr}\log(2\cosh(A/2))\) has directional Hessian at most \(\operatorname{Tr}B^2/8\), by the eigenvalue divided-difference formula and \((\log(2\cosh(x/2)))''\le1/4\). Relative-entropy variation against \(e^{O_{A+tB}}\) gives

\[
t\,\operatorname{Tr}[(\gamma-\gamma_A)O_B]
\le D(\gamma\|\gamma_A)+t^2\operatorname{Tr}B^2/16.
\]

Optimizing over real \(t\) proves (19).

Restriction of a Gaussian state is Gaussian because its Wick moments restrict and Majorana monomials span the subsystem algebra. Apply (19) on \(K_X\), then use (15), to obtain the pointwise **actual conditional** comparison

\[
\boxed{
\left|
\operatorname{Tr}_{\rm F}(\gamma_X\overline J_L(X))
-j_L^0(X;\beta)
\right|
\le\sqrt{W(X)V(X)\eta_X}.
}
\tag{20}
\]

Equivalently, defining the one-particle covariance by \((\mathsf C_\gamma)_{ab}=\delta_{ab}-2\operatorname{Tr}(\gamma\psi_a\psi_b)\), the exact difference is

\[
\frac14\operatorname{Tr}
\left[\mathsf A_X
\left(\mathsf C_{\gamma_X}
-\tanh(\beta\mathsf D_X/2)\right)\right],
\]

and its absolute value is at most \(\tfrac12\sqrt{WV}\) times the Hilbert–Schmidt norm of the covariance difference compressed to \(K_X\). Inequality (19) also gives that covariance norm at most \(2\sqrt{\eta_X}\).

Thus the required comparison concerns at most 32 real fermion modes selected by the actual current, rather than the relative entropy of an exponentially large full fermion space. This reduction avoids a spurious full-Fock-dimension factor. It does not prove that \(\eta_X\) is small.

Integrating (20) against the actual position marginal gives

\[
\left|\langle\overline J_L\rangle
-\mathbb E_{N,\beta,s}j_L^0(X;\beta)\right|
\le\mathbb E_{N,\beta,s}\sqrt{WV\eta_X}.
\tag{21}
\]

At each fixed positive mass these quantities are finite by the polynomial Gibbs moment estimates already established in the unit. For example, the minimum eigenvalue of the reduced Gaussian reference gives \(\eta_X\le16\log2+2\beta\|F(X)\|\), which grows at most linearly in \(|X|\) at fixed rank. This only proves fixed-mass integrability. No rank-uniform, small-mass decay of the right side follows from those domain statements.

## Exterior transfer target

The [exterior-current reduction](exterior-supercharge-current.md) allows the remaining current estimate to be sought on \(w:=W/N^2>s^{-\delta}\), with any fixed \(0<\delta<1\). If \(\chi_s\) is a position cutoff supported there, (20) gives

\[
\frac1{sN^2}
\left|
\langle\chi_s\overline J_L\rangle
-\mathbb E(\chi_s j_L^0)
\right|
\le\frac1s\mathbb E\left[
\chi_s\sqrt{w\,v\,\eta_X}\right],
\qquad v=V/N^2.
\tag{22}
\]

One explicit sufficient condition for an integrable covariance-transfer error would be a uniform estimate

\[
\eta_X\le C_I w^{-r}
\quad\text{on the exterior},\qquad
r>1+\frac1{2\delta}.
\tag{23}
\]

Under this unproved condition, (5) and Cauchy–Schwarz would bound the right side of (22) by

\[
C_I s^{-5/4+\delta(r-1)/2}\ell(s)^{1/4},
\]

which is integrable at zero. Condition (23) is a concrete possible transfer target, not a result for BFSS. An averaged weighted entropy bound sufficient directly in (22) would be weaker and would also suffice.

Even a successful proof of this transfer would concern only the complete cubic piece. The actual angular-current terms, the static cubic average's temperature dependence, and their cancellation remain part of the full residual in the invariant-current note. In particular, the static sign (16) cannot be combined with a discarded angular term to claim the desired current bound.

The exact equality (13) further warns against deriving (23) from a global assertion that \(\mathsf D_X^2\) is close to \(1\otimes\mathcal I_X\): curvature has order-one relative weight on the current-selected radial directions themselves. A successful argument must retain those directions and their fermionic covariance, or exploit a different dynamical cancellation.
