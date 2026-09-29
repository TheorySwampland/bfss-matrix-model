# Valley commuting cover

This note turns the dimension-independent commuting approximation into a complete metric cover of the normalized global valley. It uses no matrix operator-norm cutoff and discards no color subspace. The resulting cover has a number of parameters of order \(N^2\), compared with the \(9(N^2-1)\)-dimensional configuration space. It does not yet give a quantum trace upper bound.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The input is the constructive [commuting approximation](valley-commuting-approximation.md), together with the [global valley reduction](cluster-global-control.md). The unitary and matrix-ball covering arguments below were independently checked before being recorded.

## Commuting approximation

For a tuple \(Y=(Y_1,\ldots,Y_9)\) of traceless Hermitian \(N\)-by-\(N\) matrices, put

\[
\|Y\|_2^2=\frac1N\sum_I\operatorname{Tr}Y_I^2,\qquad
\varepsilon(Y)^2
=\frac1N\sum_{I,J}\|[Y_I,Y_J]\|_{\rm HS}^2.
\tag{1}
\]

The commutator sum in this note is ordered. Let \(\mathcal C_N\) be the set of commuting traceless Hermitian tuples with \(\|C\|_2\le1\). The approximation theorem gives

\[
\boxed{
\|Y\|_2=1
\quad\Longrightarrow\quad
\operatorname{dist}_2(Y,\mathcal C_N)
\le\min\{1,64\varepsilon(Y)^{1/13122}\}.
}
\tag{2}
\]

The zero tuple supplies the first bound. The approximants in the construction may be made traceless by subtracting their individual scalar traces; this orthogonal projection decreases their distance to a traceless input and preserves commutativity. Projecting the resulting tuple radially onto the joint unit ball also preserves commutativity and cannot increase its distance to \(Y\). Thus the unit-ball and traceless requirements in (2) introduce no extra constant.

In the global valley, write \(L=R/\sqrt N\) and \(Y_I=X_I/L\), so \(\|Y\|_2=1\). The exact valley inequality gives

\[
\varepsilon(Y)^2
<256\sqrt2\,\frac{\sqrt{1+L^2}}{L^4}
\le\frac{512}{L^3}
\qquad(L\ge1).
\tag{3}
\]

Consequently every such normalized valley tuple satisfies

\[
\boxed{
\operatorname{dist}_2(Y,\mathcal C_N)
\le h_L:=\min\{1,65L^{-1/8748}\}
\qquad(L\ge1),
}
\tag{4}
\]

uniformly in rank. The exponent is deliberately not presented as optimal. The estimate is a relative configuration-space approximation: in the original variables, the bound is \(Lh_L\) in joint normalized Hilbert–Schmidt norm and need not be small in absolute units.

## Uniform net

For \(0<\rho\le1\), the commuting unit ball \(\mathcal C_N\) has a \(\rho\)-net of cardinality at most

\[
\boxed{
\mathcal N(\mathcal C_N,\rho)
\le\left(\frac{27}{\rho}\right)^{N^2+9N}.
}
\tag{5}
\]

All constants are independent of rank. To prove this, simultaneously diagonalize the tuple:
\(C_I=UD_IU^\dagger\), with \(U\in U(N)\) and diagonal \(D_I\). The diagonal entries form a real vector in a \(9N\)-dimensional unit ball for the norm \(N^{-1/2}\|\cdot\|_{\ell^2}\). A volumetric \(\rho/2\)-net inside that ball has cardinality at most \((1+4/\rho)^{9N}\). Restricting to the traceless subspace only decreases the required dimension.

Every \(U\in U(N)\) has a Hermitian logarithm \(A\) with \(\|A\|_{\rm op}\le\pi\). The Hermitian operator-norm ball has real dimension \(N^2\), so a volumetric \(\rho/4\)-net has at most \((1+8\pi/\rho)^{N^2}\) elements. Duhamel's identity gives

\[
\|e^{iA}-e^{iB}\|_{\rm op}\le\|A-B\|_{\rm op}.
\]

Thus the corresponding unitary net has the same resolution in operator norm. For a joint diagonal tuple with \(\|D\|_2\le1\),

