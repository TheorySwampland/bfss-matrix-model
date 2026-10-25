# Logarithmic curvature pinching obstruction

Logarithmic singular-value control of a commutator is insufficient to repeat the ordinary spectral-pinching estimate with a dimension-linear residual profile bound. The obstruction persists even when the commutator has rank two. It also persists under a uniformly bounded normalized weak Schatten \(1/3\) quantity, the exponent produced by the first pinched-curvature estimate.

The example below has singleton spectral bins for every offset, so choosing a better offset cannot repair it. It concerns the proposed next-pinching argument. It is not a counterexample to a gauge-orbit entropy bound, to the BFSS target, or to a recursive construction retaining the exact source of its curvature. In particular, its normalized Hilbert–Schmidt commutator energy is large.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The proof is elementary and uses no external theorem beyond finite-dimensional matrix inequalities proved below. The earlier [potential-sensitive pair cover](potential-sensitive-pair-cover.md) is compatible with the example because that cover retains Hilbert–Schmidt commutator control.

## Profile convention

For any matrix \(T\), let \(\nu_a(T)\) count singular values at least \(a>0\). Define

\[
J_\tau(T)=\sum_{s\ge0}\nu_{2^s\tau}(T).
\tag{1}
\]

Equivalently, a singular value in \([2^s\tau,2^{s+1}\tau)\) contributes \(s+1\). A singular value \(z\ge\tau\) contributes exactly \(1+\lfloor\log_2(z/\tau)\rfloor\); a smaller singular value contributes zero.

The construction uses \(\tau=h=1\). Rescaling the matrices gives analogous statements at other fixed positive widths.

## Cauchy displacement pair

Let \(m\ge2\) and \(n=2m\). Define the real \(m\times m\) matrix

\[
C_{ab}=\frac1{2(a-b)+1},\qquad 1\le a,b\le m.
\tag{2}
\]

For \(M>0\), set

\[
\begin{aligned}
A&=\operatorname{diag}(2,4,\ldots,2m,1,3,\ldots,2m-1)
-\frac{2m+1}{2}I_n,\\
B&=M\begin{pmatrix}0&C\\ C^T&0\end{pmatrix}.
\end{aligned}
\tag{3}
\]

Both matrices are real symmetric and traceless. If \(\mathbf 1\in\mathbb R^m\) denotes the all-ones column, then the entrywise cancellation in (2) gives

\[
R:=[A,B]
=M\begin{pmatrix}
0&\mathbf 1\mathbf 1^T\\
-\mathbf 1\mathbf 1^T&0
\end{pmatrix}.
\tag{4}
\]

Thus \(R\) has rank two and exactly two nonzero singular values, both equal to \(Mm\).

The eigenvalues of \(A\) are consecutive numbers at spacing one. Every half-open bin \([t+\ell,t+\ell+1)\), for every offset \(t\in[0,1)\), contains at most one eigenvalue. Consequently the pinching \(\mathcal P_t\) associated with these bins is the projection onto the diagonal in the displayed eigenbasis. Since \(B\) has zero diagonal,

\[
\mathcal P_t(B)=0,
\qquad E_t:=B-\mathcal P_t(B)=B
\quad\text{for every }t.
\tag{5}
\]

## Singular-value lower bound

Every singular value of \(C\) is at least \(1/m\). To prove this, consider its symmetric part

\[
S=\frac{C+C^T}{2},
\qquad
S_{aa}=1,
\qquad
S_{ab}=-\frac1{4(a-b)^2-1}\quad(a\ne b).
\tag{6}
\]

The telescoping identity

\[
\sum_{d=1}^{L}\frac1{4d^2-1}
=\frac12\left(1-\frac1{2L+1}\right)
\tag{7}
\]

shows that the diagonal-dominance margin in row \(a\) is

\[
1-\sum_{b\ne a}|S_{ab}|
=\frac12\left(\frac1{2a-1}+\frac1{2m-2a+1}\right)
\ge\frac1m.
\tag{8}
\]

The last inequality follows because the two denominators sum to \(2m\). For every \(z\in\mathbb C^m\), bounding each off-diagonal quadratic term by \(|S_{ab}|(|z_a|^2+|z_b|^2)\) therefore gives

\[
z^*Sz\ge\frac1m\|z\|^2.
\tag{9}
\]

Since \(S\) is the Hermitian part of \(C\), Cauchy–Schwarz implies

