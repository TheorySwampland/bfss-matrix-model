# Valley commuting approximation

This note proves a constructive, dimension-independent approximation theorem for nine Hermitian matrices with bounded total normalized Hilbert–Schmidt norm and small commutators in that norm. No operator-norm hypothesis or discarded spectral tail is required. The commuting approximation preserves each trace and does not increase any individual Hilbert–Schmidt norm.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The radial reduction, weighted compression estimate, explicit bounded-tuple recursion, and constant below passed independent algebra and geometric audits. This is a finite-matrix geometric result. It supplies neither a smooth selection of approximants nor an IMS partition, heat-trace bound, or any of the requested BFSS thermal limits.

## Theorem

Write

\[
\tau_N(A)=N^{-1}\operatorname{Tr}A,\qquad
\|A\|_{2,N}=\tau_N(A^\dagger A)^{1/2}.
\]

Let \(Y_1,\ldots,Y_9\) be Hermitian matrices with

\[
\sum_{i=1}^9\|Y_i\|_{2,N}^2=1,\qquad
\varepsilon=\left(\sum_{i,j=1}^9
\|[Y_i,Y_j]\|_{2,N}^2\right)^{1/2}.
\tag{1}
\]

The commutator sum is over ordered pairs. There are mutually commuting Hermitian matrices \(C_1,\ldots,C_9\) such that

\[
\boxed{
\left(\sum_{i=1}^9\|Y_i-C_i\|_{2,N}^2\right)^{1/2}
\le64\varepsilon^{1/13122}.
}
\tag{2}
\]

The construction additionally satisfies

\[
\tau_N(C_i)=\tau_N(Y_i),\qquad
\|C_i\|_{2,N}\le\|Y_i\|_{2,N}.
\tag{3}
\]

In particular, traceless input has traceless commuting approximants in the same closed unit ball. For \(\varepsilon=0\), take \(C_i=Y_i\). For \(\varepsilon\ge1\), the scalar choices \(C_i=\tau_N(Y_i)1_N\) prove (2)–(3). It remains to treat \(0<\varepsilon<1\).

The small exponent is explicit and is not claimed to be optimal. If the hypothesis is instead \(\max_{i,j}\|[Y_i,Y_j]\|_{2,N}\le\delta\), then \(\varepsilon\le\sqrt{72}\delta\), which can be substituted in (2).

For arbitrary positive total norm \(R=(\sum_i\|Y_i\|_{2,N}^2)^{1/2}\), scaling gives the homogeneous version

\[
\inf_{\substack{[C_i,C_j]=0\\C_i=C_i^\dagger}}
\left(\sum_i\|Y_i-C_i\|_{2,N}^2\right)^{1/2}
\le64R\left[
\frac{(\sum_{i,j}\|[Y_i,Y_j]\|_{2,N}^2)^{1/2}}{R^2}
\right]^{1/13122}.
\tag{4}
\]

## Random spectral bin

Let \(A=A^\dagger\), let \(B_j=B_j^\dagger\), and fix a bin width \(s>0\). For a uniformly shifted partition of the real line into intervals of width \(s\), let \(P_b\) be the spectral projections of \(A\) in those intervals and let

\[
\mathcal E(B)=\sum_bP_bBP_b.
\]

Two eigenvalues \(a_u,a_v\) are separated with probability

\[
\min\{1,|a_u-a_v|/s\}\le |a_u-a_v|/s.
\]

In an eigenbasis of \(A\), Cauchy–Schwarz therefore gives

\[
\begin{aligned}
\mathbb E\|B-\mathcal E(B)\|_{2,N}^2
&\le\frac1{sN}\sum_{u,v}|a_u-a_v|\,|B_{uv}|^2\\
&\le s^{-1}\|[A,B]\|_{2,N}\|B\|_{2,N}.
\end{aligned}
\tag{5}
\]

This estimate does not involve \(\|A\|_{\rm op}\) or \(\|B\|_{\rm op}\). Summing (5) permits one common shift for a finite family. Empty bins do not contribute, so the number or extent of possible bins incurs no additional factor.

