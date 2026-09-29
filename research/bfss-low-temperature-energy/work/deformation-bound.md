# Deformation bound

Status: an exact trial-state reduction, together with a concrete obstruction to obtaining a rank-uniform vanishing bound from the BMN energy and virial identities alone. No rank-uniform upper bound \(E_0(N,m)/N^2\leq C m^a\), \(a>0\), is established here. This is not a counterexample to the [target claim](../input/problem.md).

Subsequently, the independent [smooth-frequency trial](smooth-frequency-bound.md) proves a vanishing scalar-regulated vacuum bound without resolving the BMN radius condition below. The present note records the remaining limitation of this particular deformation route.

The notation \(H_N=T+V+F\geq0\), \(Q_\alpha\), and \(\sum_\alpha Q_\alpha^2=16H_N\) is fixed by the [operator audit](operator-audit.md). Put \(d=N^2-1\), \(r_3^2=\sum_{i=1}^3\operatorname{Tr}X_i^2\), \(r_6^2=\sum_{a=4}^9\operatorname{Tr}X_a^2\), and \(r^2=r_3^2+r_6^2\). The scalar regulator is \(m^2W\), where \(W=Nr^2/2\).

## Exact trial identity

Let \(C=\Gamma^{123}\), so that \(C^T=-C\), \(C^2=-1\), and \(C^TC=1\). Define Hermitian multiplication operators

\[
S_\alpha=\sqrt N\left(\frac13\sum_{i=1}^3x_i^b\Gamma^iC+\frac16\sum_{a=4}^9x_a^b\Gamma^aC\right)_{\alpha\beta}\psi_\beta^b,
\qquad Q_{\mu,\alpha}=Q_\alpha+\mu S_\alpha.
\]

The spinor trace

\[
\operatorname{tr}_{16}\big((\Gamma^IC)^T\Gamma^JC\big)=16\delta_{IJ}
\]

and the Clifford anticommutator give the operator identity

\[
\frac1{16}\sum_\alpha S_\alpha^2=M,
\qquad M=\frac N{72}(4r_3^2+r_6^2),
\qquad 9M\leq W\leq36M.
\tag{1}
\]

The summed deformed supercharge square is

\[
H_N^{\mathrm{BMN}}(\mu)
=\frac1{16}\sum_\alpha Q_{\mu,\alpha}^2
=H_N+\mu^2M+\mu(B_0+S_0),
\tag{2}
\]

where

\[
B_0=-iN\operatorname{Tr}X_1[X_2,X_3],
\qquad S_0=-\frac i8\sum_b\psi_\alpha^b C_{\alpha\beta}\psi_\beta^b.
\tag{3}
\]

For the mixed kinetic term, the first-order differential term vanishes by \(\operatorname{tr}(\Gamma^I\Gamma^JC)=0\), while differentiating \(x_J^b\) gives

\[
\sum_\alpha\{K_\alpha,S_\alpha\}=-2i\sum_b\psi_\alpha^bC_{\alpha\beta}\psi_\beta^b.
\]

