# Common curvature support cover

The operator-norm cover extends from one prescribed curvature to the whole class whose commutators have a common support of dimension at most \(r\), modulo scalar matrices. Both the curvature and its support may vary. Modulo the full \(SU(n)\) action, the logarithmic covering bound remains

\[
\boxed{
\log M\le C_dn^2+
C_d(nr+n)\log\left(1+\frac R\varepsilon\right).
}
\]

Every center is an actual tuple in the same class with operator radius at most \(R\). There is no extra curvature net or support-orientation net. The smaller class with commutators literally supported on the common subspace satisfies the same statement.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new geometric extension of [core spectral fiber slice](core-spectral-fiber-slice.md) and [gap-free commutator fiber cover](gap-free-commutator-fiber-cover.md), using [algebraic entropy in an arbitrary norm](algebraic-norm-entropy.md). Its centers can have different commutators, which must be retained in any later operator comparison.

## Matrix class

Let \(d\ge1\), \(n\ge2\), and \(0\le r<n\). Work in

\[
\mathcal V=\{B\in\operatorname{Herm}(n)^d:
\operatorname{Tr}B_i=0\},
\qquad
\|B\|_{\rm op,\infty}=\max_i\|B_i\|_{\rm op}.
\tag{1}
\]

Define \(\mathcal C_r\) to be the tuples for which there is a common subspace \(W_B\subset\mathbb C^n\), of dimension at most \(r\), such that, with \(P_B\) its projection and \(Q_B=I-P_B\),

\[
\boxed{
Q_B[B_i,B_j]Q_B=\gamma_{ij}Q_B,
\qquad
Q_B[B_i,B_j]P_B=0
\quad\text{for every }i,j.
}
\tag{2}
\]

The purely imaginary scalars \(\gamma_{ij}\) may depend on the tuple. They are not prescribed and are not additional parameters in the proof. Equivalently,

\[
[B_i,B_j]=J_{ij}+\gamma_{ij}I,
\qquad J_{ij}=P_BJ_{ij}P_B.
\tag{3}
\]

Since commutators have trace zero,

\[
\gamma_{ij}=-\frac{\operatorname{Tr}J_{ij}}n,
\qquad [B_i,B_j]=\operatorname{tf}J_{ij}.
\tag{4}
\]

Thus this is the class with common curvature support modulo scalar identity. The raw common-support subclass \(\mathcal C_r^0\) imposes \(\gamma_{ij}=0\).

A witnessing subspace may be enlarged to dimension exactly \(r\). The old complementary curvature is scalar, so it has no cross block between the new complement and newly added directions; hence (2) is preserved. Put

\[
\mathcal C_r(R)=\{B\in\mathcal C_r:\|B\|_{\rm op,\infty}\le R\}.
\tag{5}
\]

The class is invariant under the full simultaneous \(SU(n)\) conjugation.

## Covering theorem

For every \(R>0\) and \(\varepsilon>0\), there are centers \(B^{(1)},\ldots,B^{(M)}\in\mathcal C_r(R)\) with

\[
\boxed{
\mathcal C_r(R)\subset\bigcup_{j=1}^M
SU(n)\left(B^{(j)}+\mathbb B_{\rm op,\infty}(\varepsilon)\right),
}
\tag{6}
\]

and

\[
\boxed{
\begin{aligned}
\log M
&\le C_dn^2+
d(2nr-r^2+n-r-1)
\log\left(1+\frac R\varepsilon\right)\\
&\le C_dn^2+
C_d(nr+n)\log\left(1+\frac R\varepsilon\right).
\end{aligned}}
\tag{7}
\]

The constants depend only on \(d\). The same theorem holds for \(\mathcal C_r^0(R)\), with all centers chosen in that raw subclass.

For \(r=n\), set \(\mathcal C_n=\mathcal V\); the coarser second line follows from an ambient norm-ball cover. For \(r=0\), every commutator is scalar and traceless, hence zero, and the first line gives the commuting coefficient \(d(n-1)\).

Closed balls are understood in (6). An open-radius cover follows by constructing the net at \(\varepsilon/2\); the fixed scale change is absorbed into \(C_dn^2\).

## Fix the support

Fix one reference subspace \(W\) of rank \(r\), put \(Q=W^\perp\), \(m=n-r\), and \(H=SU(Q)\). Every tuple in \(\mathcal C_r\) can be conjugated by \(SU(n)\) so that its enlarged witnessing subspace equals \(W\). A scalar phase corrects the determinant of a unitary aligning the subspaces without changing its conjugation action.

