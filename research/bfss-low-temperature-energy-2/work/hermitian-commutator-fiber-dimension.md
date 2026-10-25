# Hermitian commutator fiber dimension

Every fiber of the prescribed commutator map on \(d\) traceless Hermitian \(n\times n\) matrices has real dimension at most
\[
n^2+(d-1)n-d.
\]
If the prescribed curvature is supported on a common fixed \(r\)-dimensional space, its quotient by \(SU(n-r)\) has dimension at most
\[
\boxed{2nr-r^2+d(n-1).}
\]
For the nine-matrix problem this is \(2nr-r^2+9(n-1)\). The result includes singular fibers and nonfree group orbits. It also applies after taking the tracefree part of a common-support curvature.

The argument uses Hermitian spectral structure, not a general claim about homogeneous maps. It gives both a spectral induction and a finite explicit reconstruction. The latter uses a complex row frame with \(2nr-r^2\) parameters and at most \(d(n-1)\) scalar parameters. It does not supply a uniform metric-entropy, tube-volume, or heat bound.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new deduction, with parallel derivations within the current exploration rather than an independent audit. The motivating source is [low rank curvature source](low-rank-curvature-source.md); the thermal question remains the one in [shifted core curvature heat](shifted-core-curvature-heat.md).

## Statement and dimension convention

Let \(\operatorname{Herm}(n)\) be the real space of Hermitian matrices. Fix skew-Hermitian constants \(F_{ij}=-F_{ji}\), \(1\le i,j\le d\), and define

\[
\begin{aligned}
\mathcal F_F(n,d)
&=\{(B_1,\ldots,B_d)\in\operatorname{Herm}(n)^d:
[B_i,B_j]=F_{ij}\},\\
\mathcal M_F(n,d)
&=\mathcal F_F(n,d)\cap\{\operatorname{Tr}B_i=0\text{ for every }i\}.
\end{aligned}
\tag{1}
\]

The original convention \(-i[B_i,B_j]=-K_{ij}\) corresponds to \(F_{ij}=-iK_{ij}\). A nonempty fiber necessarily has \(\operatorname{Tr}F_{ij}=0\). We make no further compatibility assumption: an incompatible collection gives an empty fiber.

All dimensions below are real semialgebraic dimensions. For a compact real algebraic subgroup \(H\subset SU(n)\) centralizing every \(F_{ij}\), the quotient means the orbit space with its semialgebraic dimension. The theorem is

\[
\boxed{
\begin{aligned}
\dim\mathcal F_F(n,d)&\le n^2+(d-1)n,\\
\dim\mathcal M_F(n,d)&\le n^2+(d-1)n-d,\\
\dim(\mathcal M_F(n,d)/H)
&\le n^2-1-\dim H+d(n-1).
\end{aligned}}
\tag{2}
\]

For the subgroup acting as \(SU(n-r)\) on \(W^\perp\) and identically on \(W\), where \(0\le r<n\), the last line becomes

\[
\boxed{\dim(\mathcal M_F/SU(W^\perp))
\le2nr-r^2+d(n-1).}
\tag{3}
\]

Only the fact that this subgroup fixes the curvature is needed. Thus (3) holds both for \(K_{ij}\) supported on \(W\) and for
\(K_{ij}^{\rm tf}=K_{ij}-(\operatorname{Tr}K_{ij})I/n\).
The latter may have full matrix rank.

We use the elementary semialgebraic dimension rules for a finite union, an image, and a family with bounded fiber dimension. The constant-fiber rule also gives the dimension of a quotient stratum after its actual orbit dimension is subtracted. These rules follow from semialgebraic triviality; an author-hosted reference is Michel Coste, [An Introduction to Semialgebraic Geometry](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf), Theorem 4.1 and Corollary 4.2. The matrix arguments establishing the needed fiber and stabilizer bounds are given below.

## Spectral induction

We first prove the traceful bound in (2) by induction on \(d\). For \(d=1\), the fiber is all of \(\operatorname{Herm}(n)\), of dimension \(n^2\).

