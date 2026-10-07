# Three-block inertia rounding

Two small collective inertia eigenvalues, separated from the third by a fixed gap, force the actual matrix tuple to lie near a regular three-block tuple. The required smallness is \(O(g/N)\), and the squared Hilbert–Schmidt displacement is at most \(3N\varepsilon\). Minimizing over the entire three-block locus supplies a true normal displacement. A separate uniform nearest-point argument makes this normal representation canonical on a fixed-width unordered tube.

This is a geometric statement about the original configuration space. It provides neither a complete adjoint frame on the three-block tube nor an IMS heat comparison on the whole region \(\lambda_3>g\). In particular, the shrinking-gap high branch would require an additional estimate.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [one-weak-inertia proof](one-weak-inertia-heat25.md) were read. The root suggested the cubic stationary first cut and the normality transfer mechanism; the author independently derived the estimates and the polar/logarithm proof of global three-block injectivity. The same existing focused reviewer independently checked both mechanisms and every numerical constant before this source was written. The [completed full-source review](three-block-inertia-rounding-review26.md) passes all 31 numbered displays, every untagged formula, and every proof and scope paragraph, including the general-block tube corollary. The root also read the complete three-block proof and independently checked the general-block extension. This records a full-source audit of shared development rather than discovery without prior knowledge of the construction.

## Statement

For a tuple \(X=(X_1,\ldots,X_9)\) of traceless Hermitian \(N\times N\) matrices, use the real Hilbert–Schmidt inner product and the norms

\[
\|X\|^2=\sum_I\operatorname{Tr}X_I^2,\qquad
L_XK=(i[K,X_I])_I,\qquad
\mathcal I_X=L_X^*L_X=\sum_I\operatorname{ad}_{X_I}^2,
\qquad
0\le\lambda_1(X)\le\lambda_2(X)\le\lambda_3(X)\le\cdots.
\tag{1}
\]

The eigenvalues in (1) are on the real traceless Hermitian color space. A commutant below includes the complex scalar identity. Let \(\mathcal R_3\) be the set of tuples admitting three nonzero mutually orthogonal commuting projectors whose sum is the identity. A regular three-block tuple has commutant exactly \(\mathbb CP_1\oplus\mathbb CP_2\oplus\mathbb CP_3\); its three blocks are irreducible and mutually inequivalent.

Suppose \(N\ge2\), \(g>0\), and

\[
\lambda_3(X)\ge g,\qquad
\lambda_2(X)\le\varepsilon,\qquad
0\le\varepsilon\le\frac{g}{2^{20}N}.
\tag{2}
\]

Then \(N\ge3\), and there is a nearest point \(B_3\) to \(X\) in the entire set \(\mathcal R_3\), with \(Y_3=X-B_3\), such that

\[
\boxed{
\begin{aligned}
\|Y_3\|^2&\le3N\varepsilon,\\
\lambda_3(B_3)&\ge
\left(1-\frac{\sqrt3}{512}\right)^2g>\frac g2,\\
\operatorname{Comm}(B_3)&=\mathbb CP_1\oplus\mathbb CP_2\oplus\mathbb CP_3,\\
P_jY_{3,I}P_j&=0,\qquad L_{B_3}^*Y_3=0.
\end{aligned}
}
\tag{3}
\]

The last line is true normality, including orbit directions, at the final three-block base.

There is also a rank-independent canonical tube. For any \(G>0\), let \(\Gamma_{3,G}=\{B\in\mathcal R_3:\lambda_3(B)>G\}\), and use the disjoint union of the physical normal bundles of its unordered-rank components. The map

\[
(B,Y)\longmapsto B+Y,\qquad
B\in\Gamma_{3,G},\quad
Y\in N_B\Gamma_{3,G},\quad
\|Y\|<\frac{\sqrt G}{100}
\tag{4}
\]