In this frame write

\[
B_i=\begin{pmatrix}C_i&A_i\\A_i^\dagger&D_i\end{pmatrix}.
\tag{8}
\]

The fixed-support class \(\mathcal C_W\) is defined by

\[
\boxed{
\begin{aligned}
Q[B_i,B_j]P_W&=0,\\
Q[B_i,B_j]Q
-\frac1m\operatorname{Tr}_Q(Q[B_i,B_j]Q)\,I_Q&=0.
\end{aligned}}
\tag{9}
\]

These are quadratic equations in the original tuple entries, with no curvature variable. For the raw subclass, replace the second line by \(Q[B_i,B_j]Q=0\). The saturation identity

\[
\mathcal C_r=SU(n)\mathcal C_W
\tag{10}
\]

introduces no support-orientation net.

## Curvature is determined by retained entries

The two diagonal blocks of a commutator are

\[
\begin{aligned}
Q[B_i,B_j]Q
&=[C_i,C_j]+A_iA_j^\dagger-A_jA_i^\dagger,\\
P_W[B_i,B_j]P_W
&=[D_i,D_j]+A_i^\dagger A_j-A_j^\dagger A_i.
\end{aligned}
\tag{11}
\]

Taking the complementary trace gives

\[
\boxed{
\gamma_{ij}
=\frac1m\operatorname{Tr}
(A_iA_j^\dagger-A_jA_i^\dagger).
}
\tag{12}
\]

Thus the actual curvature, and the supported matrix \(J_{ij}\) in (3), are determined by the incident matrices \(A_i\) and corners \(D_i\). In particular,

\[
(J_{ij})_{WW}
=[D_i,D_j]+A_i^\dagger A_j-A_j^\dagger A_i-\gamma_{ij}I_W.
\tag{13}
\]

Counting independent curvature matrices for every pair would overcount these data. For the Hermitian convention \(\mathcal C_{ij}=-i[B_i,B_j]\), multiply (3), (12), and (13) by \(-i\). A source chosen to cancel the actual curvature uses the negative of this supported representative; no such cancellation is assumed in the covering theorem.

## Representative slice and dimension

Use the fixed normalized core direction set

\[
\mathcal T_{m,d}
=\left\{\frac t{|t|_2}:
t\in\{1,\ldots,m(m-1)+1\}^{d}\right\}.
\tag{14}
\]

As proved in the core-slice note, some direction maximizes the number \(s\) of distinct eigenvalues of \(C_t=\sum_it_iC_i\). Conjugation by \(H\) takes its spectral projections to fixed ordered coordinate blocks \(E_\alpha\) of sizes \(m_\alpha\), and maximality forces

\[
E_\alpha C_iE_\alpha=\nu_{i\alpha}E_\alpha.
\tag{15}
\]

For fixed \(t\) and multiplicity composition, define \(S_{t,\mathbf m}^{\rm var}\) inside the original traceless tuple space by (9), the scalar-compression equations (15), the equation
\[
C_t=\sum_\alpha\lambda_\alpha E_\alpha,
\]
and the strict inequalities
\[
\lambda_1<\cdots<\lambda_s.
\]
Here \(\nu_{i\alpha}=m_\alpha^{-1}\operatorname{Tr}(E_\alpha C_i)\) and \(\lambda_\alpha=\sum_it_i\nu_{i\alpha}\) are linear functions of the original tuple, not extra variables.

These slices use only linear and quadratic equations and \(s-1\) strict linear inequalities. Every \(H\)-orbit in \(\mathcal C_W\) meets one of them.

Even though the complementary curvature varies, it is scalar. The off-diagonal core equation is therefore unchanged:

\[
\boxed{
(\lambda_\alpha-\lambda_\beta)C_{i,\alpha\beta}
=-A_{t,\alpha}A_{i,\beta}^\dagger
+A_{i,\alpha}A_{t,\beta}^\dagger,
\qquad\alpha\ne\beta,
}
\tag{16}
\]

where \(A_t=\sum_it_iA_i\). On a strict slice, projection to \((A_i,D_i,\nu_{i\alpha})\) is injective. Its parameter space has \(2dmr+dr^2+ds\) real coordinates and the \(d\) independent trace equations
\[
\sum_\alpha m_\alpha\nu_{i\alpha}+\operatorname{Tr}D_i=0.
\]
Consequently,

