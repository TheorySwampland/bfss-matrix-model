# Quantized block operator tube

The exact internal flatness of the centered-lattice Moreau field has a uniform operator-norm neighborhood. The neighborhood includes all active-label interfaces and does not depend on the score gap to an inactive lattice orbit. Its proof uses one-matrix label optimality and compatibility of the resulting nine quantizers.

The [entry](../ENTRY.md) was reread in full. This extends [commuting quantized block contact](commuting-quantized-block-contact.md), whose point-dependent inactive-orbit margin is not used below. The result concerns internal block perturbations; cross-block perturbations and the actual low-frequency complementary current are not estimated here.

## Notation

Use source lattice spacing \(h=L/(1+\lambda)\) and write

\[
\Phi_h(Z)=\sup_{D\in\Lambda_h}
\left\{\langle Z,D\rangle-\frac12|D|^2\right\},
\qquad
B(X)=(1+\lambda)\nabla(\Phi_h)_\lambda(X).
\tag{1}
\]

Let \(\mathcal A_h(Z)\) be its set of active nearest lattice tuples. For a commuting input \(X\), its proximal point \(Z\) and subgradient \(q\) obey

\[
X=Z+\lambda q,\qquad
q\in\operatorname{conv}\mathcal A_h(Z),\qquad
B(X)=(1+\lambda)q.
\tag{2}
\]

They are simultaneously diagonal with \(X\). The coordinate contraction proved in the cited note is

\[
|z_{aI}-z_{bI}|\le|x_{aI}-x_{bI}|.
\tag{3}
\]

Choose disjoint common spectral projections \(P_p\) of the commuting tuple \(X\), with ranks \(n_p\). Assume its coordinate spectral diameter inside \(P_p\) is at most \(R_p\), in each of the nine coordinates. The same bounds hold at \(Z\).

## Uniform active-set theorem

Let \(v\) be a tuple satisfying

\[
v_I=\sum_pP_pv_IP_p,\qquad
\operatorname{Tr}(P_pv_IP_p)=0,\qquad
\|P_pv_IP_p\|_{\mathrm{op}}\le a_p.
\tag{4}
\]

No commutativity among the nine perturbations inside a block is assumed. Outside the selected projections the perturbation is zero. If

\[
\boxed{n_p>\frac{2N(R_p+2a_p)}h\quad\text{for every selected }p,}
\tag{5}
\]

then the exact active sets and subdifferentials satisfy

\[
\boxed{
\mathcal A_h(Z+v)=\mathcal A_h(Z),\qquad
\partial\Phi_h(Z+v)=\partial\Phi_h(Z).}
\tag{6}
\]

Consequently the original Moreau field obeys

\[
\boxed{B(X+v)=B(X).}
\tag{7}
\]

Equivalently, for a single selected cluster, the explicit allowed radius is

\[
\boxed{
a_p<\frac{h n_p}{4N}-\frac{R_p}{2}.}
\tag{8}
\]

It is positive precisely under the strict large-cluster condition \(n_p>2NR_p/h\). Unlike a radius defined by the nearest inactive lattice score, (8) is uniform over all commuting inputs with the stated cluster data.

## Coordinatewise proof

For one traceless Hermitian matrix \(Y_I\), let \(\phi_h(Y_I)\) be the envelope over its centered scalar spectral lattice. Two results from the cited scalar label argument apply to every such matrix:

* Every maximizing lattice matrix is a scalar function of \(Y_I\). In particular it assigns the same label to an entire degenerate eigenspace.
* If \(n\) selected eigenvalues lie in an interval of width \(R\), a maximizing label assignment can split them only if \(n\le2NR/h\).

Always,

\[
\Phi_h(Y)\le\sum_{I=1}^9\phi_h(Y_I),
\tag{9}
\]

since the right side drops the requirement that the nine maximizing lattice matrices commute.

