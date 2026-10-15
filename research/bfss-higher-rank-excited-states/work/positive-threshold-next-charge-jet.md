# Positive threshold next charge jet

Date: 2026-10-16. Batch: 045. Status: an actual finite-source recurrence and coefficient-class result for the next normalized radial charge jet. No new numerical interaction coefficient is evaluated. The deduction has not been independently reviewed. The unit [entry](../ENTRY.md) was read in full.

## Setting

Keep the physical binary slice, the covariant fast projection, and the complete finite child energy window of [the dressed charge calculation](positive-threshold-dressed-charge.md). Use the bounded physical radial momentum convention of [the radial symbol calculation](positive-threshold-radial-symbol.md), including $k=0$. Thus $\eta=R^{-1/2}$, the coefficient of interest is $\eta^8=R^{-4}$, and the leading slow charge is

$$
S=S_{\mathrm{child}}+S_C(k).
\tag{1}
$$

The slower exterior differentiation and finite angular operator are retained in $\eta^2S_2$. All compositions below are ordered compositions of the actual finite-source jets. Derivatives act on the intervening coefficients. They are not formulas obtained by replacing those compositions with commuting scalar symbols.

All fast inverses act on the full fast complement. Intermediate child states are not projected into the finite retained energy window. The external child columns are Schwartz, so each prescribed finite sequence of polynomial multipliers, derivatives, and scalar fast inverses is defined on the required finite source enlargement.

## Graph recurrence

For one normalized real charge spinor, write

$$
Q_\eta=
\begin{pmatrix}A_\eta&B_\eta^*\\B_\eta&C_\eta\end{pmatrix},
$$

with

$$
\begin{aligned}
A_\eta&=S+\eta^2S_2+\eta^6a_6+\eta^8a_8+\cdots,\\
B_\eta&=\eta^2\beta+\eta^3\gamma+\eta^4\delta+\eta^5\varepsilon+\cdots,\\
C_\eta&=\eta^{-1}c+T+\eta c_1+\eta^2c_2+\cdots.
\end{aligned}
\tag{2}
$$

Here $c^2=L$, $g=c^{-1}$, and $T$ is the complete slow charge (1) lifted to the fast complement. The coefficient $c_2$ includes the lifted exterior operator corresponding to $S_2$, as well as the actual quadratic-fast and orbit-spin charge terms. At this order the retained diagonal has no additional lower jet beyond the exact slow comparison, by the preceding calculation.

Let $X=\eta^3x_3+\eta^4x_4+\eta^5x_5+\eta^6x_6+\cdots$ be the normal graph from the retained fast line into its complement. Its charge equation is

$$
B_\eta+C_\eta X-XA_\eta-XB_\eta^*X=0.
\tag{3}
$$

The nonlinear term in (3) starts at $\eta^8$ and therefore does not enter the four coefficients below. Matching orders $\eta^2$ through $\eta^5$ gives the actual recurrence

$$
\boxed{
\begin{aligned}
x_3&=-g\beta,\\
x_4&=-g\bigl(\gamma+Tx_3-x_3S\bigr),\\
x_5&=-g\bigl(\delta+Tx_4-x_4S+c_1x_3\bigr),\\
x_6&=-g\bigl(\varepsilon+Tx_5-x_5S+c_1x_4
+c_2x_3-x_3S_2\bigr).
\end{aligned}}
\tag{4}
$$

In particular, the exterior derivative in $c_2x_3-x_3S_2$ differentiates the scalar fast source and its frame coefficients. That term cannot be omitted when passing from the frozen coefficient to the next radial jet.

These graph coefficients are common to all sixteen charges. To see this without positing an exact common frozen kernel, let

$$
F_Q(X)=B+CX-XA-XB^*X.
$$

The graph defect for $H=Q^2$ satisfies the exact algebraic identity

$$
\boxed{F_H(X)=(C-XB^*)F_Q(X)+F_Q(X)(A+B^*X).}
\tag{5}
$$

It follows by applying $Q$ twice to the column $(I,X)^t$ and separating its tangential and normal components. Equation (4) gives $F_Q(X)=O(\eta^6)$ on the finite source class, hence $F_H(X)=O(\eta^5)$. The leading Hamiltonian normal operator is $\eta^{-2}L$, so its graph equation determines $x_3,x_4,x_5,x_6$ uniquely through order $\eta^4$. Since the actual Hamiltonian is independent of the chosen charge spinor, these coefficients coincide. This is a finite-jet uniqueness statement with the full fast inverse, not a spectral truncation or a convergent operator-norm series.

