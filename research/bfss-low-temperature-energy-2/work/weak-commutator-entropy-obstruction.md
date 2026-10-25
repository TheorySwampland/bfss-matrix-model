# Weak commutator entropy obstruction

The weak quartic condition
\[
\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2\le C_0nD
\]
does not give a fixed-width quotient cover with logarithmic size \(Cn^2+o(n^2)\log D\). The obstruction remains on the exact normalized Hilbert–Schmidt radius shell \(|B|_{\rm HS}/\sqrt n=D\), with every component bounded in operator norm by \(D\).

For even \(n=2m\), a concrete family on that shell has unit-width \(SU(n)\)-orbit covering entropy at least
\[
\boxed{
\frac74(m^2-1)\log D-C_{C_0}n^2.
}
\]
An arbitrary eight-matrix core of width \(D^{1/4}\), placed in one block of a large commuting marker, supplies the family. The proof counts operator-norm volume and controls how closely a unitary can mix the two marker blocks.

This is a geometric entropy obstruction, not a heat-trace counterexample. It rules out summing a uniform local heat estimate over a small unweighted fixed-width cover of the entire weak-commutator class. It does not rule out center-dependent thermal weights or a different analytic decomposition.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new deduction motivated by [uniform local core heat](uniform-local-core-heat.md). The exact-fiber and common-support covers remain unchanged.

## Covering convention

For \(k\) traceless Hermitian \(p\times p\) matrices, write
\[
\mathcal E_{p,k}=\operatorname{Herm}_0(p)^k,
\qquad
\|Y\|_\infty=\max_i\|Y_i\|_{\rm op},
\qquad
g_p=p^2-1.
\tag{1}
\]

The real dimension of \(\mathcal E_{p,k}\) is \(kg_p\). Let
\(\mathbb B_{p,k}(w)=\{Y:\|Y\|_\infty\le w\}\).
For a set \(S\), let \(\mathcal N_G(S,\varepsilon)\) be the smallest number of orbit balls
\[
G\bigl(Z_j+\mathbb B_\infty(\varepsilon)\bigr)
\]
covering \(S\), where the centers \(Z_j\) may be arbitrary ambient tuples. The metric is
\[
d_G(Y,Z)=\inf_{u\in G}\max_i\|Y_i-uZ_iu^\dagger\|_{\rm op}.
\tag{2}
\]

Internal centers give a more restrictive covering number, denoted \(\mathcal N_G^{\rm in}\). If a cover ball meets \(S\), choose one point of \(S\) in it and recenter. The quotient triangle inequality then gives a cover with internal centers and radius \(2\varepsilon\). Consequently
\[
\boxed{
\mathcal N_G(S,\varepsilon)
\ge\mathcal N_G^{\rm in}(S,2\varepsilon).
}
\tag{3}
\]

No assumption about centers satisfying a commutator equation is made in the lower bound.

## Quotient ball volume

There is a uniform lower bound

\[
\boxed{
\mathcal N_{SU(p)}^{\rm in}(\mathbb B_{p,k}(w),\eta)
\ge
\left(\frac{w}{2\eta}\right)^{kg_p}
\left(1+\frac{8\pi w}{\eta}\right)^{-g_p}.
}
\tag{4}
\]

For the conjugation action, every unitary has a representative \(e^{iA}\) with
\[
A=A^\dagger,\qquad
\operatorname{Tr}A=0,\qquad
\|A\|_{\rm op}\le2\pi.
\tag{5}
\]
Indeed, take a principal Hermitian logarithm with norm at most \(\pi\), and subtract its mean trace. This only changes the unitary by a scalar phase, which does not affect conjugation. The resulting exponential lies in \(SU(p)\).

