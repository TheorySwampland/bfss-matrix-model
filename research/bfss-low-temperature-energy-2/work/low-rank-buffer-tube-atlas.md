# Low rank buffer tube atlas

A low-rank buffer can be localized to finitely many fixed core subspaces without differentiating its range projection. The localization leaves a uniformly small core–buffer incidence outside each chosen subspace. Its label entropy is \(O(Nq\log(\mathrm e+D/\varepsilon))+O(N^2)\), and its kinetic cost at the inherited ambient coefficient \(1/(2N)\) is \(O(Nq/\varepsilon^2)\). Both bounds are independent of the smallest nonzero buffer singular value.

This is a retained-coordinate geometric result. It does not extract a positive intrinsic-core Hamiltonian or estimate the heat of the discarded sector. The latter still contains its original fermions and interactions.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The motivating curvature defect is [protected core curvature obstruction](protected-core-curvature-obstruction.md). The convolution argument is a rectangular-matrix version of [operator tube IMS partition](operator-tube-ims-partition.md). The finite-net volume estimate and its use below are elementary deductions and have not undergone independent review.

## Buffer coordinate

Let the core and buffer ranks be \(n\) and \(q\). Stack the nine core–buffer blocks horizontally:

\[
Z=(\beta_{1,0Q},\ldots,\beta_{9,0Q})
\in\mathbb C^{n\times r},
\qquad r=9q.
\tag{1}
\]

For the nontrivial case assume \(1\le r\le n\). The exact common range
\(L(Z)=\operatorname{ran}Z\) has dimension at most \(r\). If \(r>n\), one can take the entire core as the discarded space, with one label and no additional localization cost; that case leaves no protected core and is not improved by the present construction.

Use the rectangular Hilbert–Schmidt metric and suppose

\[
\|Z\|_{\rm HS}\le B.
\tag{2}
\]

