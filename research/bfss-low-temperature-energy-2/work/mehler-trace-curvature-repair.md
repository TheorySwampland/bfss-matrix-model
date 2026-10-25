# Mehler trace curvature repair

The displaced affine Mehler penalty produces a nearby actual tuple whose total commutator trace norm is linear in the rank and has an arbitrarily small coefficient on the penalty. The movement has the same adjustable logarithmic spectral-profile budget. This statement holds for all nine matrices, with constants independent of their amplitudes and of the rank. The adjustable coefficient is needed to absorb a later covering cost into the actual negative local heat weight.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The penalty is the one in [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md); the spectral cutoff is related to [two matrix Mehler repair](two-matrix-mehler-repair.md). The new point is to retain the actual repaired curvature in trace norm, including every nonlinear term. No commuting approximation is asserted. This deduction has not undergone independent review.

## Setting

Let \(B=(B_1,\ldots,B_9)\) be a traceless Hermitian \(n\times n\) tuple. Use the real Hilbert–Schmidt tuple norm, the real bracket \([A,B]_R=-i[A,B]\), and

\[
\begin{aligned}
(\mathcal L_B Z)_{IJ}
&=[B_I,Z_J]_R+[Z_I,B_J]_R,
\qquad I<J,\\
\Omega_B&=(\mathcal L_B^*\mathcal L_B)^{1/2},\\
P=\mathcal P_{\tau,L}(B)
&=\inf_{\max_I\|Y_I\|_{\rm op}\le L}
\left\langle B/2+Y,
\Omega_B\tanh(\tau\Omega_B/2)(B/2+Y)\right\rangle,
\end{aligned}
\tag{1}
\]

where \(\tau>0\) and \(L\ge0\) are fixed. The infimum is over traceless Hermitian tuples. It is attained because the admissible set is compact in finite dimension. Choose a minimizer \(Y\), and put

\[
z=B/2+Y,
\qquad
h\ge\max\{1,2/\tau\},
\qquad c=\tanh(\tau h/2)\ge\tanh1>0.
\tag{2}
\]

Define the spectral correction and the actual repaired tuple by

\[
\boxed{
\delta=-\mathbf1_{[h,\infty)}(\Omega_B)z,
\qquad
X=B+Y+\delta.
}
\tag{3}
\]

The spectral projection acts on the original real tuple space. Therefore \(\delta\) and \(X\) are still traceless Hermitian nine-tuples. No spatial component, color momentum, or fermionic state has been deleted.

## Movement and affine remainder

For \(\omega\ge h\), the scalar coefficient in (1) is at least \(hc\). Thus

\[
\boxed{|\delta|_{\rm HS}^2\le\frac{P}{hc}.}
\tag{4}
\]

Let

\[
R=\mathcal L_B(z+\delta)
=\mathcal L_B\mathbf1_{[0,h)}(\Omega_B)z.
\tag{5}
\]

The function \(\omega\coth(\tau\omega/2)\) is increasing for \(\omega\ge0\), with continuous value \(2/\tau\) at zero. Spectral calculus gives

\[
\begin{aligned}
|R|_{\rm HS}^2
&\le h\coth(\tau h/2)
\left\langle z,
\Omega_B\tanh(\tau\Omega_B/2)z\right\rangle\\
&=\frac h c P.
\end{aligned}
\tag{6}
\]

Since \(|Y|_{\rm HS}\le3\sqrt n\,L\), (3)–(4) also yield

\[
\boxed{
\begin{aligned}
|B-X|_{\rm HS}^2
&\le18nL^2+\frac{2P}{hc},\\
|X|_{\rm HS}
&\le|B|_{\rm HS}+3\sqrt n\,L+\sqrt{\frac{P}{hc}}.
\end{aligned}
}
\tag{7}
\]

These bounds use the total penalty \(P\), without replacing it by \(P/n\).

There is also a radius bound independent of \(P\) and the cutoff. Indeed, (3) gives

\[
X=B/2+\mathbf1_{[0,h)}(\Omega_B)(B/2+Y),
\qquad
\boxed{|X|_{\rm HS}\le|B|_{\rm HS}+|Y|_{\rm HS}
\le|B|_{\rm HS}+3\sqrt n\,L.}
\tag{7a}
\]

Thus \(|B|_{\rm HS}\le\sqrt nD\) implies \(|X|_{\rm HS}\le\sqrt n(D+3L)\).

If only \(B_1,B_2\) are active, choose the minimizer with \(Y_3=\cdots=Y_9=0\). This is possible because the active pair and the seven inactive components are invariant orthogonal summands of \(\Omega_B^2\), and each inactive component has zero center and nonnegative energy. The spectral projection in (3) preserves those summands. Consequently \(\delta\) and \(X\) also have only two active components. The repair is therefore admissible as input to a theorem specifically for Hermitian pairs.

