# Hermitian two-scale cusp exclusion

A fixed Hermitian matrix family of the form

\[
C_i(T)=T D_i+\sqrt T\,E_i+F_i+o(1),
\qquad T\longrightarrow\infty,
\tag{1}
\]

cannot use a quadratic cancellation between its \(T\) and \(\sqrt T\) scales to escape every bounded neighborhood of the commuting set, if its commutators remain bounded. A unitary gauge removes the off-block part of the \(\sqrt T\) coefficient, and the remaining growing coefficients commute exactly.

The conclusion is for fixed \(n\), fixed \(d\), and fixed coefficients \(D,E,F\). It is a structural exclusion of one possible degeneration, not a uniform entropy bound or a bound with constants independent of \(n\).

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new elementary deduction using the Hermitian joint spectral decomposition and an explicit unitary expansion. It does not rely on a generic fiber-dimension estimate.

## Statement

Let \(D_i,E_i,F_i\), \(1\le i\le d\), be fixed Hermitian \(n\times n\) matrices. Suppose (1) holds in operator norm and

\[
\max_{i,j}\|[C_i(T),C_j(T)]\|_{\mathrm{op}}=o(T).
\tag{2}
\]

In particular, a uniformly bounded commutator family satisfies (2). There is a fixed anti-Hermitian, tracefree matrix \(K\) such that, for

\[
U(T)=\exp(T^{-1/2}K),
\tag{3}
\]

one has

\[
\boxed{
U(T)C_i(T)U(T)^\dagger
=T D_i+\sqrt T\,E_i^0+F_i^0+o(1),
}
\tag{4}
\]

where

\[
\begin{aligned}
E_i^0&=E_i+[K,D_i],\\
F_i^0&=F_i+[K,E_i]+\tfrac12[K,[K,D_i]],
\end{aligned}
\tag{5}
\]

and

\[
\boxed{
[D_i,D_j]=0,\qquad
[D_i,E_j^0]=0,\qquad
[E_i^0,E_j^0]=0
\quad\text{for every }i,j.
}
\tag{6}
\]

Consequently the tuple \(T D+\sqrt T\,E^0\) is commuting, and

\[
\boxed{
\limsup_{T\to\infty}
\operatorname{dist}_{\mathrm{op},\infty}
\bigl(C(T),\mathcal C_{n,d}\bigr)
\le\max_i\|F_i^0\|_{\mathrm{op}},
}
\tag{7}
\]

where \(\mathcal C_{n,d}\) denotes the commuting Hermitian tuples and the distance uses the maximum component operator norm. If the original family is traceless, every coefficient in (1), (4) is traceless, and the commuting approximants in (7) are traceless as well. The gauge \(U(T)\) belongs to \(SU(n)\).

## Coefficient equation

For tuples \(A,B\), define the bilinear commutator form

\[
(\mathcal L_A B)_{ij}
=[A_i,B_j]+[B_i,A_j].
\tag{8}
\]

Write the remainder in (1) as \(r_i(T)=o(1)\). Since \(D,E,F\) are fixed, every commutator involving \(r(T)\) and \(TD+\sqrt T\,E+F\) is \(o(T)\). Thus

\[
\begin{aligned}
[C_i(T),C_j(T)]
={}&T^2[D_i,D_j]
+T^{3/2}(\mathcal L_D E)_{ij}\\
&+T\bigl((\mathcal L_D F)_{ij}+[E_i,E_j]\bigr)
+o(T).
\end{aligned}
\tag{9}
\]

The omitted terms involving only \(E,F\) have order at most \(\sqrt T\), and are also \(o(T)\). Successively divide (9) by \(T^2\), \(T^{3/2}\), and \(T\), using (2) and each identity already obtained. This gives

\[
\boxed{
[D_i,D_j]=0,\qquad
\mathcal L_D E=0,\qquad
\mathcal L_D F+[E,E]=0.
}
\tag{10}
\]

The \(o(1)\) remainder in (1) is sufficient to identify the coefficient of \(T\). No coefficient of order \(\sqrt T\) is being extracted.

## Remove the leading gauge direction

The commuting Hermitian tuple \(D\) has a joint spectral decomposition

\[
D_i=\sum_{\alpha=1}^s d_{i\alpha}P_\alpha,
\qquad
d_\alpha=(d_{1\alpha},\ldots,d_{d\alpha})\in\mathbb R^d,
\tag{11}
\]

where the joint vectors \(d_\alpha\) are pairwise distinct. Let

\[
\Delta_{\alpha\beta}=d_\alpha-d_\beta
\quad(\alpha\ne\beta).
\tag{12}
\]