## Normalized coefficient

Normalize the graph by $(I+X^*X)^{-1/2}$. Its charge compression is

$$
Q_{\mathrm{eff}}=(I+X^*X)^{-1/2}
\bigl(A+B^*X+X^*B+X^*CX\bigr)
(I+X^*X)^{-1/2}.
\tag{6}
$$

Using (3) through the required order, (6) reduces to

$$
Q_{\mathrm{eff}}=A+\frac12(B^*X+X^*B)
\quad\text{through order }\eta^8.
\tag{7}
$$

The Gram correction involving $S_2$ has not disappeared: it is already included by the $-x_3S_2$ and lifted exterior terms in the last line of (4). The resulting exact coefficient formula is

$$
\boxed{
q_8=a_8+\frac12\left(
\beta^*x_6+\gamma^*x_5+\delta^*x_4+\varepsilon^*x_3
+\text{adjoint}\right).
}
\tag{8}
$$

Fast-boson reflection removes odd powers of $\eta$, including the intervening seventh charge jet. It does not remove (8). Every term displayed there has even reflection parity.

The common normalized Hamiltonian has the corresponding interaction coefficient

$$
\boxed{H_{8,\mathrm{norm}}=\{S,q_8\}+\{S_2,q_6\}.}
\tag{9}
$$

This is an operator-composition formula. A radial Weyl-symbol version must retain its coefficient derivatives and ordering corrections. The residual off-diagonal charge after (4) is $O(\eta^6)$; its positive square starts at $\eta^{12}$ and therefore adds nothing to (9).

## Actual source grading

The relevant grading counts slow Clifford generators and child coefficients, rather than merely powers of $\eta$. Denote the internal bracket by $F_{ij}=[B_i,B_j]$. A child-independent coefficient below may still depend on the outer direction and scaled radius, act on the fast oscillator, or contain the prescribed finite exterior angular operator.

The exact slice charge and the covariant fast section give the following source classes:

| Source | Slow Clifford degree | Child coefficient |
| --- | --- | --- |
| $\beta$ | $1$ | Independent of $B,p_B$ |
| $\gamma$ | $0$ | Linear in $p_B$ or $F(B)$ |
| $\delta$ | $1$ | Linear in $B$ |
| $\varepsilon$ | $0$ | Cubic in $B$, linear in $Bp_B$, or child-independent |
| $\varepsilon$ | $2$ | Child-independent |
| $c_1$ | $0$ | Linear in $B$ |
| $a_8$ | $1$ | Cubic in $B$, linear in $Bp_B$, or child-independent |

Fast odd operators carry their usual slow-parity factor. The table lists the additional slow Clifford degree and does not suppress that factor.

Here is the actual scale count behind the table. The frozen fast charge has physical factor $\eta^{-1}$ and depends smoothly on $\eta^2B$. Its first surviving normal defect is the noncommuting quadratic source at $\eta^3$; the next such source is cubic at $\eta^5$. The leading quadratic-fast, orbit-spin, section-derivative, and density charge terms have size $\eta^2$ and one slow Clifford generator. Their next child-dependent normal coefficient is $\eta^4B$. The longitudinal term has size $\eta^3t p_B$; its next coefficient is $\eta^5B t p_B$. Radial center momentum gives no extra term in this longitudinal source because $t_e=0$ and the canonical radial vector is orthogonal to the gauge orbit.

The intrinsic slow-row orbit-spin term first has size $\eta^5$: its geometric factors are $C_\ell=O(Y/r)=O(\eta^3)$ and $K_e^{-1}=O(\eta^2)$. The off-block Gauss generator contains one slow and one fast Clifford generator, and the slow-row charge contraction supplies a second slow generator. Thus this is precisely a degree-two slow Clifford component of $\varepsilon$, with child-independent leading coefficient. Its direct retained diagonal vanishes by fast fermion parity, but its cross in (8) need not vanish. The intrinsic fast derivative and half-density corrections beginning at the same order have no additional slow Clifford generator. These terms must be retained when determining $q_8$.

For the direct coefficient $a_8$, the leading diagonal remainder is $r^{-1}\mathcal A(c+B/r)$. Its next Taylor coefficient after the quadratic term used in the preceding batch is cubic in $B$. The order-$r^{-3}$ metric correction acquires a term linear in $B/r$, hence a coefficient of type $r^{-4}Bp_B$. Applying its derivative to a section coefficient produces child-independent terms at this order. The section Berry term has the same degree count. No direct retained degree-three slow Clifford term is introduced by the odd-fast intrinsic orbit-spin source.

