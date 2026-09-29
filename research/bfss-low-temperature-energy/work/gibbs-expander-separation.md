# Gibbs expander separation

At fixed positive mass and inverse temperature, an actual Gibbs tuple is, with exponentially high position probability, uniformly separated from every intertwiner with a bounded matrix expander of a fixed positive relative rank. Equivalently, the gauge-orbit Gram operator of the block sum has a positive lower bound on its off-block directions. This is a consequence of the actual [macroscopic block irreducibility theorem](gibbs-block-irreducibility.md), not a hypothesis about selected classical backgrounds.

The lower bound is uniform in matrix rank when the relative block size is fixed. It need not stay positive as that fraction tends to zero. The result controls gauge-orbit inertia; it asserts neither positivity of the BFSS potential Hessian nor a physical singlet recovery map.

## Rectangular commutator estimate

Let \(A_I\) and \(B_I\), \(1\le I\le9\), be Hermitian matrices of sizes \(n\) and \(q\), with \(q\le n\). For \(Z\in M_{n,q}(\mathbb C)\), define

\[
e_{A,B}(Z)=\sum_I\|A_IZ-ZB_I\|_{\rm HS}^2,\qquad
S=(ZZ^*)^{1/2},\qquad T=(Z^*Z)^{1/2}.
\tag{1}
\]

Then

\[
\boxed{\quad
\sum_I\|[A_I,S]\|_{\rm HS}^2\le2e_{A,B}(Z),\qquad
\sum_I\|[B_I,T]\|_{\rm HS}^2\le2e_{A,B}(Z).
\quad}
\tag{2}
\]

Both statements are exact finite-dimensional inequalities. To prove them, take singular coordinates \(Z_{ij}=s_i\delta_{ij}\), \(1\le i\le q\), and pad \(s_i=0\) for \(q<i\le n\). For \(i<j\le q\), write \(a=(A_I)_{ij}\), \(b=(B_I)_{ij}\). The corresponding pair of summands in (1) is

\[
|s_ja-s_ib|^2+|s_ia-s_jb|^2
=(s_i^2+s_j^2)(|a|^2+|b|^2)
-4s_is_j\operatorname{Re}(a\bar b).
\tag{3}
\]

Minimizing over \(b\), or over \(a\), bounds this below respectively by

\[
\frac{(s_i^2-s_j^2)^2}{s_i^2+s_j^2}|a|^2
\ge(s_i-s_j)^2|a|^2,\qquad
\frac{(s_i^2-s_j^2)^2}{s_i^2+s_j^2}|b|^2
\ge(s_i-s_j)^2|b|^2,
\]

with the zero-denominator term defined as zero. These are half of the corresponding commutator contributions. For \(i>q\), \(j\le q\), (1) contains \(s_j^2|(A_I)_{ij}|^2\), exactly half of the contribution to \(\|[A_I,S]\|_{\rm HS}^2\). Diagonal terms are nonnegative and the remaining commutator entries vanish. Summing proves (2).

## Expander and projection

Assume that \(B\) has adjoint gap \(g>0\):

\[
\sum_I\|[B_I,H]\|_{\rm HS}^2
\ge g\left\|H-\frac{\operatorname{Tr}H}{q}1_q\right\|_{\rm HS}^2
\quad\text{for every Hermitian }H.
\tag{4}
\]

Normalize \(\|Z\|_{\rm HS}=1\), and abbreviate \(e=e_{A,B}(Z)\). With \(a=\operatorname{Tr}T/q\), (2) gives

\[
v:=\|T-a1_q\|_{\rm HS}^2=1-qa^2\le2e/g.
\]

Since \(T\ge0\), \(a\ge0\), and

\[
\left\|T-\frac1{\sqrt q}1_q\right\|_{\rm HS}^2
=2(1-\sqrt{1-v})\le2v\le4e/g.
\tag{5}
\]

In particular, at most \(16eq/g\) singular values are at most \(1/(2\sqrt q)\). If \(e<g/32\), more than \(q/2\) singular values exceed this threshold.

Assume also the radial bound

\[
\sum_I\operatorname{Tr}A_I^2\le Kn.
\tag{6}
\]