For \(d\ge2\), stratify the first matrix by its ordered distinct eigenvalues and their positive multiplicities

\[
n_1+\cdots+n_s=n.
\tag{4}
\]

The corresponding stratum of \(B_1\) has dimension

\[
n^2-\sum_{\alpha=1}^s n_\alpha^2+s.
\tag{5}
\]

Indeed, its spectral flag has dimension \(n^2-\sum n_\alpha^2\), and its ordered eigenvalues supply \(s\) parameters.

Fix one such \(B_1=\sum_\alpha\lambda_\alpha P_\alpha\). For each \(j>1\), the equation \([B_1,B_j]=F_{1j}\) fixes every off-diagonal spectral block:

\[
P_\alpha B_jP_\beta
=\frac{P_\alpha F_{1j}P_\beta}{\lambda_\alpha-\lambda_\beta},
\qquad \alpha\ne\beta.
\tag{6}
\]

If a diagonal block \(P_\alpha F_{1j}P_\alpha\) is nonzero, this \(B_1\) has no extension and can be discarded. Otherwise write \(D_{j,\alpha}=P_\alpha B_jP_\alpha\). For \(i,j>1\), the diagonal block of the remaining commutator equation is

\[
[D_{i,\alpha},D_{j,\alpha}]
=P_\alpha F_{ij}P_\alpha
-\sum_{\beta\ne\alpha}
\left(
B_{i,\alpha\beta}B_{j,\beta\alpha}
-B_{j,\alpha\beta}B_{i,\beta\alpha}
\right).
\tag{7}
\]

For fixed \(B_1\), the right side is fixed by (6). Thus the diagonal blocks belong to a product of \((d-1)\)-matrix fibers of sizes \(n_\alpha\). Ignoring the off-diagonal parts of the remaining commutator equations only enlarges this product. By induction, its dimension is at most

\[
\sum_\alpha\left[n_\alpha^2+(d-2)n_\alpha\right].
\tag{8}
\]

Combining base and fiber dimensions gives

\[
\begin{aligned}
\dim\mathcal F_F\big|_{(n_\alpha)}
&\le n^2-\sum_\alpha n_\alpha^2+s
+\sum_\alpha[n_\alpha^2+(d-2)n_\alpha]\\
&=n^2+s+(d-2)n\\
&\le n^2+(d-1)n.
\end{aligned}
\tag{9}
\]

There are finitely many multiplicity patterns, proving the first line of (2).

Scalar translations do not change any commutator. More precisely,

\[
\mathcal F_F(n,d)
\cong\mathcal M_F(n,d)\times\mathbb R^d,
\qquad
B_i=B_i^0+x_iI.
\tag{10}
\]

This is a semialgebraic product, so the traceless bound follows by subtracting exactly \(d\).

When \(F=0\), simultaneous diagonalization gives a stratum with distinct joint eigenvalue vectors. Its flag dimension is \(n^2-n\), and the tracefree diagonal data have dimension \(d(n-1)\). Hence

\[
\dim\mathcal M_0(n,d)=n^2+(d-1)n-d.
\tag{11}
\]

Therefore the zero fiber has maximal real dimension for this particular Hermitian commutator map. Equations (5)–(9), not homogeneity, prove that conclusion.

## Algebra type and actual stabilizer

Here is a refinement of the induction that proves the quotient bound, including points with large stabilizer.

The unital algebra generated by a Hermitian tuple is closed under adjoints. In finite dimension it has a unitary decomposition

\[
\mathcal A_B
\cong\bigoplus_{\alpha=1}^t
\left(M_{k_\alpha}(\mathbb C)\otimes I_{m_\alpha}\right),
\qquad
\sum_\alpha k_\alpha m_\alpha=n.
\tag{12}
\]

The finite-dimensional \(C^*\)-algebra classification used here is stated in Ian Putnam's author-hosted [Lecture Notes on \(C^*\)-Algebras](https://web.uvic.ca/~ifputnam/ln/C%2A-algebras.pdf), Theorem 1.7.1. The multiplicity \(m_\alpha\) records its representation on \(\mathbb C^n\).

