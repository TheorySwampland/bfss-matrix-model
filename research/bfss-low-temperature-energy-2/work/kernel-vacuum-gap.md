# Kernel vacuum gap

The trace square-root Jensen gap controls the trace norm of an operator's adjoint restricted to its kernel. The constant is sharp among finite square operators. Applied to the full two-matrix BFSS vacuum energy, this gives a lower bound involving the complete matrix centralizer, without an inertia denominator.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new finite-dimensional operator deduction. The BFSS normalization is fixed in [two-matrix vacuum profile](two-matrix-vacuum-profile.md). All nine bosonic coordinates and all sixteen adjoint Majorana flavors remain present in that application. No general-rank distance-to-normal estimate is proved, and this deduction has not undergone independent review.

## Kernel inequality

Let \(T\) be an operator on a finite-dimensional complex Hilbert space. Put

\[
\begin{aligned}
A&=(T^*T)^{1/2},
&B&=(TT^*)^{1/2},\\
C&=\left(\frac{A^2+B^2}{2}\right)^{1/2},
&P&=P_{\ker T},\\
J(T)&=\operatorname{Tr}C-\operatorname{Tr}A.
\end{aligned}
\tag{1}
\]

The two square roots \(A,B\) are isospectral. Operator concavity of the square root gives

\[
S=\frac{A+B}{2},
\qquad D=\frac{A-B}{2},
\qquad L=C-S\succeq0,
\qquad J(T)=\operatorname{Tr}L.
\tag{2}
\]

Since \(AP=0\), one has \(DP=-SP\). The exact identity

\[
C^2-S^2=D^2=SL+LS+L^2
\tag{3}
\]

therefore gives, after compression to \(P\),

\[
R=SP,\qquad Q=LP,
\qquad
R^*R=R^*Q+Q^*R+Q^*Q.
\tag{4}
\]

Rearranging yields

\[
(R-Q)^*(R-Q)=2Q^*Q,
\qquad
\|R-Q\|_1=\sqrt2\,\|Q\|_1.
\tag{5}
\]

The triangle inequality and the trace ideal property imply

\[
\|R\|_1
\le(1+\sqrt2)\|Q\|_1
\le(1+\sqrt2)\|L\|_1
=(1+\sqrt2)J(T).
\tag{6}
\]

Finally, \(BP=2SP=2R\), and polar decomposition gives \(\|T^*P\|_1=\|BP\|_1\). Hence

\[
\boxed{
J(T)\ge c_*\|T^*P_{\ker T}\|_1,
\qquad
c_*:=\frac{\sqrt2-1}{2}
=\frac1{\sqrt2}-\frac12.
}
\tag{7}
\]

No inverse, spectral gap, dimension factor, or normality hypothesis occurs in this proof. The norm in (7) is the trace norm of the map from \(\ker T\) into the ambient Hilbert space.

## Sharp constant

For \(m\ge1\), take the \((m+1)\times(m+1)\) weighted upper shift

\[
T_{i,i+1}=w_i=\frac{m+1-i}{m},
\quad 1\le i\le m,
\qquad T_{ij}=0\ \text{otherwise}.
\tag{8}
\]

Then \(\ker T=\operatorname{span}\{e_1\}\) and \(\|T^*P_{\ker T}\|_1=w_1=1\). Both \(T^*T\) and \(TT^*\) are diagonal. With \(w_0=w_{m+1}=0\),

\[
J(T)=\sum_{i=0}^m g(w_i,w_{i+1}),
\qquad
g(a,b)=\sqrt{\frac{a^2+b^2}{2}}-\frac{a+b}{2}.
\tag{9}
\]

The first summand is \(g(0,1)=c_*\), and the last is \(c_*/m\). For \(a,b\ge0\), \(a+b>0\), rationalization gives

\[
0\le g(a,b)
=\frac{(a-b)^2}
{4\left(\sqrt{(a^2+b^2)/2}+(a+b)/2\right)}
\le\frac{(a-b)^2}{4(a+b)}.
\tag{10}
\]

For the interior summands, \(|w_i-w_{i+1}|=1/m\) and \(w_i+w_{i+1}\) is an odd positive integer divided by \(m\). Thus their sum is \(O((\log m)/m)\), and

\[
\boxed{J(T)\longrightarrow c_*.}
\tag{11}
\]

Consequently the constant in (7) cannot be increased for arbitrary finite square operators. This does not establish sharpness after restricting \(T\) to a matrix derivation.

## Two-matrix application

Let \(M=B_1+iB_2\), where \(B_1,B_2\) are Hermitian and the other seven spatial centers vanish. On \(\operatorname{End}(\mathbb C^n)\) with its Hilbert–Schmidt metric, define

\[
\mathfrak Z(M)=\{X:MX=XM\},
\qquad P_M=P_{\mathfrak Z(M)}.
\tag{12}
\]