## Actual trace curvature

Write \(T=Y+\delta\). The identity \(\mathcal L_BB/2=([B_I,B_J]_R)_{I<J}\) gives, for every spatial pair,

\[
\begin{aligned}
[X_I,X_J]_R
&=[B_I,B_J]_R+(\mathcal L_BT)_{IJ}+[T_I,T_J]_R\\
&=R_{IJ}+[Y_I,Y_J]_R
+[Y_I,\delta_J]_R+[\delta_I,Y_J]_R
+[\delta_I,\delta_J]_R.
\end{aligned}
\tag{8}
\]

All terms in (8) are retained. In particular, the last term is not estimated by an operator norm of \(\delta\).

For any \(n\times n\) matrix \(A\), \(\|A\|_1\le\sqrt n\|A\|_{\rm HS}\). There are 36 spatial pairs, so

\[
\sum_{I<J}\|R_{IJ}\|_1
\le6\sqrt n\,|R|_{\rm HS}.
\tag{9}
\]

The bounded part satisfies

\[
\sum_{I<J}\|[Y_I,Y_J]_R\|_1
\le72nL^2.
\tag{10}
\]

For the mixed terms, the ideal property of the Hilbert–Schmidt norm gives

\[
\begin{aligned}
&\sum_{I<J}\left(
\|[Y_I,\delta_J]_R\|_1
+\|[\delta_I,Y_J]_R\|_1\right)\\
&\qquad\le2L\sqrt n
\sum_{I<J}\left(\|\delta_I\|_{\rm HS}+\|\delta_J\|_{\rm HS}\right)\\
&\qquad=16L\sqrt n\sum_I\|\delta_I\|_{\rm HS}
\le48L\sqrt n\,|\delta|_{\rm HS}.
\end{aligned}
\tag{11}
\]

For the quadratic correction, the Schatten product inequality is decisive:

\[
\begin{aligned}
\sum_{I<J}\|[\delta_I,\delta_J]_R\|_1
&\le2\sum_{I<J}\|\delta_I\|_{\rm HS}\|\delta_J\|_{\rm HS}\\
&\le8|\delta|_{\rm HS}^2.
\end{aligned}
\tag{12}
\]

Indeed, if \(a_I=\|\delta_I\|_{\rm HS}\), then \(2\sum_{I<J}a_Ia_J=(\sum_Ia_I)^2-\sum_Ia_I^2\le8\sum_Ia_I^2\). No fourth power of \(|\delta|_{\rm HS}\) appears.

Combining (4), (6), and (8)–(12), and using \(2\sqrt{nP}\le n+P\), proves

\[
\boxed{
\begin{aligned}
\sum_{I<J}\|[X_I,X_J]_R\|_1
&\le72nL^2
+\left(6\sqrt{\frac h c}+\frac{48L}{\sqrt{hc}}\right)\sqrt{nP}
+\frac{8P}{hc}\\
&\le C_{\tau,L,h}(n+P).
\end{aligned}
}
\tag{13}
\]

This is a bound for the commutators of the actual tuple \(X\), not merely for its affine remainder. The constant is finite for each fixed \(\tau>0,L\ge0,h\), and is independent of \(n\) and the amplitude of \(B\). The cutoff \(h\) remains free and will be chosen below.

## Logarithmic movement profile

For a fixed mesh \(\sigma>0\), use the [spectral residual profile](spectral-residual-operator-cover.md)

\[
J_\sigma(E)
=\sum_{I=1}^9\sum_{s\ge0}\nu_{2^s\sigma}(E_I),
\tag{14}
\]

where \(\nu_a\) counts singular values at least \(a\). This \(J_\sigma\) is distinct from the trace square-root Jensen gap used in the two-matrix vacuum calculation.

The singular-value count obeys \(\nu_a(E_I)\le a^{-2}\|E_I\|_{\rm HS}^2\). Summing the geometric series gives

\[
J_\sigma(E)
\le\frac4{3\sigma^2}|E|_{\rm HS}^2.
\tag{15}
\]

Apply (15) to (7). The movement in (3) has the explicit budget

\[
\boxed{
J_\sigma(B-X)
\le\frac{24L^2}{\sigma^2}n
+\frac8{3\sigma^2hc}P
\le C_{\sigma,\tau,L,h}(n+P).
}
\tag{16}
\]

The estimate permits a large singular value of \(\delta\); it pays its actual Hilbert–Schmidt budget. Neither a common color support nor a low-rank approximation of \(\delta\) is required.

## Adjustable penalty coefficient

