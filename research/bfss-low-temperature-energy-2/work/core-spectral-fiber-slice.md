# Core spectral fiber slice

A fixed common-support commutator fiber admits a finite family of representative slices in the original matrix coordinates. Each slice is defined by linear and quadratic equations, together with at most \(n-1\) strict linear inequalities. Its real dimension is at most \(C_d(nr+n)\), where \(r\) is the common support dimension.

This construction keeps the actual tuple operator norm. It needs neither a special-unitary completion of a row frame nor a lower bound on an eigenvalue gap. Distinctness enters only through strict inequalities in the slice definition and through a uniqueness argument for its dimension. Dropping those inequalities can create components of order \(n^2\) dimension, so the associated pure quartic zero set is not asserted to have small dimension.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new structural deduction following [Hermitian commutator fiber dimension](hermitian-commutator-fiber-dimension.md). It supplies a possible starting point for an entropy theorem in the original operator norm; it does not prove such an entropy theorem or a heat estimate.

## Fixed source and block coordinate

Let \(W\subset\mathbb C^n\) have dimension \(0\le r<n\), put \(Q=W^\perp\), and write

\[
m=n-r,\qquad H=SU(Q).
\tag{1}
\]

For \(d\) traceless Hermitian matrices, use fixed block coordinates

\[
B_i=
\begin{pmatrix}
C_i&A_i\\
A_i^\dagger&D_i
\end{pmatrix},
\quad
C_i\in\operatorname{Herm}(m),\
A_i\in\mathbb C^{m\times r},\
D_i\in\operatorname{Herm}(r).
\tag{2}
\]

Let the prescribed skew-Hermitian commutators be \(F_{ij}=-F_{ji}\). Assume only that

\[
QF_{ij}Q=\gamma_{ij}I_Q,
\qquad
QF_{ij}P_W=0.
\tag{3}
\]

The scalars \(\gamma_{ij}\) are purely imaginary. The \(W\)-corner is arbitrary. Thus \(H\) centralizes the source. This includes a raw curvature supported on \(W\), for which \(\gamma_{ij}=0\), and its tracefree projection, for which the complementary corner is scalar.

The exact fiber is

\[
\mathcal M_F=
\{B\in\operatorname{Herm}(n)^d:
\operatorname{Tr}B_i=0,\ [B_i,B_j]=F_{ij}\}.
\tag{4}
\]

The original convention \(-i[B_i,B_j]=-K_{ij}\) corresponds to \(F_{ij}=-iK_{ij}\). All equations below keep the complete fixed source in (4), including its diagonal compatibility conditions.

## Finite core direction

Choose a direction \(t\in\mathbb R^d\) for which

\[
C_t=\sum_i t_iC_i
\tag{5}
\]

has the largest possible number \(s\) of distinct eigenvalues among all real linear combinations of the core compressions \(C_i\).

The choice can be made from the fixed normalized grid

\[
\boxed{
\mathcal T_{m,d}=
\left\{\frac t{|t|_2}:
t\in\{1,\ldots,m(m-1)+1\}^{d}\right\}.
}
\tag{6}
\]

Its cardinality is at most \((m(m-1)+1)^d\), including \(m=1\). To see that it suffices, for each \(s\le m\) use

\[
\Delta_s(t)=
\det[\operatorname{Tr}(C_t^{a+b})]_{a,b=0}^{s-1}.
\tag{7}
\]

This is a polynomial of degree at most \(s(s-1)\le m(m-1)\). It is the Gram determinant of \(I,C_t,\ldots,C_t^{s-1}\), and is positive exactly when the Hermitian matrix \(C_t\) has at least \(s\) distinct eigenvalues. For the maximal \(s\), it is a nonzero polynomial. Repeated one-variable interpolation guarantees a nonzero value on the tensor grid in (6). Normalization does not change the number of distinct eigenvalues.

Let the ordered multiplicities be
\[
m_1+\cdots+m_s=m,
\]
and let \(E_\alpha\) be fixed consecutive coordinate blocks of these sizes in \(Q\). A conjugation by \(H\) carries the spectral projections of \(C_t\) to these blocks. A unitary diagonalizer can be made special-unitary by multiplying it by a scalar phase on \(Q\); this leaves its action on the \(C_i\) unchanged.

Maximality of the spectrum gives, for every \(i,\alpha\),

