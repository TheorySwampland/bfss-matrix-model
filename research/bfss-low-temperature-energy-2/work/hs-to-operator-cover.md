# Hilbert–Schmidt to operator cover

A Hilbert–Schmidt residual ball of radius \(\sqrt N\,r\) can be covered by operator-norm balls of radius \(K\) with logarithmic cardinality \(O(N^2r^2/K^2)\). Combining this with a commuting-center net costs only \(O(N\log(1+D/K))\) further entropy in the relevant range \(K\le D\). There is no rank-squared logarithm of the rank and no separate gauge-orbit covering cost.

The reference pairs can be chosen from the original geometric pair set. In particular, their residuals can remain in their own exact normal fibers, their commuting centers can remain genuine nearest points, and their total tuples can remain on the original sphere. This is achieved by selecting representatives from nonempty product cells, rather than comparing normal projectors at nearby centers. The resulting references need not themselves commute or have small residual operator norm.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The covering estimate is the classical dual Sudakov inequality, originally due to Pajor–Tomczak-Jaegermann and stated in the primary research paper [Mendelson–Milman–Paouris, *Generalized Dual Sudakov Minoration via Dimension Reduction*, arXiv:1610.09287v2, introduction, p. 2](https://arxiv.org/pdf/1610.09287v2). A complete elementary Gaussian proof with the constants needed here is given below, so no external entropy theorem is needed for the deduction. The compatible localization construction is [operator tube IMS partition](operator-tube-ims-partition.md). The deduction has not undergone independent review.

## Matrix norm and Gaussian mean

Let \(\mathcal V_N\) be the real Euclidean space of nine traceless Hermitian \(N\times N\) matrices, with

\[
|Y|^2=\sum_{I=1}^9\|Y_I\|_{\mathrm{HS}}^2,
\qquad
\|Y\|_{\max}=\max_{1\le I\le9}\|Y_I\|_{\mathrm{op}}.
\tag{1}
\]

The second norm is at most the first, so its distance functions are one-Lipschitz in the Euclidean metric. Let \(E\subset\mathcal V_N\) be any real linear subspace, and let \(G_E\) be its standard Euclidean Gaussian. This includes a fixed normal fiber with all of its spatial and color correlations.

For every unit vector \(u\in\mathbb C^N\), the real functional \(u^*(G_E)_Iu\) has variance at most one. Indeed, its coefficient vector is the orthogonal projection of the corresponding rank-one Hermitian matrix, whose Hilbert–Schmidt norm is one. A \(1/4\)-net of the complex unit sphere has at most \(9^{2N}\) points, and every Hermitian matrix has operator norm at most twice the maximum absolute quadratic form on that net. Consequently

\[
\Pr\{\|G_E\|_{\max}>2t\}
\le\min\{1,18\exp(2N\log9-t^2/2)\}.
\tag{2}
\]

Integrating this tail at \(t_0=\sqrt{2(2N\log9+\log18)}\) yields

\[
\mathbb E\|G_E\|_{\max}
\le2t_0+2/t_0\le8\sqrt N,
\qquad N\ge2.
\tag{3}
\]

No independence among the nine matrices or their entries is used. Restricting to a subspace does not worsen the bound.

## Gaussian packing proof

More generally, let \(E\) be a Euclidean space with another norm \(\|\cdot\|\), and put \(m_E=\mathbb E\|G_E\|\). For \(R,\kappa>0\), choose a maximal \(\kappa\)-separated set \(x_1,\ldots,x_M\) in the Euclidean ball \(B_E(R)\), using the norm distance. It is a \(\kappa\)-cover with centers inside that same Euclidean ball.

Assume \(E\ne\{0\}\), and set \(\sigma=\kappa/(4m_E)\). If \(\gamma_\sigma\) is the centered Gaussian of covariance \(\sigma^2I\), Markov's inequality gives

\[
\gamma_\sigma(B_{\|\cdot\|}(\kappa/2))\ge\frac12.
\tag{4}
\]

For every symmetric measurable set \(B\), the Gaussian density and Jensen's inequality give

\[
\begin{aligned}
\gamma_\sigma(x+B)
&=e^{-|x|^2/(2\sigma^2)}
\int_B e^{-\langle x,z\rangle/\sigma^2}d\gamma_\sigma(z)\\
&\ge e^{-|x|^2/(2\sigma^2)}\gamma_\sigma(B).
\end{aligned}
\tag{5}
\]

The conditional mean of \(z\) on the symmetric set is zero. The translates \(x_j+B_{\|\cdot\|}(\kappa/2)\) have disjoint interiors by separation. Their Gaussian masses therefore sum to at most one. Equations (4)–(5) imply

\[
\boxed{
M\le2\exp\left(\frac{8R^2m_E^2}{\kappa^2}\right).
}
\tag{6}
\]

For a zero-dimensional space the cover has one member. Applying (3), (6) to any matrix subspace \(E\subset\mathcal V_N\) and \(R=\sqrt N\,r\) proves

\[
\boxed{
\log\mathcal N\bigl(B_E(\sqrt N\,r),\|\cdot\|_{\max},\kappa\bigr)
\le\log2+512\frac{N^2r^2}{\kappa^2}.
}
\tag{7}
\]

The centers may all be chosen in \(E\cap B_E(\sqrt N\,r)\). Thus (7) applies directly in an exact fixed normal fiber, without replacing it by an independent-entry matrix model.

At \(\kappa\ge cr\), the entropy in (7) is \(O_c(N^2)\). This does not assert that individual residual matrices have norm \(O(r)\). A residual can have norm as large as \(\sqrt N\,r\); it is then represented by a corresponding nonzero net center.

## Commuting-center net

Diagonalize a commuting traceless tuple, and write its labeled joint centers as \(c_a\in\mathbb R^9\), with

\[
\sum_ac_a=0,
\qquad\sum_a|c_a|^2\le ND^2.
\tag{8}
\]

Its tuple operator norm is the largest absolute scalar coordinate among the \(9N\) coordinates \(c_a^I\). Round each coordinate to the lattice \(\kappa\mathbb Z\). The rounded vector has Euclidean norm at most \(\sqrt N(D+3\kappa/2)\). Subtract the spatial mean of the rounded points to restore (8)'s trace condition. Each scalar coordinate changes from the original by at most \(\kappa\): one half from rounding and one half from mean correction.

To count the possible rounded vectors, put a disjoint cube of side \(\kappa\) around each lattice point encountered. All those cubes lie in the \(9N\)-dimensional Euclidean ball of radius \(\sqrt N(D+3\kappa)\). Ball volume and \(\Gamma(s+1)\ge(s/e)^s\) give

\[
\boxed{
M_C\le\bigl[5(1+D/\kappa)\bigr]^{9N}.
}
\tag{9}
\]

Thus the labeled centered diagonal tuples have a \(\kappa\)-cover in \(\|\cdot\|_{\max}\) with this cardinality. Different labelings can represent the same commuting orbit; counting them only enlarges the upper bound. No extra factor \(N!\), and no net of unitary matrices, is introduced.

For \(\kappa\le D\), the logarithm in (9) is \(O(N\log(1+D/\kappa))\). Uniformly for all \(\kappa>0\), it is \(O(N[1+\log(1+D/\kappa)])\). The dimension factor in the Euclidean ball volume is what cancels the apparent \(\sqrt N\) in the radius.

## Joint reference preserving the original fiber

Let \(\mathscr B\) be any specified set of pairs \((C,Y)\) such that

\[
C\text{ is diagonal and commuting},
\quad |C|\le\sqrt N D,
\quad |Y|\le\sqrt N r.
\tag{10}
\]

Additional exact conditions may be included in \(\mathscr B\). Examples are that \(Y\) lies in the normal fiber at \(C\), that \(C\) is a genuine nearest commuting tuple to \(C+Y\), that specified multiplicities occur, or that \(|C+Y|\) has a fixed spherical radius. No continuity of the fiber as \(C\) varies is assumed.

Choose the diagonal-center cover (9) and the ambient residual cover (7) at the same radius \(\kappa\). For every product cell

\[
\{(C,Y):\|C-C_i\|_{\max}\le\kappa,
\ \|Y-Y_j\|_{\max}\le\kappa\}
\tag{11}
\]

that meets \(\mathscr B\), select one actual pair \((C_{ij}^*,Y_{ij}^*)\) in the intersection. Discard empty cells. Any pair in that cell then obeys

\[
\|C-C_{ij}^*\|_{\max}\le2\kappa,
\qquad
\|Y-Y_{ij}^*\|_{\max}\le2\kappa.
\tag{12}
\]

Every selected reference satisfies all original conditions defining \(\mathscr B\), because it was selected from \(\mathscr B\) itself. In particular, the original normal-fiber requirement is preserved at its own selected center. There is no step transporting \(Y\) from the normal fiber at \(C\) into the different normal fiber at \(C_i\).

Set \(X_{ij}^*=C_{ij}^*+Y_{ij}^*\). By (12), the corresponding total tuples form a \(4\kappa\)-cover. The number of references is at most the product of (7) and (9).

## Gauge-orbit cover

Suppose a gauge-invariant configuration set \(\mathscr S\) is described by pairs that become members of \(\mathscr B\) after simultaneous unitary conjugation. A commuting nearest point can be diagonalized by \(SU(N)\), since a scalar phase adjusts the determinant without changing conjugation.

For each selected reference \(X_j^*\), define the invariant distance

\[
d_j(X)=\inf_{U\in SU(N)}
\max_I\|X_I-U(X_j^*)_IU^\dagger\|_{\mathrm{op}}.
\tag{13}
\]

The compact gauge group makes the infimum attainable. It is gauge invariant and one-Lipschitz in the ambient Hilbert–Schmidt metric. Diagonalizing the commuting component of any pair representing \(X\in\mathscr S\), then using (12), shows that some \(d_j(X)\le4\kappa\).

Taking \(\kappa=K/4\) proves the explicit cover bound

\[
\boxed{
\mathscr S\subset\bigcup_{j=1}^{M}\{X:d_j(X)\le K\},
\qquad
\log M\le\log2+
8192\frac{N^2r^2}{K^2}
+9N\log\bigl[5(1+4D/K)\bigr].
}
\tag{14}
\]

In the range \(0<K\le D\), this has the desired form

\[
\boxed{
\log M\le C\frac{N^2r^2}{K^2}
+C N\log(1+D/K)+C.
}
\tag{15}
\]

The sets in (13) are entire gauge-orbit neighborhoods. Their definition and count do not require choosing a unique diagonalizer or a smooth gauge-equivariant nearest-point map. Ambiguity at collisions is absorbed by covering the original pair set and then taking its orbits.

## Angular scale and localization boundary

For example, suppose an actual fixed-radius family has \(|X|=\sqrt{2N}\,y\) and admits nearest commuting pairs with
\(|Y|\le\sqrt N r(y)\), where \(r(y)=c_0y^{1-\gamma}\), \(0<\gamma<1\). Orthogonality to radial scaling of the commuting cone gives \(|C|\le|X|\), so take \(D=\sqrt2y\). At \(K=cr(y)\), equation (15) gives

\[
\log M\le C_cN^2+C_{c,c_0,\gamma}N\log(e+y).
\tag{16}
\]

Thus the residual cover has an extensive exponential cost and the commuting-center cover contributes only a rank-linear power of the radius. This covers operator-norm spikes by noncommuting reference tuples instead of discarding them.

Entropy alone does not control the derivative cost of a normalized partition. In particular, using the number of overlapping balls directly can be exponentially expensive. The compatible [operator tube IMS partition](operator-tube-ims-partition.md) uses invariant distance cells and a compact Gaussian mollifier to supply the physical IMS cost independently of the number of cover elements. The present note supplies the finite cover and its exact reference conditions; it does not infer a gradient bound from (14) alone.

Finally, the reference \(Y_j^*\) can still have large operator norm and need not be block diagonal. A frozen oscillator theorem requiring a small normal background relative to every pair gap cannot be applied to these references merely because their neighborhoods have small operator radius. The new conclusion is a complete, rank-controlled geometric cover with genuine references. The local operator comparison around those general references remains a separate task.
