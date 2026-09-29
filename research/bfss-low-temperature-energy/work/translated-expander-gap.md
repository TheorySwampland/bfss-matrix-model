# Translated expander gap

A finite family of scalar translations of one matrix expander supplies an off-block orbit gap against every Hermitian tuple. The gap is proportional to the block-rank ratio, rather than to the possibly very small Gibbs irreducibility constant. The choice can be localized by gauge-invariant Lipschitz functions with an explicit IMS cost. This is a deterministic algebraic and localization theorem; it is not a normal-tube injection or a full singlet recovery construction.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The earlier [Gibbs expander separation](gibbs-expander-separation.md) supplies the rectangular commutator identity and the existence of bounded traceless expander tuples. The present result needs no probability assumption or radial bound on the competing tuple.

The complete theorem and localization argument passed the [independent review](translated-expander-gap-review.md).

## Statement

Let \(1\le q\le n\), and let \(B=(B_1,\ldots,B_9)\) be a Hermitian \(q\)-tuple satisfying

\[
\sum_I\|[B_I,H]\|_{\rm HS}^2
\ge g\left\|H-\frac{\operatorname{Tr}H}{q}1_q\right\|_{\rm HS}^2,
\qquad g>0,
\tag{1}
\]

for every Hermitian \(H\). The same inequality holds for every complex matrix by separating its Hermitian real and imaginary parts.

Define

\[
s=\left\lceil(32n/q)^{1/3}\right\rceil,\qquad
J=s^3,\qquad
h=\frac{\sqrt g}{8\sqrt3\,s},
\tag{2}
\]

and index \(J\) vectors by \(j=(j_1,j_2,j_3)\in\{1,\ldots,s\}^3\):

\[
b_j=h\left(j_1-\frac{s+1}{2},
j_2-\frac{s+1}{2},j_3-\frac{s+1}{2},0,\ldots,0\right)
\in\mathbb R^9.
\tag{3}
\]

For every Hermitian \(n\)-tuple \(A=(A_1,\ldots,A_9)\), at least one \(j\) satisfies

\[
\boxed{\quad
\sum_I\|A_IZ-Z(B_I+b_{j,I}1_q)\|_{\rm HS}^2
\ge 2^{-20}g\,\frac qn\,\|Z\|_{\rm HS}^2
\quad\text{for every }Z\in M_{n,q}(\mathbb C).
\quad}
\tag{4}
\]

There is no operator-norm or Hilbert–Schmidt bound on \(A\). The family is fixed independently of \(A\), and

\[
32n/q\le J\le256n/q,\qquad
|b_j|\le\sqrt g/16.
\tag{5}
\]

Scaling \(B\) and every \(b_j\) by any \(\Lambda>0\) replaces the lower constant in (4) by \(2^{-20}g\Lambda^2q/n\).

## Translation separation

For \(j\ne k\), put \(\delta=b_j-b_k\). The scalar and traceless subspaces are orthogonal invariant subspaces for

\[
T\longmapsto([B_I,T]+\delta_IT)_{I=1}^9.
\]

On the scalar subspace its squared norm is \(|\delta|^2\|T\|_{\rm HS}^2\). On the traceless subspace the triangle inequality and (1) give the lower bound
\((\sqrt g-|\delta|)^2\|T\|_{\rm HS}^2\). Since \(|\delta|\le\sqrt g/8\), it follows that

\[
\sum_I\|[B_I,T]+\delta_IT\|_{\rm HS}^2
\ge |b_j-b_k|^2\|T\|_{\rm HS}^2
\quad\text{for every complex }T.
\tag{6}
\]

The inverse-square row sum is controlled without replacing all distances by the least distance. In the cubic integer lattice, the shell \(|j-k|_\infty=\ell\) has at most \(24\ell^2+2\le26\ell^2\) points. Thus

\[
\sum_{k\ne j}\frac1{|b_j-b_k|^2}
\le h^{-2}\,26s
=\frac{4992}{g}J.
\tag{7}
\]

Three translation directions are enough because their shell count is summable after the inverse-square weight on a fixed-size box. In one or two directions the corresponding estimate would have a worse dependence on \(J\).

## Capping an approximate intertwiner

Write

\[
e_j(Z)=\sum_I\|A_IZ-Z(B_I+b_{j,I}1_q)\|_{\rm HS}^2.
\]

