# Decorated splitting vertex

Date: 2026-10-14. Status: exact finite-dimensional derivation and integer coefficient certificate, not independently reviewed. This note computes the first transverse derivative of the order-$h$ three-root splitting vertex, including the Gauss-spin kinetic contribution. It retains the full Cartan Clifford spectator. No propagation or radiation conclusion is asserted.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The source convention is `eq:square` in [the charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex), together with `fast:gauge-momentum` and `fast:neutral-square` in [the exact slice calculation](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). The normalization and previously computed bosonic-input blocks are in [the triangle transition note](triangle-pair-transition.md).

## Convention

Keep

$$
c_1=-ae,\qquad c_2=z\eta,\qquad c_3=be,
\qquad a,b>0,\quad s=a+b,\quad |\eta|=1,\quad \eta\perp e.
$$

Work on the fixed-$e$ slice and remove the common factor $hz$ from the first derivative coefficient. Write $U_{ab}=V_B\oplus S_{ab,F}$ for the one-quantum superspace on the ordered root $ab$. Both summands have dimension eight, and their parities are even and odd. Put $\Gamma=\gamma^e$ and $S_\pm=\ker(\Gamma\mp1)$.

The two splitting maps, with the displayed target factor order, are

$$
K_-:U_{31}\longrightarrow U_{21}\otimes U_{32},
\qquad
K_+:U_{13}\longrightarrow U_{12}\otimes U_{23}.
\tag{1}
$$

All fermions in $K_-$ use $S_+$ at $z=0$, and all fermions in $K_+$ use $S_-$. In a two-fermion target, the first target edge's creator is written before the second's. Every tensor product is graded. The Cartan Clifford factor is unchanged by $K_\pm$.

The matrix field and momentum convention is

$$
t_{ab,r}=\frac{B_{ab,r}^\dagger+B_{ba,r}}{\sqrt{2r_{ab}}},
\qquad
p_{ab,r}=i\sqrt{\frac{r_{ab}}2}
(B_{ab,r}^\dagger-B_{ba,r}).
$$

Take real symmetric gamma matrices. On either chosen chirality define

$$
J_i=\gamma^\eta\gamma^i\big|_S,
\qquad
J(w)=\sum_i w_iJ_i,
\qquad
w_\perp=w-(\eta\cdot w)\eta.
$$

Thus $J(w_\perp)$ is skew, while $J(\eta)=I$.

## Gauss-spin term

Let

$$
Q_{ab}=\sum_{k,\mu}\theta_{ak,\mu}\theta_{kb,\mu}.
$$

The trace identity for the adopted real bracket is

$$
-\frac i2\theta^t\operatorname{ad}(w)\theta
=\operatorname{Tr}(wQ).
$$

Consequently the eliminated momentum contains

$$
\frac{P_{e,ab}}{\sqrt L}
=-\frac{\delta c_r^{ab}}{\delta c_e^{ab}}p_{ab,r}
+\frac{ih}{\delta c_e^{ab}}Q_{ab}+\cdots .
$$

Its order-$hz$ kinetic cross term is

$$
\frac{K_{\rm GS}}{hz}
=-\frac i{a^2}p_{12,\eta}Q_{21}
+\frac i{a^2}p_{21,\eta}Q_{12}
+\frac i{b^2}p_{23,\eta}Q_{32}
-\frac i{b^2}p_{32,\eta}Q_{23}.
\tag{2}
$$

For the negative splitting, the relevant color factors are

$$
Q_{12}=\theta_{13}^t\theta_{32}
=-\theta_{32}^t\theta_{13},
\qquad
Q_{23}=\theta_{21}^t\theta_{13}.
$$

Annihilating $F_{31}^\dagger(\chi)$ and creating the indicated short boson gives the two positive gauge contributions

$$
F_{31}\longrightarrow B_{21}(u)F_{32}:
\quad \frac{\eta\cdot u}{\sqrt2\,a^{3/2}}I,
\qquad
F_{31}\longrightarrow F_{21}B_{32}(v):
\quad \frac{\eta\cdot v}{\sqrt2\,b^{3/2}}I.
\tag{3}
$$

The fermion field in (2) can be evaluated at $z=0$: the cross term already has a factor $z$. Opposite circulation gives the same signs. No choice of Cartan state enters (2) or (3).

## Fermion input

The three-root Yukawa expression is exactly

$$
Y=\sum_{i,j,k,r}t_{ij,r}\theta_{jk}^t\gamma^r\theta_{ki}.
$$

For $K_-$ the relevant terms are $t_{21}\theta_{13}^t\gamma\theta_{32}$ and $t_{32}\theta_{21}^t\gamma\theta_{13}$. Use the short-fermion frames

$$
U_{21}=e^{\frac12\arctan(z/a)\gamma^\eta\Gamma},
\qquad
U_{32}=e^{-\frac12\arctan(z/b)\gamma^\eta\Gamma}.
$$

After putting the created short fermion before the annihilated long fermion, their first derivatives are respectively

$$
\frac{J(u)}{2b\sqrt{2a}},
\qquad
\frac{J(v)}{2a\sqrt{2b}}.
$$

Adding (3), the complete fermion-input blocks are

$$
\boxed{
(K_{BF}\chi)_{i\nu}
=\frac1{\sqrt{2a}}
\left[\left(\frac{\eta_i}{a}I+\frac{J_i}{2b}\right)\chi\right]_\nu,
\qquad
(K_{FB}\chi)_{\mu j}
=\frac1{\sqrt{2b}}
\left[\left(\frac{\eta_j}{b}I+\frac{J_j}{2a}\right)\chi\right]_\mu.
}
\tag{4}
$$