Fix any \(\varepsilon>0\) and mesh \(\sigma>0\), and put \(c_0=\tanh1\). Choose the cutoff in (2) so that

\[
\boxed{
h\ge\max\left\{
1,\frac2\tau,\frac{16}{c_0\varepsilon},
\frac8{3\sigma^2c_0\varepsilon}
\right\}.
}
\tag{16a}
\]

Then \(c\ge c_0\). Define

\[
D_h=6\sqrt{\frac h c}+\frac{48L}{\sqrt{hc}}.
\tag{16b}
\]

The quadratic correction term in (13) is at most \(\varepsilon P/2\). Young's inequality treats the two square-root terms together:

\[
D_h\sqrt{nP}
\le\frac\varepsilon2P+\frac{D_h^2}{2\varepsilon}n.
\tag{16c}
\]

Equations (7), (13), and (16) now prove the simultaneous bounds

\[
\boxed{
\begin{aligned}
|B-X|_{\rm HS}^2
&\le18L^2n+\varepsilon P,\\
J_\sigma(B-X)
&\le\frac{24L^2}{\sigma^2}n+\varepsilon P,\\
\sum_{I<J}\|[X_I,X_J]_R\|_1
&\le\left(72L^2+\frac{D_h^2}{2\varepsilon}\right)n
+\varepsilon P.
\end{aligned}
}
\tag{16d}
\]

Thus, for every fixed \(\varepsilon,\sigma,\tau,L\), one can choose \(X\) with both the logarithmic movement profile and the actual trace curvature bounded by \(C_{\varepsilon,\sigma,\tau,L}n+\varepsilon P\). The rank coefficient is allowed to grow when \(\varepsilon\) decreases. It remains independent of \(n\) and \(B\). To use the movement bound at mesh \(\sigma/2\), make the same choice with \(\sigma/2\) in (16a).

## Conditional commuting step

Suppose a further geometric theorem supplies the following statement at the fixed mesh \(\sigma/2\): every tuple \(X\) in the relevant class admits a traceless commuting Hermitian tuple \(C\) with

\[
J_{\sigma/2}(X-C)
\le A_\sigma n
+A_\sigma\sum_{I<J}\|[X_I,X_J]_R\|_1.
\tag{17}
\]

No such general theorem is proved here. If it is available for pairs, the following deduction applies to the two-active case; availability for nine-tuples would give the corresponding nine-matrix statement.

The singular-value sum inequality gives

\[
\nu_a(E+F)\le\nu_{a/2}(E)+\nu_{a/2}(F),
\qquad
J_\sigma(E+F)\le J_{\sigma/2}(E)+J_{\sigma/2}(F).
\tag{18}
\]

Taking \(B-C=(B-X)+(X-C)\), use (16d) at mesh \(\sigma/2\) with penalty coefficient \(\eta=\varepsilon/(1+A_\sigma)\). Equations (17)–(18) would then yield

\[
\boxed{
J_\sigma(B-C)\le C_{\varepsilon,\sigma,\tau,L}n+\varepsilon P,
\qquad
nJ_\sigma(B-C)\le C_{\varepsilon,\sigma,\tau,L}n^2
+\varepsilon nP.
}
\tag{19}
\]

For \(N\ge n\), the favorable local heat weight satisfies

\[
\mathcal W(B)=\tau E_{\rm vac}(B)+\frac N2P
\ge\frac n2P.
\tag{20}
\]

Thus (19), conditional on (17), would give

\[
nJ_\sigma(B-C)
\le C_{\varepsilon,\sigma,\tau,L}n^2
+2\varepsilon\mathcal W(B).
\tag{21}
\]

If a spectral-profile cover costs \(K_\sigma nJ_\sigma\), choose \(\varepsilon\) after its fixed coefficient \(K_\sigma\) is known. For example, \(K_\sigma\varepsilon<1/2\) makes its penalty-dependent cost strictly smaller than the retained negative term \(NP/2\). A bound with an unspecified fixed coefficient \(CnP\) would not justify this absorption.

The vacuum gap would not be needed for this particular closure. It remains a separate nonnegative contribution available in the actual full-fermion local heat bound.

## Boundary

Equation (16d) is an unconditional pointwise geometric statement for the actual Mehler penalty of the original tuple, with a freely prescribed penalty coefficient. The repaired tuple need not commute. Its role is to reduce the desired profile estimate to (17), with trace-norm curvature data that are stronger than a logarithmic curvature profile alone.

The construction uses a minimizing fluctuation and a spectral projection. No differentiability of either choice is asserted or needed for this geometric reduction. It is not a coordinate change applied to a quantum wavefunction, and it does not omit an induced connection, an auxiliary charge, or any fermion from a heat trace. Any later chart assembly must retain its own physical isometry and localization cost.
