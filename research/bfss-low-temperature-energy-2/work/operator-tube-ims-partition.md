# Operator tube IMS partition

A finite cover by matrix operator-norm tubes admits a gauge-invariant partition with physical IMS cost \(CN^2/K^2\), independent of the number of tubes and their overlap. The partition is constructed by convolving disjoint measurable cells with one compactly supported matrix Gaussian cutoff. Its Fisher information, rather than the number of cells, controls the sum of squared gradients.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The argument below is a new elementary finite-dimensional deduction without independent review. It provides a localization step for a given cover. It does not construct an interacting heat comparison inside its tubes.

## Matrix metric

Work in the real Euclidean space

\[
\mathcal V=(\operatorname{Herm}_0(N))^9,\qquad
d=9(N^2-1),\qquad
|Z|^2=\sum_{I=1}^9\operatorname{Tr}Z_I^2,
\]

and put

\[
M(Z)=\max_I\|Z_I\|_{\mathrm{op}}.
\tag{1}
\]

The function \(M\) is a norm and is one-Lipschitz relative to \(|\cdot|\). Both norms are invariant under simultaneous \(SU(N)\) conjugation. The physical kinetic coefficient is \(1/(2N)\).

For a reference tuple \(X_j\), let \(\mathcal O_j\) be its conjugation orbit and define the invariant distance

\[
d_j(X)=\min_{U\in SU(N)}M(X-UX_jU^\dagger).
\tag{2}
\]

The minimum exists by compactness. These distances are one-Lipschitz in \(M\), hence in the Hilbert–Schmidt metric. They need not be differentiable.

Fix a width \(K>0\). Suppose the invariant target set \(\mathcal D\) is covered by finitely many such tubes:

\[
\mathcal D\subset\bigcup_{j=1}^J\{d_j\le K/4\}.
\tag{3}
\]

The references can be noncommuting, and the cover may have arbitrary overlap.

## Compact invariant kernel

Let \(g_\sigma\) be the centered isotropic Gaussian density on \(\mathcal V\) with covariance \(\sigma^2 I\). An elementary net estimate gives

\[
\Pr_{g_\sigma}\{M(Z)>t\}
\le18\,9^{2N}\exp[-t^2/(8\sigma^2)].
\tag{4}
\]

To verify it, for one matrix use a \(1/4\)-net of the unit sphere in \(\mathbb C^N\), of size at most \(9^{2N}\). The operator norm of a Hermitian matrix is at most twice the largest absolute quadratic form on that net. For a fixed unit vector \(u\), the traceless Gaussian quadratic form \(u^\dagger Z_Iu\) is real Gaussian with variance
\(\sigma^2\|uu^\dagger-I/N\|_{\mathrm{HS}}^2\le\sigma^2\).
The scalar Gaussian tail, the net union and the nine spatial indices give (4).

Choose

\[
\sigma^2=\frac{K^2}{8192N}.
\tag{5}
\]

For \(N\ge2\), (4) at \(t=K/8\) is less than \(1/2\). Let \(\eta\) be an even invariant cutoff, obtained as a piecewise linear function of \(M(Z)\), with

\[
0\le\eta\le1,\qquad
\eta=1\text{ on }M\le K/8,\qquad
\eta=0\text{ on }M\ge K/4,\qquad
|\nabla\eta|\le8/K
\tag{6}
\]

almost everywhere. Define

\[
p=\int_{\mathcal V}\eta^2g_\sigma\ge\frac12,
\qquad
h(Z)=p^{-1}\eta(Z)^2g_\sigma(Z).
\tag{7}
\]

The density \(h\) is even, invariant, normalized and supported on \(M(Z)\le K/4\). Its square-root Fisher information satisfies

\[
\begin{aligned}
\mathcal I(h)
&:=\int_{\mathcal V}|\nabla\sqrt h|^2\\
&\le\frac2p\left[
\int|\nabla\sqrt{g_\sigma}|^2+
\int|\nabla\eta|^2g_\sigma
\right]\\
&\le\frac d{\sigma^2}+\frac{256}{K^2}
\le74000\,\frac{N^3}{K^2}.
\end{aligned}
\tag{8}
\]

Here \(\int|\nabla\sqrt{g_\sigma}|^2=d/(4\sigma^2)\).
The numerical constant is deliberately loose. No expectation involving the interacting BFSS state is used.

## Convolved cell partition

Let \(U_j=\{X:d_j(X)<K/2\}\). Assign their union to disjoint invariant Borel cells, for example

\[
A_1=U_1,\qquad
A_j=U_j\setminus\bigcup_{i<j}U_i,\qquad
A_0=\mathcal V\setminus\bigcup_{j=1}^J U_j.
\tag{9}
\]

These cells partition the entire matrix space. Set

\[
p_j(X)=\int_{\mathcal V}1_{A_j}(Z)h(X-Z)\,dZ,
\qquad
\chi_j(X)=\sqrt{p_j(X)},\qquad 0\le j\le J.
\tag{10}
\]

