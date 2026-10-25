# Gap-free row-frame section

The common-support commutator-fiber quotient has explicit rational representatives on only \(r+1\) row-frame charts. Each representative map uses
\[
k=2nr+d(s-1)
\]
real variables and has a single common real denominator, with every numerator and the denominator of degree at most
\[
\boxed{D_s=\frac{s(s-1)}2+4r+3.}
\tag{1}
\]
Here \(s\le n\) is the number of distinct eigenvalues in the maximal-spectrum reconstruction. No lower bound on a spectral gap or a chart denominator is assumed. The maps represent actual quotient orbits and preserve any imposed operator-norm bound on the actual tuples.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new construction for the row-frame reconstruction in [Hermitian commutator fiber dimension](hermitian-commutator-fiber-dimension.md). It supplies the rational degree and chart count needed by a separate quantitative entropy argument; it does not itself bound covering numbers.

## Setup

Assume \(0<r<n\), let
\[
W=\operatorname{span}(e_{n-r+1},\ldots,e_n),
\qquad
E=\begin{pmatrix}0\\I_r\end{pmatrix}\in\mathbb C^{n\times r},
\tag{2}
\]
and write the fixed curvature as \(F_{ij}=E f_{ij}E^\dagger\), with \(f_{ij}\) skew-Hermitian. The same construction applies when a scalar multiple of \(I_n\) is subtracted from each curvature component to take its tracefree part.

The row-frame parameter is
\[
V\in\mathbb C^{r\times n},
\qquad VV^\dagger=I_r,
\qquad T=V^\dagger.
\tag{3}
\]
Thus \(T^\dagger T=I_r\). We construct \(U(V)\in SU(n)\) whose last \(r\) rows are precisely \(V\), equivalently
\[
E^\dagger U(V)=V.
\tag{4}
\]
Two such special-unitary completions differ on the left by
\[
H=SU(W^\perp)
=\{\operatorname{diag}(h,I_r):h\in SU(n-r)\}.
\tag{5}
\]

Choose once and for all \(r+1\) distinct unit complex numbers
\[
\mathcal Z_r=\{\zeta\in\mathbb C:\zeta^{r+1}=1\}.
\tag{6}
\]
For each \(\zeta\in\mathcal Z_r\), define
\[
C_\zeta=I_r-\bar\zeta VE,
\qquad q_\zeta=\det C_\zeta,
\qquad \mathcal O_\zeta=\{V:q_\zeta\ne0\}.
\tag{7}
\]
These charts cover every row frame. Indeed, \(p(z)=\det(I_r-zVE)\) has degree at most \(r\) and constant coefficient \(1\), so it cannot vanish at all \(r+1\) distinct points \(z=\bar\zeta\).

## Rational unitary completion