The input $\chi\in S$ is arbitrary.

For $K_+$, the Yukawa terms are $t_{12}\theta_{23}^t\gamma\theta_{31}$ and $t_{23}\theta_{31}^t\gamma\theta_{12}$. The ordering sign and the opposite $\Gamma$ eigenvalue reverse together. Formula (4) is unchanged, with $S_+$ replaced by $S_-$.

## Complete vertex

The boson-input blocks, in the same target order, are

$$
\begin{aligned}
(K_{BB}w)_{ij}
&=\frac{-\delta_{ij}(\eta\cdot w)
+(s/a)\eta_iw_j+(s/b)\eta_jw_i}{\sqrt{2abs}},\\
(K_{FF}w)_{\mu\nu}
&=\frac1{\sqrt{2s}}
\left[-d(\eta\cdot w)I-qJ(w_\perp)\right]_{\mu\nu},\\
d&=\frac12\left(\frac1a-\frac1b\right),
\qquad q=\frac12\left(\frac1a+\frac1b\right).
\end{aligned}
\tag{5}
$$

The minus sign and transpose relating the second line to a coefficient ordered $F_{32}^\dagger$ before $F_{21}^\dagger$ are essential. Formulas (4) and (5) give both $K_\pm$; only the chosen chiral gamma block differs.

Both complete Grams are scalar:

$$
\boxed{
K_\pm^\dagger K_\pm=\lambda I_{16},
\qquad
\lambda=\frac{s^3}{2a^3b^3}>0.
}
\tag{6}
$$

For the fermion-input part, the two target summands are orthogonal, and its Gram is

$$
\frac{(1/a+1/(2b))^2+7/(4b^2)}{2a}
+\frac{(1/b+1/(2a))^2+7/(4a^2)}{2b}
=\frac{s^3}{2a^3b^3}.
$$

This uses $J(\eta)=I$ and $J(f)^\dagger J(f)=I$ for each real unit $f\perp\eta$. The boson-input $BB$ and $FF$ Grams add to the same scalar: their parallel-minus-perpendicular differences are $4/(abs)$ and $-4/(abs)$. Even and odd input blocks have orthogonal outputs. At $a=b=1$, $\lambda=4$.

## Clifford relation

Choose real triality matrices $g_i:S_{\rm Cartan}\to S$ so that

$$
\gamma^i=\begin{pmatrix}0&g_i\\g_i^t&0\end{pmatrix},
\qquad
\Gamma=\begin{pmatrix}I&0\\0&-I\end{pmatrix}.
$$

For the other fast chirality replace $g_i$ by $g_i^t$. For each opposite-chirality Cartan spinor component $A$, put

$$
(G_A)_{\mu i}=(g_i)_{\mu A},
\qquad
q_A=i\begin{pmatrix}0&-G_A^t\\G_A&0\end{pmatrix}
\quad\text{on }U=V_B\oplus S_F,
\qquad
\Pi=\operatorname{diag}(I_8,-I_8).
$$

Then $q_A$ are Hermitian odd Clifford matrices, $\{q_A,q_B\}=2\delta_{AB}I$, and the actual vertex satisfies

$$
\boxed{
\left(\sqrt a\,q_A\otimes I+
\sqrt b\,\Pi\otimes q_A\right)K_\pm
=\sqrt s\,K_\pm q_A.
}
\tag{7}
$$

The parity factor in (7) implements the graded target action. This identity is compatible with (6), but it does not identify the full physical internal Cartan-Yukawa transport with the left side of (7): that transport has separate root Cartan Clifford differences and inverse square-root frequency coefficients.

An exact bounded [coefficient certificate](decorated-yukawa-vertex.py) verifies (6) and (7), including both chiralities and all eight $A$, without constructing a full Fock space. To see why its finite checks prove identities for arbitrary $a,b$, define rational blocks by

$$
K_{BB}=\frac{H}{\sqrt{2abs}},\quad
K_{FF}=\frac{N}{\sqrt{2s}},\quad
K_{BF}=\frac{D}{\sqrt{2a}},\quad
K_{FB}=\frac{E}{\sqrt{2b}},
$$

and put $\widetilde H=2abH$, and similarly for $N,D,E$. Their entries are

$$
\begin{aligned}
\widetilde H_{ij,w}
&=-2ab\delta_{ij}\eta_w
+2bs\eta_i\delta_{jw}+2as\eta_j\delta_{iw},\\
\widetilde N_w&=2a\eta_wI-sJ_w,\\
\widetilde D_i&=2b\eta_iI+aJ_i,\\
\widetilde E_j&=2a\eta_jI+bJ_j.
\end{aligned}
$$

After removing square-root denominators in the four parity blocks, (7) is homogeneous polynomial of degree at most two in $a,b$. The two Gram identities become

$$
\widetilde H^t\widetilde H+ab\widetilde N^t\widetilde N
=4s^4I_8,
\qquad
b\widetilde D^t\widetilde D+a\widetilde E^t\widetilde E
=4s^3I_8.
$$

All contractions are over their output indices. The maximal homogeneous degree is four. Thus exact integer checks at $(a,b)=(1,1),\ldots,(1,5)$ prove every coefficient identity by polynomial interpolation. The certificate uses explicit signed tensor products of real two-by-two matrices, and also verifies their Clifford relations. The command `uv run --no-project --with numpy python research/bfss-higher-rank-excited-states/work/decorated-yukawa-vertex.py` passes.
