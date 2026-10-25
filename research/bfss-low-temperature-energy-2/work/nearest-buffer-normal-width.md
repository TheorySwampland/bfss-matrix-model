# Nearest buffer normal width

An actual nearest commuting tuple admits a pointwise decomposition with three properties: its retained coordinate space is small under a local density bound; every remaining diagonal cell has small operator width; and the intrinsic horizontal projection of the remaining far field has small **global** operator norm. The last property follows by trimming the full spatial row in each cell. A preliminary buffer for distant color centers makes the number of cells only a power of the logarithmic radius.

The construction is an algebraic decomposition at a fixed configuration. It does not supply a simultaneous nonlinear gauge chart, a smooth partition, or a heat factorization for the retained weak and buffer coordinates. In particular, projecting the far field horizontally does not prove that the actual configuration is gauge equivalent to that projection. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The new deduction has not undergone independent review.

## Hypothesis

Let \(X=C+Y\) be a Hermitian nine-tuple, where \(C\) is a globally nearest commuting tuple in the Hilbert–Schmidt metric. Work in a joint eigenbasis,

\[
C_I=\operatorname{diag}(c_1^I,\ldots,c_N^I),
\qquad c_a\in\mathbb R^9,
\qquad |Y|^2=\sum_I\operatorname{Tr}Y_I^2.
\tag{1}
\]

Assume, for parameters \(D>0\), \(A\ge1\), \(\nu>0\), and \(\varepsilon\ge0\), that

\[
\begin{aligned}
\sum_a|c_a|^2&\le ND^2,\\
|Y|^2&\le\varepsilon ND^2,\\
M_C(s):=\#\{(a,b):a\ne b,\ |c_a-c_b|\le s\}
&\le A N^2(s/D)^\nu
\end{aligned}
\tag{2}
\]

at the scale used below. The pair count is ordered and includes multiplicity. Only its aggregate version in (2), not a bound at each individual center, is needed.

The nearest-point input is the [nearest cluster operator-width estimate](nearest-cluster-operator-width.md): for any joint spectral projection whose centers have diameter \(d\),

\[
\max_I\|P Y_I P\|_{\rm op}\le146d.
\tag{3}
\]

The diagonal first variation gives \((Y_I)_{aa}=0\). Consequently \(|X|^2=|C|^2+|Y|^2\), so the first inequality of (2) follows whenever \(|X|^2\le ND^2\).

## Cell and exterior buffer

Fix \(R\ge1\), \(0<\rho\le D\), and \(0<a\le1\). Let \(Q_0\) be the joint spectral projection onto centers with \(|c_a|>RD\). Its rank obeys

\[
q_0\le N/R^2.
\tag{4}
\]

Partition the remaining centers into half-open cubes of side \(a\rho/3\), so each cell has diameter at most \(a\rho\). Write \(P_p\) for the nonempty cell projections, \(n_p=\operatorname{rank}P_p\), and

\[
\bar c_p=\frac1{n_p}\sum_{a\in p}c_a,
\qquad g_{pq}=|\bar c_p-\bar c_q|.
\tag{5}
\]

The number \(m\) of cells satisfies

\[
m\le\left(2+\frac{6RD}{a\rho}\right)^9
\le\left(\frac{8RD}{a\rho}\right)^9.
\tag{6}
\]

Indeed, an occupied cube intersects \([-RD,RD]^9\); in each coordinate at most \(2+6RD/(a\rho)\) grid intervals can do so. If all colors lie in \(Q_0\), retain the entire space and omit the subsequent construction.

Call an unordered pair of distinct cells far if \(g_{pq}\ge\rho\), and near otherwise. Every original color pair in one cell or in two near cells has separation at most

\[
s_\rho=(1+2a)\rho.
\tag{7}
\]

Thus the real Hermitian color dimension of all diagonal cells and near rectangles is at most

\[
N+M_C(s_\rho)
\le N+A(1+2a)^\nu N^2(\rho/D)^\nu.
\tag{8}
\]

The estimate remains true after replacing each \(P_p\) by any subprojection: the corresponding rectangle dimensions can only decrease, even if that subprojection is not diagonal in the original joint eigenbasis.

By (3), the actual internal field in every cell obeys

\[
\max_I\|P_pX_IP_p-\bar c_{p,I}P_p\|_{\rm op}
\le147a\rho.
\tag{9}
\]