Fix one type \((k_\alpha,m_\alpha)_\alpha\), and set

\[
c=\sum_\alpha m_\alpha^2.
\tag{13}
\]

Its unitary commutant has dimension \(c\). The space of embedded algebras of this type is the \(U(n)\)-orbit of one model algebra. The connected normalizer consists, in each factor, of its inner \(U(k_\alpha)\) action and its commuting \(U(m_\alpha)\) action, with one shared scalar \(U(1)\). Permutations of equal factors are finite. Consequently the embedding space has dimension

\[
\boxed{
n^2-\sum_\alpha k_\alpha^2-\sum_\alpha m_\alpha^2+t.
}
\tag{14}
\]

For a fixed embedding, feasibility requires every \(F_{ij}\) to belong to that algebra. Incompatible embeddings contribute no tuples. For a compatible embedding, the tuple is represented by one Hermitian \(k_\alpha\times k_\alpha\) tuple per factor, with fixed commutators in each factor. By (9), the fiber dimension inside the embedded algebra is at most

\[
\sum_\alpha[k_\alpha^2+(d-1)k_\alpha].
\tag{15}
\]

Requiring that the tuple generate the whole chosen algebra can only decrease this bound. It gives a semialgebraic restriction: the span of matrix words of length at most \(n^2-1\) equals the generated unital algebra, so generation can be expressed by a finite rank condition.

Combining (14)–(15), and then using the global scalar product (10), bounds the traceless type stratum \(S\) by

\[
\begin{aligned}
\dim S
&\le n^2-c+t+(d-1)\sum_\alpha k_\alpha-d\\
&\le n^2-c+d(n-1).
\end{aligned}
\tag{16}
\]

The second line uses \(t\le\sum_\alpha k_\alpha\le n\). Scalar translations preserve the generated **unital** algebra, so subtracting \(d\) in this fixed-type stratum is legitimate.

Now fix the dimension \(h\) of the stabilizer in \(H\). This is another semialgebraic restriction, determined by the kernel dimension of

\[
\operatorname{Lie}(H)\longrightarrow
\operatorname{Herm}(n)^d,
\qquad
\xi\longmapsto([\xi,B_i])_i.
\tag{17}
\]

Since \(H\subset SU(n)\), its stabilizer is contained in the special-unitary part of the commutant. The trace functional on the commutant Lie algebra is nonzero, because that algebra contains \(iI\). Hence

\[
h\le c-1.
\tag{18}
\]

Every orbit on the fixed-\(h\) stratum has dimension \(\dim H-h\). The semialgebraic fiber-dimension rule therefore gives

\[
\begin{aligned}
\dim(S_h/H)
&=\dim S_h-\dim H+h\\
&\le n^2-c+d(n-1)-\dim H+(c-1)\\
&=n^2-1-\dim H+d(n-1).
\end{aligned}
\tag{19}
\]

There are finitely many algebra types and stabilizer dimensions. Taking their union proves the last line of (2).

For completeness, the quotient dimension in (19) does not require a free action or a globally smooth quotient. Every compact orbit has a unique lexicographically minimal point in fixed real coordinates, obtained by successively minimizing its coordinates. The set of these representatives and the relation assigning one to a point are semialgebraic by quantifier elimination. On a fixed-\(h\) stratum, the fibers of this relation are exactly the orbits of dimension \(\dim H-h\). Applying the usual dimension rule to its graph gives (19). Singular orbit strata are retained.

## Finite maximal-spectrum direction

There is also a more explicit spectral reconstruction, useful for identifying the parameters that a later metric estimate would need to control.

For a tuple \(B\), set

\[
A(t)=\sum_{i=1}^d t_iB_i,
\qquad t\in\mathbb R^d.
\tag{20}
\]

Choose \(t\) so that \(A(t)\) has the largest possible number \(s\) of distinct eigenvalues in this real span. Such a direction can always be chosen from one finite grid depending only on \(n,d\). Namely, put