## Propagation of the grading

The recurrence (4) sharpens the source count:

| Graph coefficient | Slow Clifford degree | Child coefficient |
| --- | --- | --- |
| $x_3$ | $1$ | Child-independent |
| $x_4$ | $0$ | Linear in $p_B,F(B),k$ |
| $x_5$ | $1$ | Linear in $B$ |
| $x_6$ | $0$ | Cubic in $B$, linear in $Bp_B$ or $kB$, or child-independent |
| $x_6$ | $2$ | Child-independent |

For the second row, $Tx_3-x_3S$ is a slow Clifford anticommutator after the fast odd slow-parity factor is moved into place. Its two slow generators contract, leaving degree zero. For the third row, $x_4$ has even fast parity and no slow Clifford generator, so $Tx_4-x_4S$ contains commutators of child momenta and bracket multipliers. The only nonzero child commutator at this level differentiates $F(B)$ and is linear in $B$.

For the last row, write a typical component of $x_5$ as one slow Clifford generator times a coefficient linear in $B$, together with a fast odd factor. Moving its slow-parity factor through $S$ splits $Tx_5-x_5S$ into a slow Clifford anticommutator multiplying a child coefficient anticommutator, and a slow Clifford commutator multiplying a child coefficient commutator. The former has degree zero and coefficients $Bp_B,B^3,kB$. The latter has degree two, but its only child derivative is $[p_B,B]$, so its coefficient is child-independent. The term $c_2x_3-x_3S_2$ preserves this conclusion: its new slow degree-two piece contains either the child-independent leading orbit-spin coefficient or an exterior derivative of $x_3$. The degree-two part of $\varepsilon$ was already child-independent.

Consequently (8) has the actual structural form

$$
\boxed{
q_8=q_8^{(1)}+q_8^{(3)},\qquad
q_8^{(1)}:\ B^3,\ Bp_B,\ kB,\ 1,
\qquad
q_8^{(3)}:\ \text{child-independent coefficient}.
}
\tag{10}
$$

The superscripts denote slow Clifford degree. In particular the linear-Clifford rigidity argument used for $q_6$ cannot simply be reused at this order. The degree-three source in (10) is allowed by both fast reflection and the actual intrinsic geometry.

## Fermion consequence

Equation (10) nevertheless excludes a degree-four slow fermion term in the actual order-$r^{-4}$ normalized Hamiltonian. For a child-independent coefficient $C$ and slow Clifford generators $\vartheta_a$,

$$
\{\vartheta_a,\vartheta_b\vartheta_c\vartheta_d\}
=\delta_{ab}\vartheta_c\vartheta_d
-\delta_{ac}\vartheta_b\vartheta_d
+\delta_{ad}\vartheta_b\vartheta_c.
\tag{11}
$$

The exterior degree-four Clifford product cancels. A child momentum in $S$ does not differentiate $C$, and the child bracket multipliers commute with it. Thus $\{S,q_8^{(3)}\}$ has slow Clifford degree at most two. The other terms in (9) also have degree at most two. An exterior derivative of the degree-three coefficient gains a further factor $R^{-1}$ and belongs to a later radial order.

Therefore

$$
\boxed{H_{8,\mathrm{norm}}\text{ has no slow Clifford degree-four coefficient}.}
\tag{12}
$$

This is a statement about the actual finite-jet source class, not a claim that parity by itself forbids a four-fermion invariant. The permitted order-$r^{-4}$ coefficient still includes bosonic and degree-two slow fermion terms, together with the exterior derivative terms of (9).

## Scope

The formulas above specify the finite source calculation still required: the actual $a_8,\delta,\varepsilon,c_1,c_2$ enter the recurrence (4) and the coefficient (8). They do not assign these contractions their values. In particular they do not prove that the complete order-$r^{-4}$ coefficient is removable by a coordinate change or a fermion-frame unitary.

Such a removal is compatible with part of the coefficient class. A child-dependent quadratic fermion-frame generator can produce a degree-three charge connection, while differentiation of the already known child dilation generator produces an exterior first-derivative term. This compatibility is not a cancellation identity. Determining the remaining degree-two Hamiltonian coefficient requires the actual finite contractions or an additional exact charge identity. No all-order interaction cancellation or threshold continuation follows from (10)--(12).