## Row buffer

For each cell form the full spatial row operator

\[
\mathcal R_p:
\bigoplus_{\substack{q:\{p,q\}\ \mathrm{far}\\1\le I\le9}}
\operatorname{ran}P_q
\longrightarrow\operatorname{ran}P_p,
\qquad
\mathcal R_p=(P_pY_IP_q)_{(q,I)}.
\tag{10}
\]

Choose a threshold \(\tau>0\). Let \(Q_p\le P_p\) be the left singular projection of \(\mathcal R_p\) for singular values strictly greater than \(\tau\). Set

\[
P'_p=P_p-Q_p,
\qquad Q=Q_0+\sum_pQ_p,
\qquad q=\operatorname{rank}Q=q_0+q_1.
\tag{11}
\]

The row buffer has the bound

\[
\begin{aligned}
q_1
&\le\tau^{-2}\sum_p\|\mathcal R_p\|_{\rm HS}^2\\
&=\tau^{-2}\sum_{\substack{p\ne q:\{p,q\}\ \mathrm{far}\\I}}
\|P_pY_IP_q\|_{\rm HS}^2
\le\frac{|Y|^2}{\tau^2}.
\end{aligned}
\tag{12}
\]

Each unordered rectangle occurs twice in this sum, precisely as it does in the Hilbert–Schmidt norm of a Hermitian matrix. Bilateral compression cannot increase a row norm. Therefore the far core field

\[
Z_{pq,I}=P'_pY_IP'_q\quad(\{p,q\}\ \mathrm{far}),
\qquad Z_{pq,I}=0\quad\text{otherwise},
\tag{13}
\]

obeys the simultaneous row estimate

\[
\left\|(Z_{pq,I})_{(q,I)}\right\|_{\rm op}\le\tau
\quad\text{for every }p.
\tag{14}
\]

All coordinates incident to \(Q\) are retained. Their real Hermitian color dimension is exactly

\[
N^2-(N-q)^2=2Nq-q^2\le2Nq.
\tag{15}
\]

Let \(E_{\rm ret}\) be the sum of this buffer-incident space, the core diagonal cells, and the near core rectangles. It is a real linear coordinate space at the fixed configuration, and (8), (12), and (15) give

\[
\boxed{
\dim_{\mathbb R}E_{\rm ret}
\le N+A(1+2a)^\nu N^2(\rho/D)^\nu
+2N\left(\frac N{R^2}+\frac{|Y|^2}{\tau^2}\right).
}
\tag{16}
\]

The traceless color dimension is no larger, and the nine-tuple coordinate dimension is at most nine times (16). No independent special-unitary singlet condition is imposed on the buffer.

## Intrinsic row projection

Write the actual core diagonal background as

\[
b_{p,I}=P'_pX_IP'_p
=\bar c_{p,I}P'_p+B_{p,I}.
\tag{17}
\]

Compression of (9) gives

\[
\|B_{p,I}\|_{\rm op}\le e\rho,
\qquad e=147a.
\tag{18}
\]

Keep the original cell means in (17). The matrices \(B_{p,I}\) need not be traceless after the buffer is removed. That does not affect the following estimate.

For a far pair, define the self-adjoint rectangular Hilbert–Schmidt operators

\[
D_{pq,I}T=b_{p,I}T-Tb_{q,I},
\qquad S_{pq}=\sum_ID_{pq,I}^2,
\tag{19}
\]

and its intrinsic horizontal projector

\[
(\Pi_{pq}U)_I
=U_I-D_{pq,I}S_{pq}^{-1}\sum_JD_{pq,J}U_J.
\tag{20}
\]

The harmless common factor \(i\) in the real Hermitian gauge map cancels from (20). We prove that, if \(e\le1/48\), applying (20) simultaneously to all far rectangles in a fixed row enlarges the stacked row norm by less than three.