Suppose \(\|Z\|_{\rm HS}=1\), and let \(T=|Z|=(Z^*Z)^{1/2}\). The [rectangular commutator estimate](gibbs-expander-separation.md#rectangular-commutator-estimate) gives
\(\sum_I\|[B_I,T]\|_{\rm HS}^2\le2e_j(Z)\). Applying (1), positivity of \(T\), and \(\|T\|_{\rm HS}=1\) proves

\[
\left\|T-\frac1{\sqrt q}1_q\right\|_{\rm HS}^2
\le\frac{4e_j(Z)}g.
\tag{8}
\]

Indeed, if \(v=\|T-q^{-1}\operatorname{Tr}T\|_{\rm HS}^2\), the left side equals \(2(1-\sqrt{1-v})\le2v\).

Cap each singular value of \(Z\) at \(2/\sqrt q\), obtaining \(W\). Then

\[
\|W\|_{\rm op}\le2/\sqrt q,\qquad
1-\frac{16e_j(Z)}g\le\|W\|_{\rm HS}^2\le1,
\qquad e_j(W)\le e_j(Z).
\tag{9}
\]

The loss of squared norm is at most four times the left side of (8): for \(t=q^{-1/2}\) and \(x>2t\),
\(x^2-4t^2\le4(x-t)^2\).

To prove the last assertion without differentiating polar factors, set

\[
\mathscr Z=\begin{pmatrix}0&Z\\Z^*&0\end{pmatrix},
\qquad
\mathscr D_I=\operatorname{diag}(A_I,B_I+b_{j,I}1_q).
\]

Let \(\varphi\) be the odd real function that equals the identity on \([-2/\sqrt q,2/\sqrt q]\) and is constant on each exterior half-line. In an eigenbasis of \(\mathscr Z\), its Lipschitz constant one gives

\[
\|[\mathscr D_I,\varphi(\mathscr Z)]\|_{\rm HS}^2
\le\|[\mathscr D_I,\mathscr Z]\|_{\rm HS}^2.
\tag{10}
\]

The off-diagonal block of \(\varphi(\mathscr Z)\) is \(W\). Both sides of (10) are twice their rectangular squared norms, proving \(e_j(W)\le e_j(Z)\). Zero singular values cause no difficulty.

## Frame count

Suppose every translation has a normalized approximate intertwiner \(Z_j\) with \(e_j(Z_j)\le e\), where \(e\le g/32\). Let \(W_j\) be its capped version, and put

\[
E_{j,I}=A_IW_j-W_j(B_I+b_{j,I}1_q).
\]

For \(j\ne k\), the overlap \(T_{jk}=W_j^*W_k\) obeys

\[
[B_I,T_{jk}]+(b_{j,I}-b_{k,I})T_{jk}
=W_j^*E_{k,I}-E_{j,I}^*W_k.
\]

Using (9) and the triangle inequality in the tuple Hilbert space, the right side has squared norm at most \(16e/q\). Equation (6) therefore implies

\[
\|W_j^*W_k\|_{\rm HS}^2
\le\frac{16e}{q|b_j-b_k|^2}.
\tag{11}
\]

Define the positive \(n\)-dimensional frame operator
\(\mathscr R=\sum_jW_jW_j^*\). Equations (9) give
\(\operatorname{Tr}\mathscr R\ge J/2\) and
\(\operatorname{Tr}(W_jW_j^*)^2\le4/q\). Cauchy–Schwarz for its \(n\) eigenvalues, followed by (7) and (11), yields

\[
\frac{J^2}{4n}
\le\operatorname{Tr}\mathscr R^2
\le\frac{4J}{q}+\frac{79872eJ^2}{gq}.
\tag{12}
\]

Since \(J\ge32n/q\), the diagonal term is at most \(J^2/(8n)\). Consequently

\[
e\ge \frac{gq}{638976n}.
\tag{13}
\]

If every least intertwiner energy were at most \(2^{-20}gq/n\), finite-dimensional minimizers would supply the preceding vectors with \(e=2^{-20}gq/n\le g/32\), contradicting (13). This proves (4), with a strict margin. The cap in (9) is essential: a Hilbert–Schmidt bound alone would not give the factor \(1/q\) in (11).

## Gauge-invariant localization

Now use the scaled family \(\Lambda B,\Lambda b_j\), and write

\[
r^2=2^{-20}g\Lambda^2q/n,\qquad
\sigma_j(A)=\inf_{\|Z\|_{\rm HS}=1}
\left(\sum_I\|A_IZ-Z(\Lambda B_I+\Lambda b_{j,I}1_q)\|_{\rm HS}^2\right)^{1/2}.
\tag{14}
\]

The theorem says \(\max_j\sigma_j(A)\ge r\) everywhere. Each \(\sigma_j\) is invariant under \(SU(n)\) conjugation of \(A\), and is Lipschitz with constant one in the full tuple Hilbert–Schmidt metric. Indeed, the variation of the rectangular operator has norm at most
\((\sum_I\|\Delta A_I\|_{\rm op}^2)^{1/2}\le\|\Delta A\|_{\rm HS}\), and the least singular value is Lipschitz in operator norm.

Set

\[
u_j(A)=\min\{(\sigma_j(A)-r/2)_+,r/2\},
\qquad
\chi_j(A)=\frac{u_j(A)}{(\sum_ku_k(A)^2)^{1/2}}.
\tag{15}
\]

These are globally defined Lipschitz, gauge-invariant functions. They satisfy

\[
\sum_j\chi_j^2=1,\qquad
\chi_j\ne0\ \Longrightarrow\ \sigma_j>r/2,\qquad
\sum_j|\nabla\chi_j|^2\le\frac{4J}{r^2}
\quad\text{almost everywhere}.
\tag{16}
\]

For the derivative bound, the denominator squared is at least \(r^2/4\). Differentiating normalized vectors gives
\(\sum_j|\nabla\chi_j|^2\le(\sum_j|\nabla u_j|^2)/\sum_ju_j^2\le4J/r^2\).
This uses almost-everywhere weak derivatives, which suffice for quadratic-form IMS localization.

For corner kinetic coefficient \(1/(2M)\), \(M\ge n\), the localization error is at most

\[
\boxed{\quad
W_{\rm IMS}\le\frac{2J}{Mr^2}
\le\frac{2^{29}n^2}{Mg\Lambda^2q^2}.
\quad}
\tag{17}
\]

All multiplication terms, including the complete corner Yukawa operator, commute with the cutoffs. Gauge invariance also makes the cutoffs commute with the full corner Casimir and its spectral projections; an existing radial support and charge cutoff are preserved.

For a finite-energy, finite-entropy corner density matrix \(\rho\), put
\(p_j=\operatorname{Tr}(\chi_j\rho\chi_j)\) and
\(\rho_j=\chi_j\rho\chi_j/p_j\), omitting zero weights. The IMS identity and entropy bound give

\[
\begin{aligned}
\sum_jp_j\operatorname{Tr}(H\rho_j)
&\le\operatorname{Tr}(H\rho)+\frac{2J}{Mr^2},\\
\sum_jp_jS(\rho_j)
&\ge S(\rho)-H(p)\ge S(\rho)-\log J.
\end{aligned}
\tag{18}
\]

The entropy inequality follows by applying the isometry
\(\psi\mapsto\sum_j|j\rangle\chi_j\psi\) and dephasing only the finite label. Each component is a Dirichlet form vector for \(\{\sigma_j>r/2\}\) by zero extension. Standard Lipschitz approximation gives the same statement for density matrices in the physical form domain. At positive mass, the existing oscillator energy bound ensures finiteness of the localized entropies.

For every nonnegative function \(b\) of the corner Casimir,

\[
\sum_jp_j\operatorname{Tr}\bigl(b(C_2)\rho_j\bigr)
=\operatorname{Tr}\bigl(b(C_2)\rho\bigr).
\tag{19}
\]

Thus localization does not multiply the averaged charge cost by the number of branches. Equations (18)–(19) may be combined before selecting a branch by a variational bound. They do not assert that every normalized branch separately has the original charge mean.

## Physical center and scale

For traceless \(A_I,B_I\), set \(M=n+q\) and \(v_j=\Lambda b_j\). The block-diagonal physical tuple

\[
\mathscr X_I=
\operatorname{diag}\left(
A_I-\frac qM v_{j,I}1_n,\,
\Lambda B_I+\frac nM v_{j,I}1_q
\right)
\tag{20}
\]

is traceless. Its rectangular orbit operator is exactly the operator in (14); no trace shift changes the gap. Relative center radius and regulator energy are respectively

\[
\frac{nq}{M}|v_j|^2,
\qquad
\frac{m^2nq}{2}|v_j|^2.
\tag{21}
\]

The bounded traceless expander tuples constructed in [Gibbs expander separation](gibbs-expander-separation.md#bounded-physical-tuple) have a fixed \(g=2\), uniformly bounded operator norm, and radius squared \(O(q)\), at every sufficiently large \(q\). Their use here therefore gives spectator self-quartic energy \(O(Mq\Lambda^4)\), and spectator plus relative-center mass energy \(O(m^2Mq\Lambda^2)\). These are exact estimates on the classical block tuple. Quantum localization, spectator kinetic energy, cross interactions, and the full enlarged gauge orbit are additional tasks.

For \(\zeta=q/n\), the proved gap scales as \(\Lambda^2\zeta\), and the number of branches is \(O(\zeta^{-1})\). If a future physical recovery argument had an additional kinetic cost bounded by \(C nq/r^2\), then that term would scale as \(Cn^2/\Lambda^2\). Balancing it against \(Cnq\Lambda^4\) would suggest \(\Lambda=\zeta^{-1/6}\) and cost \(O(n^2\zeta^{1/3})\). This balance is only a conditional design calculation: such a recovery estimate is not proved by (4) or (17).

The theorem replaces a probabilistic fixed-fraction separation argument by a deterministic polynomial-ratio separation and explicit localization. It supplies no global normal chart, no bound for the potential Hessian, and no full \(SU(M)\)-singlet embedding. It therefore does not prove a rank-pressure relation or any of the target thermal limits.