\[
\boxed{E_\alpha C_iE_\alpha=\nu_{i\alpha}E_\alpha.}
\tag{8}
\]

Indeed, a nonscalar compression would split that eigenvalue cluster under \(C_t+\epsilon C_i\) for small real \(\epsilon\), while the other clusters remain separated. The elementary Hermitian first-order splitting proof is given in the dimension note.

## Slice in the original matrix space

Fix \(t\in\mathcal T_{m,d}\) and an ordered positive composition \(\mathbf m=(m_1,\ldots,m_s)\). For any tuple \(B\), define the linear scalar functions

\[
\nu_{i\alpha}(B)=\frac1{m_\alpha}\operatorname{Tr}(E_\alpha C_i),
\qquad
\lambda_\alpha(B)=\sum_it_i\nu_{i\alpha}(B).
\tag{9}
\]

Define \(S_{t,\mathbf m}\) directly in the original traceless matrix space by the conditions

\[
\boxed{
\begin{aligned}
[B_i,B_j]&=F_{ij},\\
E_\alpha C_iE_\alpha&=\nu_{i\alpha}(B)E_\alpha
&&\text{for every }i,\alpha,\\
C_t&=\sum_\alpha\lambda_\alpha(B)E_\alpha,\\
\lambda_1(B)&<\lambda_2(B)<\cdots<\lambda_s(B).
\end{aligned}}
\tag{10}
\]

The first line is quadratic. The second and third are linear equations. The last consists of \(s-1\) strict linear inequalities. No eigenvalue, projector, unitary, or graph coordinate is an additional variable in this definition.

The gauge choice above proves the finite orbit cover

\[
\boxed{
\mathcal M_F
=\bigcup_{t\in\mathcal T_{m,d}}\ \bigcup_{\mathbf m} H S_{t,\mathbf m}.
}
\tag{11}
\]

The reverse inclusion is immediate because the first line of (10) is the actual fixed-source equation and \(H\) fixes its source. The slice does not need to impose that its chosen \(t\) remain a maximizing direction for every tuple in it; this only enlarges the representative set inside the same exact fiber.

There are \(2^{m-1}\) ordered compositions of \(m\). Hence the total number of labels is at most

\[
2^{m-1}(m(m-1)+1)^d,
\qquad
\log(\text{number of labels})=O_d(m+\log(m+1)).
\tag{12}
\]

## Dimension from the off-diagonal equation

Put \(A_t=\sum_it_iA_i\), and let \(A_{i,\alpha}=E_\alpha A_i\). The \(Q\)-corner of the exact commutator equation is

\[
[C_t,C_i]+A_tA_i^\dagger-A_iA_t^\dagger
=\gamma_{ti}I_Q,
\qquad
\gamma_{ti}=\sum_jt_j\gamma_{ji}.
\tag{13}
\]

Its off-diagonal spectral blocks therefore satisfy

\[
\boxed{
(\lambda_\alpha-\lambda_\beta)C_{i,\alpha\beta}
=-A_{t,\alpha}A_{i,\beta}^\dagger
+A_{i,\alpha}A_{t,\beta}^\dagger,
\qquad\alpha\ne\beta.
}
\tag{14}
\]

The scalar curvature in (13) contributes only to diagonal compatibility. It does not change (14).

Because the eigenvalues in (10) are distinct, (14) uniquely determines all off-diagonal core blocks from the incident matrices \(A_i\) and the scalars \(\nu_{i\alpha}\). The diagonal core blocks are already fixed by (8), and the \(W\)-corners \(D_i\) are retained. Thus the linear projection

\[
B\longmapsto ((A_i)_i,(D_i)_i,(\nu_{i\alpha})_{i,\alpha})
\tag{15}
\]

is injective on \(S_{t,\mathbf m}\).

These parameters have \(2dmr+dr^2+ds\) real coordinates. The original trace conditions become the \(d\) independent linear equations

\[
\sum_\alpha m_\alpha\nu_{i\alpha}+\operatorname{Tr}D_i=0,
\qquad 1\le i\le d.
\tag{16}
\]

An injective semialgebraic map preserves real dimension. Consequently

\[
\boxed{
\begin{aligned}
\dim_{\mathbb R}S_{t,\mathbf m}
&\le2dmr+dr^2+ds-d\\
&=d(2nr-r^2+s-1)\\
&\le d(2nr-r^2+n-r-1).
\end{aligned}}
\tag{17}
\]

