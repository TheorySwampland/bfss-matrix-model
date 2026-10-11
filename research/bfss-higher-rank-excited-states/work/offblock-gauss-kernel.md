# Off-block Gauss kernel

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full, together with [four-color-obstruction.md](four-color-obstruction.md) and [unpaired-relative-equilibrium.md](unpaired-relative-equilibrium.md). These are exact algebraic deductions, pending independent review. No numerical search is used.

## Result

The four-dimensional off-block subspace $W\subset\mathfrak{su}(3)$ has a two-dimensional self-dual commutator kernel. Every nonzero kernel element has rank four. Thus a rank-four Gauss cancellation need not arise from commuting color pairs.

An explicit Gauss-constrained configuration in this subspace, with four positive angular values, violates the proposed kinetic inequality

$$
T\mathrel{\not\ge}\frac12\left(\frac{\lambda_2^2}{h}+\frac{\lambda_3^2}{q_3}+\frac{\lambda_4^2}{q_4}\right),
\qquad h=\frac{q_1q_2}{q_1+q_2}.
$$

The potential compensates for this kinetic freedom. For every coordinate configuration contained in $W$, with arbitrary momentum and no Gauss assumption, the full angular spectrum $a\ge b\ge c\ge d\ge0$ obeys

$$
\boxed{H\ge\frac32[(a+b)(c+d)]^{2/3}.}
\tag{1}
$$

Using the previously proved scalar bound on $F$, this gives

$$
\boxed{\frac{H}{F(b,c,d)}\ge\frac{2^{5/3}}3>1}
\qquad\text{when }F(b,c,d)>0.
\tag{2}
$$

This excludes binding throughout this entire off-block coordinate family, including arbitrary unequal coordinate radii and momenta outside the coordinate color span. It remains a classical family result, not a quantum absence theorem.

## Kernel

For $v\in\mathbb C^2$, set

$$
M(v)=\frac1{\sqrt2}\begin{pmatrix}0_{2\times2}&v\\v^\dagger&0\end{pmatrix},
\qquad W=\{M(v):v\in\mathbb C^2\}.
$$

The real trace inner product is $\langle M(v),M(w)\rangle=\operatorname{Re}(v^\dagger w)$. Choose the orthonormal basis

$$
B_1=S_{13},\quad B_2=A_{13},\quad B_3=S_{23},\quad B_4=A_{23},
$$

where $S_{ij}=(E_{ij}+E_{ji})/\sqrt2$ and $A_{ij}=-i(E_{ij}-E_{ji})/\sqrt2$. Use the real Hermitian bracket $\{A,B\}=-i[A,B]$ and define $\beta:\Lambda^2W\to\mathfrak{su}(3)$ by this bracket. Direct multiplication gives

$$
\begin{aligned}
\beta(e_1\wedge e_2)&=D_{13},&
\beta(e_3\wedge e_4)&=D_{23},\\
\beta(e_1\wedge e_3)&=A_{12}/\sqrt2,&
\beta(e_2\wedge e_4)&=A_{12}/\sqrt2,\\
\beta(e_1\wedge e_4)&=S_{12}/\sqrt2,&
\beta(e_2\wedge e_3)&=-S_{12}/\sqrt2,
\end{aligned}
$$

with $D_{13}=\operatorname{diag}(1,0,-1)$ and $D_{23}=\operatorname{diag}(0,1,-1)$. These four image directions are independent. Therefore

$$
\boxed{
\ker\beta=\operatorname{span}\{e_1\wedge e_3-e_2\wedge e_4,\ e_1\wedge e_4+e_2\wedge e_3\}.
}
\tag{3}
$$

In the displayed orientation these are self-dual two-forms. If

$$
K=x(e_1\wedge e_3-e_2\wedge e_4)+y(e_1\wedge e_4+e_2\wedge e_3),
$$

then its skew-matrix representative satisfies

$$
K^2=-(x^2+y^2)I_4,\qquad \operatorname{Pf}K=x^2+y^2.
$$

Every nonzero kernel element consequently has two equal positive skew singular values and rank four. A decomposable nonzero two-form in four dimensions has zero Pfaffian, so the kernel contains none. In particular, $W$ contains no two independent commuting matrices.

