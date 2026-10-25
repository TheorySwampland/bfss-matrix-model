# Rank-defect commuting repair

Small common support of the commutators gives polynomial propagation of the defect and an exact Hermitian repair when all but one generator have bounded spectral cardinality. It does not presently give the unrestricted Hermitian rank repair needed for the growing-core route. The verified rank-stability theorem supplies commuting complex approximants, and explicitly leaves preservation of the matrix type unresolved.

This note records that source boundary, proves the finite-spectrum repair, and derives only the rank-to-Hilbert–Schmidt consequence of the existing commuting approximation. It makes no heat comparison.

## Common support

Let \(B_1,\ldots,B_d\) be Hermitian matrices on \(\mathbb C^n\), and suppose that a subspace \(W\), of dimension \(r\), supports every commutator:

\[
[B_i,B_j]=P_W[B_i,B_j]P_W.
\tag{1}
\]

For a skew-Hermitian matrix, its kernel is the orthogonal complement of its range. Consequently, containment of all commutator ranges in \(W\) already implies (1). Conversely, if only

\[
\operatorname{rank}[B_i,B_j]\le s
\]

is given, take \(W=\sum_{i<j}\operatorname{ran}[B_i,B_j]\). Then

\[
\operatorname{rank}[B_i,B_j]\le r,
\qquad
r\le\binom d2s.
\tag{2}
\]

Thus common support and small individual commutator rank are equivalent up to a fixed factor when \(d\) is fixed. In particular, the common-support condition alone does not separate the nine-matrix problem from general rank stability.

## Source boundary