\[
\left(\sum_I\|UD_IU^\dagger-VD_IV^\dagger\|_{2,N}^2\right)^{1/2}
\le2\|U-V\|_{\rm op}.
\]

The unitary error and diagonal error together are at most \(\rho\). Since \(1+8\pi/\rho\le27/\rho\) and \(1+4/\rho\le5/\rho\), this proves (5). The operator-norm net is essential here: replacing it by a Frobenius net without tracking normalization could introduce an unnecessary \(\log N\) into the bound.

Combining (2) with (5), for every \(\varepsilon>0\), the normalized tuples with \(\varepsilon(Y)\le\varepsilon\) are covered by

\[
\left(\frac{27}{h}\right)^{N^2+9N}
\quad\text{balls of radius }2h,
\qquad
h=\min\{1,64\varepsilon^{1/13122}\}.
\tag{6}
\]

The same conclusion holds for the normalized valley at radius \(L\), with \(h=h_L\). The centers may be chosen commuting and traceless. This covers the complete valley section, including configurations with arbitrarily large individual matrix operator norms and those with no fixed positive spectral gap in any matrix direction.

## Angular volume

There is a direct geometric volume consequence. Let
\(D_N=9(N^2-1)\), and give the unit sphere in the traceless tuple space its normalized rotationally invariant surface measure \(\sigma_N\). Define

\[
\mathcal A_{N,L}
=\left\{Y:\|Y\|_2=1,\ X_I=LY_I
\text{ belongs to the global valley}\right\}.
\]

When \(h_L\le1/8\), a radius-\(2h_L\) ball with center in the unit ball cuts out a spherical cap contained in a radius-\(4h_L\) chordal cap. The elementary sphere-area estimate bounds its normalized area by \((16h_L)^{D_N-1}\). For completeness, the polar-coordinate cap formula bounds the area by a universal constant times \(\sqrt{D_N}\,r^{D_N-1}\) for chordal radius \(r\le1/2\); the dimension factor is absorbed by \(4^{D_N-1}\). Applying this estimate to (6) proves

\[
\boxed{
\sigma_N(\mathcal A_{N,L})
\le
\min\left\{
1,\,
27^{N^2+9N}16^{D_N-1}
h_L^{\,8N^2-9N-10}
\right\}.
}
\tag{7}
\]

The exponent is positive for every \(N\ge2\). In particular, the valley occupies a quantitatively small angular region as \(L\to\infty\), with a rank-uniform power after division of its logarithm by \(N^2\). The very weak exponent in (4) makes the displayed threshold large. Equation (7) is not a Gibbs probability estimate; it is a statement about ordinary Euclidean surface measure.

## Remaining trace step

This result removes the geometric uncertainty about whether normalized high-radius valley tuples can lie a fixed Hilbert–Schmidt distance from every commuting tuple. They cannot. It also supplies a complete finite metric cover with an explicit rank-uniform entropy bound.

A trace upper bound still needs information absent from a metric cover. The approximation is not a smooth configuration-dependent coordinate chart, does not separate eigenvalue collisions, and supplies no bound on derivatives of a partition of unity. Its error in original coordinates grows like \(L^{1-1/8748}\), so it does not imply the fixed internal-amplitude hypotheses of the existing cluster trace theorem. Most importantly, the cover alone does not compare the original Yukawa operator and kinetic energy with transverse quantum oscillators while preserving their cancellation.

Neither the covering count nor the angular-volume bound may therefore be inserted as a substitute for the unresolved local heat-trace comparison. The concrete remaining task is to turn this complete relative cover into gauge-compatible quantum localization with controlled kinetic error and a trace estimate on collision regions. The full rank limit, subsequent mass removal, and \(14/5\) energy law remain open.

## Review

An independent reviewer checked the ordered-commutator normalization in (3), the exponent and constant in (4), the volumetric nets in (5), and the sphere dimension and cap estimate in (7). All passed. The zero-commutator case is handled directly by \(\mathcal C_N\); the finite net formula (6) explicitly uses positive resolution. The review did not infer a heat-trace bound from geometric covering.
