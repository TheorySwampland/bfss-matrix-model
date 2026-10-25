# Macroblock normal completion

The full nonlinear scalar-center normal Hamiltonian admits a rank-defect form comparison with its completed supersymmetric oscillator, including the entire actual Yukawa term. The cubic bosonic completion extends to arbitrary child block ranks. The offblock current-square bound controls the Yukawa term by oscillator excitation energy and a rank-defect inverse-gap term, with no operator-norm tube width or vacuum remainder. The convex quartic form estimate also permits a tube width that grows as a small fraction of the gap.

This avoids identifying the Yukawa term of a projected normal supercharge square with the full physical Yukawa term. The result is a frozen normal-plane comparison; varying internal blocks and the remaining slow-normal interactions are not included. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The new deductions have not undergone independent review.

## Frozen model

Let a rank-\(n\) block, with ambient coupling coefficient \(N\ge n\), split into child sizes \(n_1,\ldots,n_k\). Put

\[
\Delta=n^2-\sum_i n_i^2,
\qquad q=n-\max_i n_i,
\qquad nq\le\Delta.
\tag{1}
\]

Fix scalar child centers \(c_i\in\mathbb R^9\), with \(r_{ij}=|c_i-c_j|\ge g>0\). Let \(Y\) be off-block, with \((c_i-c_j)\cdot Y_{ij}=0\). Its real normal coordinate dimension is \(D=8\Delta\). The inherited Yukawa operator acts on the complete rank-\(n\) adjoint fermion module, including child-internal and fast fermions.

On this fixed linear normal space, write

\[
\begin{aligned}
H_{\rm poly}
&=T_Y+V_N(c+Y)+F(c)+F(Y),\\
H_{\rm osc}
&=T_Y+V_2(c;Y)+F(c)=K_B+K_F,\\
K_B&=T_Y+V_2-E_0\succeq0,
\qquad K_F=F(c)+E_0\succeq0,
\end{aligned}
\tag{2}
\]

where \(T_Y=-\Delta_Y/(2N)\), \(E_0=\tfrac12\sum_l r_l\), and each root-pair frequency \(r_{ij}\) occurs \(16n_in_j\) times. The balanced normal fermion vacuum cancels \(E_0\) exactly. Untouched internal fermions are retained as a finite spectator factor in this identity, rather than assigned a separate singlet constraint.

The potential decomposes as \(V_N(c+Y)=V_2+V_3+V_4\), with \(V_4=V_N(Y)\). All form statements below hold on compact smooth normal-plane spinors, and then on a stated Dirichlet tube by closure.

## Cubic completion for arbitrary child ranks

Use \(x=\sqrt N Y\), and define the linear bracket map \(\mathcal L_c\) and quadratic bracket map \(\mathcal Q\) as in [normal fiber interaction](normal-fiber-interaction.md). On the perpendicular normal plane,

\[
V_2=\tfrac12|\mathcal L_cx|^2,
\quad V_3=\langle\mathcal L_cx,\mathcal Q(x)\rangle,
\quad V_4=\tfrac12|\mathcal Q(x)|^2,
\quad \mathcal L_c^*\mathcal L_c=\Omega^2,
\tag{3}
\]

where \(\Omega\) acts as \(r_{ij}I\) on each real normal pair. Set

\[
\mathcal A=\nabla+\Omega x,
\qquad h(x)=\Omega^{-1}\mathcal L_c^*\mathcal Q(x).
\tag{4}
\]

Then \(K_B=\mathcal A^*\mathcal A/2\), \(|h|^2\le2V_4\), and \(\langle\Omega x,h\rangle=V_3\).

The divergence of \(h\) is zero for arbitrary child ranks. Indeed, the off-block \((i,j)\) entry of \([Y_I,Y_J]\) sums products through a third child block \(l\ne i,j\), since \(Y_{ii}=Y_{jj}=0\). It is independent of every variable in its own \((i,j)\) pair. Both \(\mathcal L_c^*\) and \(\Omega^{-1}\) act inside that output pair, while diagonal-block outputs are killed by \(\mathcal L_c^*\). Thus each component of \(h\) is independent of its own normal pair variables, even when a child contains many color indices.

Integration by parts therefore gives

\[
V_3=\frac12(\mathcal A^*h+h^*\mathcal A).
\tag{5}
\]

