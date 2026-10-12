# Common fast ground degeneracy

## Result

There is no everywhere-simple neutral ground line for the spinor-averaged frozen fast Hamiltonian on ordered binary backgrounds. An exact $SU(4)$ example with a $3+1$ split has a $70$-dimensional neutral ground space. The neutral excitation gap closes at a point of a smooth family that retains a fixed positive slicing gap.

This is a statement about the frozen quadratic Hamiltonian

$$
\overline H_f=\frac1{16}\sum_{\alpha=1}^{16}E_{v_\alpha}(b)^2.
\tag{1}
$$

It does not obstruct the selected single-charge line. It also does not obstruct the [common Hamiltonian low band](block-schur.md#common-hamiltonian-band), which allows rank zero on backgrounds whose frozen ground energy lies above a specified low-energy window. The example here necessarily belongs to that excluded region.

## Ordered background

Let $g>0$, let $\tau\ge0$ be a dimensionless parameter, and define

$$
\mathsf B=
\begin{pmatrix}
0&4\sqrt2&0\\
0&0&4\sqrt{33}\\
0&0&0
\end{pmatrix},\qquad
R_1=\frac{\mathsf B+\mathsf B^*}{2},\qquad
R_2=\frac{\mathsf B^*-\mathsf B}{2i}.
\tag{2}
$$

Both $R_1$ and $R_2$ are traceless Hermitian matrices, and $R_1-iR_2=\mathsf B$. Take

$$
b_9=g\operatorname{diag}\left(\frac14 I_3,-\frac34\right),
\qquad
b_1=g\tau\operatorname{diag}(R_1,0),\qquad
b_2=g\tau\operatorname{diag}(R_2,0),
\tag{3}
$$

with all other components zero. This is an exactly ordered $3+1$ background. Its slicing gap equals $g$ for every $\tau$, and its complex cross-block color space is $\mathbb C^3$.

The fast bosonic oscillator is positive and has a unique ground Gaussian. Indeed its kinetic matrix is positive definite, and the terms involving the slicing direction give the potential lower bound $V\ge g^2|t|^2$. Its possible degeneracy therefore comes entirely from the fermionic quadratic form.

## Fermionic matrix

For a scalar cross-block slicing difference $gI$, with only two transverse matrices $g\tau R_1,g\tau R_2$, the exact spinor trace of the sliced charge coefficients gives the Hermitian one-body matrix

$$
L=g\left[
\gamma^9\otimes I_3
+\tau\gamma^1\otimes R_1
+\tau\gamma^2\otimes R_2
-\frac{\tau^2}{8}\gamma^{129}\otimes[R_1,R_2]
\right].
\tag{4}
$$

The coefficient $1/8$ includes the missing slicing momentum. This is the same coefficient contraction as in equations (10)--(13) of [Common fast kernel](common-fast-kernel.md); the scalar $K_9$ and the two transverse directions suffice for that calculation, and no Pauli identity is required for the color matrices.

Choose one complex irreducible orientation of the three gamma matrices as $\gamma^1=X$, $\gamma^2=Y$, $\gamma^9=Z$, where $X,Y,Z$ are the Pauli matrices. Then $\gamma^{129}=iI_2$. With

$$
T=-\frac i8[R_1,R_2]
=\frac{\mathsf B^*\mathsf B-\mathsf B\mathsf B^*}{16}
=\operatorname{diag}(-2,-31,33),
\tag{5}
$$

the corresponding six-dimensional block of $L$ is

$$
L_+(\tau)=g
\begin{pmatrix}
I_3+\tau^2T&\tau\mathsf B\\
\tau\mathsf B^*&-I_3+\tau^2T
\end{pmatrix}.
\tag{6}
$$

Let $u_j,v_j$ denote the upper and lower color basis vectors. The block on $\operatorname{span}(u_1,v_2)$ is

$$
g\begin{pmatrix}
1-2\tau^2&4\sqrt2\tau\\
4\sqrt2\tau&-1-31\tau^2
\end{pmatrix},
\tag{7}
$$

whose determinant divided by $g^2$ is

$$
(\tau^2-1)(62\tau^2+1).
\tag{8}
$$

At $\tau=1$ it has the exact zero vector $4\sqrt2\,u_1+v_2$, and its other eigenvalue is $-33g$. The normalized zero eigenvalue has derivative $-42g/11$ at the crossing, so this is a genuine linear closing of the one-body gap.

The other two-dimensional block, on $\operatorname{span}(u_2,v_3)$, is

$$
g\begin{pmatrix}
1-31\tau^2&4\sqrt{33}\tau\\
4\sqrt{33}\tau&-1+33\tau^2
\end{pmatrix},
\tag{9}
$$

with strictly negative determinant $-g^2(1+464\tau^2+1023\tau^4)$. Its eigenvalues at $\tau=1$ are $g(1\pm\sqrt{1489})$. The uncoupled modes are $g(1+33\tau^2)$ on $u_3$ and $g(-1-2\tau^2)$ on $v_1$. Thus

$$
\operatorname{spec}L_+(1)
=g\{34,-3,-33,0,1+\sqrt{1489},1-\sqrt{1489}\}.
\tag{10}
$$

This orientation has three negative, two positive, and one zero level at the crossing.

## Spin multiplicity and neutrality

The complexified sixteen-dimensional Spin$(9)$ spinor restricts to four copies of each of the two complex orientations of the three-generator Clifford algebra. One way to see the equal multiplicities is that $\gamma^{129}$ has eigenvalues $+i$ and $-i$, each of multiplicity eight; a gamma matrix outside these three directions interchanges the eigenspaces.

Choosing the other orientation by reversing $\gamma^9$ gives

$$
L_-(\tau)=-\mathcal ZL_+(\tau)\mathcal Z,
\qquad \mathcal Z=\operatorname{diag}(I_3,-I_3).
\tag{11}
$$

Consequently the full one-body matrix has $48$ complex levels. At $\tau=1$ their signs and multiplicities are

| Sign | Multiplicity |
| --- | ---: |
| Negative | $20$ |
| Zero | $8$ |
| Positive | $20$ |

For $\tau\ne1$, the count is $24$ negative and $24$ positive, with no zero level. This follows directly from (8), the strictly negative determinant in (9), the fixed signs of the uncoupled modes, and the opposite-orientation pairing (11).

The central relative gauge group acts with the same charge on all $48$ complex cross-block fermion modes. With the standard Clifford vacuum subtraction, neutrality requires half filling, namely $24$ occupied modes. At $\tau=1$, a fermionic ground state fills all $20$ negative levels, leaves all $20$ positive levels empty, and chooses any four of the eight zero modes. Hence

$$
\boxed{\qquad
\dim\ker(\overline H_f-e_0)\big|_{\rm neutral}
=\binom84=70.
\qquad}
\tag{12}
$$

The bosonic ground Gaussian is central-torus invariant, so it does not change this count. Every state counted in (12) has even fermion parity. Off the crossing, the half-filled fermionic ground is unique. The spacing between the highest occupied and lowest unoccupied one-body levels tends to zero at $\tau=1$, so this is also a closure of the neutral many-body gap, not merely a change of the charge of an unrestricted fermionic vacuum.

More quantitatively, exchanging one occupied near-zero level with one unoccupied near-zero level preserves the half filling. Equations (7)--(11) give the neutral excitation-gap upper bound

$$
\operatorname{gap}_{\rm neutral}(\overline H_f)
\le\frac{84}{11}g|\tau-1|+O\bigl(g(\tau-1)^2\bigr).
\tag{13}
$$

## Consequence

Uniform one-body invertibility and a globally simple neutral averaged ground line are both false on the full ordered noncommuting domain. The example uses only two nonzero transverse spatial components and a three-dimensional internal block. The slicing gap never closes.

There is no conflict with the selected-line min--max estimate. It says that the second eigenvalue of $\overline H_f$ is at least a fixed fraction of a selected fast-charge gap. A $70$-fold ground space must therefore have ground energy above that low window. The common low-band construction in [Ordered block Schur form](block-schur.md#common-hamiltonian-band) excludes this background by assigning rank zero there, and its actual-state capture estimate controls the mass of that excluded region.

This example concerns the frozen fast Hamiltonian. It does not create a BFSS bound state or determine the spectrum of the full slow-fast operator.