\[
\|Cz\|\,\|z\|
\ge\operatorname{Re}(z^*Cz)
=z^*Sz
\ge\frac1m\|z\|^2.
\tag{10}
\]

Hence \(\sigma_{\min}(C)\ge1/m\). The singular values of the symmetric block matrix in (3) are those of \(C\), each repeated twice. All \(n\) singular values of \(B\) consequently satisfy

\[
\sigma_a(B)\ge M/m.
\tag{11}
\]

## Pure logarithmic input

Take \(M=e^n\). Equations (1), (4), and (11) give

\[
\begin{aligned}
J_1(R)
&=2\bigl(1+\lfloor\log_2(Mm)\rfloor\bigr)
=O(n),\\
J_1(E_t)
&=J_1(B)
\ge n\bigl(1+\lfloor\log_2(M/m)\rfloor\bigr)\\
&\ge\frac{n}{\log2}(n-\log m)
\ge\frac{n^2}{2\log2}.
\end{aligned}
\tag{12}
\]

The final inequality uses \(\log m\le m=n/2\). Thus no absolute constant \(C_0\) can make

\[
J_1\bigl(B-\mathcal P_t(B)\bigr)
\le C_0n+C_0J_1([A,B])
\tag{13}
\]

hold for a suitable offset \(t\) for every Hermitian pair. In fact it fails for every offset in this family. The same example disproves a bound of the form \(Cn\,\Phi(J_1([A,B])/n)\) for any fixed function \(\Phi\) bounded on bounded intervals.

Replacing \(J_1\) by \(\operatorname{Tr}\log(1+|\cdot|)\) does not change this conclusion: the input trace logarithm is \(2\log(1+Mm)=O(n)\), whereas the residual trace logarithm is at least \(n\log(1+M/m)=\Omega(n^2)\).

## Weak Schatten input

For \(p>0\), define the normalized weak Schatten quantity in its \(p\)-power convention by

\[
W_p(T)=\sup_{a>0}\frac{a^p\nu_a(T)}n.
\tag{14}
\]

For the rank-two commutator (4), this quantity is exactly

\[
W_p(R)=\frac{(Mm)^p}{m}=M^p m^{p-1}.
\tag{15}
\]

Choose

\[
M=m^{1/p-1}.
\tag{16}
\]

Then \(W_p(R)=1\), while every residual singular value is at least

\[
M/m=m^{1/p-2}.
\tag{17}
\]

For each fixed \(p<1/2\), equations (1), (5), and (17) imply

\[
\boxed{
W_p([A,B])=1,
\qquad
J_1\bigl(B-\mathcal P_t(B)\bigr)
\ge n(1/p-2)\log_2m
\quad\text{for every }t.
}
\tag{18}
\]

In particular, for \(p=1/3\), take \(M=m^2\). The commutator has two singular values \(m^3\), so

\[
W_{1/3}([A,B])=1,
\qquad
J_1(E_t)\ge n\bigl(1+\lfloor\log_2m\rfloor\bigr).
\tag{19}
\]

This specialization already has \(J_1([A,B])=2(1+\lfloor3\log_2m\rfloor)=O(\log n)\), so it also disproves (13). The earlier exponential-amplitude specialization provides the separate linear-input versus quadratic-output comparison in (12).

It follows that a uniformly bounded normalized weak Schatten \(1/3\) curvature quantity cannot by itself yield a bound \(J_1(E_t)\le Cn\) in the next ordinary pinching. This example also obeys the pointwise tail envelope

\[
\nu_a(R)\le n\min\{1,a^{-1/3}\},
\qquad a>0,
\tag{20}
\]

so retaining that envelope instead of its supremum in (14) does not remove the obstruction.

## Exact source requirement

The normalized Hilbert–Schmidt commutator energy of (3) is

\[
e=\frac1n\|[A,B]\|_{\mathrm{HS}}^2=M^2m.
\tag{21}
\]

In the weak Schatten \(1/3\) specialization, \(e=m^5\), so this is not a bounded-potential family. Nor has the commutator (4) been realized here as the precise curvature inherited from a bounded-potential first pinching.

The obstruction therefore isolates the necessary information for a recursive argument: logarithmic profiles and normalized weak Schatten \(1/3\) tails alone discard too much of the relation between the inherited curvature, its original off-block factors, and the remaining matrices. A successful continuation must retain additional source structure or use a different decomposition. No entropy or BFSS counterexample is claimed.