\[
\boxed{
\dim_{\mathbb R}S_{t,\mathbf m}^{\rm var}
\le2dmr+dr^2+ds-d
=d(2nr-r^2+s-1).
}
\tag{17}
\]

The raw subclass adds the quadratic equations \(\gamma_{ij}=0\), so it satisfies the same bound.

The label count is at most

\[
L\le2^{m-1}(m(m-1)+1)^d.
\tag{18}
\]

No label specifies a curvature value or support orientation.

## Entropy in the original norm

Each slice has ambient real dimension \(d(n^2-1)\), defining degree at most two, at most \(m-1\) strict linear inequalities, and real dimension bounded by (17). The arbitrary-norm entropy theorem applies directly with \(\|B\|_{\rm op,\infty}\), giving internal centers and

\[
\log N_{t,\mathbf m}^{\rm in}(\varepsilon)
\le C_dn^2+
d(2nr-r^2+s-1)\log\left(1+\frac R\varepsilon\right).
\tag{19}
\]

Every center is an actual tuple satisfying (9), with norm at most \(R\). Summing over (18), and first aligning the witnessing support and then the core spectral blocks, proves (6)–(7). All conjugations preserve the operator norm, so neither alignment changes the covering radius.

For the raw subclass, apply the theorem to its smaller slices and choose their internal centers. Covering the raw subclass merely by the larger class would not by itself guarantee raw-class centers; the direct application does.

The strict eigenvalue inequalities are retained. Their margins may be arbitrarily small, but the entropy theorem applies without a uniform margin. No algebraic closure or weak-order replacement is made.

## Full-rank commutator example

The scalar extension is substantive. For \(d\ge2\), in the basis \(e_0,\ldots,e_{n-1}\), let

\[
a=\sum_{j=1}^{n-1}\sqrt j\,|e_{j-1}\rangle\langle e_j|,
\qquad
B_1=\frac{a+a^\dagger}{\sqrt2},
\qquad
B_2=\frac{a-a^\dagger}{i\sqrt2},
\tag{20}
\]

and set the other matrices to zero. These matrices are Hermitian and traceless, and

\[
[a,a^\dagger]=I-nP_{n-1},
\qquad
[B_1,B_2]=i(I-nP_{n-1}).
\tag{21}
\]

The tuple belongs to \(\mathcal C_1\), with \(W=\mathbb Ce_{n-1}\), although its nonzero commutator has full rank. The pair is irreducible: \(a,a^\dagger\) and the endpoint projection obtained from their commutator generate all matrix units. Thus no reducing complement is presumed.

One has \(\|a\|_{\rm op}=\sqrt{n-1}\), so
\(\max(\|B_1\|_{\rm op},\|B_2\|_{\rm op})\le\sqrt{2(n-1)}\). Rescaling gives examples in a fixed operator-radius ball.

## Fixed-width neighborhood and scope

For fixed \(w>0\), define inside \(\mathcal V\)

\[
\mathcal U_{r,w}(R)
=\{X\in\mathcal V:
\operatorname{dist}_{\rm op,\infty}(X,\mathcal C_r(R))<w\}.
\tag{22}
\]

It is \(SU(n)\)-invariant. Taking
\(\varepsilon=\min\{R,w/4,1/4\}\) in (6) gives

\[
\boxed{
\mathcal U_{r,w}(R)
\subset\bigcup_{j=1}^M SU(n)
\left(B^{(j)}+\mathbb B_{\rm op,\infty}^{\,\circ}(2w)\right),
}
\tag{23}
\]

with

\[
\boxed{
\log M\le C_{d,w}n^2+
C_d(nr+n)\log(\mathrm e+R).
}
\tag{24}
\]

The same statement holds for the raw-support subclass and its neighborhood. Every center has \(|B^{(j)}|_{\rm HS}\le\sqrt{dn}\,R\).

This is a cover of a variable-curvature class under the full gauge group. It does not impose an independent singlet constraint on any matrix sector, or show that every low-potential configuration belongs to the class or a uniformly narrow neighborhood.

The commutators of different centers need not coincide or vanish. A local Hamiltonian estimate must retain each center's actual curvature and its full fermionic and gauge structure. The present conclusion is the geometric cover (23) with entropy (24).