For fixed \(d=9\), this is \(O(nr+n)\). No inverse gap is estimated: (14) is used only for uniqueness on the strict ordered stratum.

## Metric and degree retained

The slice lies inside the original real vector space of dimension

\[
M=d(n^2-1).
\tag{18}
\]

The number of real polynomial equations in (10) is \(O_d(n^2)\), and every equation has degree at most two. They can be combined into one sum-of-squares equation of degree at most four. The complete slice still requires the \(s-1\le n-1\) strict linear inequalities in (10).

For a bounded fiber, intersect the slice with

\[
\mathbb B_{\rm op,\infty}(R)
=\{B:\max_i\|B_i\|_{\rm op}\le R\}.
\tag{19}
\]

This is the original tuple norm ball. The gauge action is isometric for this norm. Therefore any ordinary \(\varepsilon\)-cover of the bounded slices, with actual slice centers, gives an \(H\)-orbit \(\varepsilon\)-cover of the bounded fiber after the finite sum (12). There is no row-frame completion, rational-coordinate Lipschitz bound, Hilbert–Schmidt conversion, or change of norm in this implication.

The fixed-degree description refers to the unbounded slice before the arbitrary norm-ball restriction (19). Encoding the matrix operator-norm ball by principal-minor inequalities would raise polynomial degrees; no such encoding is being used to claim a fixed-degree entropy estimate.

## Strict order cannot be removed

The low dimension in (17) is a statement about the semialgebraic slice with strict ordering. It need not hold for the algebraic zero set obtained by retaining only the equations in (10).

For example, take \(r=0\), \(F=0\), \(d\ge2\), \(t=e_1\), and the multiplicity pattern consisting of \(n\) singleton blocks. The scalar-compression conditions then impose no restriction on the diagonal entries of the \(C_i=B_i\), and the remaining linear condition says only that \(B_1\) is diagonal. With strict distinct eigenvalues of \(B_1\), commutativity forces every \(B_i\) to be diagonal, giving dimension \(d(n-1)\).

If strict distinctness is dropped, one may instead set \(B_1=0\) and choose an arbitrary commuting \((d-1)\)-tuple \(B_2,\ldots,B_d\). This subset has dimension

\[
n^2+(d-2)n-(d-1),
\tag{20}
\]

which is of order \(n^2\). The same example can be expressed for any nonzero fixed \(t\) by an invertible real change of the \(d\) spatial coordinates.

Thus a norm-entropy theorem applied to this construction must retain the strict linear stratum, or justify a separate closure or component-selection argument. The small dimension of a pure quartic zero set does not follow from (17).

## Optional incident-range reduction

The core spectral form exposes some genuine scalar reducing subspaces, although it does not make all of \(Q\) reducing. Inside each \(E_\alpha Q\), set

\[
L_\alpha=\sum_i\operatorname{Ran}A_{i,\alpha},
\qquad
\dim L_\alpha\le\min(m_\alpha,dr).
\tag{21}
\]

Equation (14) has left and right supports in \(L_\alpha,L_\beta\). Hence \(T_\alpha=E_\alpha Q\ominus L_\alpha\) is reducing for every full \(B_i\), and \(B_i\) acts there as the scalar \(\nu_{i\alpha}\). Residual block unitaries may align each \(L_\alpha\) with a fixed coordinate subspace; a single scalar phase corrects the total determinant while preserving all support conditions.

If some complementary scalar curvature \(\gamma_{ij}\ne0\), no \(T_\alpha\) can be nonzero, since a commutator vanishes on a common scalar reducing subspace. Then \(m_\alpha\le dr\) for every spectral block. This further restriction is not needed for (17).

The direct slice (10) already has the required low real dimension, so this optional range alignment is unnecessary for the finite representative cover and its fixed-degree description.

## Remaining analytic task

The established output is a finite representative family of fixed-degree semialgebraic slices in the original operator norm, with dimension (17) and label count (12). A coefficient-uniform entropy bound of the form

\[
\log N_\varepsilon
\le C_d n^2+
C_d(nr+n)\log(\mathrm e+R/\varepsilon)
\]

would follow from a suitable arbitrary-norm covering theorem for these bounded strict strata. Such a theorem is a separate requirement. No entropy, tube-volume, IMS, or heat conclusion is asserted by the slice construction alone.