For \(0<\delta<1\), Cauchy–Schwarz followed by the retained positive \(V_4\) proves

\[
\boxed{
V_3+V_4\succeq
-\delta K_B-(\delta^{-1}-1)V_4.
}
\tag{6}
\]

In particular, no negative multiple of \(E_0\) appears. The extension from singleton roots to child blocks does not introduce a child-rank factor.

## Full Yukawa form with a rank-defect cost

Every off-block \(Y_I\) has rank at most \(2q\), by [cross-block nonlinear rank budget](cross-block-nonlinear-rank-budget.md). Clifford diagonalization and the elementary adjoint trace bound give

\[
\begin{aligned}
\|F(Y)\|
&\le4\sum_I\operatorname{Tr}_{\rm ad}|\operatorname{ad}(Y_I)|\\
&\le8n\sum_I\operatorname{Tr}|Y_I|\\
&\le24\sqrt2\,n\sqrt q\,|Y|,
\qquad |Y|^2=\sum_I\operatorname{Tr}Y_I^2.
\end{aligned}
\tag{7}
\]

This is the full multiplication-operator norm on the inherited rank-\(n\) fermion module. It includes all fast-internal mixing terms and uses no fermion vacuum projection.

For one oscillator coordinate with frequency \(r_l\), positivity of its momentum square gives

\[
Y_l^2\preceq\frac{2K_{B,l}}{Nr_l^2}+\frac1{Nr_l}.
\]

Summing the anisotropic coordinates proves

\[
\boxed{|Y|^2\preceq\frac{2K_B}{Ng^2}+\frac{8\Delta}{Ng}.}
\tag{8}
\]

The zero-point term is summed with its own inverse frequency before using the minimum gap; it contains no maximum-gap factor.

For a normalized form vector with \(h_B=\langle K_B\rangle\), equations (7)–(8), scalar Cauchy–Schwarz, and \(nq\le\Delta\) yield

\[
|\langle F(Y)\rangle|
\le\frac{48n\sqrt q}{\sqrt N g}\sqrt{h_B}
+96\sqrt{\frac nN}\frac\Delta{\sqrt g}.
\tag{9}
\]

Young's inequality now gives the explicit form estimate, for every \(\eta>0\),

\[
\boxed{
\pm F(Y)\preceq
\eta K_B
+576\frac nN\frac\Delta{\eta g^2}
+96\sqrt{\frac nN}\frac\Delta{\sqrt g}.
}
\tag{10}
\]

The estimate has no tube-width dependence. The last inverse-square-root term is the price of using only the rank and position norm; it is still proportional to the rank defect. Formula (10) concerns the rank-\(n\) inherited fermion module. If the same internal matrix acts on additional ambient off-block fermions, their Yukawa term must be retained separately; it is not a spectator covered by (10).

## Annihilation improvement

The independent [offblock Yukawa square](offblock-yukawa-square.md) gives a stronger current estimate on exactly this normal space. If \(B_\mu\) are the complete Yukawa coefficients in an orthonormal normal basis, then

\[
\sum_\mu B_\mu^2\preceq8064n\Delta.
\tag{10a}
\]

Completing the bosonic annihilation squares mode by mode consequently proves

\[
\boxed{\pm F(Y)\preceq\eta K_B+
4032\frac nN\frac\Delta{\eta g^2}.}
\tag{10b}
\]

The sign reversal is obtained by reversing all coefficients in the same completion. Different fermion coefficients need not commute. Unlike (10), this bound has no scalar inverse-square-root vacuum term. The elementary rank-position proof above remains a direct alternative that does not use the partial Casimir result.

## Nonlinear oscillator comparison

Combining (2), (6), and (10b) gives, for \(\delta+\eta<1\),

\[
\boxed{
H_{\rm poly}\succeq
(1-\delta-\eta)H_{\rm osc}
-(\delta^{-1}-1)V_4
-4032\frac nN\frac\Delta{\eta g^2}.
}
\tag{11}
\]

Here \(K_B\preceq H_{\rm osc}\) was used after the matched ground energies had canceled. No projected normal Yukawa identity is needed.

On an operator-norm tube \(\max_I\|Y_I\|_{\rm op}\le K\), the pointwise quartic bound is