is smooth, globally injective, and a local diffeomorphism. Its image \(\mathcal U_{3,G}\) is open. On this image \(B\) is the unique nearest point in all of \(\mathcal R_3\), and \(B(X),Y(X)\) are smooth and gauge-equivariant. With \(G=g/2\), (2) lies strictly inside this tube.

## Cubic stationary cut

Let \(S\) be the actual two-dimensional real spectral subspace of \(\mathcal I_X\) for its two lowest eigenvalues. The third-eigenvalue gap in (2) separates it from its orthogonal complement. Every \(u\in S\) obeys \(\|L_Xu\|^2\le\varepsilon\|u\|_{\mathrm{HS}}^2\). Choose \(t\) on the unit circle in \(S\) maximizing \(\operatorname{Tr}t^3\), and let \(u\) be a unit vector in \(S\) orthogonal to \(t\). Put

\[
a=\operatorname{Tr}t^3\ge0,\quad
M=\|t\|_{\mathrm{op}},\quad
q=t^2-at-I/N,\quad
\Delta=\sqrt{a^2+4/N},\quad
r=\varepsilon/g.
\tag{5}
\]

Stationarity gives \(\operatorname{Tr}t^2u=0\). Hence \(q\) is orthogonal to \(I\) and to all of \(S\). Since \(|a|\le M\), the commutator product rule gives

\[
g\|q\|_{\mathrm{HS}}^2
\le\|L_Xq\|^2,\qquad
\|L_Xq\|
\le\|L_X(t^2)\|+|a|\|L_Xt\|
\le3M\sqrt\varepsilon,
\qquad
\|q\|_{\mathrm{HS}}\le3M\sqrt r.
\tag{6}
\]

The maximizing vector need not itself be an inertia eigenvector. Equation (6) uses only its membership in the actual slow spectral plane.

If \(M\ge2\Delta\), evaluating the scalar residual at an eigenvalue of \(t\) with absolute value \(M\) gives \(\|q\|_{\mathrm{HS}}\ge M^2-\Delta M-\Delta^2/4\ge7M^2/16\). Together with (6), this implies \(M\le(48/7)\sqrt r\). But \(M\ge2\Delta\ge4/\sqrt N\), forcing \(r\ge49/(144N)\), contrary to (2). Thus \(M<2\Delta\).

The two roots of \(z^2-az-1/N\) are separated by \(\Delta\). Every eigenvalue of \(t\) lies within

\[
d_0=12\sqrt r
\tag{7}
\]

of one of them: the distance to the nearer root is at most \(2|q(z)|/\Delta\), and (6) bounds the residual by \(6\Delta\sqrt r\). The assumption (2) implies \(d_0<\Delta/4\) and \(Nd_0^2<1\). Both root intervals contain eigenvalues. Otherwise all eigenvalues would lie in one interval of width \(2d_0\), whose variance, together with \(\operatorname{Tr}t=0\), would give \(1=\operatorname{Tr}t^2\le Nd_0^2<1\).

Let \(P,Q\) be the two nonzero cluster projectors. The gap between opposite-cluster eigenvalues of \(t\) is at least \(\Delta/2\). In a basis diagonalizing \(t\), its commutator energy therefore gives

\[
\left\|X-(PXP+QXQ)\right\|^2
\le\frac4{\Delta^2}\|L_Xt\|^2
\le\frac{4\varepsilon}{\Delta^2}
\le N\varepsilon.
\tag{8}
\]

Here and below, block projection acts on every tuple component.

## Nearest two-block base

Let \(\mathcal R_2\) be the entire reducible locus. A nearest tuple \(B\in\mathcal R_2\) exists by minimizing over the finite union of compact proper Grassmannians and taking the orthogonal block projection for each projector. Set \(Y=X-B\) and \(\rho=\|Y\|\). Equation (8) and \(\|L_Y\|\le2\rho\) imply

\[
\rho^2\le N\varepsilon,\qquad
G_B:=\lambda_3(B)
\ge(\sqrt g-2\rho)^2
\ge\left(\frac{511}{512}\right)^2g>\frac g2.
\tag{9}
\]