Inside an ambient Hilbert–Schmidt ball of radius \(C\sqrt N D\), one has \(B\le C'\sqrt N D\). The corresponding Hermitian off-diagonal blocks contribute \(2\|Z\|_{\rm HS}^2\) to the full matrix metric. Thus passage between the rectangular and inherited trace metrics changes every gradient estimate below only by a fixed factor of two. The nine spatial components are already included in \(r=9q\).

For every \(\varepsilon>0\), the construction gives fixed orthogonal projections \(P_j\) of rank at most \(r\), and a partition on the rectangular coordinate space, supported on tubes

\[
\boxed{\|(1-P_j)Z\|_{\rm op}<\varepsilon.}
\tag{3}
\]

Each \(P_j\) may be enlarged once to rank exactly \(r\), if a common retained rank is needed. This enlargement only decreases the left side of (3). No projection in the construction depends differentiably on the current \(Z\).

## Rectangular net volume

Let \(\mathbb B_{\rm HS}(B)\) be the Hilbert–Schmidt ball in \(\mathbb C^{n\times r}\), of real dimension \(d=2nr\). Its volume satisfies

\[
\operatorname{Vol}\mathbb B_{\rm HS}(B)
=\frac{\pi^{nr}B^{2nr}}{(nr)!}
\le
\left(\frac{\pi\mathrm e B^2}{nr}\right)^{nr}.
\tag{4}
\]

There is a dimension-independent \(c>0\) such that the rectangular operator-norm ball obeys

\[
\boxed{
\operatorname{Vol}\mathbb B_{\rm op}(a)
\ge
\left(\frac{c\,a}{\sqrt n}\right)^{2nr}.
}
\tag{5}
\]

Here is a direct proof. Let \(G\) have independent standard complex Gaussian entries, with joint density \(\pi^{-nr}e^{-\|G\|_{\rm HS}^2}\). Take \(1/4\)-nets of the complex unit spheres in dimensions \(n,r\), of sizes at most \(9^{2n},9^{2r}\). Approximating both vectors in the variational formula for the operator norm gives

\[
\|G\|_{\rm op}
\le2\max_{u,v\ {\rm in\ the\ nets}}|u^*Gv|.
\tag{6}
\]

For fixed \(u,v\), \(\Pr\{|u^*Gv|>t\}=e^{-t^2}\). The union bound, \(r\le n\), and a sufficiently large numerical \(C\) therefore give
\(\Pr\{\|G\|_{\rm op}\le C\sqrt n\}\ge1/2\).
Since the Gaussian density is at most \(\pi^{-nr}\), the ball of operator radius \(C\sqrt n\) has volume at least \(\pi^{nr}/2\). Scaling gives (5).

Choose a maximal \(\delta\)-separated subset
\(\{Z_1,\ldots,Z_J\}\subset\mathbb B_{\rm HS}(B)\) in operator norm. It is a \(\delta\)-net. The operator balls of radius \(\delta/2\) about its points have disjoint interiors, and their union is contained in the Hilbert–Schmidt ball of radius
\(B+\delta\sqrt r/2\), because \(\|A\|_{\rm HS}\le\sqrt r\|A\|_{\rm op}\). Equations (4) and (5) imply

\[
\boxed{
\log J
\le 2nr\log\left[C\left(1+\frac{B}{\delta\sqrt r}\right)\right].
}
\tag{7}
\]

The factor \(\sqrt r\) in this estimate is useful. Bounding an operator ball only by the Hilbert–Schmidt ball of the same radius would create an unnecessary \(\log r\) entropy.

Set \(\delta=\varepsilon/4\), and let \(P_j\) project onto \(\operatorname{ran}Z_j\). Every \(Z\) satisfying (2) has a label with

\[
\|Z-Z_j\|_{\rm op}\le\varepsilon/4,
\qquad
\|(1-P_j)Z\|_{\rm op}\le\varepsilon/4.
\tag{8}
\]

The centers need not have the same rank or singular spectrum as \(Z\). Only their fixed column spaces are used.

The counting statement also applies to all maps \(A:\mathbb C^k\to\mathbb C^n\) of rank at most \(r\le\min\{n,k\}\), with \(\|A\|_{\rm HS}\le B\), independently of \(k\). Choose an isometry \(V:\mathbb C^r\to\mathbb C^k\) containing the right support of \(A\), and factor \(A=TV^*\), with \(T=AV\in\mathbb C^{n\times r}\). Its Hilbert–Schmidt norm equals that of \(A\). The same finite net of rectangular factors supplies a label \(j\) with
\(\|(1-P_j)A\|_{\rm op}=\|(1-P_j)TV^*\|_{\rm op}\le\|T-Z_j\|_{\rm op}\le\delta\).
There is no net over \(V\) and no factor depending on the right-frame dimension. This is a counting extension only: smoothing in the full ambient \(n\times k\) coordinate space has a Fisher bound with \(k\), not merely the rank \(r\). For the actual buffer coordinate (1), the direct choice \(k=r=9q\) gives both claimed budgets.

With \(B\le C_0\sqrt N D\), \(n\le N\), and \(r=9q\le n\), equation (7) yields

\[
\begin{aligned}
\log J
&\le CNq\log(\mathrm e+D/\varepsilon)
+CNq\log(N/q)+CNq\\
&\le
\boxed{CN^2+CNq\log(\mathrm e+D/\varepsilon).}
\end{aligned}
\tag{9}
\]

The last step uses
\(Nq\log(N/q)\le N^2/\mathrm e\).
Constants may depend on the fixed radius factor \(C_0\), but not on \(n,q,N,D\), or buffer singular values.

## Compact rectangular kernel

On the real Euclidean space underlying \(\mathbb C^{n\times r}\), choose an isotropic Gaussian of variance

\[
\sigma^2=c_1\varepsilon^2/n,
\tag{10}
\]

with \(c_1>0\) sufficiently small and numerical. The same two-sphere net estimate used in (6) gives probability at least \(1/2\) for
\(\|Z\|_{\rm op}\le\varepsilon/8\).

Let \(\eta\) be a Lipschitz function of \(\|Z\|_{\rm op}\), equal to one below \(\varepsilon/8\), zero at and above \(\varepsilon/4\), between zero and one, and with
\(|\nabla\eta|\le8/\varepsilon\).
The operator norm is one-Lipschitz in Hilbert–Schmidt norm, so this derivative bound holds almost everywhere. If \(g_\sigma\) is the Gaussian density, put

\[
h(Z)=p^{-1}\eta(Z)^2g_\sigma(Z),
\qquad
p=\int\eta^2g_\sigma\ge1/2.
\tag{11}
\]

The kernel is nonnegative, normalized, even, and supported in the operator ball of radius \(\varepsilon/4\). Its square-root Fisher information satisfies

\[
\boxed{
\mathcal I(h):=\int|\nabla\sqrt h|^2
\le
C\left(\frac{d}{\sigma^2}+\frac1{\varepsilon^2}\right)
\le C\frac{n^2r}{\varepsilon^2}.
}
\tag{12}
\]

Indeed,
\(\int|\nabla\sqrt{g_\sigma}|^2=d/(4\sigma^2)\);
differentiate \(\eta\sqrt{g_\sigma}/\sqrt p\) and use the two-term square inequality. Compact support and the squared cutoff give admissible weak derivatives. Smooth approximants within an arbitrarily small support margin are also available.

## Convolved tube partition

Take the open seed tubes

\[
U_j=\{Z:\|(1-P_j)Z\|_{\rm op}<\varepsilon/2\}.
\tag{13}
\]

Assign their union to disjoint measurable cells by choosing the first available label:

\[
A_j=U_j\setminus\bigcup_{i<j}U_i,
\qquad
A_0=\left(\bigcup_{j=1}^JU_j\right)^c.
\tag{14}
\]

The cells partition the entire rectangular space. Define

\[
p_j=h*1_{A_j},
\qquad
\chi_j=\sqrt{p_j},
\qquad 0\le j\le J.
\tag{15}
\]

Then

\[
\boxed{
\sum_{j=0}^J\chi_j^2=1,\qquad
\chi_0=0\text{ on }\mathbb B_{\rm HS}(B),\qquad
\operatorname{supp}\chi_j
\subset
\{\|(1-P_j)Z\|_{\rm op}\le3\varepsilon/4\}.
}
\tag{16}
\]

For the vanishing statement, (8) supplies a seed with residual at most \(\varepsilon/4\). Every shift from the interior support of \(h\) stays in that seed. For the support statement, a seed residual below \(\varepsilon/2\) changes by at most \(\varepsilon/4\) under convolution. The outer tubes (3) leave a genuine Dirichlet support margin.

Differentiating the convolution and applying Cauchy–Schwarz gives

\[
\frac{|\nabla p_j(Z)|^2}{p_j(Z)}
\le
\int_{A_j}\frac{|\nabla h(Z-W)|^2}{h(Z-W)}\,dW.
\tag{17}
\]

Summing over the disjoint cells before integrating proves

\[
\boxed{
\sum_{j=0}^J|\nabla\chi_j(Z)|^2
\le\mathcal I(h)
\le C\frac{n^2r}{\varepsilon^2}
}
\tag{18}
\]

almost everywhere. The square roots have these weak derivatives across their zero sets, by regularization. There is no factor involving the number of labels, overlap multiplicity, or the smallest nonzero singular value.

## Inherited kinetic coefficient

Apply the partition in an ordinary retained-coordinate chart whose kinetic lower form contains the complete flat \(Z\) derivatives with the inherited ambient coefficient \(1/(2N)\). All other retained coordinates are unchanged, and every cutoff acts as a scalar on the full fermion module. The kinetic IMS identity and (18) give the scalar loss

\[
\boxed{
E_{\rm IMS}^{\rm buffer}
\le C\frac{n^2r}{N\varepsilon^2}
\le C\frac{Nq}{\varepsilon^2}.
}
\tag{19}
\]

The factor of two between the rectangular and Hermitian trace metrics is absorbed in \(C\). In particular the denominator is \(N\), not the retained core rank \(n-r\). If the available ordinary lower form has a different scalar kinetic coefficient, (18) must be multiplied by that coefficient.

For a Dirichlet source support satisfying (2), \(\chi_0\) contributes zero. The map to the direct sum of the \(J\) localized ordinary spaces is isometric, and all multiplication potentials and Yukawa terms satisfy the exact partition identity. Thus (19) can be appended after an already justified physical-to-ordinary chart comparison. Each localized domain is intersected with the original chart domain; the construction does not enlarge any other coordinate support.

These cutoffs use fixed subspaces of a previously chosen core. They are not asserted to be gauge-invariant multipliers on the original physical Hilbert space. Applying them before chart compression would require a separate covariant or orbit-averaged construction. The statement here concerns the actual retained flat-coordinate kinetic term after the existing chart isometry, with the full fermion space still present.

## Singular range obstruction

Directly rotating the exact range \(L(Z)\) to a fixed plane has no uniform derivative bound. Already for \(n=2,r=1\), take

\[
Z_s(t)=s e_1+t e_2,\qquad s>0.
\tag{20}
\]

Then \(\|\dot Z_s(0)\|_{\rm HS}=1\), while the range projection is

\[
P_s(t)=
\frac{(s e_1+t e_2)(s e_1+t e_2)^*}{s^2+t^2},
\qquad
\boxed{
\|\dot P_s(0)\|_{\rm op}=s^{-1}.
}
\tag{21}
\]

Any differentiable unitary frame realizing this projection has an off-diagonal angular derivative of at least this order. Its squared connection therefore has a possible \(s^{-2}\) cost. A rank bound and an upper radius bound do not control that cost as \(s\downarrow0\). At a rank drop the exact range need not even extend continuously.

A sharp singular-value cutoff does not by itself remove the problem: its spectral projection is discontinuous at the threshold unless a gap is imposed. The fixed tube construction instead tolerates the residual in (3), so it remains valid through arbitrarily small singular values and rank changes.

## Remaining operator problem

On tube \(j\), split the original core as
\(P_j\mathbb C^n\oplus(1-P_j)\mathbb C^n\).
The large buffer field now meets the second summand only through a stacked operator of norm below \(\varepsilon\). The newly discarded core space has dimension at most \(9q\); compressing a core field of operator width \(R\) creates new incident core blocks of width at most \(R\). This is a fixed-coordinate statement, without a moving-basis derivative.

Consequently the new coordinate and fermion incidence has rank scale \(O(Nq)\), and the proved entropy and localization budgets are compatible with paying \(O(Nq\log D)\) for that sector. A heat theorem still requires an operator comparison for its bosonic curvature, its mixed Yukawa terms, and its coupling to the retained core. Neither the tube cover nor the isometry proves that those terms are nonnegative or bounded by the intrinsic smaller-rank Hamiltonian.

In particular, no generic scalar potential split and no independent discarded-sector singlet projection is asserted. The proven advance is that choosing a low-rank discarded subspace need not introduce an inverse-small-singular-value kinetic obstruction.