### Momentum outside the color span

Let $\mathfrak h=W^\perp$ be the block-diagonal $\mathfrak u(2)$ subspace. The symmetric-space decomposition satisfies

$$
[W,W]\subset\mathfrak h,\qquad[W,\mathfrak h]\subset W.
$$

For coordinates in $W$, decompose the momentum as $P=P_W+P_{\mathfrak h}$. The two pieces of the Gauss expression belong to the orthogonal subspaces $\mathfrak h$ and $W$ and cannot cancel each other. If the original momentum obeys Gauss law, then $P_W$ does so separately. Discarding $P_{\mathfrak h}$ preserves spatial angular momentum and decreases kinetic energy. Thus momentum outside $W$ offers no compensating Gauss mechanism for this particular coordinate subspace.

## Kinetic counterexample

Let all four coordinate squared radii equal $q>0$, and use eight spatial directions. In color-column notation choose

$$
X=\begin{pmatrix}\sqrt q\,I_4\\0_4\end{pmatrix},
\qquad
P=\begin{pmatrix}-\delta J/(2\sqrt q)\\kI_4/\sqrt q\end{pmatrix},
$$

where $J\in\ker\beta$ satisfies $J^2=-I_4$, $\delta\ge0$, and $k>0$. The ninth spatial component is zero. The color antisymmetric moment is

$$
X^TP-P^TX=-\delta J\in\ker\beta,
$$

so Gauss law holds exactly. The spatial angular matrix is

$$
L=XP^T-PX^T=\begin{pmatrix}\delta J&kI_4\\-kI_4&0\end{pmatrix}.
$$

Its ordered positive skew singular values are $(u,u,v,v)$, where

$$
u-v=\delta,\qquad uv=k^2,\qquad
u=\frac{\sqrt{\delta^2+4k^2}+\delta}{2},\quad
v=\frac{\sqrt{\delta^2+4k^2}-\delta}{2}>0.
$$

The kinetic energy is

$$
T=\frac{\delta^2+4k^2}{2q}=\frac{(u+v)^2}{2q}.
$$

The proposed dropped-largest kinetic lower bound would instead give

$$
\frac12\left(\frac{u^2}{q/2}+\frac{v^2}{q}+\frac{v^2}{q}\right)=\frac{u^2+v^2}{q},
$$

which exceeds the actual $T$ by $(u-v)^2/(2q)$ whenever $u>v$. Thus that kinetic estimate fails even at full angular rank and exact Gauss law. For this configuration the potential is $3q^2$, exceeding the general four-color lower estimate $2q^2$ at the same radii.

Minimizing this explicit family's total energy over $q$ gives

$$
E_{\rm example}=3\left(\frac3{16}\right)^{1/3}(u+v)^{4/3}.
$$

The bound $F(u,v,v)\le\tfrac94(2uv)^{2/3}$ and $u+v\ge2\sqrt{uv}$ imply the sharper family-specific comparison

$$
\frac{E_{\rm example}}{F(u,v,v)}\ge\left(\frac43\right)^{2/3}>1.
$$

This last constant is attained at $u=v$, where the in-span antisymmetric momentum vanishes. The strict kinetic counterexamples have $u>v$ and are also above breakup.

## Potential at arbitrary radius

For arbitrary $v,w\in\mathbb C^2$, direct multiplication gives

$$
\|[M(v),M(w)]\|_{\rm HS}^2
=\frac12\left(\|v\|^2\|w\|^2-[\operatorname{Re}(v^\dagger w)]^2\right)
+\frac32[\operatorname{Im}(v^\dagger w)]^2.
\tag{4}
$$

Diagonalize the real coordinate Gram matrix by a spatial rotation. The four resulting color directions are trace orthogonal, with squared radii $q_1\ge q_2\ge q_3\ge q_4\ge0$. On their normalized frame the complex structure of $\mathbb C^2$ is an orthogonal complex structure $I$, and (4) gives

$$
V=\frac14\sum_{i<j}q_iq_j+\frac34\sum_{i<j}q_iq_jI_{ij}^2.
\tag{5}
$$

Choose the frame orientation so that $I$ is self-dual. Its nonzero entry pairs can be written

