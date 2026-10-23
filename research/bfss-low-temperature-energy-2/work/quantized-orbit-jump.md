# Horizontal jump of the quantized commuting envelope

The unsmoothed envelope for the centered commuting lattice has a genuine codimension-one jump already at rank two. In the example below, the jump is entirely orthogonal to the gauge orbit and its trace coefficient is exactly the lattice spacing \(L\). This is a local geometric statement; estimating integrated or Gibbs-weighted jump mass requires additional information.

## Rank-two model

Use the lattice \(\Lambda_L\) of [quantized commuting probe](quantized-commuting-probe.md), and its unscaled envelope

\[
\Phi_L(X)=\sup_{C\in\Lambda_L}
\left(\langle X,C\rangle-\frac12|C|^2\right).
\tag{1}
\]

For \(N=2\), let \(T_a=\sigma_a/\sqrt2\), so \(\operatorname{Tr}(T_aT_b)=\delta_{ab}\), and write \(X_I=x_I\cdot T\) with \(x_I\in\mathbb R^3\). Set \(c=L/\sqrt2\). Every lattice tuple has the form

\[
C_I=c\,k_I\,n\cdot T,
\qquad k\in\mathbb Z^9,\quad n\in S^2.
\tag{2}
\]

Indeed its two centered joint eigenvalues are \(\pm Lk/2\). Optimizing the orientation gives the exact branch formula

\[
\phi_k(X)
=c\left|\sum_I k_Ix_I\right|-\frac{c^2}{2}|k|^2,
\qquad \Phi_L(X)=\sup_{k\in\mathbb Z^9}\phi_k(X).
\tag{3}
\]

The labels \(k\) and \(-k\) describe the same orbit.

## Exact tie and strict gap

Take

\[
X^0_1=cT_1,\qquad X^0_2=cT_2,
\qquad X^0_I=0\quad(I\ge3).
\tag{4}
\]

At this point

\[
\phi_k(X^0)
=c^2\sqrt{k_1^2+k_2^2}-\frac{c^2}{2}|k|^2
\le c^2\left(|k|-\frac12|k|^2\right).
\tag{5}
\]

The maximum is \(c^2/2\), attained exactly by \(k=\pm e_1,\pm e_2\). Each active orbit has a unique maximizing orientation, giving precisely two nearest lattice tuples,

\[
C^{(1)}=(cT_1,0,\ldots,0),
\qquad C^{(2)}=(0,cT_2,0,\ldots,0).
\tag{6}
\]

Here is the strict comparison with the entire lattice. The zero label has score zero. A unit label outside the first two spatial directions has score \(-c^2/2\). Every remaining label has \(|k|\ge\sqrt2\), and \(r-r^2/2\) decreases for \(r\ge1\), so its score is at most \((\sqrt2-1)c^2\). Thus the gap to all inactive orbits is exactly

\[
\gamma c^2,
\qquad \gamma=\frac32-\sqrt2>0,
\tag{7}
\]

with equality for \(k=e_1+e_2\).

The two-branch description persists on an explicit open ball. Put \(\eta=|X-X^0|/c\) and require

\[
\eta<\frac{\gamma}{1+\sqrt2}.
\tag{8}
\]

Each active branch is at least \(c^2(1/2-\eta)\). For \(|k|\ge\sqrt2\), Cauchy–Schwarz gives

\[
\phi_k(X)
\le c^2\left((1+\eta)|k|-\frac12|k|^2\right)
\le c^2(\sqrt2-1+\sqrt2\eta)
<c^2(1/2-\eta).
\tag{9}
\]

The middle inequality uses \(1+\eta<\sqrt2\), which follows from (8). The zero label and the other unit labels remain strictly below the active branches as well. Therefore throughout this ball,

\[
\Phi_L(X)=\max\{\phi_1(X),\phi_2(X)\},
\qquad
\phi_j(X)=c|x_j|-\frac{c^2}{2},\quad j=1,2.
\tag{10}
\]

## Jump coefficient

Both \(x_1\) and \(x_2\) are nonzero in the ball. Let

\[
\Sigma=\{X:|x_1|=|x_2|\},
\qquad h=\phi_2-\phi_1,
\qquad \Delta C=\nabla h.
\tag{11}
\]

Writing \(\widehat x_j=x_j/|x_j|\), the branch difference and the unit normal pointing toward the second branch are

\[
\Delta C=(-c\widehat x_1\cdot T,
             c\widehat x_2\cdot T,0,\ldots,0),
\qquad |\Delta C|=\sqrt2c=L,
\qquad \nu=\frac{\Delta C}{L}.
\tag{12}
\]

The hypersurface \(\Sigma\) is smooth because \(\nabla h\ne0\). Since the ambient real dimension is \(9(2^2-1)=27\), the singular part of the distributional Hessian in this ball is exactly

\[
\boxed{
(D^2\Phi_L)_{\mathrm{sing}}
=\Delta C\otimes\nu\,
  \mathcal H^{26}\!\restriction_\Sigma
=L\,\nu\otimes\nu\,
  \mathcal H^{26}\!\restriction_\Sigma.}
\tag{13}
\]

Thus its trace measure is \(L\,\mathcal H^{26}\!\restriction_\Sigma\).

For every Hermitian gauge generator \(K\), the tangent vector at \(X\) has components \(i[K,X_I]\). Each nonzero component of \(\Delta C\) is proportional to the corresponding \(X_I\), so

\[
\sum_I[X_I,\Delta C_I]=0,
\qquad
\langle\Delta C,(i[K,X_I])_I\rangle=0.
\tag{14}
\]

If \(P_{\mathrm{hor}}(X)\) is the orthogonal projection onto the complement of the gauge tangent space, (13)–(14) give

\[
\boxed{
\operatorname{Tr}\!\left[
P_{\mathrm{hor}}(X)(D^2\Phi_L)_{\mathrm{sing}}
\right]
=L\,\mathcal H^{26}\!\restriction_\Sigma.}
\tag{15}
\]

This normality also follows from orbit stationarity: every nearest point in a gauge-invariant target obeys \(\sum_I[X_I,C_I]=0\), and subtracting the condition for two nearest points gives (14). Gauge projection therefore removes none of this jump.

## Scope

The two active points have different joint spectra and different orientations. The example establishes a local horizontal jump between distinct lattice orbits. It supplies no rank dependence for an integrated jump bound. Moreau regularization, as used in [quantized commuting probe](quantized-commuting-probe.md), replaces the singularity by a transition region; the calculation here concerns the raw envelope before that regularization. For a source lattice of spacing \(L/(1+\lambda)\), the same calculation uses that spacing in place of \(L\).