Now take \(Y=Z+v\). Each \(P_p\) reduces every \(Y_I\). The eigenvalues of \(Y_I|_{P_p}\) lie in an interval of width at most \(R_p+2a_p\): this follows directly from the operator-order bounds
\(Z_I|_{P_p}-a_pI\le Y_I|_{P_p}\le Z_I|_{P_p}+a_pI\).
Condition (5) therefore forces every individually maximizing lattice matrix for \(Y_I\) to be scalar on every selected \(P_p\).

On the unperturbed complement, each such maximizer is a scalar function of the original \(Z_I\). Those outside matrices share the original joint diagonal basis. On each selected block all nine maximizers are scalar. Hence any choice of the nine individual maximizers commutes, even though the matrices \(Y_I\) themselves need not commute inside the selected blocks. They form an admissible joint lattice tuple, so equality holds in (9).

Every joint maximizer at \(Y\) must therefore maximize all nine individual summands; it too is scalar on each selected block. The same statement holds at \(Z\), since (5) implies the unperturbed no-split condition.

Let \(\mathcal C\subset\Lambda_h\) be the class of tuples scalar on every selected \(P_p\). Both active sets are contained in \(\mathcal C\), and for every \(D\in\mathcal C\), the block trace conditions in (4) give

\[
\langle Z+v,D\rangle-\frac12|D|^2
=\langle Z,D\rangle-\frac12|D|^2.
\tag{10}
\]

Both maxima are attained in this same class with the same objective. Their values and entire maximizing sets coincide. This proves the first assertion of (6), and taking convex hulls gives its subdifferential assertion. The original \(q\) in (2) remains a subgradient at \(Z+v\). Thus
\(X+v=(Z+v)+\lambda q\)
is the proximal equation at the perturbed input; uniqueness of that minimizer proves (7).

This proof controls new labels and new orientations together. It does not first restrict to previously active orbits, and it needs no lower bound on an inactive score gap.

## Internal derivative consequence

Let \(V\) be the space of block-traceless perturbations supported on the selected \(P_p\). At a point \(X+v\) satisfying the strict inequalities (5), equation (7) remains true in an open neighborhood of \(v\) inside \(V\). Thus every directional derivative of \(B\) along \(V\) is zero there. Where the ambient derivative exists,

\[
DB(X+v)|_V=0.
\tag{11}
\]

This remains valid when the original commuting input lies on a Moreau label interface. No boundary contribution in these internal directions is omitted: the full active set was retained in (6), and the field is exactly constant on the displayed neighborhood.

For a full partition of the commuting input into clusters of width at most \(R\), choose a common perturbation bound \(a\). Call a block protected if \(n_p>2N(R+2a)/h\), and allow perturbations only in those blocks. Since \(0\le DB\le L_\lambda I\), the same counting argument as in the commuting contact note gives, wherever the derivative exists at the resulting \(X+v\),

\[
\boxed{
\frac{\operatorname{Tr}(P_{\mathrm{block}}DB(X+v))}{N^2}
\le\frac{9L_\lambda}{N}
+18L_\lambda\frac{R+2a}{h},
\qquad L_\lambda=\frac{1+\lambda}{\lambda}.}
\tag{12}
\]

The terms count block-scalar directions and all internal directions of the unprotected blocks. Thus the earlier commuting-input contact statement now has an explicit neighborhood containing noncommuting internal configurations.

## Scope of the tube

The perturbation outside the protected blocks must remain the original commuting tuple. If arbitrary noncommuting perturbations are also inserted in unprotected blocks, the nine independent one-matrix optimizers need not commute there. Equality in (9) would then require another argument. Cross-block perturbations have the same unresolved compatibility issue.

For the single exact-degeneracy block \(P=I_N\), \(R=0\), the theorem gives \(a<h/4\), agreeing with the previously proved full operator-norm plateau at the origin. For a block of rank \(n\), the new radius scales as \(hn/N\), rather than the earlier active-orbit radius \(h/N\); a macroscopic block therefore has a rank-uniform internal neighborhood.

This is a geometric extension with all active interfaces included. Transferring it to an ambient Gaussian average or to the actual low-frequency complementary current must still retain cross-block motion and the surviving block-scalar and unprotected directions. No thermal low-frequency bound is inferred from (12).
