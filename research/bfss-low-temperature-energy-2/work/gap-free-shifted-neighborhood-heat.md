# Gap-free shifted neighborhood heat

The fixed-width neighborhood of the entire bounded exact shifted commutator fiber has an actual subgroup-equivariant Dirichlet heat bound, without a spectral-gap restriction. The remaining geometric cost is
\(C(nr+n)[\log(n+1)+\log(\mathrm e+D)]\).
It is uniform in the fixed curvature and includes all spectral multiplicities and singular orbit strata.

This is the gap-free specialization of the abstract finite-orbit-cover theorem in [shifted fiber neighborhood heat](shifted-fiber-neighborhood-heat.md), using the newly proved [commutator fiber quotient net](commutator-fiber-quotient-net.md). Both notes were read in full. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. No earlier note is changed. These new deductions have not undergone independent review.

## Fixed operator and source

Let \(2\le n\le N\le\Lambda n\), with \(\Lambda\) fixed. Let \(K=(K_{IJ})_{I<J}\) be a fixed Hermitian two-form supported on a common subspace \(W\subset\mathbb C^n\), of dimension \(r<n\). Set

\[
H=SU(W^\perp),\qquad
K^0_{IJ}=K_{IJ}-\frac{\operatorname{Tr}K_{IJ}}nI,
\qquad
c_K=\frac N{2n}\sum_{I<J}(\operatorname{Tr}K_{IJ})^2.
\tag{1}
\]

The group \(H\) fixes both \(K\) and \(K^0\). On the full traceless tuple space \(\mathfrak{su}(n)^9\), retain the actual nonlinear shifted operator

\[
H_K=
-\frac1{2N}\Delta
+\frac N2\sum_{I<J}
\|[X_I,X_J]_R+K_{IJ}\|_{\rm HS}^2
+F_n(X),
\qquad [X,Y]_R=-i[X,Y],
\tag{2}
\]

and its complete fermion module \(\mathscr F_n\) of dimension \(2^{8(n^2-1)}\). Its averaged shifted-supercharge identity gives \(H_K\ge c_K\) on the ordinary space.

For \(D\ge1\), define the entire bounded exact fiber and its open neighborhood by

\[
\begin{aligned}
\mathcal F_{K,D}
&=\left\{
B\in\mathfrak{su}(n)^9:
[B_I,B_J]_R=-K^0_{IJ},\
\max_I\|B_I\|_{\rm op}\le D
\right\},\\
\mathcal N_w(\mathcal F_{K,D})
&=\left\{
X:\inf_{B\in\mathcal F_{K,D}}
\max_I\|X_I-B_I\|_{\rm op}<w
\right\},
\qquad w>0.
\end{aligned}
\tag{3}
\]

The width \(w\) is fixed independently of \(n,D,K\). Take any \(H\)-invariant open Dirichlet region
\(\Omega\subset\mathcal N_w(\mathcal F_{K,D})\).
If the exact fiber is empty, the neighborhood and source are empty.

Let \(\mathscr V\) be any unitary auxiliary \(H\)-module, and let \(A\ge0\) have spectral projections commuting with that representation, with
\(\operatorname{Tr}_{\mathscr V}e^{-\beta A}<\infty\).
The trace below is on the joint invariant space
\((L^2(\Omega)\otimes\mathscr F_n\otimes\mathscr V)^H\).

## Actual heat theorem

For every fixed \(\beta_0>0\), uniformly for \(\beta\ge\beta_0\),

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{H}
e^{-\beta(H_K^{\Omega,D}\otimes I+I\otimes A)}\\
&\quad\le
\exp\!\left[
C_{\Lambda,\beta_0,w}n^2
+C(nr+n)\bigl\{\log(n+1)+\log(\mathrm e+D)\bigr\}
-\beta c_K
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\end{aligned}
}
\tag{4}
\]

The superscript \(D\) on the operator denotes its Dirichlet realization. No lower spectral gap, regularity of an exact fiber, or freeness of the group action is assumed. Every original core fermion and ambient momentum remains in the calculation.