\[
D_n=n(n-1),
\qquad
\mathcal T_{n,d}=\{0,1,\ldots,D_n\}^{d}.
\tag{21}
\]

For \(1\le s\le n\), consider the moment determinant

\[
\Delta_s(t)=
\det\left[\operatorname{Tr}(A(t)^{a+b})\right]_{a,b=0}^{s-1}.
\tag{22}
\]

This is the Gram determinant of \(I,A(t),\ldots,A(t)^{s-1}\) in the Hilbert–Schmidt inner product. For Hermitian \(A(t)\), it is positive exactly when \(A(t)\) has at least \(s\) distinct eigenvalues. Its degree in \(t\) is at most

\[
s(s-1)\le D_n.
\tag{23}
\]

If \(s\) is the maximum attained number, then \(\Delta_s\) is a nonzero polynomial. A polynomial of degree at most \(D_n\) in each variable cannot vanish on all of \(\{0,\ldots,D_n\}^d\), by repeated one-variable interpolation. Thus a maximizing direction belongs to (21). There is no countable-union or tuple-dependent direction-set issue.

Fix such a maximizing \(A=\sum_\alpha\lambda_\alpha P_\alpha\), with ordered distinct eigenvalues and multiplicities \(m_\alpha\). Every diagonal spectral compression of every \(B_i\) is scalar:

\[
\boxed{P_\alpha B_iP_\alpha=\mu_{i\alpha}P_\alpha.}
\tag{24}
\]

To prove this, suppose one compression has two distinct eigenvalues. For sufficiently small \(\epsilon\), the eigenvalue cluster of \(A+\epsilon B_i\) near \(\lambda_\alpha\) splits to first order according to the eigenvalues of \(P_\alpha B_iP_\alpha\), while distinct original clusters remain separated. This produces more than \(s\) eigenvalues, a contradiction. The first-order statement can be seen directly by conjugating \(A+\epsilon B_i\) by \(e^{\epsilon S}\), choosing the off-diagonal anti-Hermitian blocks of \(S\) to cancel the off-diagonal blocks to order \(\epsilon\). The conjugated matrix is
\(A+\epsilon\sum_\alpha P_\alpha B_iP_\alpha+O(\epsilon^2)\); the min–max eigenvalue perturbation bound then makes the splitting strict.

Put

\[
L_i(t)=\sum_j t_jF_{ji}=[A,B_i].
\tag{25}
\]

All off-diagonal spectral blocks are fixed:

\[
\boxed{
B_i=
\sum_\alpha\mu_{i\alpha}P_\alpha
+\sum_{\alpha\ne\beta}
\frac{P_\alpha L_i(t)P_\beta}{\lambda_\alpha-\lambda_\beta},
\qquad
\lambda_\alpha=\sum_i t_i\mu_{i\alpha}.
}
\tag{26}
\]

The tracefree conditions are

\[
\sum_\alpha m_\alpha\mu_{i\alpha}=0,
\qquad 1\le i\le d.
\tag{27}
\]

Thus the scalar data have dimension \(d(s-1)\). A spectral flag contributes
\(n^2-\sum_\alpha m_\alpha^2\), giving the direct stratum bound

\[
\dim S_{t,(m_\alpha)}
\le n^2-\sum_\alpha m_\alpha^2+d(s-1).
\tag{28}
\]

Since \(\sum_\alpha m_\alpha^2\ge n\) and \(s\le n\), (28) supplies another proof of the ambient bound in (2).

## Common-support row-frame reconstruction

Now suppose the fixed curvature has common support \(W\) of dimension \(r<n\). Choose coordinates so that \(W\) consists of the last \(r\) coordinates, and write

\[
F_{ij}=
\begin{pmatrix}0&0\\0&f_{ij}\end{pmatrix}.
\tag{29}
\]

Choose an ordered eigenframe \(U\in SU(n)\) for the maximizing \(A\), and let

\[
V=P_WU\in\mathbb C^{r\times n},
\qquad VV^\dagger=I_r.
\tag{30}
\]

