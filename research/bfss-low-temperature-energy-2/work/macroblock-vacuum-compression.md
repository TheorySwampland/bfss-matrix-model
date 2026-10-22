# Macroblock vacuum compression

The moving-vacuum upper compression extends to arbitrary block ranks, with the original kinetic metric and every gauge term retained. Together with the actual-longitudinal-spectrum version of [spectral block interaction comparison](spectral-block-interaction-comparison.md), it gives a physical two-sided reset comparison whenever the input slow marginal is supported on the residual block singlet space. No fast tube and no bound on longitudinal block width are required.

The key new estimate absorbs the weighted orbit-position term into a small multiple of the retained longitudinal internal potential. The error density is \(C[(a_\perp^2+B^2)/R+R^{-2}]\), plus \(R^{-3}\) times slow transverse kinetic and longitudinal internal potential densities. The general charged slow marginal is not covered by the neutral reset. The [entry](../ENTRY.md) was read in full.

## Chart and reference

Fix ordered spectral clusters of \(X_1\), with ranks \(n_A\), and let

\[
D=X_1=\operatorname{diag}(D_1,\ldots,D_k),\qquad
X_r=Y_r+Z_r,\quad r=2,\ldots,9,
\]

where \(Y_r\) is block diagonal and \(Z_r\) is strictly off block. The slow and fast real color spaces are denoted by \(\mathfrak h\) and \(\mathfrak m\). All coordinates retain their original trace metric and the original kinetic coefficient \((2N)^{-1}\). Write

\[
Y_r=\operatorname{diag}(c_{Ar}1_{n_A}+A_{Ar})_A,
\qquad \operatorname{Tr}A_{Ar}=0,
\qquad
a_\perp^2=\sum_{r=2}^9\|A_r\|_{\rm op}^2.
\]

The transverse block-center diameter is bounded by \(B\), meaning \(\sum_{r=2}^9|c_{Ar}-c_{Br}|^2\le B^2\) for every block pair. Diagonalize each \(D_A\) only to state invariant formulas, and denote the resulting eigenvalues by \(\lambda_i\). Let \(\mathcal F\) be the set of positive roots joining different blocks. Assume the actual cross-block spectral gaps satisfy

\[
\delta_{ij}=|\lambda_i-\lambda_j|\ge R>0\quad(ij\in\mathcal F),
\qquad 0\le s\le R^2.
\tag{1}
\]

There is no lower bound on internal eigenvalue gaps. Nor is a longitudinal block-width bound imposed unless explicitly stated below. Set

\[
\Omega_{ij}=\sqrt{\delta_{ij}^2+s},\qquad
K=K_{\rm b}+K_{\rm f},\qquad
E_0(D)=8\sum_{ij\in\mathcal F}(\Omega_{ij}-\delta_{ij})\ge0.
\tag{2}
\]

Here \(K_{\rm b}\) is the excitation operator of the sixteen real bosons per cross root, with frequency \(\Omega_{ij}\), and \(K_{\rm f}\) is the collinear fermion excitation operator, with frequency \(\delta_{ij}\). The reference uses the complete matrix \(D\), so there is no longitudinal internal-matrix perturbation to estimate.

## Density and exact metric

The partial spectral chart has Jacobian \(J(D)=j(D)^2\), where

\[
j(D)=\prod_{ij\in\mathcal F}\delta_{ij}>0.
\tag{3}
\]

Multiplication by \(j\) identifies its Hilbert space with flat slow and fast coordinates, subject to the residual group \(K_0=S(U(n_1)\times\cdots\times U(n_k))\). This flattening adds no scalar potential.

To see the last point, put \(\Delta_{\rm all}=\Delta_{\rm int}j\), where \(\Delta_{\rm int}\) is the product of the within-block Vandermondes. Both \(\Delta_{\rm all}\) and \(\Delta_{\rm int}\) are harmonic for the eigenvalue Laplacian. Consequently

\[
\left(\Delta_\lambda+2\nabla\log\Delta_{\rm int}\cdot\nabla\right)j=0.
\tag{4}
\]

The operator on the left is exactly the radial flat Laplacian of the block matrices \(D_A\). Thus \(\Delta_Dj=0\), which cancels the scalar term \((2N)^{-1}j^{-1}\Delta_Dj\) from density flattening. The determinant expression in (3) is smooth even at internal eigenvalue collisions, so this argument extends across them.

