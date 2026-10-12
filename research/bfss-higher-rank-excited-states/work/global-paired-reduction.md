# Global paired reduction

Date: 2026-10-12. Status: new complete classical reduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full for this continuation. This note does not prove the remaining global SU(4) inequality; it reduces that inequality to an exact four-matrix problem. All statements use the normalization of [the specified Hamiltonian](../input/69-bfss-higher-rank-excited-states.md).


Subsequent result: [the SU(4) weighted-frame theorem](su4-weighted-frame-bound.md) proves the remaining inequality and the full classical infimum, with finite strictness at positive fourth angular row.

## Result

For any rank $N\ge2$, let $X_I,P_I\in\mathfrak{su}(N)$ be traceless Hermitian matrices and set

$$
H_{\rm cl}(X,P)=\frac12\sum_I\operatorname{Tr}P_I^2
+\frac12\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2,
\qquad
L_{IJ}=\operatorname{Tr}(X_IP_J-X_JP_I).
\tag{1}
$$

Every finite configuration admits a replacement $(\widetilde X,\widetilde P)$ with the following properties:

* Its angular two-form is exactly $L$.
* It obeys the color Gauss constraint, whether or not the original configuration did.
* It occupies at most four mutually orthogonal spatial two-planes, with one trace-orthogonal coordinate color matrix per plane and a parallel-color transverse momentum.
* Its energy is no greater than $H_{\rm cl}(X,P)$.

Consequently, if $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$ is the angular spectrum, the global infimum, the Gauss-constrained global infimum, and the paired infimum agree:

$$
\boxed{
\begin{aligned}
\mathcal E_N(\lambda)
&=\inf_{\operatorname{spec}_{\rm skew}L=\lambda}H_{\rm cl}
=\inf_{\substack{\operatorname{spec}_{\rm skew}L=\lambda\\\sum_I[X_I,P_I]=0}}H_{\rm cl}\\
&=\inf_{\substack{B_1,\ldots,B_s\ {
m trace\ orthonormal}\\q_1,\ldots,q_s>0}}
\left\{
\frac12\sum_{i=1}^s\frac{\lambda_i^2}{q_i}
+\frac12\sum_{i<j}q_iq_j\|[B_i,B_j]\|_{
\rm HS}^2
\right\},
\end{aligned}
}
\tag{2}
$$

where $s$ is the number of positive angular values. If a prescribed angular spectrum has more nonzero values than the available color dimension, both sides use the empty-set convention. For SU(4), $s\le4<15$, so no such qualification is needed.

This is an energy-minimization statement. It does not assert that every classical trajectory, stationary point, or relative equilibrium has paired form. In particular it is compatible with the previously constructed unpaired relative equilibria.

The SU(4) assertion

$$
\mathcal E_4(\lambda)\ge
D_*(\lambda_3\lambda_4)^{2/3},
\qquad D_*:=3\,2^{-2/3},
\tag{3}
$$

is therefore a question solely about four trace-orthogonal color matrices. Moreover it is equivalent to the one-parameter angular family $(1,1,1,t)$, $0<t\le1$, and to the explicit potential inequality (15) below. A violation of that potential inequality would directly construct a finite Gauss-satisfying counterexample to (3).

## Exact potential after Gram diagonalization

Use a trace-orthonormal color basis and regard the nine spatial coefficient rows as a real matrix. Diagonalize its color Gram matrix by an orthogonal change of color coordinates. This is a basis change in the color vector space, not an assertion that every orthogonal color transformation is a Lie algebra automorphism. The bracket tensor is evaluated on the resulting actual color basis elements $B_i$.

The nonzero coordinate columns $x_i\in\mathbb R^9$ are mutually orthogonal, with squared lengths $q_i>0$, and

$$
X_I=\sum_{i=1}^m(x_i)_I B_i,
\qquad x_i\cdot x_j=q_i\delta_{ij},
\qquad m\le\min\{9,N^2-1\}.
$$

Let $p_i$ be the corresponding momentum columns. Momentum columns in the unused color directions contribute no angular momentum and only nonnegative kinetic energy. Put

$$
y_i=\sqrt{q_i}\,|p_i|,
\qquad
c_{ij}=\frac12\|[B_i,B_j]\|_{\rm HS}^2\ge0.
$$

Orthogonality of the spatial columns makes their pairwise wedges orthogonal. Hence the actual quartic potential, without a scalar lower approximation, is

$$
\boxed{
V_4=\sum_{i<j}c_{ij}q_iq_j,
\qquad
T\ge\frac12\sum_i\frac{y_i^2}{q_i},
\qquad L=\sum_i x_i\wedge p_i.
}
\tag{4}
$$

Indeed, $[X_I,X_J]=\sum_{i<j}(x_i\wedge x_j)_{IJ}[B_i,B_j]$, and the wedge Gram matrix is diagonal with entries $q_iq_j$. This is the only place where diagonalizing the coordinate Gram matrix is needed.

Columns with $y_i=0$ can be removed from the scalar comparison: they contribute no angular bivector, and deleting their coordinate radii decreases the nonnegative potential in (4). Thus it suffices to treat $q_i,y_i>0$. If $L=0$, the zero configuration is already the required replacement.