\[
V_4\le144\frac Nn\Delta K^4.
\tag{12}
\]

Consequently,

\[
\boxed{
H_{\rm poly}^D\succeq
(1-\delta-\eta)H_{\rm osc}^D-\Delta\mathcal C,
}
\tag{13}
\]

where

\[
\mathcal C
=144\frac Nn\frac{K^4}{\delta}
+4032\frac nN\frac1{\eta g^2}.
\tag{14}
\]

The Dirichlet oscillator can be enlarged to its full normal space in the resulting ordinary heat upper bound. If \(D_s\) is the dimension of the explicitly retained slow fermion spectator factor, then

\[
\boxed{
\operatorname{Tr}e^{-\beta H_{\rm poly}^D}
\le D_s e^{\beta\Delta\mathcal C}
\prod_{i<j}
\coth\!\left(
\frac{\beta(1-\delta-\eta)r_{ij}}2
\right)^{16n_in_j}.
}
\tag{15}
\]

Every charged fast state is included. Equation (15) is a heat bound for the specified frozen polynomial model; the slow factor is not an interacting slow partition function.

## Convex tube alternative

On the same convex Dirichlet tube, [relative tube nonlinear square](relative-tube-nonlinear-square.md#gaussian-form-bound) gives the Gaussian form bound

\[
V_4\preceq4096\frac nN\frac\Delta{g^2}
+192\frac{K^2}{g^2}K_B.
\tag{15a}
\]

Insert it into (11), replacing \(\delta^{-1}-1\) by the larger \(\delta^{-1}\). The complete frozen polynomial Hamiltonian obeys

\[
\boxed{
H_{\rm poly}^D\succeq
\left(1-\delta-\eta-\frac{192K^2}{\delta g^2}\right)
H_{\rm osc}^D
-\frac{n\Delta}{Ng^2}
\left(\frac{4096}{\delta}+\frac{4032}{\eta}\right).
}
\tag{15b}
\]

This comparison includes the full actual \(F(Y)\). It is not a replacement of the projected Yukawa term in an averaged normal square. For example, taking \(\delta=\eta=14K/g\) makes the total relative loss at most \(42K/g\). When \(0<K/g\le1/84\), it proves

\[
\boxed{
H_{\rm poly}^D\succeq
\left(1-42K/g\right)H_{\rm osc}^D
-581\frac nN\frac\Delta{Kg}.
}
\tag{15c}
\]

The width may grow with the gap; only its ratio to the gap occurs in the positive oscillator coefficient. Ordinary min-max gives the corresponding full charged heat bound by the oscillator at inverse temperature \(\beta(1-42K/g)\), with prefactor \(\exp[581\beta(n/N)\Delta/(Kg)]\) and the same explicit finite spectator factor. The zero-width case has no open Dirichlet tube and is not part of this statement.

## Compatibility with the tree budget

Assume the conditional natural-width and gap hypotheses

\[
K\le B g^{-1/2},
\qquad g^2\ge\kappa N/q,
\tag{16}
\]

and choose \(\delta=\eta=cq/(2n)\), with \(0<c<1\). The total temperature loss is \(cq/n\), exactly the form used in [cluster temperature-loss budget](cluster-temperature-loss-budget.md). The two terms of (14) obey

\[
\begin{aligned}
144\frac Nn\frac{K^4}{\delta}
&\le\frac{288B^4}{c\kappa},\\
4032\frac nN\frac1{\eta g^2}
&\le\frac{8064}{c\kappa}\left(\frac nN\right)^2.
\end{aligned}
\tag{17}
\]

Thus all additive errors are bounded by a constant times \(\Delta\), including a chain of highly unbalanced splits. Their sum telescopes to \(O(N^2)\). The previously established temperature inheritance also keeps the normal heat factors uniformly controlled under (16).

The actual Coulomb slice kinetic bound contributes a further inverse-gap cost \(C\operatorname{tr}\mathcal I_c^{-1}\le C\Delta/g^2\), which is compatible with this numerical budget on its stated tube. Combining that kinetic result with a full moving slow-normal potential comparison remains necessary: the frozen model (2) does not include arbitrary noncommuting internal child matrices or their action on earlier fast auxiliary fermions. Natural-width coverage and this remaining interaction comparison are not asserted here.