The left quotient \(SU(n-r)\backslash SU(n)\) is represented exactly by this row frame. Two special-unitary completions of the same \(V\) differ by left multiplication by \(SU(n-r)\). Conversely, every orthonormal \(r\)-row frame has a special-unitary completion. Its real dimension is

\[
\boxed{\dim V=2nr-r^2.}
\tag{31}
\]

In the \(A\)-eigenbasis,

\[
U^\dagger F_{ij}U=V^\dagger f_{ij}V.
\tag{32}
\]

Let \(E_\alpha\) be the fixed coordinate projection onto the \(\alpha\)-th eigenvalue block, and let
\(\ell_i(t)=\sum_jt_jf_{ji}\). Formula (26) becomes the explicit reconstruction

\[
\boxed{
\widehat B_i(V,\mu)=
\sum_\alpha\mu_{i\alpha}E_\alpha+
\sum_{\alpha\ne\beta}
\frac{E_\alpha V^\dagger\ell_i(t)VE_\beta}
{\lambda_\alpha-\lambda_\beta},
\qquad
\lambda_\alpha=\sum_i t_i\mu_{i\alpha}.
}
\tag{33}
\]

An actual tuple is \(B_i=U\widehat B_iU^\dagger\). Its \(SU(n-r)\)-orbit is independent of the chosen special-unitary completion of \(V\).

The admissible parameter set imposes ordered distinct \(\lambda_\alpha\), (27), the diagonal compatibility
\(E_\alpha V^\dagger\ell_i(t)VE_\alpha=0\), and all remaining equations

\[
[\widehat B_i,\widehat B_j]=V^\dagger f_{ij}V.
\tag{34}
\]

These conditions define a semialgebraic subset after clearing the nonzero eigenvalue-gap denominators. No dimension estimate is lost by retaining these equations or by imposing a bounded Hilbert–Schmidt radius.

There are finitely many directions (21) and multiplicity patterns. Equations (30)–(34) therefore give a finite semialgebraic parametrization of the quotient with at most

\[
2nr-r^2+d(s-1)\le2nr-r^2+d(n-1)
\tag{35}
\]

parameters. This proves (3) directly, without estimating the dimension of a possibly singular stabilizer.

For tracefree-projected raw curvature, replace (32) and the right side of (34) by

\[
V^\dagger f_{ij}V-\frac{\operatorname{Tr}f_{ij}}nI.
\tag{36}
\]

The diagonal compatibility condition must likewise use
\(E_\alpha(V^\dagger\ell_i(t)V-(\operatorname{Tr}\ell_i(t))I/n)E_\alpha=0\).
The added scalar contributes no off-diagonal block, so the reconstruction (33) is unchanged. The same parameter count follows.

The case \(r=0\) reduces to the commuting fiber and has no row-frame parameter. If a scalar curvature is nonzero, the exact commutator fiber is empty by its trace condition.

## Consequence and limitation

For \(d=9\) and common support \(r\le9q<n\),

\[
\boxed{
\dim(\mathcal M_K/SU(n-r))
\le 9(n-1)+2nr-r^2
\le9(n-1)+18nq.
}
\tag{37}
\]

In particular, for \(r=o(n)\), the quotient dimension cannot exceed the full-gauge commuting-moduli scale \(9(n-1)\) by order \(n^2\). The proof does not assert that \(W^\perp\) reduces the matrices. Irreducible tuples with low-rank commutator are compatible with (33).

The raw fiber is a real quadratic algebraic set, and the quotient has the finite rational reconstruction above. Neither fact alone bounds its metric entropy with constants uniform in \(n\), the curvature, or the radius. In (33), inverse spectral gaps are explicit; small gaps require additional strata or a quantitative argument. Clearing denominators can raise degrees, and estimates based on degree or elimination can introduce factors such as \(n^2\log n\). A dimension count also does not control neighborhoods of the fiber or the potential away from it.

Thus the established result is structural: a real dimension bound, including singular orbit strata, together with the stated finite parameter description. A semialgebraic tube bound with a usable uniform constant, and any resulting heat comparison, remain separate tasks.