At diagonal \(D\), the exact kinetic form in the flattened partial chart is

\[
\boxed{
T=T_{D,Y}+T_Z+
\frac1{2N}\sum_{t\in\mathfrak m}\delta_t^{-2}
(G_{Y+Z,t}+G_{F,t})^2.
}
\tag{5}
\]

The sum uses the two normalized real generators of each cross root. In an arbitrary block frame, \(\delta_t^{-2}\) denotes the positive inverse-square adjoint metric on \(\mathfrak m\). The slow kinetic operator \(T_{D,Y}\) is the original flat kinetic operator on the block matrices, before any restriction of their representation. The final term is the complete nonnegative cross-orbit form. Equation (5) does not discard the internal gauge kinetic energy: that energy is already part of the flat block-matrix kinetic operator. This distinction is essential when the slow block representation is charged.

## Neutral physical embedding

Let \(\mathcal B_D(Z)\) be the normalized Gaussian with precision \(N\Omega(D)\) on each of the eight fast matrices. Let \(\omega\) be the collinear fast fermion vacuum. Its occupied spin subspace is constant on each ordered block pair, so it is invariant under the residual block group. Define

\[
(I\phi)(D,Y,Z)=\mathcal B_D(Z)\,\omega\otimes\phi(D,Y).
\tag{6}
\]

The Gaussian is equivariant under block conjugation, \(I\) is an isometry, and \(I\) intertwines the slow and total residual group actions. Thus a slow block singlet gives a physical full singlet. The inverse density factor \(j^{-1}\) reconstructs the original, unflattened slice wavefunction.

The following upper compression is an operator-form statement on the slow singlet space. It retains all internal bosons and fermions. Internal eigenvalue collisions cause no singularity: \(\Omega(D)\) is a smooth positive operator on \(\mathfrak m\), bounded below by \(R\).

## Gaussian and fermion metric

The already derived radial and intra-block Gaussian metrics from [abelian vacuum compression](abelian-vacuum-compression.md) combine with the cross-orbit fast-fast Gaussian term. Put

\[
r_{ij}=\begin{cases}\Omega_{ij}^{-1},&ij\in\mathcal F,\\0,&\text{otherwise},\end{cases}
\qquad s_i=\sum_jr_{ij}.
\]

For every pair \(i,j\), an intermediate index \(k\) contributes only if both \(ik\) and \(jk\) are fast. Its variance per real generator is

\[
2\frac{(\Omega_{ik}-\Omega_{jk})^2}{\Omega_{ik}\Omega_{jk}}.
\]

If \(i,j\) lie in one block, this is a derivative of the moving Gaussian along a block-matrix angular direction. Otherwise it is part of the last term of (5). In either case \(|\Omega_{ik}-\Omega_{jk}|\le|\lambda_i-\lambda_j|\), so the internal angular denominator cancels. Adding the radial metric gives the common bound

\[
0\le V_{\rm Gaussian}\le\frac1N\sum_i s_i^2\le\frac{N^2}{R^2}.
\tag{7}
\]

This bound also follows at internal collisions by continuity. The Gaussian first derivative has zero expectation, so no Berry or cross term with the slow derivative is left.