The construction is finite: the partition changes only when the shift crosses an eigenvalue modulo \(s\). Testing a point in each interval between those finitely many breakpoints finds a shift with error no larger than the average. Repeated or boundary eigenvalues cause no problem after choosing a shift outside the finite breakpoint set.

## Bounded tuple

We first prove an explicit auxiliary statement. If \(A_1,\ldots,A_k\) are Hermitian contractions in a finite block-diagonal matrix algebra equipped with a normalized tracial state, and

\[
\max_{i,j}\|[A_i,A_j]\|_2\le t,
\]

then they admit commuting Hermitian contraction approximants \(B_i\) with

\[
\left(\sum_i\|A_i-B_i\|_2^2\right)^{1/2}
\le A_k t^{\alpha_k},\qquad
\alpha_k=3^{-(k-1)}.
\tag{6}
\]

For \(2\le k\le9\), constants may be specified by

\[
A_2=\sqrt2,\qquad
A_k=\sqrt{k}+A_{k-1}
\left(1+4\sqrt{k-1}\right)^{3^{-(k-2)}}\quad(k\ge3).
\tag{7}
\]

Every step preserves each trace and decreases each individual Hilbert–Schmidt norm. The same statement is therefore available after passing to any of the block algebras created during the construction.

For \(t\ge1\), replace each matrix by its scalar trace times the identity. The tuple error is at most \(\sqrt{k}\), and the constants in (7) are at least \(\sqrt{k}\). If \(t=0\), no change is needed. Suppose \(0<t<1\). Apply (5) to \(A_1\), with \(s=t^{1/3}\), and all the other matrices simultaneously. A shift exists with

\[
S:=\sum_{j=2}^k\|A_j-\mathcal E(A_j)\|_2^2
\le(k-1)t/s=(k-1)t^{2/3}.
\tag{8}
\]

Replace \(A_1\) inside each resulting block by its scalar mean, and replace \(A_j\), \(j\ge2\), by \(\mathcal E(A_j)\). Each spectral interval has width \(s\), so its variance is at most \(s^2/4\). Thus the first replacement has total tuple error at most

\[
\sqrt{s^2/4+S}\le\sqrt{k}\,t^{1/3}.
\tag{9}
\]

All replacement matrices are contractions. The first one is central in the new block algebra. For \(j,l\ge2\), put \(E_j=A_j-\mathcal E(A_j)\). Expanding the difference of commutators, using the contraction bounds, gives

\[
\begin{aligned}
\|[\mathcal E(A_j),\mathcal E(A_l)]\|_2
&\le t+2\|E_j\|_2+2\|E_l\|_2\\
&\le t+4\sqrt S\\
&\le(1+4\sqrt{k-1})t^{1/3}.
\end{aligned}
\tag{10}
\]

Recurse on the remaining \(k-1\) matrices inside this block algebra. The previous central matrix remains unchanged. The tuple triangle inequality, the induction hypothesis valid for all positive error parameters, and \(t^{1/3}\le t^{\alpha_k}\) prove (6)–(7). For \(k=2\), the initial replacement already gives a commuting pair with error at most \(\sqrt{5/4}\,t^{1/3}\), proving the stated base constant.

This proof also applies to direct sums with nonuniform trace weights: the entrywise sum in (5), conditional expectation, scalar variance bound, and normalized Cauchy–Schwarz inequality all use the same given tracial state. No estimate uses the smallest block size.

Pinching and replacement by block means are orthogonal projections in the tracial Hilbert–Schmidt space. Scalar replacement in the \(t\ge1\) branch has the same property. This proves trace preservation and the individual norm contraction.

For transparency, one rational upper chain following (7) is

| \(k\) | Upper bound for \(A_k\) |
| --- | --- |
| 3 | \(5\) |
| 4 | \(8.5\) |
| 5 | \(11.6\) |
| 6 | \(14.398\) |
| 7 | \(17.19198\) |
| 8 | \(20.090748\) |
| 9 | \(23.13093<24\) |