For \(P_t=\mathbf1_{(t,\infty)}(S)\), the exact spectral coarea identity and Cauchy--Schwarz give

\[
\begin{aligned}
\int_0^\infty\sum_I\|[A_I,P_t]\|_{\rm HS}^2\,dt
&=\sum_{i,j,I}|(A_I)_{ij}|^2|s_i-s_j|\\
&\le
\left(\sum_I\operatorname{Tr}A_I^2\right)^{1/2}
\left(\sum_I\|[A_I,S]\|_{\rm HS}^2\right)^{1/2}\\
&\le\sqrt{2Kne}.
\end{aligned}
\tag{7}
\]

Here \(s_1,\ldots,s_n\) are the padded singular values. Integrating only over \(t\in[1/(4\sqrt q),1/(2\sqrt q)]\), an interval of width \(1/(4\sqrt q)\), therefore supplies a projection \(P\) with

\[
\boxed{\quad
q/2\le\operatorname{rank}P\le q,\qquad
\sum_I\|[A_I,P]\|_{\rm HS}^2\le4\sqrt{2Knqe},
\quad}
\tag{8}
\]

whenever \(e<g/32\). No inverse of \(T\), smallest nonzero singular value, or operator-norm cutoff on \(A\) is used.

Consequently, if

\[
\sum_I\|[A_I,P]\|_{\rm HS}^2\ge\kappa n
\quad\text{for every projection with }q/2\le\operatorname{rank}P\le q,
\tag{9}
\]

then the intertwiner operator obeys

\[
\boxed{\quad
e_{A,B}(Z)\ge
\min\left\{\frac g{32},\frac{\kappa^2n}{32Kq}\right\}
\|Z\|_{\rm HS}^2
\quad\text{for every }Z\in M_{n,q}(\mathbb C).
\quad}
\tag{10}
\]

Indeed a smaller normalized value would satisfy (8) and contradict (9). Homogeneity removes the normalization.

## Bounded physical tuple

There are traceless Hermitian nine-tuples \(B^{(q)}\) of every sufficiently large size \(q\), with

\[
\max_I\|B_I^{(q)}\|_{\rm op}\le2,\qquad
\sum_I\operatorname{Tr}(B_I^{(q)})^2\le4q,
\tag{11}
\]

and a gap \(g>0\) independent of \(q\).

The only external input is Hastings's finite-dimensional random-unitary expander theorem. In the Hermitian case with \(D=8\), four independent Haar unitaries and their adjoints define a selfadjoint channel whose nontrivial spectral radius converges in probability to \(2\sqrt7/8=\sqrt7/4<3/4\). Hence, for every sufficiently large \(q\), some such channel has its nontrivial spectral radius at most \(a=3/4\). This is the main result stated on pages 1--2, equations (1)--(3), of [Hastings, *Random Unitaries Give Quantum Expanders*](https://arxiv.org/pdf/0706.0556).

Explicitly choose \(U_1,\ldots,U_4\) and set

\[
\Phi(H)=\frac18\sum_{j=1}^4(U_jHU_j^*+U_j^*HU_j),\quad
\widetilde B_{2j-1}=\frac{U_j+U_j^*}{2},\quad
\widetilde B_{2j}=\frac{U_j-U_j^*}{2i}.
\]

Take \(B_I=\widetilde B_I-q^{-1}\operatorname{Tr}\widetilde B_I\) for \(I\le8\) and \(B_9=0\). Scalar subtraction leaves all commutators unchanged. The parallelogram identity and unitary invariance give

\[
\begin{aligned}
\sum_{I=1}^8\|[B_I,H]\|_{\rm HS}^2
&=\sum_{j=1}^4\|[U_j,H]\|_{\rm HS}^2\\
&=8\langle H,(1-\Phi)H\rangle_{\rm HS}
\ge8(1-a)\|H-q^{-1}\operatorname{Tr}H\|_{\rm HS}^2.
\end{aligned}
\tag{12}
\]