The scalar color direction contributes zero to every expression below, so the full matrix space and its tracefree subspace give the same nonzero trace norms. Since

\[
\operatorname{ad}_M^*=\operatorname{ad}_{M^*},
\qquad E_{\rm vac}(B)=4J(\operatorname{ad}_M),
\tag{13}
\]

equation (7) gives

\[
\boxed{
E_{\rm vac}(B)
\ge2(\sqrt2-1)
\left\|\operatorname{ad}_{M^*}P_M\right\|_1.
}
\tag{14}
\]

The coefficient in (13) is the complete affine BFSS coefficient: the eight positive bosonic frequency copies contribute \(4\operatorname{Tr}\sqrt{\mathcal I}\), and the sixteen-flavor Majorana vacuum contributes \(-2\operatorname{Tr}\sqrt{\mathcal A_+}-2\operatorname{Tr}\sqrt{\mathcal A_-}\). Formula (14) does not select a spinor or remove any charged fermion states.

The right side vanishes exactly when \(M\) is normal. One direction is immediate. Conversely, if it vanishes, then \(M\in\mathfrak Z(M)\) implies \([M^*,M]=0\). This is a zero-set statement, without a quantitative distance estimate.

The local heat weight \(\tau E_{\rm vac}+N\mathcal P_{\tau,L}/2\) therefore retains either the bound (14) or the frequency-profile bound in the companion note. Their sum cannot be substituted for \(E_{\rm vac}\) without dividing coefficients; their maximum is a valid lower bound, and any convex combination is also valid.

## Trace norm and rank

The trace norm in (14) should not be replaced by a Hilbert–Schmidt norm when seeking distance information. Let \(M=S_n\) be the upper shift with all \(n-1\) nonzero entries equal to one. Its commutant has the orthonormal basis

\[
E_k=\frac{S_n^k}{\sqrt{n-k}},
\qquad 0\le k\le n-1.
\tag{15}
\]

For \(k\ge1\), the matrix \([S_n^*,S_n^k]\) has two nonzero boundary entries of modulus one. Outputs for distinct \(k\) are Hilbert–Schmidt orthogonal, while the \(k=0\) output is zero. Consequently

\[
\begin{aligned}
\left\|\operatorname{ad}_{S_n^*}P_{S_n}\right\|_{\rm HS}^2
&=2\sum_{j=1}^{n-1}\frac1j,\\
\left\|\operatorname{ad}_{S_n^*}P_{S_n}\right\|_1
&=\sqrt2\sum_{j=1}^{n-1}\frac1{\sqrt j}
\sim2\sqrt{2n}.
\end{aligned}
\tag{16}
\]

The strictly upper Schur part of \(S_n\) has Hilbert–Schmidt square \(n-1\). Thus the Hilbert–Schmidt norm in the first line grows too slowly to control that Schur quantity uniformly, whereas the trace norm has the matching square-root rank scale. This example concerns Schur departure, not the optimal distance to a normal matrix: closing the shift by one corner entry already gives a normal cyclic shift at Hilbert–Schmidt distance one.

## Rank two distance

For \(n=2\), a direct calculation gives a genuine distance bound. Subtracting a scalar, multiplying \(M\) by a phase, and conjugating unitarily put its Schur form in the shape

\[
M=\begin{pmatrix}t&z\\0&-t\end{pmatrix},
\qquad t,z\ge0.
\tag{17}
\]

Set \(a=\sqrt{t^2+z^2/4}\) and \(b=z/2\). The Hermitian real and imaginary parts have orthogonal Pauli vectors of lengths \(a\ge b\). Hence

\[
J(\operatorname{ad}_M)
=2\left(a+b-\sqrt{a^2+b^2}\right)
\ge2(2-\sqrt2)b.
\tag{18}
\]

A normal \(2\times2\) matrix has parallel Pauli vectors for its Hermitian real and imaginary parts. The nearest such pair is the best rank-one approximation to the two-column real matrix with singular values \(a,b\). With the trace metric, its squared error is \(2b^2\). Therefore

\[
\boxed{
J(\operatorname{ad}_M)
\ge2(\sqrt2-1)
\inf_{Z\ {m normal}}\|M-Z\|_{\rm HS},
\qquad n=2.
}
\tag{19}
\]

Equality is attained at \(t=0\), a nonzero nilpotent upper shift. The transformations preceding (17) preserve both sides. No general-rank extension of (19) is asserted.

## Limit

The new general-rank result is the kernel trace-norm bound (14). A dimension-uniform comparison between \(\|\operatorname{ad}_{M^*}P_M\|_1\) and the distance of \(M\) to normal matrices remains unproved. The centralizer consists of matrices commuting with \(M\); an arbitrary Schur triangular part does not belong to it and cannot be inserted as a test vector.

Neither (14) nor the rank-two distance calculation establishes the global weighted orbit-cover estimate. They provide further exact local vacuum information while retaining the full original fermion module.