The exponential map is operator-norm \(1\)-Lipschitz on Hermitian matrices:
\[
\|e^{iA}-e^{iA'}\|_{\rm op}\le\|A-A'\|_{\rm op},
\tag{6}
\]
by the Duhamel integral. The norm-ball packing argument in the \(g_p\)-dimensional space of traceless Hermitian matrices therefore supplies a conjugation-group \(\delta\)-net with at most
\[
\left(1+\frac{4\pi}{\delta}\right)^{g_p}
\tag{7}
\]
representatives.

Suppose \(M\) orbit balls of radius \(\eta\), with centers in \(\mathbb B_{p,k}(w)\), cover that ball. Take \(\delta=\eta/(2w)\). Moving a group element to its \(\delta\)-net representative changes the conjugated center by at most
\[
2w\delta=\eta.
\]
Thus the orbit cover gives an ordinary cover by at most
\[
M\left(1+\frac{8\pi w}{\eta}\right)^{g_p}
\]
balls of radius \(2\eta\) in the \(kg_p\)-dimensional normed space. Volume comparison proves (4).

For \(w\ge\eta\), it follows that

\[
\boxed{
\log\mathcal N_{SU(p)}^{\rm in}(\mathbb B_{p,k}(w),\eta)
\ge(k-1)g_p\log(w/\eta)-C_k g_p.
}
\tag{8}
\]

The constant is independent of \(p\) and of the norm-ball volume. There is no \(p^2\log p\) loss. Conjugation by \(U(p)\) has the same orbits, so (4)–(8) also apply to that group.

## Sublevel ball obstruction

For nine matrices with \(\|B\|_\infty\le w\),

\[
\|[B_i,B_j]\|_{\rm HS}
\le2\|B_i\|_{\rm op}\|B_j\|_{\rm HS}
\le2\sqrt n\,w^2.
\tag{9}
\]

Summing the 36 pairs gives

\[
\boxed{
\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2\le144nw^4.
}
\tag{10}
\]

Fix \(C_0>0\), and choose \(c_0>0\) with \(c_0\le1\) and \(144c_0^4\le C_0\). For \(D\ge1\), set
\[
w=c_0D^{1/4}.
\tag{11}
\]
The whole ball \(\mathbb B_{n,9}(w)\) lies in

\[
\mathcal W_n(D)=
\left\{
B:\max_i\|B_i\|_{\rm op}\le D,\
\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2\le C_0nD
\right\}.
\tag{12}
\]

Apply (3) and (8) with \(k=9\), \(p=n\), and fixed unit covering radius. After absorbing fixed constants,

\[
\boxed{
\log\mathcal N_{SU(n)}(\mathcal W_n(D),1)
\ge2(n^2-1)\log D-C_{C_0}n^2.
}
\tag{13}
\]

For bounded \(D\) the right side may be negative; increasing the constant makes (13) valid for all \(D\ge1\). The next construction removes the possibility that this lower bound is only a small-radius feature of (12).

## Exact radius shell

Let \(n=2m\), \(m\ge2\). Take eight arbitrary traceless Hermitian \(m\times m\) matrices
\[
Y=(Y_2,\ldots,Y_9)\in\mathbb B_{m,8}(w),
\]
where

\[
w=cD^{1/4},\qquad
0<c\le1/4,\qquad
56c^4\le C_0.
\tag{14}
\]

Define

\[
\begin{aligned}
a(Y)^2&=D^2-\frac{|Y|_{\rm HS}^2}{n},\\
B_1(Y)&=a(Y)
\begin{pmatrix}I_m&0\\0&-I_m\end{pmatrix},\\
B_i(Y)&=\begin{pmatrix}Y_i&0\\0&0\end{pmatrix},
\qquad 2\le i\le9.
\end{aligned}
\tag{15}
\]

Since \(|Y|_{\rm HS}^2\le8mw^2=4nw^2\), for \(D\ge1\),

\[
\boxed{
\frac{\sqrt3}{2}D\le a(Y)\le D,
\qquad
\frac{|B(Y)|_{\rm HS}}{\sqrt n}=D,
\qquad
\max_i\|B_i(Y)\|_{\rm op}\le D.
}
\tag{16}
\]

The first inequality follows from
\(4w^2\le D^{1/2}/4\le D^2/4\).
All matrices are traceless. The marker \(B_1\) commutes with every other component, so only the 28 core pairs contribute to the curvature:

\[
\boxed{
\sum_{i<j}\|[B_i(Y),B_j(Y)]\|_{\rm HS}^2
\le28\cdot4mw^4
=56nw^4
\le C_0nD.
}
\tag{17}
\]

Thus the family lies on the exact radius shell

\[
\mathcal W_n^{\rm shell}(D)=
\mathcal W_n(D)\cap
\{|B|_{\rm HS}=\sqrt n\,D\}.
\tag{18}
\]

It also lies in every nonzero-width shell about that radius.

## The marker controls block mixing

Let
\[
P=\operatorname{diag}(I_m,0),\qquad J=2P-I.
\]
Suppose two family points have quotient distance at most \(\eta\). Choose \(g\in SU(n)\) with

\[
\max_i\|B_i(Y)-gB_i(Z)g^\dagger\|_{\rm op}\le\eta,
\tag{19}
\]

and write \(a=a(Y)\), \(a'=a(Z)\), \(P'=gPg^\dagger\), \(J'=2P'-I\). The marker equation is
\[
\|aJ-a'J'\|_{\rm op}\le\eta.
\]

The exact cross-projection identity

\[
(I-P)(aJ-a'J')P'=-(a+a')(I-P)P'
\tag{20}
\]