In particular, if

\[
r\log(n+1)\le A_0 n,
\tag{5}
\]

the rank logarithm can be absorbed into the extensive constant:

\[
\boxed{
Z_{\Omega,H}(\beta;A)
\le
\exp\!\left[
C_{\Lambda,\beta_0,w,A_0}n^2
+C(nr+n)\log(\mathrm e+D)
-\beta c_K
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
}
\tag{6}
\]

Here \(n\log(n+1)\le n^2\) handles the remaining baseline rank term. If also \((r+1)\log(\mathrm e+D)\le A_1n\), the complete upper exponent apart from the retained central floor is \(O(n^2)\). For a Gram source with \(r\le9q\), one may replace \(nr\) by \(9nq\) in these bounds.

## Cover and assembly

Choose
\(\eta=\min\{w/4,1/4\}\).
The gap-free quotient-net theorem supplies actual points
\(B_1,\ldots,B_J\in\mathcal F_{K,D}\) such that every point of the exact fiber is within \(H\)-orbit operator distance \(\eta\) of one of them, and

\[
\log J
\le C(nr+n)
\left[
\log(n+1)+\log\!\left(\mathrm e+\frac D\eta\right)
\right].
\tag{7}
\]

The theorem covers all exact spectral strata with the same fixed curvature. Its centers are chosen from the actual admissible fiber, so the nonlinear local heat theorem applies to every one. Neither an approximate rational reconstruction nor a dimension-only covering inference is used.

Every point of \(\Omega\) is within \(w+\eta<2w\), after an \(H\) conjugation, of some center. Apply the abstract finite-cover theorem with tube radius \(a=2w\). Its ordinary seeds have width \(4w\), its outer local tubes have width \(6w\), and its invariant compact convolution has operator-width scale \(w/2\). The physical kinetic IMS loss is \(C n^3/(Nw^2)=O_{\Lambda,w}(n^2)\), independently of \(J\).

The uniform nonlinear ordinary trace on each outer tube is \(e^{C_{\Lambda,\beta_0,w}n^2}\) at inverse temperature \(\beta_0\). The original nonnegative shifted operator is warmed before localization; the auxiliary factor and the central source floor remain at the original \(\beta\). The abstract theorem therefore gives

\[
Z_{\Omega,H}(\beta;A)
\le
e^{C_{\Lambda,\beta_0,w}n^2+\log J-\beta c_K}
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\tag{8}
\]

Since \(\eta\) is a fixed number depending only on \(w\), (7)–(8) prove (4), and (5) gives (6). This is a complete isometric form and trace comparison on the stated source region, rather than only a count of exact zeros or a family of frozen oscillator traces.

The quotient-net theorem also permits an ordinary ambient operator-norm cover. Hence one may use the smaller entropy contribution

\[
\min\!\left\{
C(nr+n)\bigl[\log(n+1)+\log(\mathrm e+D)\bigr],\
Cn^2\log(\mathrm e+D)
\right\},
\tag{9}
\]

after adjusting the \(C_{\Lambda,\beta_0,w}n^2\) term in (4). This avoids imposing the rank-log condition merely to handle large \(r\).

## Boundary

The theorem now covers the neighborhood of the entire bounded exact fiber, including arbitrarily small nonzero spectral gaps. It does not show that every point of small shifted potential lies within that neighborhood, and it does not bound the shifted heat on a whole centered ball unless that ball has the stated coverage.

The curvature, its common support, and the subgroup \(H\) are fixed parameters. Dynamic Gram columns and the mixed differential terms of a larger core–buffer system require an additional operator argument. Only the joint \(H\) constraint is used; no original full-\(SU(n)\) singlet condition is inferred when \(K\) breaks that symmetry.

The trace remains the Dirichlet heat on \(\Omega\), with the complete fermion and auxiliary spaces. A full-space heat trace with an inserted spatial cutoff does not follow by replacing that cutoff with a Dirichlet restriction.