Fix \(p\), and let \(\mathcal V_p=\bigoplus_{q:\{p,q\}\ \mathrm{far}}\operatorname{ran}P'_q\). All right operators below are block diagonal on \(\mathcal V_p\). Put

\[
\begin{aligned}
G&=\operatorname{diag}_q(g_{pq}),\\
C_I&=\operatorname{diag}_q\left(
\frac{\bar c_{p,I}-\bar c_{q,I}}{g_{pq}}I\right),\\
T_I&=\operatorname{diag}_q(B_{q,I}/g_{pq}).
\end{aligned}
\tag{21}
\]

Thus \(\sum_IC_I^2=1\), \(\|G^{-1}\|\le\rho^{-1}\), and \(\|T_I\|\le e\). Every \(C_I\) and \(G\) commutes with every \(T_J\). On rectangular row operators \(U:\mathcal V_p\to\operatorname{ran}P'_p\), define

\[
\mathscr D_IU=UC_I+B_{p,I}UG^{-1}-UT_I,
\qquad\mathscr S=\sum_I\mathscr D_I^2.
\tag{22}
\]

These are the operators \(D_{pq,I}/g_{pq}\) and \(S_{pq}/g_{pq}^2\), assembled along the row. Their right scalar normalization cancels from (20).

Let \(\delta_IU=B_{p,I}UG^{-1}-UT_I\). Then \(\|\delta_I\|_{{\rm op}\to{\rm op}}\le2e\). The mixed term in \(\mathscr S-1\) satisfies

\[
\left\|\sum_I\delta_I(U)C_I\right\|_{\rm op}
\le6e\|U\|_{\rm op}.
\tag{23}
\]

For its left part, factor the sum as the row \((B_{p,I})_I\), the diagonal repetition of \(U\), and the column \((C_IG^{-1})_I\). Their norms are at most \(3e\rho\), \(\|U\|\), and \(\rho^{-1}\). For the right part, in each \(q\)-block use \(\sum_I|\bar c_{p,I}-\bar c_{q,I}|/g_{pq}\le3\), obtaining \(\|\sum_IT_IC_I\|\le3e\).

Since \(\delta_I\) commutes with right multiplication by \(C_I\), equations (22)–(23) imply

\[
\|\mathscr S-1\|_{{\rm op}\to{\rm op}}
\le12e+36e^2=:\kappa_e<1,
\qquad
\|\mathscr S^{-1}\|_{{\rm op}\to{\rm op}}
\le(1-\kappa_e)^{-1}.
\tag{24}
\]

This also proves that each \(S_{pq}\) is invertible. The formula in (20) is therefore the Hilbert–Schmidt orthogonal projector onto \(\sum_ID_{pq,I}U_I=0\).

For a spatial row \(U=(U_1,\ldots,U_9)\), use its stacked operator norm \(\|U\|_{\rm row}=\|(U_I)_I\|_{\rm op}\). Directly from (21)–(22),

\[
\left\|\sum_I\mathscr D_IU_I\right\|_{\rm op}
\le(1+12e)\|U\|_{\rm row}.
\tag{25}
\]

Indeed, the scalar term uses the isometric column \((C_I)_I\); the left perturbation is bounded by \(\sum_I\|B_{p,I}\|\|U_I\|/\rho\le9e\|U\|_{\rm row}\); and the right perturbation uses the column \((T_I)_I\), of norm at most \(3e\). Conversely,

\[
\|(\mathscr D_IV)_I\|_{\rm row}
\le(1+6e)\|V\|_{\rm op}.
\tag{26}
\]

For (26), the scalar row has norm \(\|V\|\), while each of the two perturbation rows has norm at most \(3e\|V\|\).

Combining (20), (24)–(26), the simultaneous row projector satisfies

\[
\boxed{
\|\Pi U\|_{\rm row}
\le\left(1+\frac{(1+6e)(1+12e)}{1-12e-36e^2}\right)
\|U\|_{\rm row}
\le\frac{137}{47}\|U\|_{\rm row}
<3\|U\|_{\rm row}.
}
\tag{27}
\]

The numerical bound uses \(e\le1/48\). The estimate holds for unweighted rows as well as rows weighted by \(g_{pq}^{-1}\), because the normalization in (22) is inside the projector and cancels pairwise.

## Global normal width

Define \(W_{pq}=\Pi_{pq}Z_{pq}\) on every far core pair, and set every other rectangle to zero. The reverse rectangles are adjoints, so the resulting matrices \(W_I\) are Hermitian. Equations (14), (27) give

\[
\|(W_{pq,I})_{(q,I)}\|_{\rm op}\le3\tau
\quad\text{for each }p.
\tag{28}
\]

Assemble these rows on their mutually orthogonal range spaces. For any vector in the spatial domain,

\[
\|(W_1,\ldots,W_9)v\|^2
=\sum_p\|(W_{pq,I})_{(q,I)}v\|^2
\le9m\tau^2\|v\|^2.
\tag{29}
\]

Taking \(\tau=K/(3\sqrt m)\) proves

\[
\boxed{
\max_I\|W_I\|_{\rm op}
\le\|(W_1,\ldots,W_9)\|_{\rm op}\le K,
\qquad
q_1\le\frac{9m|Y|^2}{K^2}.
}
\tag{30}
\]

The raw far core field \(Z\) also has global stacked norm at most \(\sqrt m\tau=K/3\). Thus the global operator estimate is obtained before any inference from individual rectangle norms.

## Logarithmic scale

Let

\[
L=\log(\mathrm e+D),\qquad
R=\sqrt L,\qquad
\rho=D/L^{1/\nu},\qquad
K=\eta\rho,
\qquad 0<a\le\frac1{7056}.
\tag{31}
\]

The fixed \(a\) ensures \(147a\le1/48\). Equations (6), (12), and (30) yield

\[
\frac qN
\le\frac1L
+C a^{-9}\eta^{-2}\varepsilon
L^{\,9/2+11/\nu},
\tag{32}
\]

where \(C\) is a numerical constant. Consequently,

\[
\boxed{
\dim_{\mathbb R}E_{\rm ret}
\le N+
\bigl[A(1+2a)^\nu+2\bigr]\frac{N^2}{L}
+C a^{-9}\eta^{-2}\varepsilon N^2
L^{\,9/2+11/\nu}.
}
\tag{33}
\]

In particular, for fixed \(a,\eta,A,\nu\), every polynomially decaying \(\varepsilon(D)\) makes the last term \(o(N^2/L)\). The dimension bound is then \(N+O(N^2/\log D)\), while the actual core diagonal backgrounds obey (18) and the projected global far field obeys \(\max_I\|W_I\|_{\rm op}\le\eta\rho\).

If the centers are already known to lie in a ball of radius \(D\), one can take \(R=1\), omit \(Q_0\), and replace the logarithmic power \(9/2+11/\nu\) by \(11/\nu\).

## Pairwise alternative

There is a less expensive dimension estimate when only relative pairwise width is needed. In (10), replace each rectangle by \(Y_{pq,I}/g_{pq}\) and use the threshold \(\eta\), without an exterior buffer. The rank estimate becomes

\[
q\le\frac{|Y|^2}{\eta^2\rho^2},
\tag{34}
\]

and every surviving far rectangle satisfies \(\|Z_{pq,I}\|_{\rm op}\le\eta g_{pq}\). Applying the single-pair version of (20) gives

\[
\max_I\|W_{pq,I}\|_{\rm op}\le6\eta g_{pq}.
\tag{35}
\]

For completeness, the tuple maximum norm estimate follows from
\(\|S_{pq}/g_{pq}^2-1\|\le12e+36e^2\),
\(\|\sum_ID_{pq,I}U_I\|\le g_{pq}(3+18e)\max_I\|U_I\|\), and
\(\|D_{pq,I}\|\le g_{pq}(1+2e)\). The projector norm is at most \(272/47<6\) at \(e=1/48\). This version needs no bound on the number of cells but does not imply a small global matrix norm.

## Geometric boundary

The construction proves that the **pointwise linear horizontal component** of the far field has the global width required by a small-operator-tube argument, at a retained-dimension cost that is only logarithmic when the residual is polynomially small. It preserves actual small internal cell backgrounds because every row buffer lies inside its original cell.

Several additional steps remain distinct. The vertical remainder \((1-\Pi)Z\) has not been removed by a simultaneous nonlinear gauge transformation. The spectral cuts defining the buffer and the nearest-point map need not vary smoothly. The retained near rectangles and buffer-incident rectangles form a coordinate space, generally not a Lie subalgebra or a direct sum of independent child blocks. Their interactions, shared fermion module, and residual gauge constraint remain part of the physical problem. Finally, the projection here uses only the block-diagonal core background (17), not a background enlarged by every retained offblock weak coordinate.

Thus (30)–(33) strengthen the deterministic cover geometry but do not by themselves justify applying the [intrinsic normal nonlinear comparison](intrinsic-normal-nonlinear-completion.md) to the complete retained-field problem, or establish the global angular heat bound.