Fix a chart and suppress the subscript \(\zeta\). Put
\[
T'=\zeta T,\qquad
L=E-T',\qquad
C=I_r-T'^\dagger E=I_r-\bar\zeta VE,
\tag{8}
\]
and define
\[
Q_0=I_n-LC^{-1}L^\dagger.
\tag{9}
\]
All entries in (9) are rational functions of the \(2nr\) real coordinates of \(V\). We verify directly that \(Q_0\) is unitary and sends \(E\) to \(T'\).

First,
\[
L^\dagger E=I_r-T'^\dagger E=C,
\]
so
\[
Q_0E=E-LC^{-1}C=E-L=T'.
\tag{10}
\]
Since both \(E\) and \(T'\) have orthonormal columns,
\[
L^\dagger L
=2I_r-E^\dagger T'-T'^\dagger E
=C+C^\dagger.
\tag{11}
\]
Expanding \(Q_0^\dagger Q_0\) gives
\[
\begin{aligned}
Q_0^\dagger Q_0
&=I_n+
L\left[-C^{-1}-C^{-\dagger}
+C^{-\dagger}(C+C^\dagger)C^{-1}\right]L^\dagger\\
&=I_n.
\end{aligned}
\tag{12}
\]
The bracket vanishes because
\[
C^{-\dagger}(C+C^\dagger)C^{-1}
=C^{-\dagger}+C^{-1}.
\]
Thus no positivity or lower singular-value estimate for \(C\) is required.

Set
\[
J_\zeta=\operatorname{diag}(I_{n-r},\bar\zeta I_r),
\qquad
Q=Q_0J_\zeta,
\qquad
U_0=Q^\dagger.
\tag{13}
\]
Then
\[
QE=\bar\zeta Q_0E
=\bar\zeta T'=T,
\qquad
E^\dagger U_0=V.
\tag{14}
\]
Consequently \(U_0\) is a unitary completion with the prescribed last rows.

## Special-unitary correction

The determinant can be computed without expanding an \(n\times n\) determinant. The identity \(\det(I-AB)=\det(I-BA)\), together with (11), yields
\[
\begin{aligned}
\det Q_0
&=\det(I_r-C^{-1}L^\dagger L)\\
&=\det(-C^{-1}C^\dagger)
=(-1)^r\frac{\bar q}{q}.
\end{aligned}
\tag{15}
\]
It follows that
\[
\delta:=\det Q
=(-1)^r\bar\zeta^{\,r}\frac{\bar q}{q}
=(\det U_0)^{-1}.
\tag{16}
\]
Since \(q\ne0\), the scalar \(\delta\) has modulus one. Let
\[
D_\delta=\operatorname{diag}(\delta,1,\ldots,1),
\qquad
U=D_\delta U_0.
\tag{17}
\]
The first row is outside the prescribed last \(r\) rows because \(r<n\). Therefore
\[
\boxed{
U\in SU(n),
\qquad E^\dagger U=V.
}
\tag{18}
\]
This correction changes no prescribed row and introduces no new parameter.

## Common denominator and degree

Throughout this section, degree means total polynomial degree in the \(2nr\) real coordinates of \(V\). Complex conjugation preserves this degree.

Each entry of \(C\) and \(L\) has degree at most one, while
\[
\deg q\le r,
\qquad
\deg\operatorname{adj}(C)\le r-1.
\tag{19}
\]
For \(r=1\), the adjugate is the constant \(1\), as usual. Hence
\[
Q_0=\frac{P}{q},
\qquad
P=qI_n-L\operatorname{adj}(C)L^\dagger,
\qquad
\deg P_{ab}\le r+1.
\tag{20}
\]
It follows that \(U_0=J_\zeta^\dagger P^\dagger/\bar q\). The correction (16) cancels the \(\bar q\) in the first row:
\[
U_{1b}=(-1)^r\bar\zeta^{\,r}
\frac{(J_\zeta^\dagger P^\dagger)_{1b}}{q},
\qquad
U_{ab}=
\frac{(J_\zeta^\dagger P^\dagger)_{ab}}{\bar q}
\quad(a>1).
\tag{21}
\]
Thus the entire matrix can be written
\[
\boxed{
U(V)=\frac{\mathsf P(V)}{a(V)},
\qquad
a=q\bar q\in\mathbb R,
\qquad
\deg a\le2r,
\qquad
\deg\mathsf P_{ab}\le2r+1.
}
\tag{22}
\]
On the chart, \(a>0\). The coefficients in \(\mathsf P\) may depend on the fixed phase \(\zeta\); no estimate on their size is needed for the degree statement.

## Rational matrix reconstruction

Fix a maximal-spectrum direction \(t\), an ordered multiplicity pattern
\[
m_1+\cdots+m_s=n,
\tag{23}
\]
and the corresponding fixed coordinate projections \(E_\alpha\). The spectral reconstruction has scalar parameters \(\mu_{i\alpha}\) satisfying
\[
\sum_{\alpha=1}^s m_\alpha\mu_{i\alpha}=0
\quad(1\le i\le d).
\tag{24}
\]
Eliminate \(\mu_{is}\) linearly:
\[
\mu_{is}=-m_s^{-1}
\sum_{\alpha=1}^{s-1}m_\alpha\mu_{i\alpha}.
\tag{25}
\]
There remain \(d(s-1)\) independent real scalar variables. Define
\[
\lambda_\alpha=\sum_i t_i\mu_{i\alpha},
\qquad
\ell_i(t)=\sum_jt_jf_{ji},
\qquad
\Delta(\mu)=\prod_{\alpha<\beta}(\lambda_\alpha-\lambda_\beta),
\qquad
p=\frac{s(s-1)}2.
\tag{26}
\]
The admissible stratum has distinct \(\lambda_\alpha\), so \(\Delta\ne0\). When \(s=1\), the empty product is \(1\).

The matrix in the spectral basis is
\[
\widehat B_i=
\sum_\alpha\mu_{i\alpha}E_\alpha+
\sum_{\alpha\ne\beta}
\frac{E_\alpha V^\dagger\ell_i(t)VE_\beta}
{\lambda_\alpha-\lambda_\beta}.
\tag{27}
\]
The numerator \(V^\dagger\ell_i(t)V\) has degree two in the real entries of \(V\). Each denominator in the second sum divides \(\Delta\), up to its sign. Consequently
\[
\boxed{
\widehat B_i=\frac{\mathsf N_i(V,\mu)}{\Delta(\mu)},
\qquad
\deg(\mathsf N_i)_{ab}\le p+1.
}
\tag{28}
\]
For \(s=1\), only the diagonal term is present, and the same degree bound holds. If the curvature has been projected to its tracefree part, its added scalar has no off-diagonal spectral blocks and leaves (27)–(28) unchanged.

The actual representative is
\[
\boxed{
B_i(V,\mu)
=U(V)\widehat B_i(V,\mu)U(V)^\dagger
=
\frac{\mathsf P(V)\mathsf N_i(V,\mu)\mathsf P(V)^\dagger}
{a(V)^2\Delta(\mu)}.
}
\tag{29}
\]
Its common denominator has degree at most \(4r+p\), while each numerator has degree at most
\[
(2r+1)+(p+1)+(2r+1)=4r+p+3.
\tag{30}
\]
Taking real diagonal entries and real and imaginary parts of upper-triangular entries gives a rational map to the real Hermitian coordinate space with the same common real denominator and the same degree bound. The domain uses
\[
\boxed{k=2nr+d(s-1)}
\tag{31}
\]
real variables. Counting the row-frame variables before imposing \(VV^\dagger=I_r\) costs \(r^2\) more variables than the intrinsic dimension, which is harmless for a bound of order \(nr+n\).

The parameter restrictions retain the row-frame equations, the distinct ordered eigenvalues, the prescribed commutator equations, and any requested bound on the reconstructed matrices. They are subsets of the nonzero-denominator domain of the explicit rational map (29). For an upper bound on image complexity, one may use the rational map on its entire real nonzero-denominator domain and then restrict its image to the desired bounded actual representatives. This only enlarges the image; it avoids any quantifier elimination of the admissibility restrictions.

## Orbit and radius preservation

Let an actual admissible tuple have a special-unitary eigenframe \(U_{\rm old}\) and row frame \(V=E^\dagger U_{\rm old}\). On any chart containing \(V\), the completion (18) gives
\[
h=U(V)U_{\rm old}^\dagger\in SU(n),
\qquad
E^\dagger h
=VU_{\rm old}^\dagger
=E^\dagger.
\tag{32}
\]
Unitarity then implies \(h=\operatorname{diag}(h_\perp,I_r)\), and its determinant gives \(\det h_\perp=1\). Thus \(h\in H\), and
\[
B_i(V,\mu)=hB_{i,{\rm old}}h^\dagger.
\tag{33}
\]
The representative belongs to the same \(H\)-orbit and the same fixed-curvature fiber. In particular,
\[
\|B_i(V,\mu)\|_{\rm op}
=\|B_{i,{\rm old}}\|_{\rm op},
\qquad
\sum_i\operatorname{Tr}B_i(V,\mu)^2
=\sum_i\operatorname{Tr}B_{i,{\rm old}}^2.
\tag{34}
\]
Any operator-net covering these representatives also covers the quotient, because quotient distance is bounded above by the distance between any chosen representatives. Selecting net centers from the actual representative set preserves the exact constraints.

## Finite count and boundary

The finite maximal-spectrum direction grid in the dimension note has
\[
|\mathcal T_{n,d}|=(n(n-1)+1)^d\le n^{2d}
\quad(n\ge2)
\tag{35}
\]
points. The total number of ordered positive multiplicity patterns of \(n\) is \(2^{n-1}\). Each uses at most \(r+1\) rational section charts. Therefore the total number of rational maps is at most
\[
\boxed{(r+1)\,2^{n-1}\,n^{2d}.}
\tag{36}
\]
Every map has at most \(2nr+d(n-1)\) variables and degree
\[
D_s\le\frac{n(n-1)}2+4r+3=O(n^2).
\tag{37}
\]
The fixed phases, direction coefficients, multiplicities, and curvature entries affect polynomial coefficients, but not these degree and map-count bounds.

For \(r=0\), a nonempty common-support fiber is commuting. Simultaneous diagonalization modulo \(SU(n)\) gives a single linear diagonal representative map in \(d(n-1)\) real variables; no row-frame section is needed. The present construction assumes \(r<n\), exactly so that the determinant correction has a row outside the prescribed frame.

The construction removes a possible completion-degree obstruction. It does not provide a Lipschitz bound near \(q=0\) or \(\Delta=0\), and no such bound is asserted. A gap-free covering argument must use the bounded rational image quantitatively, with these explicit degree, parameter-count, and chart-count estimates.