## Nuclear majorization

Delete any $r$ column bivectors from $L$. Their sum has rank at most $2r$. The nuclear best-rank-approximation inequality and the triangle inequality give

$$
\sum_{j>r}\lambda_j
\le\sum_{i\notin I}y_i
\qquad (|I|=r),
\tag{5}
$$

because

$$
\|x\wedge p\|_*
=2\sqrt{|x|^2|p|^2-(x\cdot p)^2}
\le2|x||p|.
$$

The factor two on both sides comes from the double occurrence of every nonzero skew singular value. Taking $I$ to contain the largest $y_i$ yields all tail-majorization inequalities.

Let $S=\sum_i y_i$ and pad the angular list with zeros to length $m$. If $m<4$, its remaining angular values are necessarily zero by rank. Then

$$
\Lambda=(S-\lambda_2-\lambda_3-\lambda_4,\lambda_2,\lambda_3,\lambda_4,0,\ldots,0),
\qquad
\Lambda_1\ge\lambda_1,
\qquad y\prec\Lambda.
\tag{6}
$$

When $m<4$, omit the forced trailing zero entries in this expression. Thus $y$ belongs to the permutahedron generated by the coordinate permutations of $\Lambda$.

## Exchange concavity of the actual potential

Fix $a_i=y_i/q_i>0$ and, keeping the actual color frame and its constants $c_{ij}$ fixed, define

$$
f(z)=\frac12\sum_i a_i z_i
+\sum_{i<j}\frac{c_{ij}}{a_i a_j}z_i z_j.
\tag{7}
$$

Equation (4) gives $H_{\rm cl}\ge f(y)$. Along every coordinate-exchange line,

$$
\frac{d^2}{dt^2}f(z+t e_i-t e_j)
=-\frac{2c_{ij}}{a_i a_j}\le0.
\tag{8}
$$

Only the edge $\{i,j\}$ can contribute a quadratic term in that direction. Therefore the exact potential has the exchange-concavity property at every rank. No special SU(3) trace identity or color-independent scalar envelope is required for this reduction.

A continuous function concave in each edge direction of a permutahedron has a minimum at a vertex. To see this, start at a nonvertex point and take its smallest containing face. The point is in its relative interior. Moving in the direction of an edge of that face reaches two proper faces, and concavity makes one endpoint no worse. Iterating decreases the face dimension until reaching a vertex. Every permutahedron edge is parallel to a coordinate exchange. Thus

$$
H_{\rm cl}\ge f(y)\ge f(z^*)
\tag{9}
$$

for a permutation $z^*$ of $\Lambda$.

At most four entries of $z^*$ are nonzero. For those entries set $q_i^*=z_i^*/a_i$ and retain the corresponding subset of the original color frame. Give each retained color a separate spatial two-plane, with coordinate $\sqrt{q_i^*}B_i$ in one axis and momentum $z_i^*B_i/\sqrt{q_i^*}$ in its partner. This paired configuration has energy exactly $f(z^*)$, satisfies Gauss law termwise, and has angular values $(\Lambda_1,\lambda_2,\lambda_3,\lambda_4)$.

Finally decrease the first angular charge from $\Lambda_1$ to $\lambda_1$, keeping its coordinate radius fixed. This lowers its kinetic energy and changes neither its potential nor its Gauss constraint. The resulting spectrum is the prescribed $\lambda$. A spatial rotation maps its angular two-form to the original $L$. Nine spatial dimensions permit four disjoint two-planes, and the remaining kernel direction allows the rotation to have determinant $+1$.

This constructs the replacement and proves (2). If any other angular values vanish, delete their unneeded coordinate colors as well, decreasing the potential. The argument therefore includes every lower-rank angular boundary.

## Consequence by rank

For SU(2), the retained frame has at most three colors. Its bracket coefficients reproduce the exact function $F(\lambda_1,\lambda_2,\lambda_3)$, recovering the classical minimum without imposing Gauss law on the original configuration.

For SU(3), combining (2) with the already proved [four-color inequality](four-color-obstruction.md) gives the global classical obstruction. The new argument isolates why unpaired momentum cannot lower the infimum: it can be replaced through exchange concavity before applying the four-color inequality. It does not assert that the Gauss equation forces paired momentum.

For $N\ge5$, choose four trace-orthogonal Cartan directions. Their commutators vanish. Taking their coordinate radii to infinity at fixed angular charges makes the kinetic energy tend to zero, so $\mathcal E_N(\lambda)=0$ for every angular spectrum. This is a classical statement and does not infer absence of quantum point spectrum.

For SU(4), the rank-three Cartan algebra is too small for four positive angular values. The exact [proper-cluster envelope](su4-classical-channel-envelope.md) gives

$$
\mathcal E_4(\lambda)\le D_*(\lambda_3\lambda_4)^{2/3}
\tag{10}
$$

by a separating sequence. Whether equality always holds is precisely the remaining four-frame question.

## One angular parameter