The [block fermion orbit identity](abelian-vacuum-compression.md#block-orbit-extension) gives, on the full retained block-fermion space,

\[
P_\omega G_{F,t}^2P_\omega\le8(N-1)P_\omega
\quad(t\in\mathfrak m).
\]

Consequently

\[
0\le V_{\rm fermion\ orbit}\le\frac{4N^2}{R^2}.
\tag{8}
\]

The fast fermion vacuum is constant along slow block rotations. Cross-generator first moments vanish, so mixed fermion and boson orbit terms vanish after compression. The estimate retains the slow-fermion contribution to each squared gauge generator; it does not replace that generator by its mean.

## Slow-fast orbit form

For a normalized real cross generator \(t\), let

\[
L_t=P_{\mathfrak m}\,i[t,\cdot]\vert_{\mathfrak h}.
\]

The exact remaining bosonic orbit form is

\[
\mathfrak A[\phi]=\frac1{4N^2}\sum_{t\in\mathfrak m}\sum_{r=2}^9
\int\delta_t^{-2}
\left|\Omega^{-1/2}L_t\nabla_{Y_r}\phi
+N\Omega^{1/2}L_tY_r\,\phi\right|^2.
\tag{9}
\]

The color Casimir estimate \(\sum_t\|L_tU\|^2\le2N\|U\|^2\), together with (1), bounds the derivative part after splitting this square by \(2R^{-3}\langle T_Y\rangle\), where \(T_Y=-(2N)^{-1}\sum_{r=2}^9\Delta_{Y_r}\). The position part is

\[
P_{\rm pos}(D,Y)=\frac12\sum_{t\in\mathfrak m,r}
\delta_t^{-2}\|\Omega^{1/2}L_tY_r\|^2.
\tag{10}
\]

Thus \(\mathfrak A\le2R^{-3}T_Y+P_{\rm pos}\) as forms.

### Exact position functional

In a basis diagonalizing \(D\), summing the two real generators of root \(ij\), with \(i\in A,j\in B\), gives exactly

\[
\begin{aligned}
P_{\rm pos}=\sum_{r=2}^9\sum_{A<B}\sum_{i\in A,j\in B}
\delta_{ij}^{-2}\Bigg[&\Omega_{ij}|Y_{r,ii}-Y_{r,jj}|^2\\
&+\sum_{k\in A\setminus\{i\}}\Omega_{kj}|Y_{r,ki}|^2
+\sum_{l\in B\setminus\{j\}}\Omega_{il}|Y_{r,jl}|^2\Bigg].
\end{aligned}
\tag{11}
\]

The weighted output frequencies in the last two terms cannot in general be replaced by the frequency of the generator root.

For comparison, the unweighted color sum has the exact block formula

\[
\begin{aligned}
S_Y&:=\sum_{t\in\mathfrak m,r}\|[t,Y_r]\|_{\rm HS}^2\\
&=2\sum_{A,r}(N-n_A)\operatorname{Tr}A_{Ar}^2
+2\sum_{A<B}n_An_B\sum_r|c_{Ar}-c_{Br}|^2\\
&\le2N^2a_\perp^2+N^2B^2.
\end{aligned}
\tag{12}
\]

### General bandwidth bound

If \(a_1=\max_A\|D_A-c_{A1}1\|_{\rm op}\), the output roots in (11) differ from the generator root by at most \(2a_1\). Hence

\[
\Omega_{kj}\le\delta_{ij}+2a_1+\sqrt s,
\]

and (10)–(12) imply

\[
\boxed{
P_{\rm pos}\le
N^2\left(a_\perp^2+\frac{B^2}{2}\right)
\left[\frac1R+\frac{2a_1+\sqrt s}{R^2}\right].
}
\tag{13}
\]

For \(s\le R^2\), this is at most \(CN^2(a_\perp^2+B^2)(R^{-1}+a_1R^{-2})\). It allows longitudinal widths much larger than the gap. The simpler \(CN^2(a_\perp^2+B^2)/R\) bound follows when \(a_1\le CR\).

Some width dependence is necessary for a pure position bound of this type. Take blocks \(\{1,2\}\) and \(\{3\}\), eigenvalues \((-M,0,R)\) up to an irrelevant common shift, and only \(Y_{12}=Y_{21}=a\) nonzero. Equation (11) contains \(a^2\sqrt{(M+R)^2+s}/R^2\), which grows with \(M\) despite fixed \(a\) and fixed minimum cross gap.

### Bound using the retained potential

There is a stronger alternative to imposing a width bound. The Lipschitz estimate gives

\[
\Omega_{kj}\le\Omega_{ij}+|\lambda_k-\lambda_i|.
\]

Insert this in (11), use \(\Omega_{ij}/\delta_{ij}^2\le\sqrt2/R\), and sum the other block's index. Then

\[
P_{\rm pos}\le\frac{\sqrt2}{2R}S_Y
+\frac N{R^2}\sum_{r,A}\sum_{i,k\in A}
|\lambda_i-\lambda_k|\,|Y_{r,ik}|^2.
\tag{14}
\]

Define the retained longitudinal internal potential and internal size by

\[
V_{{\rm int},1}=\frac N2\sum_{r=2}^9\|[D,Y_r]\|_{\rm HS}^2,
\qquad M_A=\sum_{A,r}\operatorname{Tr}A_{Ar}^2\le Na_\perp^2.
\]

Cauchy–Schwarz followed by scalar Young's inequality proves, for every \(\zeta>0\),

\[
\frac N{R^2}\sum_{r,A,i,k}
|\lambda_i-\lambda_k|\,|Y_{r,ik}|^2
\le\frac{\sqrt{2NM_A}}{R^2}\sqrt{V_{{\rm int},1}}
\le\zeta V_{{\rm int},1}+\frac{N^2a_\perp^2}{2\zeta R^4}.
\tag{15}
\]

Taking \(\zeta=R^{-3}\) gives the width-free bound

\[
\boxed{
P_{\rm pos}\le R^{-3}V_{{\rm int},1}
+\frac{CN^2(a_\perp^2+B^2)}R.
}
\tag{16}
\]

The new slow-potential term is retained explicitly. No amplitude or occupation bound on the fast variable was used.

## Complete upper compression

Combining (7)–(10) and (16) gives the original kinetic compression

\[
I^*TI\le T_{D,Y}+4\sum_{ij\in\mathcal F}\Omega_{ij}
+\frac{2T_Y+V_{{\rm int},1}}{R^3}
+CN^2\left[\frac{a_\perp^2+B^2}{R}+\frac1{R^2}\right].
\tag{17}
\]

The term \(4\sum\Omega_{ij}\) is the flat fast-boson kinetic energy. The estimate contains all gauge-orbit terms, including the internal gauge motion of the moving Gaussian and the retained-fermion charge variance.

Let \(H_{\rm slow}\) be the original block-diagonal Hamiltonian with the original coefficient \(N\), its complete block-matrix kinetic energy, and the full slow scalar regulator. Put

\[
H_{\rm s}^0=H_{\rm slow}+E_0(D).
\]

The positive remainder \(E_0\) has not been subtracted from the Hamiltonian; it is included in the common slow comparison. The exact longitudinal fast quadratic and Yukawa terms sum to \(K+E_0\). All transverse fast-coordinate Yukawa and cubic expectations vanish by Gaussian parity, and the transverse slow-coordinate fast-fermion expectation vanishes by the spin trace. The signed internal/fast quartic cross term has zero vacuum expectation. The remaining transverse quadratic vacuum term is bounded by \(CN^2(a_\perp^2+B^2)/R\). The fast quartic vacuum term is exactly \((7/N)\sum_i s_i^2\), hence at most \(7N^2/R^2\).

These are the same multiplication estimates as in the collinear interaction comparison, now using the actual gaps. Therefore (17) yields

\[
\boxed{
I^*H_sI\le H_{\rm s}^0
+\frac{2T_Y+V_{{\rm int},1}}{R^3}
+CN^2\left[\frac{a_\perp^2+B^2}{R}+\frac1{R^2}\right].
}
\tag{18}
\]

Alternatively, using (13) instead of (16) removes the \(R^{-3}V_{{\rm int},1}\) term and replaces the position error by \(CN^2(a_\perp^2+B^2)(R^{-1}+a_1R^{-2})\). Both versions keep the actual longitudinal frequencies.

## Matching lower comparison

For clarity, the actual-spectrum form of the existing no-tube lower argument is recorded here. The transverse boson square retains the internal potential and leaves only the signed term \(W_A\), with

\[
W_A\ge-\frac{4a_\perp^2}{R^2}K_{\rm b}
-\frac{2m a_\perp^2}{R},\qquad m=16|\mathcal F|\le8N^2.
\tag{19}
\]

The full off-block transverse square is positive and is kept together before taking the lower bound. There is no longitudinal internal correction, because \(D\) itself defines the reference.

The transverse slow-coordinate fast-fermion perturbation has zero collinear vacuum scalar and only a pair-creation and pair-annihilation part: transverse gamma matrices anticommute with \(\Gamma^1\). Its pair coefficient satisfies \(\|\Delta\|_{\rm HS}^2\le CN^2(a_\perp^2+B^2)\), even though the gaps vary within a rectangle. The fermion annihilation completion gives

\[
F_{Y,\rm fast}\ge-\varepsilon K_{\rm f}
-\frac{CN^2(a_\perp^2+B^2)}{\varepsilon R}.
\tag{20}
\]

Here \(Y\) denotes the retained transverse block-diagonal variable, not a fast coordinate. The fast-coordinate Yukawa term obeys the established force-Casimir estimate

\[
F_Z\ge-\varepsilon K_{\rm b}
-\frac{120(N^2-1)}{\varepsilon R^2}.
\tag{21}
\]

Dropping the nonnegative cross-orbit term in (5) retains the entire flat slow block kinetic operator, on all slow representations. Thus for every fixed \(0<\epsilon<1\), provided \(a_\perp/R\le c_\epsilon\),

\[
\boxed{
H_s\ge H_{\rm s}^0+(1-\epsilon)K
-C_\epsilon N^2\left[\frac{a_\perp^2+B^2}{R}+\frac1{R^2}\right].
}
\tag{22}
\]

This holds on the entire fast space and does not assume a neutral slow state. The latter condition enters only in constructing the vacuum reset.

## Physical neutral-slow reset

Let \(\eta\) be a finite-energy physical density on the flattened partial chart, and let \(\eta_{\rm slow}=\operatorname{Tr}_{\rm fast}\eta\). Assume that \(\eta_{\rm slow}\) is supported on the residual block singlet subspace. Then

\[
\mathcal R\eta=I\eta_{\rm slow}I^*
\]

is a physical, trace-preserving vacuum replacement. Its entropy is exactly \(S(\eta_{\rm slow})\). It preserves the slow position marginal, all slow multiplication expectations, and \(T_Y\), because the vacuum depends only on \(D\). In particular the error operators in (18) have their original input expectations after reset. The baseline slow \(D\)-kinetic energy is not separately asserted to be preserved; its additional energy was already included in the Gaussian metric.

Combining (18) and (22) proves the genuine reset comparison

\[
\boxed{
\begin{aligned}
\operatorname{Tr}H_s\mathcal R\eta-\operatorname{Tr}H_s\eta
\le{}&-(1-\epsilon)\operatorname{Tr}(\eta K)
+R^{-3}\operatorname{Tr}\eta(2T_Y+V_{{\rm int},1})\\
&+C_\epsilon N^2\left[\frac{a_\perp^2+B^2}{R}+\frac1{R^2}\right]\operatorname{Tr}\eta.
\end{aligned}
}
\tag{23}
\]

Here \(a_\perp,B\) may be fixed bounds on the slow support. A slow multiplication cutoff preserves the support needed for this comparison. The reset uses the untruncated Gaussian on the entire fast fiber, so no fast boundary energy or truncation is needed.

The variable-frequency conditional-entropy argument of [moving fast reset](moving-fast-reset.md) applies in these fixed coordinates. Its unrestricted fast trace satisfies

\[
\operatorname{Tr}_{\rm fast}e^{-tK(D)}
=\prod_{ij\in\mathcal F}
\left(\frac{1+e^{-t\delta_{ij}}}{1-e^{-t\Omega_{ij}}}\right)^{16}
\le\coth(tR/2)^{16|\mathcal F|}.
\tag{24}
\]

Thus (23) supplies the complete moving-energy input for a localized neutral-slow reset, with an exponentially small fast oscillator entropy density as \(R\to\infty\).

For a general physical input, its slow marginal is invariant under the residual block group but need not be supported on its singlet subspace. An invariant mixed state can contain nontrivial representations whose charges are compensated by the fast factor. Applying \(I\) to that marginal would give an invariant density without singlet support, which is not an admissible physical state. Equation (23) therefore does not authorize the neutral reset of an arbitrary localized Gibbs branch. Controlling the matching representations, or establishing a sufficiently large neutral-slow branch with its own localization cost, remains necessary.

A direct finite-matrix calculation with block ranks \(3,2,2\), eight Hermitian transverse matrices, and widely varying longitudinal gaps checked the normalization of (11) and (12): their discrepancies from the real-generator sums were below \(6\times10^{-15}\) and zero, respectively. The weighted and slow-potential inequalities held in that calculation; their proofs are the algebraic estimates above.

The completed result removes the macroblock kinetic-compression gap and permits longitudinal widths larger than the cross gap. The remaining obstruction is the physical charged-sector reset and coverage of the actual Gibbs state, not a missing gauge kinetic term in the neutral vacuum upper bound.