and its complementary version imply

\[
\boxed{
\sigma:=\|P-P'\|_{\rm op}\le\frac{\eta}{a+a'}.
}
\tag{21}
\]

This works even though the two marker amplitudes differ.

Assume \(\sigma\le1/2\). In block form, the off-diagonal blocks of \(g\) have norm at most \(\sigma\). Its diagonal blocks have singular values in \([\sqrt{1-\sigma^2},1]\). Replacing each diagonal block by its unitary polar factor gives a block-diagonal unitary \(h=\operatorname{diag}(u,v)\) with

\[
\boxed{\|g-h\|_{\rm op}\le\sigma+\sigma^2\le2\sigma.}
\tag{22}
\]

No determinant correction is needed here, because conjugation by \(U(m)\) and \(SU(m)\) has the same core orbits.

For \(i\ge2\), the norm of the embedded core center is at most \(w\). Equations (19) and (22) yield

\[
\begin{aligned}
\|Y_i-uZ_iu^\dagger\|_{\rm op}
&\le\eta+2w\|g-h\|_{\rm op}\\
&\le\eta\left(1+\frac{4w}{a+a'}\right).
\end{aligned}
\tag{23}
\]

Since \(a+a'\ge\sqrt3D\) and \(c\le1/4\), the factor in parentheses is below two for \(D\ge1\). Whenever \(\eta/(\sqrt3D)\le1/2\),

\[
\boxed{
d_{U(m)}(Y,Z)\le2\,d_{SU(n)}(B(Y),B(Z)).
}
\tag{24}
\]

The inequality is meant for the distances in the stated small-radius range; compactness of the unitary group lets the infimum in (2) be attained.

## Shell entropy lower bound

Take any unit-radius orbit cover of \(\mathcal W_n^{\rm shell}(D)\), with arbitrary ambient centers, and restrict it to the embedded family (15). Recenter every nonempty cover ball at one family point, doubling its radius. For \(D\ge3\), the hypotheses of (24) hold at this doubled radius. Hence an \(M\)-ball cover of the full shell supplies a core quotient cover

\[
\mathbb B_{m,8}(w)
\quad\text{by at most }M\text{ balls of radius }4.
\tag{25}
\]

Applying (8) with \(k=8\), \(p=m\), and absorbing the fixed radius four gives

\[
\boxed{
\begin{aligned}
\log\mathcal N_{SU(n)}
(\mathcal W_n^{\rm shell}(D),1)
&\ge7(m^2-1)\log w-Cm^2\\
&\ge\frac74(m^2-1)\log D-C_{C_0}n^2.
\end{aligned}}
\tag{26}
\]

Increasing the constant again extends the lower bound to all \(D\ge1\). It holds uniformly for every even \(n=2m\ge4\).

The coefficient of \(\log D\) in (26) is
\[
\frac7{16}n^2-\frac74.
\tag{27}
\]
Thus no bound \(Cn^2+a_n\log D\), uniform in \(n,D\), can hold for this class when \(a_n=o(n^2)\). In particular, \(Cn^2+Cn\log D\) is impossible. Already the polynomial-radius sequence \(D=n^\alpha\), for any fixed \(\alpha>0\), gives an obstruction of order \(n^2\log n\).

The same conclusion holds at any fixed positive operator mesh: its value changes only the \(O(n^2)\) constant.

## Consequence for a heat-cover strategy

The family has varying commutators and a macroscopic noncommuting core of width \(D^{1/4}\). It is not an exact fixed-curvature fiber or a common-support class with small \(r\), so it does not contradict the earlier low-dimensional cover theorems.

The result rules out the proposed purely geometric entropy bound for the entire weak-quartic sublevel set, even after fixing its exact large-radius shell. A fixed-width atlas with fewer unweighted orbit patches cannot be obtained from this commutator bound alone.

It does not give a lower bound on the BFSS heat trace. A center-sensitive local heat estimate may assign strong suppression to many of these patches, and that weighted sum is not controlled by the unweighted covering number. The obstruction therefore points toward retaining thermal information about the internal core, rather than replacing every local contribution by the same \(\exp(Cn^2)\) bound.