$$
I_{12}=I_{34}=x,\qquad I_{13}=-I_{24}=y,\qquad I_{14}=I_{23}=z,
\qquad x^2+y^2+z^2=1.
$$

The last sum in (5) is therefore a convex combination of

$$
q_1q_2+q_3q_4,\qquad q_1q_3+q_2q_4,\qquad q_1q_4+q_2q_3.
$$

Ordering makes the third expression smallest. This proves the exact minimum over frame orientation,

$$
\boxed{
V\ge\frac14\sum_{i<j}q_iq_j+\frac34(q_1q_4+q_2q_3).
}
\tag{6}
$$

Equality in (6) is attainable by choosing the complex structure in the $14,23$ direction. A useful weaker consequence is

$$
\boxed{V\ge\frac12(q_1+q_2)(q_3+q_4),}
\tag{7}
$$

because subtracting the right side of (7) from that of (6) gives

$$
\frac14\left[(q_1-q_4)(q_2-q_3)+2q_1q_4+2q_2q_3\right]\ge0.
$$

No Gauss assumption enters these potential estimates.

## Nuclear tail bound

This section derives the quantitative energy compensation using only (7) and elementary matrix inequalities. Let $x_i,p_i$ be the spatial vectors of the four active coordinate colors and their momentum components. Momentum in additional colors contributes no angular momentum and only increases $T$. Write

$$
L=\sum_{i=1}^4 L_i,\qquad L_i=x_ip_i^T-p_ix_i^T.
$$

Each $L_i$ has rank at most two and nuclear norm

$$
\|L_i\|_*=2\sqrt{\|x_i\|^2\|p_i\|^2-(x_i\cdot p_i)^2}
\le2\sqrt{q_i}\,\|p_i\|.
$$

The nuclear triangle inequality and the best-rank-approximation bound after deleting $L_1+L_2$, which has rank at most four, give

$$
a+b+c+d\le\sum_{i=1}^4\sqrt{q_i}\,\|p_i\|,
\qquad
c+d\le\sum_{i=3}^4\sqrt{q_i}\,\|p_i\|.
\tag{8}
$$

Put

$$
A=q_1+q_2,\quad B=q_3+q_4,\quad S=a+b,\quad R=c+d,
$$

and assume $R>0$, so $B>0$. Let $U$ and $W_0$ be the two momentum sums on the right side of (8), grouped over indices $1,2$ and $3,4$. Cauchy--Schwarz yields

$$
T\ge\frac{U^2}{2A}+\frac{W_0^2}{2B},\qquad
U+W_0\ge S+R,\qquad W_0\ge R.
$$

Since $A\ge B$ and $S\ge R$, minimizing this elementary quadratic problem gives

$$
T\ge
\begin{cases}
\dfrac{S^2}{2A}+\dfrac{R^2}{2B},&A/B\ge S/R,\\[5pt]
\dfrac{(S+R)^2}{2(A+B)},&1\le A/B\le S/R.
\end{cases}
\tag{9}
$$

Both cases imply

$$
\boxed{T^2AB\ge S^2R^2.}
\tag{10}
$$

In the first case this follows from the arithmetic-geometric mean inequality. In the second put $x=A/B\in[1,S/R]$. The function $x/(1+x)^2$ decreases for $x\ge1$, so

$$
T^2AB\ge\frac{(S+R)^4}{4}\frac{x}{(1+x)^2}
\ge\frac{(S+R)^2SR}{4}\ge S^2R^2.
$$

Combining (7) and (10) gives $T^2V\ge S^2R^2/2$. The arithmetic-geometric mean inequality for $T/2,T/2,V$ then proves (1):

$$
H=T+V\ge3\left(\frac{T^2V}{4}\right)^{1/3}
\ge\frac32(SR)^{2/3}.
$$

The case $R=0$ is the trivial nonnegative bound. Finally $a+b\ge2b$ and the [proved scalar estimate](anisotropic-binding.md)

$$
F(b,c,d)\le\frac94[b(c+d)]^{2/3}
$$

give (2). The argument permits arbitrary momentum from the outset and hence also applies on the Gauss constraint surface. The failed kinetic estimate and the successful total-energy comparison are distinct statements.