Then

\[
\boxed{
\sum_{j=0}^J\chi_j(X)^2=1,\qquad
\operatorname{supp}\chi_j\subset\{d_j\le3K/4\}\quad(j\ge1),
\qquad
\chi_0=0\text{ on }\mathcal D.
}
\tag{11}
\]

The support inclusion is the triangle inequality: a point of \(A_j\) lies within \(K/2\) of \(\mathcal O_j\), and the convolution changes it by at most \(K/4\) in \(M\). For \(X\in\mathcal D\), choose a reference with \(d_j(X)\le K/4\). Every shift in the interior support of \(h\) then remains in \(U_j\), so \(p_0(X)=0\). Boundary shifts have zero \(h\)-mass by (6).

Every \(\chi_j\) is gauge invariant. Indeed, conjugation preserves Lebesgue measure, each cell and the density \(h\). There is no choice of a differentiable minimizing gauge transformation in this construction.

## Pointwise gradient budget

The convolution derivative and Cauchy–Schwarz give, wherever \(p_j(X)>0\),

\[
\frac{|\nabla p_j(X)|^2}{p_j(X)}
\le\int_{A_j}
\frac{|\nabla h(X-Z)|^2}{h(X-Z)}\,dZ.
\tag{12}
\]

The integrand is set to zero on the zero set of \(h\); its integral equals \(4\mathcal I(h)\). Summing (12) over the disjoint cells and using \(\nabla\sqrt p=(2\sqrt p)^{-1}\nabla p\) proves

\[
\boxed{
\sum_{j=0}^J|\nabla\chi_j(X)|^2
\le\mathcal I(h)
\le74000\,\frac{N^3}{K^2}
}
\tag{13}
\]

almost everywhere. The square roots have the indicated weak derivatives, including on their zero sets; this follows by applying (12) to \(\sqrt{p_j+\epsilon}\) and letting \(\epsilon\downarrow0\). In particular each \(\chi_j\) lies in \(W^{1,\infty}\), so these are admissible kinetic-form multipliers. Smooth approximants may also be used inside the support margin in (11).

There is no factor \(J\), \(\log J\), or an overlap multiplicity in (13). Disjointness is used before convolution, and the common probability kernel supplies the pointwise sum estimate afterward.

## Physical localization

Let \(H\) be the original BFSS Hamiltonian, with or without its positive scalar mass, on a gauge-invariant Dirichlet region contained in \(\mathcal D\). Every \(\chi_j\) preserves the physical singlet form domain. Since the potential and Yukawa operator are multiplication operators, the ordinary form IMS identity is

\[
q_H[\Psi]
=\sum_{j=1}^Jq_H[\chi_j\Psi]
-\frac1{2N}\int_{\mathcal V}
\left(\sum_{j=0}^J|\nabla\chi_j|^2\right)|\Psi|^2.
\tag{14}
\]

The \(j=0\) localized vector vanishes on this region. Its weak derivative also vanishes almost everywhere where the vector is supported. Equations (11), (13) show that

\[
\boxed{
q_H[\Psi]\ge
\sum_{j=1}^Jq_{H_j^D}[\chi_j\Psi]
-37000\,\frac{N^2}{K^2}\|\Psi\|^2,
}
\tag{15}
\]

where \(H_j^D\) may be taken on the larger invariant tube \(\{d_j<K\}\), intersected with any common invariant bounded domain that contains the localized support. The margin between \(3K/4\) and \(K\) supplies its Dirichlet boundary condition.

The map \(\Psi\mapsto(\chi_1\Psi,\ldots,\chi_J\Psi)\) is isometric. If the comparison traces are finite, min–max gives

\[
\boxed{
\operatorname{Tr}_{\mathrm{phys}}e^{-\beta H}
\le
\exp\!\left(\frac{37000\beta N^2}{K^2}\right)
\sum_{j=1}^J
\operatorname{Tr}_{\mathrm{phys}}e^{-\beta H_j^D}.
}
\tag{16}
\]

Thus a cover with \(\log J\le CN^2+CN\log(e+D/K)\) incurs only that logarithmic chart count and the explicit cost in (16). A width bounded below independently of rank makes the IMS contribution extensive.

## Remaining chart comparison

The cutoffs localize to invariant orbit tubes. Passing from each tube to an ordinary partial slice requires the isometric chart construction and density control of [partial root Coulomb slice](partial-root-coulomb-slice.md), together with quantitative injectivity and transversality for its reference. The convolved cells do not replace that step by a fictitious quotient measure.

The reference tuples in (2) may be selected from any constrained family used to obtain the cover, including actual nearest-point representatives. The construction preserves the given references and does not assert that an entire tube retains their nearest-point or density properties. Those hypotheses must be stable under the chosen tube enlargement, or the local operator comparison must use the appropriate enlarged domain.

This result supplies a gauge-invariant localization budget from a finite operator-norm cover. It neither removes weak–strong interactions nor proves that the local Dirichlet heat bounds required in (16) hold.