The traceless commutant of \(B\) has dimension at least one and at most two. If it has dimension two, its full complex commutant is a finite-dimensional unital \(*\)-algebra of dimension three, hence \(\mathbb C^3\). This already gives a three-block competitor with the stronger displacement bound \(N\varepsilon\).

Otherwise the full commutant is \(\mathbb CP\oplus\mathbb CQ\), so \(B\) is a regular two-block tuple. The minimizing block projection gives \(Y\) cross-block, and variation of the minimizing orbit gives

\[
\sum_I[B_I,Y_I]=0.
\tag{10}
\]

In particular, the first nearest-point construction supplies exactly the normality needed in the next estimate.

Split real Hermitian color matrices as block diagonal plus cross-block. The restriction of \(\mathcal I_B\) to cross-block matrices is the realification of a complex-linear self-adjoint operator on \(\operatorname{Hom}(Q,P)\). Every cross eigenvalue consequently has even real multiplicity. Since there is also one relative-scalar zero mode, no cross eigenvalue can be below \(G_B=\lambda_3(B)\). Thus

\[
\|L_Bc\|^2\ge G_B\|c\|_{\mathrm{HS}}^2
\quad\text{for every cross-block Hermitian }c.
\tag{11}
\]

This spectral-index argument is necessary: a bare perturbation bound would only transfer the small second eigenvalue with a loss of order \(N\varepsilon\).

## Normality transfer

The following estimate retains the small eigenvalue scale. Let \(u=d+c\), with \(d\) block diagonal and \(c\) cross-block. Write \(E_B(v)=\sum_I\|[B_I,v]\|_{\mathrm{HS}}^2\), and similarly for \(E_X,E_Y\). Block parity gives the exact expansion

\[
\begin{aligned}
E_X(u)
={}&E_B(d)+E_B(c)+E_Y(d)+E_Y(c)\\
&+2\operatorname{Re}\sum_I
\langle[B_I,d],[Y_I,c]\rangle_{\mathrm{HS}}
+2\operatorname{Re}\sum_I
\langle[B_I,c],[Y_I,d]\rangle_{\mathrm{HS}}.
\end{aligned}
\tag{12}
\]

The two real mixed sums are equal. Indeed \(\operatorname{ad}_{B_I}\) and \(\operatorname{ad}_{Y_I}\) are self-adjoint on complex Hilbert–Schmidt space, while (10) and the Jacobi identity give \(\sum_I\operatorname{ad}_{B_I}\operatorname{ad}_{Y_I} =\sum_I\operatorname{ad}_{Y_I}\operatorname{ad}_{B_I}\). Moreover the absolute value of the first mixed sum is at most \(2\rho\sqrt{E_B(d)}\|c\|_{\mathrm{HS}}\). Discarding the nonnegative \(E_Y\) terms in (12), applying (11), and completing the scalar square proves

\[
\boxed{
E_X(d+c)
\ge\left(1-\frac{32\rho^2}{G_B}\right)E_B(d)
+\frac{G_B}{2}\|c\|_{\mathrm{HS}}^2.
}
\tag{13}
\]

For \(u\in S\), the diagonal projection is injective, because \(\|c\|^2\le(2\varepsilon/G_B)\|u\|^2<\|u\|^2\). Its two-dimensional image satisfies

\[
\frac{E_B(d)}{\|d\|_{\mathrm{HS}}^2}
\le
\frac{\varepsilon}
{(1-32\rho^2/G_B)(1-2\varepsilon/G_B)}
\le2\varepsilon.
\tag{14}
\]

For the last inequality, (2) and (9) give \(32\rho^2/G_B\le1/16384\) and \(2\varepsilon/G_B\le1/2^{19}\). The min–max principle on the diagonal color space yields \(\lambda_2(B)\le2\varepsilon<G_B\). If \(N=2\), that diagonal traceless space has dimension one, contradicting the injective two-dimensional image just obtained. Thus (2) is impossible at \(N=2\).

