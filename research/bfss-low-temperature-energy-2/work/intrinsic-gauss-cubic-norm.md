# Intrinsic Gauss cubic norm

The frozen intrinsic Gauss cubic has a norm squared bounded by \(C n\Delta/(Ng^2)\), where \(n\) is the local block rank, \(N\) is the inherited ambient coupling, \(\Delta\) is the offblock color dimension, and \(g\) is the smallest intrinsic normal gap. The estimate allows noncommuting internal blocks. It uses the actual coefficient map on its distinguished fermion leg and a bound for cubic color traces with one small color-index range.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. This is a new algebraic deduction without independent review. It uses the exact cubic CAR identity from [cubic primitive norm](cubic-primitive-norm.md), but obtains a more suitable estimate when precisely one color-index range is small. No local Dirichlet heat comparison is asserted.

## Fermionic number matrix

Let \(c_{i\alpha}\), \(1\le i\le m\), \(1\le\alpha\le r\), be a complex CAR family, and form the operator-valued matrix

\[
E_{ij}=\sum_{\alpha=1}^r c_{i\alpha}^{\dagger}c_{j\alpha}.
\]

As an operator on \(\mathbb C^m\otimes\mathscr F\),

\[
\boxed{0\preceq E\preceq(m+r-1)I.}
\tag{1}
\]

Positivity follows directly by applying the quadratic form to a column \((\xi_i)\):

\[
\sum_{i,j}\langle\xi_i,E_{ij}\xi_j\rangle
=\sum_\alpha\left\|\sum_i c_{i\alpha}\xi_i\right\|^2.
\]

For the upper bound, the \(E_{ij}\) are the \(\mathfrak{gl}(m)\) generators on \(\Lambda(\mathbb C^m\otimes\mathbb C^r)\). Every irreducible constituent has dominant highest weight

\[
r\ge\lambda_1\ge\cdots\ge\lambda_m\ge0.
\]

Indeed, the representation is polynomial, and every weight component is an occupation number between zero and \(r\); in particular this holds for every highest weight. On the auxiliary antifundamental representation, the generators are \(-e_{ji}\). Thus the cross term in the tensor-product quadratic Casimir is \(-E\).

For the trace-normalized \(\mathfrak{gl}(m)\) Casimir,

\[
C(\lambda)=\sum_{j=1}^m\lambda_j(\lambda_j+m+1-2j),
\qquad C(\overline{\mathrm{fund}})=m.
\]

Tensoring \(V_\lambda\) with the antifundamental gives the dominant weights \(\lambda-\epsilon_j\) that occur, with their usual multiplicities. This one-box rule also follows by multiplying the Weyl alternant by \(\sum_jz_j^{-1}\) and regrouping its alternants. On such a constituent, the eigenvalue of \(E\) is

\[
\frac{C(\lambda)+m-C(\lambda-\epsilon_j)}2
=\lambda_j+m-j.
\]

It lies in \([0,m+r-1]\), proving (1). This argument concerns the full auxiliary matrix operator; it does not estimate a partial transpose by positivity of the original matrix.

## One small color-index range

Use three disjoint CAR families

\[
A_{ab},\quad B_{bc},\quad C_{ac},
\qquad
1\le a\le p,\quad1\le b\le q,\quad1\le c\le r,
\]

and set

\[
\mathfrak q^{\dagger}
=\sum_{a,b,c}A_{ab}^{\dagger}B_{bc}^{\dagger}C_{ac}^{\dagger},
\qquad
Q=\mathfrak q+\mathfrak q^{\dagger}.
\]

The previously derived exact identity is

\[
Q^2=pqr-r\mathcal N_A-p\mathcal N_B-q\mathcal N_C
+W_{AB}+W_{AC}+W_{BC}.
\tag{2}
\]

To apply (1), retain the explicit vector factorizations of its positive quartic terms. With annihilation columns

\[
(A_a)_b=A_{ab},\qquad
(A_{:b})_a=A_{ab},\qquad
(C_a)_c=C_{ac},
\]

they are

\[
\begin{aligned}
W_{AB}&=\sum_a A_a^{\dagger}E_B^L A_a,\\
W_{AC}&=\sum_b A_{:b}^{\dagger}E_C^L A_{:b},\\
W_{BC}&=\sum_a C_a^{\dagger}E_B^R C_a.
\end{aligned}
\tag{3}
\]

For example,