For \(k=4,\ldots,9\), bound the successive root factors in (7) by \(1.3,1.1,1.03,1.01,1.004,1.002\), respectively. Their verification reduces to raising positive rational numbers to the integer powers \(9,27,81,243,729,2187\). Bound the corresponding square roots by \(2,2.25,2.45,2.65,2.83,3\). For \(k=3\), the root factor is less than two. Hence the explicit consequence needed below is

\[
\left(\sum_{i=1}^9\|A_i-B_i\|_2^2\right)^{1/2}
\le24t^{1/6561}.
\tag{11}
\]

## Radial pinching

Set

\[
T=\left(\sum_{i=1}^9Y_i^2\right)^{1/2}.
\]

The key commutator estimate is

\[
\sum_i\|[T,Y_i]\|_{2,N}^2\le2\varepsilon^2.
\tag{12}
\]

To prove it, introduce the Hermitian row dilation on ten copies of \(\mathbb C^N\),

\[
\mathbb D=
\begin{pmatrix}
0&Y_1&\cdots&Y_9\\
Y_1&0&\cdots&0\\
\vdots&\vdots&&\vdots\\
Y_9&0&\cdots&0
\end{pmatrix},
\qquad
\mathbb Y_i=\operatorname{diag}(Y_i,\ldots,Y_i).
\]

The upper-left block of \(|\mathbb D|\) is \(T\). In an eigenbasis of \(\mathbb D\), the scalar inequality \(||x|-|y||\le|x-y|\) gives

\[
\|[|\mathbb D|,\mathbb Y_i]\|_{\rm HS}^2
\le\|[\mathbb D,\mathbb Y_i]\|_{\rm HS}^2
=2\sum_j\|[Y_j,Y_i]\|_{\rm HS}^2.
\]

Keep the upper-left block on the left, sum over \(i\), and divide by \(N\), not by the dimension \(10N\) of the dilation. This proves (12).

Apply (5) to \(T\), with unit-width shifted bins, and all nine \(Y_i\). There is a choice of projections \(P_b\) such that, with

\[
B_i=\sum_bP_bY_iP_b,\qquad
\eta^2=\sum_i\|Y_i-B_i\|_{2,N}^2,
\]

one has

\[
\eta^2
\le\sum_i\|[T,Y_i]\|_{2,N}\|Y_i\|_{2,N}
\le\sqrt2\,\varepsilon.
\tag{13}
\]

For each nonempty bin let \(M_b>0\) be its upper endpoint, \(w_b=\operatorname{rank}(P_b)/N\), and \(h_b=w_bM_b^2\). Since \(T\ge0\), one can take the shift strictly between zero and one, so every occupied upper endpoint is positive. Two important bounds are

\[
\boxed{
\|Y_iP_b\|_{\rm op}\le M_b,\qquad
H:=\sum_bh_b\le\tau_N((T+1)^2)\le4.
}
\tag{14}
\]

For the first, \(Y_i^2\le T^2\), so

\[
\|Y_iP_bv\|^2
\le\langle P_bv,T^2P_bv\rangle
\le M_b^2\|P_bv\|^2.
\]

This controls the complete column \(Y_iP_b\), including its component outside the bin. For the second, each eigenvalue in bin \(b\) obeys \(M_b\le T+1\) on that bin, while \(\tau_N(T^2)=1\) and \(\tau_N(T)\le1\).

No high-amplitude bin is discarded. An arbitrarily large value of \(M_b\) is permitted, with its actual weight \(h_b\) retained in all subsequent sums.

## Weighted commutator

Write \(B_{bi}=P_bY_iP_b\), and set

\[
\begin{aligned}
a_b^2&=\sum_{i,j}\|P_b[Y_i,Y_j]P_b\|_{2,N}^2,\\
e_{bi}&=\|(1-P_b)Y_iP_b\|_{2,N},\qquad
e_b^2=\sum_i e_{bi}^2.
\end{aligned}
\]

Orthogonality of the blocks gives

\[
\sum_ba_b^2\le\varepsilon^2,\qquad
\sum_be_b^2=\eta^2.
\tag{15}
\]

The normalized trace on the rank-\(n_b\) bin is \(\tau_b=\operatorname{Tr}/n_b\). Thus an operator supported in that bin has \(\|\cdot\|_{2,b}=w_b^{-1/2}\|\cdot\|_{2,N}\). Define the relative contraction commutator