[Elek–Grabowski, Theorem 1](https://ems.press/content/serial-article-files/30053), proves the following: for every \(d\) and \(\varepsilon>0\), there is \(\delta>0\), independent of \(n\), such that Hermitian inputs satisfying \(\operatorname{rank}[B_i,B_j]\le\delta n\) have commuting complex approximants \(A_i\) with \(\operatorname{rank}(B_i-A_i)\le\varepsilon n\). No amplitude bound is assumed. Their Remark 2 explicitly leaves preservation of the input matrix type unresolved. The proof uses effective algebraic ingredients but states neither a linear rank bound nor a closed power-law rate.

The distinction already occurs for two Hermitian matrices. Put \(T=B_1+iB_2\). Then

\[
[T,T^*]=-2i[B_1,B_2].
\tag{3}
\]

Commuting Hermitian repairs with individual rank cost at most \(k\) give a normal repair of \(T\) with rank cost at most \(2k\). Conversely, if \(S\) is normal and \(\operatorname{rank}(T-S)\le k\), its Hermitian real and imaginary parts commute, and each differs from the corresponding \(B_i\) by rank at most \(2k\). Hence the two-matrix problem is equivalent, up to constants, to normal approximation in rank metric. [Glebsky–Rivera, introduction](https://journals.uwyo.edu/index.php/ela/article/download/631/631), explicitly identifies this normal-approximation question and its equivalence with the Hermitian-pair problem.

These verified sources do not establish commuting Hermitian output. This note proves neither an unrestricted sublinear Hermitian repair nor a counterexample to one.

## Amplitude reduction

An amplitude bound on the inputs alone does not make the exact rank problem weaker: a common nonzero scalar rescaling leaves every rank in question unchanged. Moreover, if a Hermitian repair exists, its amplitude can be bounded at only a constant-factor rank cost.

Suppose \(\|B_i\|_{\mathrm{op}}\le R\), the Hermitian \(C_i\) commute, and \(\operatorname{rank}(B_i-C_i)\le k_i\). Clip each \(C_i\) spectrally to \([-R,R]\), obtaining \(\widehat C_i\). These matrices still commute. With \(D_i=C_i-B_i\), the variational principle gives

\[
\#\{\lambda(C_i)>R\}\le n_+(D_i),
\qquad
\#\{\lambda(C_i)<-R\}\le n_-(D_i).
\tag{4}
\]

Indeed, the quadratic form of \(D_i\) is positive on the first spectral subspace and negative on the second. Their combined dimension is therefore at most \(\operatorname{rank}D_i\). It follows that

\[
\|\widehat C_i\|_{\mathrm{op}}\le R,
\qquad
\operatorname{rank}(B_i-\widehat C_i)\le2k_i.
\tag{5}
\]

Hermitian-preserving and unitary-preserving qualitative rank stability are also equivalent up to constant factors. For the Cayley transform

\[
f(H)=(H-iI)(H+iI)^{-1},
\]

the resolvent identities imply

\[
\operatorname{rank}(f(H)-f(K))=\operatorname{rank}(H-K),
\qquad
\operatorname{rank}[f(H),f(K)]=\operatorname{rank}[H,K].
\tag{6}
\]

The inverse transform has the same property wherever its denominator is invertible. Given finitely many unitaries, a common phase rotation avoids the forbidden eigenvalue. In the reverse direction, a repaired unitary may acquire that eigenvalue even when the input avoids it. Its multiplicity is at most the rank difference: the difference between input and repair is injective on that eigenspace. Moving just that eigenvalue by commuting spectral calculus removes it at at most one additional copy of the rank cost. Thus the unitary caveat in the cited theorem cannot be bypassed merely by changing to Hermitian variables.

## Defect propagation

Define the word-generated subspace

\[
K_t=\operatorname{span}\{B_{i_1}\cdots B_{i_s}w:
0\le s\le t,\ w\in W\}.
\tag{7}
\]

Although the matrices need not commute, this subspace is already spanned by ordered monomials:

\[
K_t=\operatorname{span}\{B_1^{a_1}\cdots B_d^{a_d}w:
a_i\ge0,\ \textstyle\sum_i a_i\le t,\ w\in W\},
\qquad
\dim K_t\le r\binom{t+d}{d}.
\tag{8}
\]

To prove this, reorder a word of length \(s\) by adjacent swaps. Every swap error has the form

\[
B_{i_1}\cdots B_{i_u}[B_i,B_j]
B_{j_1}\cdots B_{j_v}w,
\qquad u+v=s-2.
\tag{9}
\]

The commutator sends its entire argument into \(W\), so this error belongs to \(K_u\subset K_{s-2}\). Induction on word length reduces all such errors to ordered monomials. The number of ordered monomials of total degree at most \(t\) is \(\binom{t+d}{d}\), proving (8).

If \(K_{t+1}=K_t\), every \(B_i\) preserves \(K_t\). Hermiticity makes \(K_t\) reducing. On its orthogonal complement, all commutators vanish because their ranges lie in \(W\subset K_t\). Writing \(q=\dim K_t\) and taking \(\lambda_i=q^{-1}\operatorname{Tr}(P_{K_t}B_i)\) when \(q>0\), the matrices

\[
C_i=\lambda_iP_{K_t}+P_{K_t^\perp}B_iP_{K_t^\perp}
\tag{10}
\]

commute, are Hermitian, preserve each trace, and satisfy

\[
\operatorname{rank}(B_i-C_i)\le q\le r\binom{t+d}{d},
\qquad
\|C_i\|_{\mathrm{op}}\le\|B_i\|_{\mathrm{op}}.
\tag{11}
\]

The limiting reducing hull can nevertheless fill the whole space. Let \(B_1\) be path adjacency on \(e_1,\ldots,e_n\), let \(B_2=|e_1\rangle\langle e_1|\), and set all remaining matrices to zero. Then

\[
[B_1,B_2]=|e_2\rangle\langle e_1|-|e_1\rangle\langle e_2|,
\qquad
W=\operatorname{span}(e_1,e_2),
\qquad
K_t=\operatorname{span}(e_1,\ldots,e_{\min(n,t+2)}).
\tag{12}
\]

Thus \(r=2\) while \(K_\infty=\mathbb C^n\). This defeats a bounded-depth invariant-hull argument; it is not a repair obstruction, since replacing \(B_2\) by zero is itself a rank-one repair.

Polynomial growth also provides some thin shell among a long interval of depths, but cutting at such a shell generally creates a new compression commutator there. It does not produce an exactly commuting compression.

## Finite-spectrum repair

Suppose only \(B_1,\ldots,B_{d-1}\) have bounded spectral cardinalities \(m_1,\ldots,m_{d-1}\). No spectral-cardinality assumption is imposed on \(B_d\). Form

\[
K=\operatorname{span}\{B_1^{a_1}\cdots B_{d-1}^{a_{d-1}}w:
0\le a_i<m_i,\ w\in W\},
\qquad
q=\dim K\le r\prod_{i=1}^{d-1}m_i.
\tag{13}
\]

The ordered-word proof, now using only the first \(d-1\) generators, shows that every such word on \(W\) is a linear combination of ordered monomials. Each Hermitian \(B_i\) obeys its degree-\(m_i\) minimal polynomial; reducing powers makes all those monomials lie in \(K\). Hence \(K\) is invariant, and therefore reducing, for \(B_1,\ldots,B_{d-1}\).

Put \(P=P_{K^\perp}\), and choose \(\lambda_i=q^{-1}\operatorname{Tr}((I-P)B_i)\) when \(q>0\). Define

\[
C_i=PB_iP+\lambda_i(I-P),\qquad 1\le i\le d.
\tag{14}
\]

For each pair \(i\ne j\), at least one of \(B_i,B_j\) commutes with \(P\). Therefore

\[
[PB_iP,PB_jP]=P[B_i,B_j]P=0.
\tag{15}
\]

The scalar blocks in (14) commute as well. These are consequently commuting Hermitian matrices satisfying

\[
\begin{aligned}
\operatorname{rank}(B_i-C_i)&\le q &&(i<d),\\
\operatorname{rank}(B_d-C_d)&\le2q,\\
\operatorname{Tr}C_i&=\operatorname{Tr}B_i,
&\qquad\|C_i\|_{\mathrm{op}}&\le\|B_i\|_{\mathrm{op}}.
\end{aligned}
\tag{16}
\]

For the last rank bound, the difference has block form \(\bigl(\begin{smallmatrix}D&A\\A^*&0\end{smallmatrix}\bigr)\) relative to \(K\oplus K^\perp\), whose rank is at most \(2q\). If \(q=0\), take \(C_i=B_i\). For nine matrices, eight bounded spectral cardinalities suffice for this explicit linear repair. Those cardinalities may grow with \(n\); the estimate is useful only when their product is controlled.

## Existing mixed-norm consequence

The [commuting probe reduction](commuting-probe-reduction.md#geometric-field), using the earlier unit's commuting-approximation theorem, already supplies a global Hermitian commuting approximation with exponent

\[
a=\frac1{13122}.
\]

There is no need to reprove that approximation here. For a traceless nine-tuple with \(\|B_i\|_{\mathrm{op}}\le R\), (1) yields

\[
w=\frac1{2n}\sum_i\|B_i\|_{\mathrm{HS}}^2\le\frac92R^2,
\qquad
v=\frac1{2n}\sum_{i<j}\|[B_i,B_j]\|_{\mathrm{HS}}^2
\le72R^4\frac rn.
\tag{17}
\]

Its existing approximation therefore gives a commuting Hermitian \(C\) with

\[
\sum_i\|B_i-C_i\|_{\mathrm{HS}}^2
\le C_0nR^2\left(\frac rn\right)^a,
\tag{18}
\]

where \(C_0\) is an absolute constant. Apply a spectral cutoff at \(k>0\) to each Hermitian residual \(E_i=B_i-C_i\), writing

\[
E_i=S_i+T_i,
\qquad
S_i=E_i\mathbf1_{\{|E_i|>k\}},
\qquad
\|T_i\|_{\mathrm{op}}\le k.
\tag{19}
\]

The span \(Q=\sum_i\operatorname{ran}S_i\) supports all \(S_i\) and has dimension

\[
\boxed{
\dim Q\le\sum_i\operatorname{rank}S_i
\le C_0n\left(\frac Rk\right)^2
\left(\frac rn\right)^a.}
\tag{20}
\]

This is a commuting tuple plus a small operator-norm residual and a common supported residual. It is not an exact rank approximation: the \(T_i\) can have full rank. Also \(Q\) need not commute with \(C\), and the exponent is too small to turn a generic \(r/n\sim1/\log D\), growing-amplitude hypothesis into the required \(O(n/\log D)\) retained rank. Neither an atlas, derivative bound, nor quantum heat estimate follows from (20).