For the regular two-block case, the second eigenvalue is positive, simple, and belongs to the traceless color space of one child of size \(n\ge2\). It cannot be a cross eigenvalue by (11); it cannot have multiplicity two below \(G_B\), because the relative scalar is already a zero mode. The next eigenvalue of that child is at least \(G_B\). Therefore the child's first two inertia eigenvalues obey

\[
\lambda_1^{\mathrm{child}}\le2\varepsilon,\qquad
\lambda_2^{\mathrm{child}}\ge G_B,\qquad
2\varepsilon
\le\frac14\,\frac{G_B}{65536n}.
\tag{15}
\]

Subtracting the child center does not change these commutators.

## Three-block normal endpoint

Apply the spectral rounding lemma (3)–(7) of the one-weak-inertia proof to the child in (15). It produces a split of that child with squared displacement at most \(n\lambda_1^{\mathrm{child}}\le2n\varepsilon\). Let \(C\) be the resulting three-block tuple in the original ambient coordinates. This second displacement is inside one original child, so it is orthogonal to the first displacement \(Y\). Hence

\[
\operatorname{dist}(X,\mathcal R_3)^2
\le\|X-C\|^2
\le\rho^2+2n\varepsilon
\le3N\varepsilon.
\tag{16}
\]

If the earlier nearest tuple already had commutant \(\mathbb C^3\), use that tuple directly in (16). If \(\varepsilon=0\), the assumptions already force the original commutant to be \(\mathbb C^3\), and the displacement is zero.

The successively constructed \(C\) is only a competitor. Its final displacement need not be normal to every three-block orbit direction. To obtain that necessary conclusion, minimize again, now over all of \(\mathcal R_3\). The minimum exists: for each of finitely many positive rank triples summing to \(N\), the space of orthogonal three-projector flags is compact, and the closest tuple for a fixed flag is the orthogonal block projection of \(X\).

Let \(B_3\) be such a minimizer. Equation (16) and singular-value perturbation give

\[
\sqrt{\lambda_3(B_3)}
\ge\sqrt g-2\|X-B_3\|
\ge\left(1-\frac{\sqrt3}{512}\right)\sqrt g.
\tag{17}
\]

The flag supplies at least two traceless commuting scalars; (17) permits no third zero mode. The commutant is consequently exactly \(\mathbb C^3\). Orthogonal block projection and stationarity under conjugation give the final two normality identities in (3). This proves the rounding assertion including its true normal endpoint.

## Projector alignment

