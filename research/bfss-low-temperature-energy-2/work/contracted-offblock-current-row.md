# Contracted offblock current row

The rank-defect current-square bound survives separate numerical contractions on its two Majorana legs. This supplies an operator row estimate for moving-frame expressions without assuming that the two legs remain orthogonal or that the fermion density factorizes.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The sole algebraic input is the proved [one-flavor partial Casimir bound](offblock-yukawa-square.md#partial-casimir). The deductions below are new and have not undergone independent review.

## Contracted bilinear

Fix a color partition \(n=\sum_i n_i\), and write

\[
\Delta=n^2-\sum_i n_i^2,
\qquad
D=\frac{n^3-\sum_i n_i^3}{4}
+3\sum_i n_i(n_i-1)(n-n_i)
\le\frac72n\Delta.
\tag{1}
\]

Let \(V=\mathfrak{su}(n)\) be its real trace-orthonormal color space, \(\mathfrak m\subset V\) the offblock subspace, and \(f^{abc}\) the structure constants. Let \(\mathcal K\) be an arbitrary finite real one-particle space with Majoranas \(\chi(u)\), normalized by
\(\{\chi(u),\chi(v)\}=\langle u,v\rangle\).
For arbitrary real maps \(M_1,M_2:V\to\mathcal K\), define

\[
r_a(M_1,M_2)
=-\frac i2\sum_{b,c}f^{abc}
[\chi(M_1e_b),\chi(M_2e_c)],
\qquad a\in\mathfrak m.
\tag{2}
\]

These are self-adjoint, pure Clifford-degree-two operators. The commutator retains the correct scalar subtraction when the two images overlap. Then

\[
\boxed{
\sum_{a\in\mathfrak m}r_a(M_1,M_2)^2
\preceq16D\,\lVert M_1\rVert^2\lVert M_2\rVert^2\,1
\preceq56n\Delta\,\lVert M_1\rVert^2\lVert M_2\rVert^2\,1.
}
\tag{3}
\]

No condition on the relative position of \(\operatorname{Ran}M_1\) and \(\operatorname{Ran}M_2\) is needed. In particular the target can contain slow and fast Majoranas with arbitrary correlations.

## Two-copy polarization

Start with two independent copies \(\chi^1,\chi^2\) of the adjoint Majorana family. Their union is one CAR system. Define

\[
q_a(\chi)=-\frac i2f^{abc}\chi_b\chi_c,
\qquad
\chi^{\pm}=(\chi^1\pm\chi^2)/\sqrt2,
\qquad
r_a=-if^{abc}\chi_b^1\chi_c^2.
\tag{4}
\]

The two \(\pm\) families are again independent canonical Majoranas, and direct expansion gives

\[
r_a=q_a(\chi^+)-q_a(\chi^-).
\tag{5}
\]

For each flavor separately, the partial Casimir theorem gives \(\sum_{a\in\mathfrak m}q_a^2\preceq D\). Operator Cauchy–Schwarz in (5) therefore gives

\[
\sum_{a\in\mathfrak m}r_a^2
\preceq2\sum_a\bigl[q_a(\chi^+)^2+q_a(\chi^-)^2\bigr]
\preceq4D.
\tag{6}
\]

This statement holds on the whole two-copy Clifford module. It has no tensor-product-state hypothesis.

## CAR contraction

For a real contraction \(T:V_1\to V_2\), there is a unital completely positive map \(\Phi_T:\operatorname{Cl}(V_1)\to\operatorname{Cl}(V_2)\) satisfying

\[
\begin{aligned}
\Phi_T(\chi(u))&=\chi(Tu),\\
\Phi_T\left(\chi(u)\chi(v)-\frac12\langle u,v\rangle\right)
&=\chi(Tu)\chi(Tv)-\frac12\langle Tu,Tv\rangle.
\end{aligned}
\tag{7}
\]

An explicit construction is useful here. Embed \(V_1\) isometrically into \(V_2\oplus V_1\) by
\(u\mapsto Tu\oplus(1-T^*T)^{1/2}u\).
The induced Clifford homomorphism, followed by the even tracial expectation on the auxiliary Clifford factor, is unital and completely positive and gives (7). Thus no positivity of a fermion path integrand is involved.

First assume \(\lVert M_1\rVert,\lVert M_2\rVert\le1\). The map

\[
T:V\oplus V\to\mathcal K,
\qquad T(u,v)=\frac{M_1u+M_2v}{\sqrt2}
\tag{8}
\]

is a contraction. Apply (7) to the pure degree-two operators in (4). It gives exactly

\[
\Phi_T(r_a)=\frac12r_a(M_1,M_2).
\tag{9}
\]

Kadison's inequality, summed over the same offblock row, now gives

\[
\frac14\sum_a r_a(M_1,M_2)^2
=\sum_a\Phi_T(r_a)^2
\preceq\Phi_T\left(\sum_a r_a^2\right)
\preceq4D.
\tag{10}
\]

This proves (3) for contractions. Normalize each nonzero map separately and use bilinearity to obtain the displayed \(\lVert M_1\rVert^2\lVert M_2\rVert^2\) factor. If either map is zero the result is immediate.

For comparison, applying one common contraction directly to \(q_a\) gives
\(\sum_a q_a(M)^2\preceq D\lVert M\rVert^4\).
In the normalization (2), \(r_a(M,M)=2q_a(M)\), so its corresponding bound is \(4D\lVert M\rVert^4\). These factors distinguish the original quadratic current from its two-leg polarization.

## Row and product use

A further numerical contraction on the offblock row costs only its operator norm. If \(L:\mathbb C^{\dim\mathfrak m}\to\mathbb C^s\) and
\(R_\mu=\sum_a L_{\mu a}r_a(M_1,M_2)\), then

\[
\boxed{
\sum_\mu R_\mu^*R_\mu
\preceq\lVert L\rVert^2\sum_a r_a(M_1,M_2)^2
\preceq16D\lVert L\rVert^2
\lVert M_1\rVert^2\lVert M_2\rVert^2.
}
\tag{11}
\]

The first inequality follows by factoring the positive numerical matrix \(\lVert L\rVert^2I-L^*L\). It does not require the current entries to commute. Consequently a pair of such rows can be combined through the standard operator row–column estimate

\[
\left\lVert\sum_a A_a^*B_a\right\rVert
\le\left\lVert\sum_a A_a^*A_a\right\rVert^{1/2}
\left\lVert\sum_a B_a^*B_a\right\rVert^{1/2}.
\tag{12}
\]

For a bounded even Clifford polynomial with grades zero, two and four, its grade-four part can also be extracted without any mode-count loss. Let \(\Phi_t\) be the uniform CAR attenuation with one-particle map \(tI\). It multiplies grade \(j\) by \(t^j\). Therefore

\[
\Pi_4=2\Phi_1-4\Phi_{1/\sqrt2}+2\Phi_0,
\qquad
\lVert\Pi_4(A)\rVert\le8\lVert A\rVert
\tag{13}
\]

on that three-grade subspace. The formula kills grades zero and two and equals one on grade four. It is a bounded linear extraction, not a positive projection.

Equations (11)–(13) can be used for contracted current products in a connection remainder once their numerical leg maps and row factors are identified. They do not assert a factorization of a particular moving-slice remainder. Nor may an unsymmetrized product \(\chi(M_1e_b)\chi(M_2e_c)\) be substituted for (2) without retaining its scalar contraction. The proven result is the complete contracted degree-two row theorem and its bounded degree-four extraction.
