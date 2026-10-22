# Free fermion insertion

Exact Haar integration of the free oscillator character defines a positive normalized state on the complete fermion algebra. Its Cauchy–Schwarz and word Gram bounds have no ratio of the full fermion dimension to the singlet multiplicity. This removes a particular normalization loss while retaining the exact unnormalized insertions. The resulting general moment estimate is still of order \(N^{2r}\) at order \(2r\); it does not establish an extensive bound for higher connected coefficients.

The [entry](../ENTRY.md) was read in full. The state below uses the prescribed ordinary full-singlet trace, canonical fermions and oscillator reference in [large-mass expansion](large-mass-expansion.md). The Markdown style skill was applied. These deductions have not undergone independent review.

## Positive reduced state

Put \(d=N^2-1\), let \(Q\) be the total occupation of the \(9d\) bosonic oscillators, and write \(U_B,U_F\) for the bosonic and fermionic gauge representations. For \(0\le q<1\), define

\[
Z_B(q,U)=\operatorname{Tr}_{\mathcal H_B}(q^Q U_B(U))
=\det(1-q\operatorname{Ad}U)^{-9},
\qquad
\mathcal D_N(q)=\int Z_B(q,U)\chi_F(U)\,dU,
\tag{1}
\]

where \(\chi_F(U)=\operatorname{Tr}_{\mathcal F_N}U_F(U)=\det(1+\operatorname{Ad}U)^8\). At \(q=0\), use \(q^Q\) to denote the bosonic vacuum projection. Its trace is one. Introduce the finite-dimensional fermion operator

\[
R_F(q)=\int Z_B(q,U)U_F(U)\,dU.
\tag{2}
\]

It is positive. Indeed, if \(P=\int U_B(U)\otimes U_F(U)\,dU\) is the orthogonal singlet projection, then

\[
R_F(q)=\operatorname{Tr}_{\mathcal H_B}\bigl[P(q^Q\otimes1)\bigr]\succeq0.
\tag{3}
\]

The two operators inside the partial trace commute and are positive; their product is trace class. Thus (3) needs no positivity claim about the individual matrices \(U_F(U)\).

There is also an exact representation formula. Decompose the bosonic Hilbert space into irreducible gauge carriers,

\[
\mathcal H_B=\bigoplus_\lambda V_\lambda\otimes\mathcal M^B_\lambda,
\qquad
b_\lambda(q)=\operatorname{Tr}_{\mathcal M^B_\lambda}(q^Q)\ge0,
\qquad
Z_B(q,U)=\sum_\lambda b_\lambda(q)\chi_\lambda(U).
\tag{4}
\]

For the corresponding fermion decomposition \(\mathcal F_N=\bigoplus_\lambda V_\lambda\otimes\mathcal M^F_\lambda\), Schur orthogonality gives

\[
R_F(q)\big|_{V_\lambda\otimes\mathcal M^F_\lambda}
=\frac{b_{\bar\lambda}(q)}{\dim V_\lambda}
1_{V_\lambda}\otimes1_{\mathcal M^F_\lambda},
\qquad
\operatorname{Tr}R_F(q)=\mathcal D_N(q).
\tag{5}
\]

The series in (4) is absolutely uniformly convergent, since \(\sum_\lambda b_\lambda(q)\dim V_\lambda=\operatorname{Tr}_{\mathcal H_B}q^Q<\infty\). Formula (5) therefore follows by termwise Haar integration. At \(q=0\), (2) is exactly the fermion-singlet projection, and its trace is the full multiplicity \(M_N\).

For every fermion operator \(A\), including a noninvariant one, define

\[
\omega_{N,q}(A)
=\frac{\operatorname{Tr}(R_F(q)A)}{\mathcal D_N(q)}
=\frac1{\mathcal D_N(q)}
\int Z_B(q,U)\operatorname{Tr}_{\mathcal F_N}(U_F(U)A)\,dU.
\tag{6}
\]

This is the reduced fermion state of the actual free singlet density matrix \(Pq^Q/\mathcal D_N(q)\). In particular,

\[
\begin{aligned}
|\omega_{N,q}(A^*B)|^2
&\le\omega_{N,q}(A^*A)\omega_{N,q}(B^*B),\\
|\omega_{N,q}(A)|&\le\|A\|.
\end{aligned}
\tag{7}
\]

Equivalently, the unnormalized integral in (6) is at most \(\mathcal D_N(q)\|A\|\) in absolute value. No factor \(\dim\mathcal F_N/M_N\) appears.

## Word Gram bound

Write the Yukawa term as \(F=\sum_A x_AB_A\), with the actual Hermitian coefficient operators \(B_A\), \(A=(I,a)\). The established [color Casimir bound](scalar-mass-laplace.md#large-mass-boundary-value) is

\[
\sum_A B_A^2\preceq S_N1,
\qquad S_N=240Nd.
\tag{8}
\]

For a word \(\mathbf a=(a_1,\ldots,a_r)\), put \(W_{\mathbf a}=B_{a_1}\cdots B_{a_r}\). Summing successively over the innermost index in \(W_{\mathbf a}^*W_{\mathbf a}\) and applying (8) gives the operator inequality

\[
\sum_{\mathbf a}W_{\mathbf a}^*W_{\mathbf a}
\preceq S_N^r1.
\tag{9}
\]

The exact integrated insertion matrix

\[
G_{\mathbf a\mathbf b}
=\omega_{N,q}(W_{\mathbf a}^*W_{\mathbf b})
\tag{10}
\]

is positive semidefinite and satisfies

\[
\operatorname{Tr}G\le S_N^r,
\qquad
\omega_{N,q}\left[\left(\sum_{\mathbf a}c_{\mathbf a}W_{\mathbf a}\right)^*
\left(\sum_{\mathbf b}c_{\mathbf b}W_{\mathbf b}\right)\right]
\le S_N^r\sum_{\mathbf a}|c_{\mathbf a}|^2.
\tag{11}
\]

These estimates hold at every order and every \(0\le q<1\). They never divide an insertion by \(\chi_F(U)\), so the antipodal zeros and the covariance-norm threshold in [large-mass expansion](large-mass-expansion.md#exact-covariance-threshold) do not create artificial singularities here.

## Scope for a connected expansion

The placement of the absolute value in (7) matters. This result bounds the absolute value of an integrated insertion. It does not bound the integral of its absolute value, does not make the fermionic trace positive at each holonomy, and does not permit replacing a holonomy-dependent bosonic contraction by an arbitrary matrix inside (6). Such a replacement changes the functional whose positivity was proved.

Even the fully summed positive contraction from (9), with the oscillator normalization included, gives only

\[
\frac1{(2N)^r}
\sum_{\mathbf a}\omega_{N,q}(W_{\mathbf a}^*W_{\mathbf a})
\le(120d)^r.
\tag{12}
\]

For \(r>1\), this is generally an \(O(N^{2r})\) estimate. An extensive connected expansion needs the cancellations that reduce its logarithmic coefficients to \(O(N^2)\); positivity of (10) alone does not furnish those cancellations. The [free interaction coefficient](free-interaction-coefficient.md) obtains the needed scaling for the two-vertex coefficient by retaining the gauge constraint and the oscillator KMS relation. No all-order connected bound, common summability domain, or fixed-mass planar limit follows from (7)–(12).