This proves (4) with \(g=8(1-a)=2\). Each uncentered Hermitian part has norm at most one and \((\operatorname{Re}U_j)^2+(\operatorname{Im}U_j)^2=1_q\); scalar subtraction decreases the squared Hilbert--Schmidt norm and gives (11). These tuples belong to the actual nine traceless Hermitian BFSS coordinate spaces. Their scalar mass and quartic energies at ambient rank \(M\) are \(O_m(Mq)\), directly from (11) and \(\|[B_I,B_J]\|_{\rm HS}\le2\|B_I\|_{\rm op}\|B_J\|_{\rm HS}\). This last statement concerns the classical tuple, not a localized quantum rotor or its kinetic energy.

## Actual Gibbs consequence

Fix \(m>0\), a compact inverse-temperature interval \(J\Subset(0,\infty)\), \(\gamma>0\), and relative ranks

\[
0<\zeta_-\le q/n\le\zeta_+\le1/2.
\]

Use the block-irreducibility theorem with any fixed \(\eta\le\zeta_-/2\). It supplies \(K\) and \(\varepsilon>0\), independent of \(n,q,\beta\in J\), such that outside an event of actual rank-\(n\) singlet Gibbs position probability at most \(2e^{-\gamma n^2}\), (6) and (9) hold with \(\kappa=\varepsilon^2\). Therefore

\[
\boxed{\quad
\mu_{n,m,\beta}\left\{
\inf_{\|Z\|_{\rm HS}=1}e_{A,B^{(q)}}(Z)<c
\right\}\le2e^{-\gamma n^2},
\qquad
c=\min\left\{\frac g{32},\frac{\varepsilon^4}{32K\zeta_+}\right\}>0.
\quad}
\tag{13}
\]

The conclusion holds simultaneously for every tuple \(B\) satisfying the same gap \(g\), because the deterministic event (6), (9) does not depend on \(B\). All minima and events are measurable by compactness of the unit sphere in the finite-dimensional intertwiner space.

The same statement, with different constants, holds for the retained corner of the actual rank-\(N\) singlet Gibbs state whenever \(n/N\) stays in a fixed compact subinterval of \((0,1]\). Indeed the exact Gaussian domination in the block-irreducibility source survives marginalization: its corner covariance is \(1/(2Nq_{\beta,m})\), which is the rank-\(n\) Gaussian covariance with parameter \((N/n)q_{\beta,m}\), while the domination exponent remains \(O(N^2)=O(n^2)\). The identical projection-net and small-ball proof applies uniformly over these bounded ratios. No corner singlet condition is assumed.

Radial IMS localization changes this failure probability by at most its normalization factor. Conditioning the invariant corner on a Casimir event of probability \(s>0\) changes it by at most \(s^{-1}\): the full failure event in (13) is invariant under conjugating \(A\), its multiplication projection commutes with the corner Casimir projector, and the latter is bounded by the identity. This observation applies to the actual charge-conditioned input in [the partial-screen source](radial-screen-control.md); it does not assert domination for arbitrary noninvariant position events after charge conditioning.

For clarity about geometry, write

\[
D_I=\begin{pmatrix}A_I&0\\0&B_I\end{pmatrix},\qquad
K_Z=\begin{pmatrix}0&Z\\-Z^*&0\end{pmatrix}.
\]

Then \(\sum_I\|[K_Z,D_I]\|_{\rm HS}^2=2e_{A,B}(Z)\) and \(\|K_Z\|_{\rm HS}^2=2\|Z\|_{\rm HS}^2\). Thus (13) is exactly coercivity of the off-block gauge-orbit Gram form of this actual block tuple.

## Scope

This establishes a physical Gibbs-probability statement about a previously uncontrolled set of orbit directions. It does not construct a global gauge slice, bound its Jacobian or kinetic correction, supply a quantum realization of the spectator rotor, or enforce the enlarged singlet condition on the partial screening state.

The constant \(\varepsilon\), hence \(c\), may deteriorate very rapidly as \(\zeta_-\downarrow0\). In particular (13) alone does not make a recovery cost subextensive when the added fraction tends to zero. There is no rank-pressure comparison or full-sequence planar-limit conclusion here.

## Review

The [independent audit](gibbs-expander-separation-review.md) passes all thirteen equations, the primary expander input, and the actual corner-marginal and conditioning arguments. A separate complete root review independently checks the same constants, primary theorem, and scope.