For the mixed quartic-supercharge term, the only nonzero spinor trace uses the three indices \(1,2,3\), and gives \(16B_0\). These calculations check (2) in the normalization of the problem. The usual BMN action is given in [Kim and Park, equations (3.2)–(3.4)](https://arxiv.org/html/hep-th/0607005#S3); reversing all bosonic coordinates matches its Yukawa and cubic orientation to (2). This is a change of variables for the auxiliary deformation, not a change to \(H_N\).

Suppose that \(\Psi_{N,\mu}\) is a normalized gauge-singlet state satisfying

\[
Q_{\mu,\alpha}\Psi_{N,\mu}=0\quad(\alpha=1,\ldots,16),
\]

and that it lies in the form domains needed below. Then

\[
\begin{aligned}
\langle H_N\rangle_{\Psi_{N,\mu}}
&=\frac1{16}\sum_\alpha\|Q_\alpha\Psi_{N,\mu}\|^2\\
&=\frac{\mu^2}{16}\sum_\alpha\|S_\alpha\Psi_{N,\mu}\|^2
=\mu^2\langle M\rangle_{\Psi_{N,\mu}}.
\end{aligned}
\tag{4}
\]

Thus no differentiation of a ground state, selection of an analytic vacuum branch, or assumption about the massless BFSS ground state is needed for this identity. The variational principle now yields

\[
\boxed{\quad
0\leq\frac{E_0(N,m)}{N^2}
\leq\frac{\mu^2\langle M\rangle+m^2\langle W\rangle}{N^2}
\leq(\mu^2+36m^2)\frac{\langle M\rangle}{N^2}.
\quad}
\tag{5}
\]

In particular,

\[
\frac{E_0(N,m)}{N^2}
\leq\left(\frac{\mu^2}{18}+\frac{m^2}{2}\right)
\frac{\langle r^2\rangle_{\Psi_{N,\mu}}}{N}.
\tag{6}
\]

Consequently, a family of such states obeying

\[
\frac{\langle r^2\rangle_{\Psi_{N,\mu}}}{N}
\leq C\mu^{-b},\qquad 0<\mu\leq\mu_*,\quad N\geq2,\quad b<2,
\tag{7}
\]

would give, upon setting \(\mu=m\),

\[
\frac{E_0(N,m)}{N^2}\leq\frac{5C}{9}m^{2-b}.
\tag{8}
\]

Only one suitable BMN ground state at each \(N,\mu\) is needed. Equation (7), rather than the existence of zero-energy BMN states by itself, is the missing input. Equations (5)–(8) are conditional variational statements; this note does not promote a formal supersymmetric index calculation into a proved Hilbert-space construction with uniform moment bounds.

## Virial obstruction

Write \(M_\mu=\mu^2M\), \(B_\mu=\mu B_0\), and \(S_\mu=\mu S_0\). In a state satisfying (4), zero BMN energy implies

\[
\langle B_\mu+S_\mu\rangle=-2\langle M_\mu\rangle.
\tag{9}
\]

If differentiating a normalized zero-energy branch with respect to \(\mu\) is justified, Feynman–Hellmann gives exactly the same identity (9), not an independent radius estimate.

The fermion term is bounded. In an orthogonal basis, \(C\) has eight unit skew blocks for each color component. Since each block of \(S_0\) has eigenvalues \(\pm1/8\),

\[
\|S_0\|=d,\qquad |\langle S_\mu\rangle|\leq\mu d.
\tag{10}
\]

This would control \(M_\mu\) if \(B_\mu\) had a suitable lower bound. It has none independent of the scalar configuration: it is a sign-indefinite cubic polynomial.

When the dilation virial identity is justified, it gives

\[
2\langle T\rangle
=4\langle V\rangle+\langle F\rangle
+3\langle B_\mu\rangle+2\langle M_\mu\rangle.
\tag{11}
\]

Combining (4), (9), and (11) reduces the full set to

\[
\begin{aligned}
\langle B_\mu\rangle&=-2\langle M_\mu\rangle-\langle S_\mu\rangle,\\
\langle V\rangle&=\langle T\rangle+\langle M_\mu\rangle+\langle S_\mu\rangle,\\
\langle F\rangle&=-2\langle T\rangle-\langle S_\mu\rangle.
\end{aligned}
\tag{12}
\]

There is no remaining upper bound on \(\langle M_\mu\rangle\). Varying the coupling in conventions where the bosonic kinetic coefficient is \(g^2/2\), the quartic and mass terms carry \(g^{-2}\), and the fermions are canonical gives \(\langle T-V-M_\mu-B_\mu\rangle=0\), which is already contained in (12).

The obstruction is visible without a quantum approximation. Let \(L_i\) be the \(N\)-dimensional irreducible \(\mathfrak{su}(2)\) generators, with \(\sum_iL_i^2=d\mathbf1/4\), and set

\[
X_i=-\frac\mu3L_i,\qquad X_a=0\quad(a=4,\ldots,9).
\]

At this classical fuzzy-sphere minimum,

\[
r^2=\frac{\mu^2Nd}{36},\qquad
V=M_\mu=\frac{\mu^4N^2d}{648},\qquad
B_\mu=-2M_\mu.
\tag{13}
\]

Thus the zero-potential cancellation and its algebraic virial relations allow \(M_\mu/N^2\) to grow like \(\mu^4N^2\). These point configurations are not normalized quantum trial states and are not a counterexample to (7) for a suitably chosen vacuum. They show precisely why energy cancellation, bounded fermion mass, and these virial identities cannot provide a bound uniform over all BMN vacua or determine the radius of the desired vacuum.

## Localization obstruction

Known BMN localization formulas do not directly supply (7). [Asano, Ishiki, Shimasaki, and Terashima, equations (4.1), (4.2), and (4.12)](https://arxiv.org/html/1711.07681#S4) localize a complex scalar \(\phi=Y_3+iY_9\) at time zero. Its quadratic expectation is

\[
\langle\operatorname{Tr}\phi^2\rangle
=\langle\operatorname{Tr}Y_3^2\rangle-\langle\operatorname{Tr}Y_9^2\rangle,
\tag{14}
\]

using the residual symmetry to remove the mixed term. The formula controls a difference, while the scalar regulator involves a positive sum. Adding the same large number to the two expectations leaves (14) unchanged. The paper explicitly explains the cancellation of contributions from high-energy modes after (4.12), and also notes omitted instanton contributions before §4.2. Identifying its localization eigenvalue moment with the full equal-time scalar radius would therefore insert an unsupported assumption, even before addressing uniformity in \(N\).

## Alternative deformation criterion

A deformation without a cubic term would have a direct advantage. Suppose one could construct, on the actual nine-boson BFSS singlet Hilbert space, an auxiliary operator

\[
\widehat H_{N,\mu}=H_N+\mu^2\widehat M+\mu\widehat B,
\qquad \widehat M\geq cW,\qquad
\|\widehat B\|\leq C N^2,
\tag{15}
\]

with \(c,C>0\) independent of \(N,\mu\), and a normalized zero-energy state in the necessary form domain. Then, for \(m\leq\sqrt c\,\mu\),

\[
\langle H_N+m^2W\rangle
\leq\langle H_N+\mu^2\widehat M\rangle
=-\mu\langle\widehat B\rangle
\leq C\mu N^2.
\tag{16}
\]

Taking \(\mu=m/\sqrt c\) would prove \(E_0(N,m)/N^2\leq (C/\sqrt c)m\). This does not require equating any thermal ensembles.

[Kim and Park, Table 1 and §4.5](https://arxiv.org/html/hep-th/0607005#S4.SS5) exhibit mass deformations without Myers terms for lower-dimensional minimal SYM quantum mechanics. Their eight-supercharge type-II model has five bosonic matrices and eight real fermions; it is not the nine-boson BFSS Hilbert space. Their uniqueness statement for BMN preserves all sixteen supersymmetries and does not exclude every deformation preserving fewer supersymmetries of BFSS. No deformation meeting all the conditions in (15) has been constructed or sourced here. Transplanting a smaller model's zero state would discard interacting BFSS degrees of freedom and is not a valid variational argument.

## Consequence

The BMN route gives the checked estimate (5), which turns vanishing planar vacuum energy into a sharply stated moment problem (7). The bounded fermion mass does not resolve it because the Myers term can absorb an arbitrarily large scalar-mass expectation through the cancellation (13). Protected localization moments control a different observable. A successful continuation must either prove (7) for a selected BMN state or construct a BFSS deformation satisfying (15); ordinary zero-energy and virial identities alone leave exactly this gap. Even a successful vacuum-energy estimate would not establish the full thermal sequence limits or the \(14/5\) coefficient in the target problem.