\[
W_{AB}
=\sum_{a,b,b'}A_{ab}^{\dagger}
\left(\sum_c B_{bc}^{\dagger}B_{b'c}\right)A_{ab'}.
\]

The matrix coefficient is even and commutes with the entries of its annihilation column. Therefore (1) gives the genuine form inequalities

\[
\begin{aligned}
W_{AB}&\preceq(q+r-1)\mathcal N_A,\\
W_{AC}&\preceq(p+r-1)\mathcal N_A,\\
W_{BC}&\preceq(q+r-1)\mathcal N_C.
\end{aligned}
\tag{4}
\]

There is no cyclic permutation inside a partial matrix trace in this step.

In particular, if \(p\le n\) and \(q=r=n\), then \(\mathcal N_A,\mathcal N_C\le pn\). Discarding the negative number terms in (2) and using (4) yields

\[
\boxed{\|Q\|^2\le7pn^2.}
\tag{5}
\]

The same estimate holds after permuting the three color-index ranges. It also bounds \(\|\mathfrak q^{\dagger}\|^2\): its charge-three Fourier projection from \(Q\) is norm contractive. A rectangle with one other range smaller than \(n\) can be embedded into the displayed one, or obtained by a CAR attenuation.

This estimate is useful when one vertex range is small and the other two are comparable. It does not assert \(\|Q\|^2\le Cpqr\) for arbitrary rectangles. For example, when \(p=q=1\) and \(r\) grows, collective pair creation can still have norm of order \(r\).

## Offblock distinguished leg

Let \(\mathfrak m\) be the offblock subspace for a partition of rank \(n\), with

\[
\Delta=\dim\mathfrak m=n^2-\sum_i n_i^2,
\qquad
q=n-\max_i n_i.
\]

For a nontrivial partition,

\[
\boxed{nq\le\Delta.}
\tag{6}
\]

Choose the largest color block and let \(P\) be its complementary rank-\(q\) projection. Every offblock matrix entry has at least one endpoint in \(P\). The incident-entry map can be written

\[
X\longmapsto PX+(1-P)XP.
\tag{7}
\]

Each of these two terms has one color-index range of size \(q\) in a cubic matrix trace. Applying (5) to each term therefore bounds its norm by \(C n\sqrt q\). The actual offblock projection is a further orthogonal one-particle contraction on this distinguished leg. Its CAR attenuation is norm contractive, so it does not increase this bound.

To make the conversion from a real matrix Majorana explicit, add the central color mode and use an orthonormal Hermitian basis of \(\mathfrak u(n)\). If \(d_a\) are complex CAR modes, write \(\chi_a=(d_a+d_a^{\dagger})/\sqrt2\). The matrix creation entries \(\sum_at^a_{ij}d_a^{\dagger}\) are independent complex CAR modes, because the basis transformation is unitary in the Hilbert–Schmidt scalar product. Every real three-Majorana trace expands into eight creation/annihilation patterns. Particle-hole exchange in any entire independent leg family converts each pattern to the creation case of (5), with a possible transpose of its color entries. These operations preserve the small color-index range and cost only a fixed factor. Removing the added central mode is another norm-contractive CAR projection.

Consequently, for three independent real adjoint Majorana copies, a cubic color trace whose distinguished first leg is projected onto \(\mathfrak m\) obeys

\[
\boxed{
\|\mathcal T_{\mathfrak m}\|
\le C n\sqrt q\le C\sqrt{n\Delta}.
}
\tag{8}
\]

The same bound holds for the structure-constant contraction \(f^{abc}\), since \(f^{abc}=-i\operatorname{Tr}(t^a[t^b,t^c])\) expresses it as the difference of two color traces with the corresponding fermion order. Fixed spin-flavor sums only change the numerical constant.

## Returning overlapping legs

The preceding bound permits independent actions on its first leg. A real one-particle contraction \(T\) is implemented by the isometric dilation

\[
h\longmapsto(Th,\sqrt{I-T^{\mathsf T}T}\,h)
\]

into a larger Clifford space, followed by the tracial conditional expectation over the auxiliary modes. This map is unital and norm contractive. When only one leg in an independent copy is transformed, its action is exactly the coefficient substitution \(h\mapsto Th\).

To return three independent copies to one common fermion space, use the orthogonal common combination \((\chi^{(1)}+\chi^{(2)}+\chi^{(3)})/\sqrt3\) and trace over the other two combinations. On a three-leg tensor this returns its degree-three exterior Clifford part multiplied by \(3^{-3/2}\). Its possible degree-one contractions cancel in that exterior part. Thus the return operation costs at most the fixed factor \(3\sqrt3\), as in [cubic primitive direction](cubic-primitive-direction.md#repeated-fermion-leg).

In particular, a distinguished-leg map of norm at most \(1/g\) changes (8) only by the factor \(1/g\), even if it mixes the sixteen fermion flavors and all offblock colors.

## Intrinsic coefficient map

Let \(b=(b_I)_{I=1}^9\) be block diagonal at local rank \(n\). Its internal blocks may be noncommuting. Define the real orbit map and inertia on \(\mathfrak m\) by

\[
\mathcal G_b w=([b_I,w]_R)_I,
\qquad
\mathcal I_b=\mathcal G_b^{\mathsf T}\mathcal G_b,
\qquad
\mathcal I_b\succeq g^2I.
\tag{9}
\]

Choose an orthonormal basis \(e_a\) of \(\mathfrak m\), and put

\[
w_a=\mathcal I_b^{-1/2}e_a,
\qquad
h_a=\mathcal G_b\mathcal I_b^{-1/2}e_a.
\]

For a fixed spinor index \(\alpha\), let

\[
(k_\alpha h)_\gamma^c
=\sum_I\Gamma^I_{\alpha\gamma}h_I^c,
\qquad
A_{\alpha a}=\psi(k_\alpha h_a).
\tag{10}
\]

The real symmetric Clifford relation implies \(k_\alpha^{\mathsf T}k_\alpha=I\): for \(I\ne J\), the diagonal entry \((\Gamma^I\Gamma^J)_{\alpha\alpha}\) vanishes because that product is antisymmetric. Therefore the \(A_{\alpha a}\) are orthonormal Majoranas.

Let \(G_F(w)\) be the full sixteen-flavor adjoint fermionic gauge generator. The cubic under consideration is

\[
S_\alpha(b)
=-\frac1{2\sqrt N}\sum_a
\{A_{\alpha a},G_F(w_a)\}.
\tag{11}
\]

A fermionic gauge generator is a pure degree-two Clifford operator. Its anticommutator with a degree-one Majorana is twice the exterior degree-three part of their product; the linear contraction cancels. Hence the distinguished-leg coefficient after the \(a\)-sum is exactly

\[
T_\alpha
=k_\alpha\mathcal G_b\mathcal I_b^{-1}:
\mathfrak m\longrightarrow\mathbb R^{16}\otimes\mathfrak m.
\tag{12}
\]

Here \(\mathcal G_b\) preserves offblock color because \(b\) is block diagonal. Its polar decomposition gives

\[
\boxed{
\|T_\alpha\|
\le\|\mathcal G_b\mathcal I_b^{-1/2}\|
\|\mathcal I_b^{-1/2}\|
\le\frac1g.
}
\tag{13}
\]

No simultaneous diagonalization of the \(b_I\) is used.

Decouple the three fermion positions in (11), apply (8) to each of the finitely many flavor terms, apply the contraction \(gT_\alpha\) to its distinguished first copy, and return its exterior cubic as above. The factor \(N^{-1/2}\) in (11) is retained. This proves

\[
\boxed{
\|S_\alpha(b)\|
\le\frac{C\sqrt{n\Delta}}{\sqrt N\,g},
\qquad
\|S_\alpha(b)\|^2
\le\frac{C^2n\Delta}{Ng^2}.
}
\tag{14}
\]

The numerical constant depends only on the fixed spatial and spin dimensions. It is independent of rank, partition, block asymmetry, and the noncommutativity of the internal blocks. A single block has \(\Delta=0\) and an empty sum in (11).

## Scope

Equation (14) is a frozen operator-norm bound for the complete anticommutator cubic in (11), before any physical restriction. It therefore remains valid on physical vectors wherever this multiplier enters the intrinsic Gauss reduction. It does not by itself control derivatives of the inertia or the moving horizontal frame, and it does not estimate other terms in the transported supercharge.

The rank-defect gain comes from the exact color support of the distinguished leg and the vector-factorized number-matrix bound (1)–(5). Bounding the sum of gauge-generator squares and then using an arbitrary Clifford-row Cauchy–Schwarz inequality would generally lose an additional factor of \(\Delta\); that is not the argument used here.