The paired infimum is coordinatewise nondecreasing in the ordered angular charges, because each fixed-frame, fixed-radius expression in (2) is. It is homogeneous of degree $4/3$: scaling angular charges by $c$ and coordinate squared radii by $c^{2/3}$ multiplies both energies by $c^{4/3}$.

If $\lambda_3=c>0$ and $t=\lambda_4/c\in[0,1]$, then

$$
\mathcal E_4(\lambda)
\ge c^{4/3}\mathcal E_4(1,1,1,t).
\tag{11}
$$

The desired right side in (3) scales by exactly the same factor. Therefore (3) for all angular spectra is equivalent to

$$
\mathcal E_4(1,1,1,t)\ge D_*t^{2/3}
\qquad(0<t\le1).
\tag{12}
$$

The case $t=0$ is simple nonnegativity. This removes the first two angular ratios from the remaining problem.

## Equivalent potential inequality

In (2), radii can be ordered $q_1\ge q_2\ge q_3\ge q_4>0$ and the angular charges assigned in the same order. For any fixed set of color-coordinate matrices, this assignment minimizes the kinetic energy by rearrangement and leaves the potential unchanged.

Define the harmonic radius of the first three coordinates by

$$
h=\left(q_1^{-1}+q_2^{-1}+q_3^{-1}\right)^{-1}.
$$

For angular values $(1,1,1,t)$, the kinetic energy of that shape is

$$
T_t=\frac1{2h}+\frac{t^2}{2q_4}.
\tag{13}
$$

A common scaling $q_i\mapsto s q_i$ changes the total energy to $T_t/s+s^2V$. Its exact minimum is

$$
\inf_{s>0}(T_t/s+s^2V)
=\frac3{2^{2/3}}(T_t^2V)^{1/3},
\tag{14}
$$

with $s^3=T_t/(2V)$ when $V>0$. Four independent commuting SU(4) colors do not exist, so $V>0$ for each finite positive four-frame shape.

Consequently (12) holds for every angular $t$ if and only if every trace-orthonormal SU(4) four-frame and every ordered positive radius list obey

$$
\boxed{
V(q,B)\ge\mathcal B(q):=
\begin{cases}
h q_4,&q_4\le h,\\[2mm]
\displaystyle\frac{4h^2q_4^2}{(h+q_4)^2},&q_4\ge h,
\end{cases}
\qquad
V(q,B)=\frac12\sum_{i<j}q_iq_j\|[B_i,B_j]\|_{\rm HS}^2.
}
\tag{15}
$$

Indeed the condition after (14) is $T_t^2V\ge t^2$ for every $0<t\le1$, and

$$
\sup_{0<t\le1}\frac{t^2}{T_t^2}
=\mathcal B(q).
$$

Differentiating in $t^2$ gives the unconstrained maximizing point $t^2=q_4/h$. If it is at most one, the value is $hq_4$; otherwise the endpoint $t=1$ gives the second branch of (15). The branches and their first derivatives match at $q_4=h$.

This equivalence is constructive in both directions. If a finite frame and radius list violate (15), choose

$$
t=\min\{\sqrt{q_4/h},1\},\qquad
s=\left(\frac{T_t}{2V}\right)^{1/3}.
\tag{16}
$$

The paired configuration with squared radii $s q_i$ and charges $(1,1,1,t)$ is then an exact finite Gauss-satisfying configuration strictly below the proper-breakup coefficient. No subsequent momentum optimization or gauge correction is required.

The simpler harmonic inequality $V\ge hq_4$ would suffice everywhere, but is stronger than necessary on $q_4>h$. At $q_i=1$, for example, the exact target is only $\mathcal B=1/4$, whereas the harmonic target is $1/3$.

## Established boundary and remaining region

The companion [SU(4) four-frame asymptote](su4-four-frame-asymptote.md) proves that a universal finite $R_0$ exists with

$$
q_2/q_3\ge R_0\quad\Longrightarrow\quad V\ge q_3q_4.
\tag{17}
$$

Since $h\le q_3$ and $\mathcal B(q)\le hq_4$, this proves (15) on that entire shape region. Thus two sufficiently large coordinate radii cannot produce a hidden classical binding configuration. The same note gives an exact obstruction to imposing $V\ge q_3q_4$ globally: a spin-one SU(2) triple inside the $3\times3$ block, plus its commuting center direction, has orthonormal radii $q_i=1$ and $V=3/4<1$. It still satisfies the much weaker necessary target $\mathcal B=1/4$.

Neither the general paired reduction nor (17) proves (15) for all finite ratios. In particular, $q_2/q_3<R_0$ still permits $q_1/q_2$ to become large; compactness of the entire residual shape problem is not being asserted. The new results identify the precise algebraic inequality that would close the SU(4) classical route, and show exactly how a counterexample would become a physical classical configuration.

The earlier [paired numerical search](su4-paired-search.md) already examined the variational family appearing in (2). The present theorem establishes that this family captures the global classical infimum; it does not convert finite numerical searches into a lower-bound proof. Quantum ordering, fermionic binding at lower order, and embedded point spectrum remain separate questions.