For the tube assertion, fix any regular three-block \(B\) with \(\lambda_3(B)\ge G>0\), and a true normal vector \(Y\), with \(\rho=\|Y\|<\sqrt G/100\). The competitor \(B'=B\) is trivial, so take \(B'\in\mathcal R_3\) with \(B'\ne B\), and write \(D=B'-B\), \(d_1=\|D\|>0\). First suppose \(d_1\le2\rho\). Singular-value perturbation shows \(\lambda_3(B')>0\). Thus \(B'\) is also regular three-block; let \(P'_1,P'_2,P'_3\) be its three minimal commutant projectors.

Conditional expectation onto the commutant of \(B\) has the form \(A_i=\mathbb E_B(P'_i)=\sum_{j=1}^3a_{ij}P_j\), with \(a_{ij}\in[0,1]\) and \(\sum_i a_{ij}=1\). Write \(e_i=\|P'_i-A_i\|_{\mathrm{HS}}\). The gap and the identity \([B_I,P'_i]=-[D_I,P'_i]\) give

\[
e_i^2\le\frac1G\sum_I\|[D_I,P'_i]\|_{\mathrm{HS}}^2,\qquad
\sum_{i=1}^3e_i^2
\le\frac{2d_1^2}{G}.
\tag{18}
\]

The last inequality uses \(\sum_i\|[D_I,P'_i]\|_{\mathrm{HS}}^2 =2\|D_I-\sum_iP'_iD_IP'_i\|_{\mathrm{HS}}^2\). Individually \(e_i^2\le d_1^2/G\), since the Hilbert–Schmidt operator norm of \(\operatorname{ad}_{P'_i}\) is one.

Round each \(a_{ij}\) at \(1/2\), forming a projection \(Q_i\in\operatorname{Comm}(B)\). If \(p_j=\operatorname{rank}P_j\), then

\[
\|P'_i-Q_i\|_{\mathrm{HS}}^2
=\sum_jp_j\min(a_{ij},1-a_{ij})
\le2\sum_jp_ja_{ij}(1-a_{ij})
=2e_i^2.
\tag{19}
\]

No coefficient equals \(1/2\), because that would give \(e_i^2\ge1/4\), contrary to \(d_1\le2\rho\). The coefficient sum over \(i\) implies that the \(Q_i\) are pairwise orthogonal. Each \(Q_i\) is nonzero: otherwise (19) would contradict \(\operatorname{rank}P'_i\ge1\). There are three nonzero orthogonal projections in \(\mathbb C^3\), so they are its three minimal projectors in some order. Relabel \(P'_i\) by that permutation, so \(Q_i=P_i\). Since (19) is less than one, \(P'_i\) and \(P_i\) have the same rank.

Define the simultaneous intertwiner and its polar unitary by

\[
M=\sum_iP'_iP_i,\quad
\delta=\|M-I\|_{\mathrm{op}},\quad
A=M^*M,\quad
U=MA^{-1/2}.
\tag{20}
\]

The relations \(P'_iM=MP_i\) show that \(UP_iU^*=P'_i\). Also \(A=\sum_iP_iP'_iP_i\le I\), so \(M\) is a contraction. Orthogonality of its right columns and (18)–(19) give

\[
\begin{aligned}
\|M-I\|_{\mathrm{HS}}^2
&=\frac12\sum_i\|P'_i-P_i\|_{\mathrm{HS}}^2
\le\sum_i e_i^2\le\frac{2d_1^2}{G},\\
\delta&\le\frac{\sqrt2\,d_1}{\sqrt G}<0.03,\qquad
\|U-I\|_{\mathrm{op}}\le2\delta.
\end{aligned}
\tag{21}
\]

The last estimate follows because every singular value of \(M\) lies in \([1-\delta,1]\), hence \(\|U-M\|_{\mathrm{op}}\le\delta\).

## Uniform conjugation remainder

The following commutator estimates avoid dependence on the size of the base matrices. For an operator \(T\), write \(\|[B,T]\|^2=\sum_I\|[B_I,T]\|_{\mathrm{HS}}^2\). Since the summands \([B_I,P'_i]P_i\) have orthogonal right columns, (18) before division by \(G\) implies

\[
\|[B,M]\|^2
=\sum_{I,i}\|[B_I,P'_i]P_i\|_{\mathrm{HS}}^2
\le2d_1^2.
\tag{22}
\]

For a positive matrix \(A\ge aI\), the spectral divided-difference formula gives \(\|[B,A^{-1/2}]\|\le\frac12a^{-3/2}\|[B,A]\|\). Apply this with \(a=(1-\delta)^2\) and use \(\|[B,A]\|\le2\|M\|_{\mathrm{op}}\|[B,M]\|\). The product rule for \(U=MA^{-1/2}\) gives

\[
\|[B,U]\|
\le\sqrt2\,d_1\left[(1-\delta)^{-1}+(1-\delta)^{-3}\right]
<3.01d_1.
\tag{23}
\]

Let \(K=-i\log U\) be its small Hermitian principal logarithm, so \(U=e^{iK}\). The phase-angle formula and \(\delta<0.03\) give
\[
k:=\|K\|_{\mathrm{op}}
\le2\arcsin\delta
\le\frac{3d_1}{\sqrt G}.
\]
The norm-convergent power series for \(\log(I+(U-I))\), with the commutator product rule in each term, also gives

\[
\|[B,K]\|
\le\frac{\|[B,U]\|}{1-\|U-I\|_{\mathrm{op}}}
<4d_1.
\tag{24}
\]

No requirement that \(K\) be cross-block is used. A scalar part may be subtracted if an \(SU(N)\) representative is wanted; its conjugation and commutators are unchanged.

Set \(H=U^*B'U-B\), which is block diagonal in the original flag, and \(v=i[K,B]\). Then \(\|H\|\le d_1+\|[B,U]\|<5d_1\) and \(\|v\|<4d_1\). The integral remainder of conjugation, using the first commutator with \(B\) rather than \(\|B\|_{\mathrm{op}}\), gives

\[
\begin{aligned}
D&=H+v+\mathcal E,\\
\|\mathcal E\|
&\le k\|v\|+2k\|H\|
\le\frac{42d_1^2}{\sqrt G}.
\end{aligned}
\tag{25}
\]

True normality of \(Y\) annihilates every block-diagonal \(H\) and every orbit derivative \(v=i[K,B]\), including a \(K\) with a diagonal component. Thus (25) yields

\[
\boxed{
\begin{aligned}
|\langle Y,D\rangle|
&\le\frac{42\rho}{\sqrt G}d_1^2,\\
\|B+Y-B'\|^2
&\ge\rho^2+
\left(1-\frac{84\rho}{\sqrt G}\right)d_1^2.
\end{aligned}
}
\tag{26}
\]

The coefficient is positive for \(\rho<\sqrt G/100\). If \(d_1>2\rho\), the triangle lower bound gives \(\|B+Y-B'\|\ge d_1-\rho>\rho\). Together these prove that \(B\) is the unique nearest point in all of \(\mathcal R_3\), including competitors of other rank triples.

## Canonical normal tube

For completeness, each unordered-rank component of \(\Gamma_{3,G}\) is an embedded smooth submanifold, and the unordered ranks are locally constant. The local model consists of arbitrary block-diagonal tuple variations and conjugation of the flag. Its tangent space is

\[
T_B\Gamma_{3,G}
=\{\text{block-diagonal tuple variations}\}
\mathbin{\oplus}
\{L_BK:K\text{ cross-block}\}.
\tag{27}
\]

The two displayed summands are orthogonal, and the gap makes \(L_B\) injective on the cross-block color space. The usual finite-dimensional constant-rank chart therefore gives a local branch. Equations (18)–(24), applied to every sufficiently close \(\mathcal R_3\) tuple, force its flag into this same local chart; they exclude additional nearby branches or changed unordered ranks. Hence this local model describes the full nearby set.

Equation (26) also supplies a shape bound without an operator-norm cap. For a curve \(B(t)\) in the regular branch with \(B(0)=B\), differentiate the first line of (26) to second order. Since \(\langle Y,B(t)-B\rangle =\tfrac12t^2\langle Y,\mathrm{II}_B(\dot B(0),\dot B(0))\rangle+o(t^2)\), one obtains

\[
\|S_Y\|\le\frac{84\|Y\|}{\sqrt G}<0.84.
\tag{28}
\]

The estimate extends to \(Y=0\) by continuity. The differential of the normal map has the standard tangent factor \(I-S_Y\) and an invertible normal block, so (28) makes it a local diffeomorphism. Global nearest-point uniqueness from (26) makes the map in (4) injective. Its image is open, and its smooth local inverses agree. Conjugation preserves the metric, the inertia spectrum, and \(\mathcal R_3\), so uniqueness proves gauge equivariance of \(B(X)\) and \(Y(X)\). The argument requires no globally ordered choice of the three minimal projectors.

Finally, for the nearest endpoint of (3) and \(G=g/2\),

\[
\frac{\|Y_3\|}{\sqrt G}
\le\frac{\sqrt6}{1024}<\frac1{100},\qquad
\lambda_3(B_3)>G,\qquad
\|S_{Y_3}\|\le\frac{84\sqrt6}{1024}<\frac14.
\tag{29}
\]

Consequently the actual spectral band has the strict inclusion

\[
\boxed{
\{X:\lambda_3(X)\ge g,\ \lambda_2(X)\le g/(2^{20}N)\}
\subset\mathcal U_{3,g/2}.
}
\tag{30}
\]

All assertions are pointwise statements about the original tuple and its actual nearest normal decomposition. No frozen base substitutes for \(X\), and no Gibbs support assertion enters.

## General block count

The tube argument has a corollary for every \(2\le k\le N\), with the same constants. Define \(\mathcal R_k\) to be the set of tuples admitting \(k\) nonzero mutually orthogonal commuting projectors whose sum is the identity, and put \(\Gamma_{k,G}=\{B\in\mathcal R_k:\lambda_k(B)>G\}\). This definition of \(\mathcal R_k\) is not replaced by a condition on the dimension of the commutant. For example, a noncommutative commutant of complex dimension at least \(k\) need not contain \(k\) nonzero orthogonal projectors.

Use the disjoint union of the physical normal bundles of the unordered-rank components of \(\Gamma_{k,G}\). Then

\[
\boxed{
\begin{gathered}
(B,Y)\longmapsto B+Y,\qquad
B\in\Gamma_{k,G},\quad Y\in N_B\Gamma_{k,G},\quad
\|Y\|<\sqrt G/100,\\
\text{is a smooth, globally injective local diffeomorphism},\\
B\text{ is the unique nearest point to }B+Y\text{ in }\mathcal R_k,
\qquad
\|S_Y\|\le84\|Y\|/\sqrt G.
\end{gathered}
}
\tag{31}
\]

Its image is open, and its inverse base and normal maps are smooth and gauge-equivariant. The constants are independent of both \(k\) and \(N\).

To verify this, the \(k\) commuting orthogonal projectors at any \(B\in\Gamma_{k,G}\) span a \(k\)-dimensional commutative subalgebra, while \(\lambda_k(B)>0\) bounds the entire complex commutant dimension by \(k\). Equality follows, so the commutant is exactly \(\mathbb C^k\). A competitor \(B'\in\mathcal R_k\) with \(d_1\le2\rho\) again satisfies \(\lambda_k(B')>0\) and therefore has the same conclusion. Conditional expectation and the aggregate identity in (18) give \(\sum_{i=1}^k e_i^2\le2d_1^2/G\), without a factor \(k\). Rounding the coefficient matrix gives \(k\) nonzero pairwise orthogonal projections in \(\mathbb C^k\), hence a permutation of its \(k\) minimal projectors.

Now \(M=\sum_{i=1}^kP'_iP_i\) obeys exactly (21)–(22): both are sums over orthogonal right columns, and their bounds use the same aggregate identity. The polar, logarithm, remainder, and nearest-point estimates (23)–(26) therefore retain all constants. The local flag chart and the shape argument (27)–(28) also apply componentwise with \(k\) blocks. This proves (31). It supplies no spectral rounding implication for \(k>3\) and no kinetic or heat comparison.

## Scope

The theorem supplies three-block spectral rounding at the \(N^{-1}\) threshold, a complete normality transfer estimate, and a global unordered three-block tube with explicit gap, distance, injectivity, and shape bounds. Its nearest-point tube argument also gives (31) for arbitrary block count, without an additional rounding assertion. It does not construct a complete covariant charge-absorption frame on these tubes, bound its normalization derivatives, or control the full kinetic form after such an absorption.

It also does not supply the high branch needed to cover the whole region \(\lambda_3>g\): a direct use of the preceding one-weak heat theorem at a shrinking second-eigenvalue threshold has additional costs that have not been bounded here. Thus no new full \(\lambda_3\)-region heat comparison, unrestricted adjoint heat ratio, mass-uniform estimate, or rank, regulator-removal, or low-temperature limit is claimed.
