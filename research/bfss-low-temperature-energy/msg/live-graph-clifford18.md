# Slow graph Clifford estimate

This frozen finite-dimensional estimate uses the normalization in the [problem](../input/problem.md). It retains the complete BFSS Clifford module and the fundamental color space. It does not require the slow color span to be a Lie subalgebra. No moving-frame, Gauss-domain, or thermal conclusion is asserted.

## Statement

Let `G` be a simple graph on `N≥2` vertices with maximum degree `Δ`. Let `S` be the real span of its two Hermitian root generators per edge together with the entire traceless Cartan subspace. Choose a full orthonormal color basis `t^a` adapted to `S`, and choose the corresponding self-adjoint color family `c_a` from one ambient BFSS Majorana species, or from a real orthogonal change of the complete BFSS Majorana basis. Thus `{c_a,c_b}=δ_ab`, and this family is part of a full ambient Clifford generating set. Set

\[
M_S=\sum_{a\in S}c_a\otimes t^a,
\qquad
\kappa_N=\sqrt{\frac{1-1/N}{2}}.
\tag{1}
\]

Then

\[
\boxed{\quad
\|M_S\|\le
\min\{\Delta+\kappa_N,\sqrt{2N}\}
\le\min\{\Delta+1/\sqrt2,\sqrt{2N}\}.
\quad}
\tag{2}
\]

In particular, the squared norm is bounded independently of `N` whenever `Δ` is bounded. This is a degree-squared bound; a universal estimate `||M_S||²≤C(Δ+1)` is not proved here. If such an estimate holds for all graphs, its constant must satisfy `C≥4`.

## Edge estimate

For each edge `e={i,j}`, with `i<j`, use

\[
t_e^x=\frac{E_{ij}+E_{ji}}{\sqrt2},
\qquad
t_e^y=\frac{-iE_{ij}+iE_{ji}}{\sqrt2},
\qquad
a_e=\frac{c_e^x-ic_e^y}{\sqrt2}.
\tag{3}
\]

The CAR give `{a_e,a_f*}=δ_ef`, `{a_e,a_f}=0`, and `||a_e||=1`. Thus the root contribution is the self-adjoint operator matrix

\[
B=\sum_{e=\{i,j\},\,i<j}
\bigl(a_e\otimes E_{ij}+a_e^*\otimes E_{ji}\bigr).
\tag{4}
\]

For `ψ=(ψ_1,…,ψ_N)` in the Clifford module tensored with the fundamental space,

\[
\begin{aligned}
\|B\psi\|^2
&\le\sum_i\left(\sum_{j\sim i}\|\psi_j\|\right)^2\\
&\le\sum_i d_i\sum_{j\sim i}\|\psi_j\|^2
\le\Delta^2\sum_j\|\psi_j\|^2.
\end{aligned}
\tag{5}
\]

This is an all-state operator estimate. More precisely, `||B||≤||A_G||`, where `A_G` is the ordinary scalar adjacency matrix, by applying it to the nonnegative scalar vector with components `||ψ_i||`.

## Cartan estimate

Write an orthonormal traceless diagonal basis as `h^r=diag(h_1^r,…,h_N^r)`. Its completeness relation is

\[
\sum_r h_i^rh_j^r=\delta_{ij}-\frac1N.
\tag{6}
\]

The Cartan contribution is `D=diag(C_1,…,C_N)`, where `C_i=Σ_r h_i^r c_r`. By the CAR,

\[
C_i^2=\frac12\sum_r(h_i^r)^2\,I
=\frac{1-1/N}{2}\,I,
\qquad
\|D\|=\kappa_N.
\tag{7}
\]

Since `M_S=B+D`, equations (5) and (7) prove the first degree bound in (2). The same proof permits the sharper graph-dependent term `||A_G||+κ_N`.

## Full-rank comparison

Extend the orthonormal color basis of `S` to all traceless Hermitian matrices and define `M_full=Σ_a c_a⊗t^a`. The established representation estimate in [Internal supercharge curvature](../work/two-block-covariant-kinetic.md#internal-supercharge-curvature), in the paragraph following its equation (21), gives

\[
\|M_{\rm full}\|^2<2N.
\tag{8}
\]

Here the comparison from `M_full` to `M_S` is justified by a completely positive contraction, rather than a presumed monotonicity of arbitrary summands. For every omitted Clifford generator, consider the orthogonal sign change that negates this generator and fixes every other generator in the complete ambient BFSS Clifford algebra. It induces a unital `*`-automorphism. Average these independent sign changes:

\[
\mathcal E_S=2^{-m}\sum_{\varepsilon\in\{\pm1\}^m}\alpha_\varepsilon,
\tag{9}
\]

where `m` is the number of omitted color generators in the chosen Majorana species. Each retained generator is fixed and each omitted generator is killed. Consequently

\[
(\mathcal E_S\otimes\operatorname{id}_{M_N})(M_{\rm full})=M_S,
\qquad
\|M_S\|\le\|M_{\rm full}\|<\sqrt{2N}.
\tag{10}
\]

The complete BFSS algebra has `16(N²−1)` real Majoranas, hence even dimension and a faithful finite-dimensional Clifford representation. Thus the sign changes used in (9) are represented by automorphisms of the actual ambient matrix algebra. The argument also works in the universal Clifford algebra. An isolated irreducible representation of an odd-dimensional Clifford algebra must not be used to justify individual sign changes: a reflection can exchange its two central characters. Averaging only the specified omitted signs need not project onto the algebra generated solely by `S`, because spectator species remain; its stated action on `M_full` is exact and is all that (10) requires.

## Tree lower bound

The desired linear bound for the squared norm, if true, cannot have a constant smaller than four. This already follows from trees and does not require a numerical search.

Let `T` be a finite rooted tree. In the occupation basis of the edge CAR, choose an initial configuration so that every edge permits the token to move from its parent to its child. For each vertex `v`, flip precisely the occupations along the unique root-to-`v` path and place the fundamental token at `v`; denote the resulting vector by `ξ_v`. These vectors are orthonormal. At `v`, each edge to a child still permits the outward move, and the edge to its parent permits the reverse move. Therefore their span is invariant under `B`, and the matrix of this restriction has the adjacency pattern of `T` with entries of modulus one. A recursive change of phases along the tree removes all edge signs. Hence

\[
\|B\|\ge\|A_T\|.
\tag{11}
\]

The reverse inequality was proved after (5), so equality holds for trees. Averaging sign changes of the Cartan generators sends `M_S` to `B`, giving `||M_S||≥||B||`.

For the complete rooted `d`-ary tree of depth `L≥2`, the maximum degree is `Δ=d+1`. The normalized vectors constant on each level form an invariant radial space on which the adjacency matrix is the path matrix with off-diagonal entries `√d`. Thus

\[
\|M_S\|^2\ge\|A_T\|^2
\ge4d\cos^2\!\left(\frac{\pi}{L+2}\right).
\tag{12}
\]

If `||M_S||²≤C(Δ+1)` held for all such trees, first letting `L→∞` and then `d→∞` in (12) would give `C≥4`. The same necessary constant applies to a proposed bound `CΔ`. Equation (12) is a lower constraint on an unproved sharper estimate, not a counterexample to its existence. This lower-constant statement ranges over abstract simple graphs; it does not assert that the entire tree family is realizable as distance-cutoff graphs in the fixed nine-dimensional BFSS background space.

## Verification

An independent checker verified the CAR normalization, block Schur estimate, Cartan coefficient, sign-averaging argument, odd-Clifford caveat, and tree-sector construction before this note was finalized. The full-rank representation estimate (8) is an established dependency; it is not rederived here.