\[
c_b=\max_{i,j}
\|[B_{bi}/M_b,B_{bj}/M_b]\|_{2,b}.
\]

The compression identity and the full-column bound in (14) imply

\[
\begin{aligned}
[B_{bi},B_{bj}]
={}&P_b[Y_i,Y_j]P_b
-P_bY_i(1-P_b)Y_jP_b
+P_bY_j(1-P_b)Y_iP_b,\\
\|[B_{bi},B_{bj}]\|_{2,N}
\le{}&\|P_b[Y_i,Y_j]P_b\|_{2,N}
+M_b(e_{bi}+e_{bj}).
\end{aligned}
\tag{16}
\]

For distinct \(i,j\), \(e_{bi}+e_{bj}\le\sqrt2\,e_b\); the diagonal commutator is zero. It follows that

\[
\begin{aligned}
h_bc_b&\le\sqrt{w_b}\,a_b+\sqrt{2h_b}\,e_b,\\
\sum_bh_bc_b
&\le\varepsilon+\sqrt{2H}\,\eta
\le\varepsilon+2\sqrt2\,\eta.
\end{aligned}
\tag{17}
\]

The weights are crucial: neither a supremum over the bin amplitudes nor a lower bound on their ranks is used.

## Completion of the construction

Put \(\alpha=1/6561\). Apply (11) to the contraction tuple \(B_{bi}/M_b\) separately inside each bin, using its own normalized trace. Let \(C_{bi}\) be the rescaled commuting approximants and put \(C_i=\bigoplus_bC_{bi}\). Then

\[
\sum_i\|B_{bi}-C_{bi}\|_{2,N}^2
\le576h_bc_b^{2\alpha}.
\]

The off-bin error \(Y_i-B_i\) is orthogonal to the block-diagonal error \(B_i-C_i\). Weighted Jensen, with \(0<2\alpha<1\), gives

\[
\begin{aligned}
\sum_i\|Y_i-C_i\|_{2,N}^2
&\le\eta^2+576\sum_bh_bc_b^{2\alpha}\\
&\le\eta^2+576H^{1-2\alpha}
\left(\sum_bh_bc_b\right)^{2\alpha}\\
&\le\sqrt2\,\varepsilon
+576\,4^{1-2\alpha}
\left(\varepsilon+2^{7/4}\sqrt{\varepsilon}\right)^{2\alpha}.
\end{aligned}
\tag{18}
\]

For \(0<\varepsilon\le1\), the parenthesis is at most \(5\sqrt{\varepsilon}\). Also \(\varepsilon\le\varepsilon^\alpha\), and \(2\alpha\le1\). Hence

\[
\begin{aligned}
\sum_i\|Y_i-C_i\|_{2,N}^2
&\le\left[\sqrt2+2304(5/4)^{2\alpha}\right]\varepsilon^\alpha\\
&\le(\sqrt2+2880)\varepsilon^\alpha
<64^2\varepsilon^\alpha.
\end{aligned}
\]

This proves (2). Pinching and the bounded-tuple construction prove (3). The construction uses spectral decompositions, finitely many shifts, and a fixed recursion depth; it is constructive without a continuity assertion.

## Scope and source

Operator-norm-bounded simultaneous approximation results are available in [Glebsky, Theorem 4](https://arxiv.org/pdf/1002.3082). A recent quantitative refinement for contractions is [Bansil–Kachkovskiy, Corollary 1.4](https://arxiv.org/html/2608.31000v1#S1.SS2). The argument above is self-contained: its bounded lemma is proved by random pinching, and the additional radial weighting is what removes the operator-norm hypothesis.

This theorem concerns the distance of a finite tuple to the commuting locus. It retains all Hilbert–Schmidt mass, including concentrated high-amplitude tails, and therefore avoids an unjustified truncation of the BFSS configuration space. It does not produce separated clusters, control the derivatives of the chosen projections, bound the multiplicity of a smooth localization cover, or estimate the Hamiltonian on the resulting neighborhood. Those analytic steps remain necessary for a global thermal argument.
