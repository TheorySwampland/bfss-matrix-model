# SU(4) triple upper route

Date: 2026-10-12. Status: exact reformulation and limited checks; the proposed triple inequality is not proved here. This auxiliary route was stopped after the parent four-frame task obtained a direct argument through the normalized $\mathfrak{so}(6)$ trace identity. The research unit [ENTRY.md](../ENTRY.md) was read in full.

## Candidate

Let $A,B,Z$ be traceless Hermitian matrices with

$$
\|A\|_{\rm HS}=\|B\|_{\rm HS}=\|Z\|_{\rm HS}=1,
\qquad \langle A,B\rangle=0,
\qquad s=\langle Z,A\rangle^2+\langle Z,B\rangle^2.
$$

Write $c_{XY}=\|[X,Y]\|_{\rm HS}^2$. The proposed inequality is

$$
\boxed{\qquad c_{ZA}+c_{ZB}-\frac12c_{AB}\le3-2s.\qquad}
\tag{1}
$$

The intended application is $4\times4$, although the expression makes sense in every dimension. No assertion of dimension-independent validity is made.

## Commuting-pair application

Suppose $D_1,D_2$ are an orthonormal commuting pair of traceless Hermitian $4\times4$ matrices, and $A,B$ complete them to an orthonormal four-frame. Simultaneously diagonalize $D_1,D_2$ and choose a unit diagonal $Z$ orthogonal to them. Then $(D_1,D_2,Z)$ is an orthonormal basis of the traceless diagonal space.

The diagonal parts of $A,B$ are respectively $\langle Z,A\rangle Z$ and $\langle Z,B\rangle Z$. Completeness of the diagonal basis gives

$$
\sum_{D\in\{D_1,D_2,Z\}}\|[D,X]\|_{\rm HS}^2
=2\bigl(\|X\|_{\rm HS}^2-\|\operatorname{diag}X\|_{\rm HS}^2\bigr).
$$

Consequently, if

$$
E_{\rm cross}=c_{D_1A}+c_{D_1B}+c_{D_2A}+c_{D_2B},
$$

then

$$
E_{\rm cross}=4-2s-c_{ZA}-c_{ZB}.
\tag{2}
$$

Thus (1) would give

$$
2E_{\rm cross}+c_{AB}\ge2,
$$

which is the desired coefficient-two four-frame estimate on this commuting-pair subclass. This application only needs (1) when the diagonal parts of $A,B$ are parallel to $Z$; the unrestricted triple candidate is stronger.

## Exact deficit form

Define the deficit in the sharp Hermitian commutator bound by

$$
d(X,Y)=2\bigl(\|X\|_{\rm HS}^2\|Y\|_{\rm HS}^2-\langle X,Y\rangle^2\bigr)-c_{XY}\ge0.
$$

The nonnegativity follows by subtracting the component of $Y$ parallel to $X$, diagonalizing $X$, and using $(x_i-x_j)^2\le2\sum_kx_k^2$.

Under the normalization above,

$$
d(Z,A)+d(Z,B)=4-2s-c_{ZA}-c_{ZB},
\qquad d(A,B)=2-c_{AB}.
$$

Therefore (1) is exactly equivalent to

$$
\boxed{\qquad d(A,B)\le2\bigl(d(Z,A)+d(Z,B)\bigr).\qquad}
\tag{3}
$$

This is a proposed quantitative stability statement for the sharp commutator inequality, rather than a consequence of the individual inequalities $d\ge0$.

## Operator form

On the real Hilbert space of traceless Hermitian matrices, set

$$
K_{A,B}X=[A,[A,X]]+[B,[B,X]]
+2\langle A,X\rangle A+2\langle B,X\rangle B.
$$

It is self-adjoint, and (1) for every unit $Z$ is equivalent to

$$
\lambda_{\max}(K_{A,B})\le3+\frac12c_{AB}.
\tag{4}
$$

Alternatively, for fixed $Z$, the operator

$$
L_ZX=[Z,[Z,X]]+2\langle Z,X\rangle Z
$$

has eigenvalue $2$ along $Z$, eigenvalue $0$ on diagonal directions orthogonal to $Z$, and a repeated eigenvalue $(z_i-z_j)^2$ on each real off-diagonal root plane. The candidate becomes

$$
\operatorname{Tr}_{\operatorname{span}\{A,B\}}L_Z-\frac12c_{AB}\le3.
$$

The commutator term is essential: the largest two eigenvalues of $L_Z$ alone can sum to four.

## Established case and limitation

If $A,B,Z$ all lie in one embedded traceless Hermitian $2\times2$ block, the Pauli identity gives

$$
c_{ZA}=2\bigl(1-\langle Z,A\rangle^2\bigr),\qquad
c_{ZB}=2\bigl(1-\langle Z,B\rangle^2\bigr),\qquad c_{AB}=2.
$$

Thus (1) is an equality for every such triple, including nonzero $s$. If merely $Z\in\operatorname{span}\{A,B\}$, then $s=1$ and $c_{ZA}+c_{ZB}=c_{AB}$, so (1) reduces to the proved bound $c_{AB}\le2$.

A focused optimization of (4), using three perturbed Pauli-pair starts and retaining the orthonormality constraints, returned residuals compatible with zero. This is only a diagnostic and supplies no global certificate. No broad four-frame scan was performed.

One tempting relaxation replaces the decomposable bivector $A\wedge B$ by an arbitrary unit bivector. The resulting exterior-space operator need not be positive semidefinite. At $Z=\operatorname{diag}(1,-1,0,0)/\sqrt2$, its diagonal entry on $Z\wedge X_{12}$ vanishes, but its commutator term couples this bivector to $X_{13}\wedge X_{23}$, where $X_{ij}=(E_{ij}+E_{ji})/\sqrt2$. Indeed, $[Z,X_{12}]=E_{12}-E_{21}$ and $[X_{13},X_{23}]=(E_{12}-E_{21})/2$. A positive semidefinite matrix cannot have a nonzero entry in a row with zero diagonal. Therefore the exterior relaxation loses a necessary decomposability constraint and does not prove (1).

The unresolved point is precisely (3), or equivalently (4), outside the established cases. This note must not be cited as a proof of the triple inequality.