On an off-diagonal block, the middle identity in (10) reads

\[
\Delta_{\alpha\beta,i}E_{j,\alpha\beta}
-\Delta_{\alpha\beta,j}E_{i,\alpha\beta}=0.
\tag{13}
\]

Since \(\Delta_{\alpha\beta}\ne0\), these equations imply

\[
E_{i,\alpha\beta}
=\Delta_{\alpha\beta,i}K_{\alpha\beta},
\qquad
K_{\alpha\beta}
:=
\frac{\sum_j\Delta_{\alpha\beta,j}E_{j,\alpha\beta}}
{|\Delta_{\alpha\beta}|^2}.
\tag{14}
\]

Define \(K_{\alpha\alpha}=0\). Hermiticity of every \(E_i\) and \(\Delta_{\beta\alpha}=-\Delta_{\alpha\beta}\) give

\[
K_{\beta\alpha}^\dagger=-K_{\alpha\beta}.
\tag{15}
\]

Therefore \(K^\dagger=-K\), and its zero diagonal blocks give \(\operatorname{Tr}K=0\).

Moreover,

\[
[K,D_i]_{\alpha\beta}
=-\Delta_{\alpha\beta,i}K_{\alpha\beta}
=-E_{i,\alpha\beta}
\quad(\alpha\ne\beta).
\tag{16}
\]

It follows that

\[
\boxed{E_i^0=E_i+[K,D_i]
=\sum_\alpha P_\alpha E_iP_\alpha.}
\tag{17}
\]

Thus every \(E_i^0\) commutes with every \(D_j\). This is an actual gauge removal of the off-block coefficient, with a second-order correction retained in \(F_i^0\).

## Orthogonality of the remaining equation

Expanding conjugation by (3) gives (4)–(5). The omitted third-order term from \(TD_i\) is \(O(T^{-1/2})\); the omitted second-order term from \(\sqrt T\,E_i\) and the omitted first-order term from \(F_i\) have the same order. Conjugating \(r_i(T)=o(1)\) preserves its operator norm. Hence the error in (4) is indeed \(o(1)\).

Unitary conjugation preserves (2). Apply the coefficient calculation (9) to (4). Its order-\(T\) identity is

\[
\mathcal L_D F^0+[E^0,E^0]=0.
\tag{18}
\]

The two terms in (18) occupy disjoint joint spectral block sectors:

* Every diagonal joint block of \(\mathcal L_D F^0\) vanishes, because each \(D_i\) is scalar on that block.
* The tuple \(E^0\) is block diagonal by (17), so every off-diagonal joint block of \([E_i^0,E_j^0]\) vanishes.

Compressing (18) to each diagonal block therefore gives \([E_i^0,E_j^0]=0\) on that block, and hence globally. The off-diagonal part then gives

\[
\mathcal L_D F^0=0.
\tag{19}
\]

This proves (6). It identifies the obstruction to a putative cancellation of the growing terms: after the leading gauge direction is removed, the linear curvature from \(D\) and the quadratic curvature from \(E^0\) cannot cancel because they have different block support.

## Commuting approximation and limitation

Let

\[
A_i(T)=U(T)^\dagger
\bigl(TD_i+\sqrt T\,E_i^0\bigr)U(T).
\tag{20}
\]

Equation (6) makes \(A(T)\) an exactly commuting tuple. Equations (4)–(5) give

\[
\max_i\|C_i(T)-A_i(T)\|_{\mathrm{op}}
=\max_i\|F_i^0+o(1)\|_{\mathrm{op}},
\tag{21}
\]

which proves (7).

If \(D\) has at least two joint spectral blocks, put

\[
g=\min_{\alpha\ne\beta}|d_\alpha-d_\beta|>0.
\tag{22}
\]

Formula (14) gives the coefficient bound

\[
\|K\|_{\mathrm{HS}}
\le g^{-1}
\left(\sum_i\|E_i^{\mathrm{off}}\|_{\mathrm{HS}}^2\right)^{1/2}.
\tag{23}
\]

When \(D\) has only one joint spectral block, take \(K=0\). The bound on \(F^0\) can therefore depend on the fixed coefficient gaps and on \(E,F\). Nothing here bounds that dependence uniformly as \(n\), the coefficient tuple, or the joint spectral gaps vary.

The result does not cover arbitrary multi-scale families, growing numbers of scales, nonuniform asymptotic expansions, or the full class with a supported source and bounded curvature residual. It isolates one Hermitian mechanism that a general polynomial-map argument misses. Turning that mechanism into an entropy estimate would require quantitative control across changing joint spectral strata.
