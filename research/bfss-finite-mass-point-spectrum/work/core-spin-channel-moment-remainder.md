# A two-moment spin-channel remainder

## Result

A scalar moment problem gives a computable lower bound on the intrinsic Spin(9) Jensen remainder. Unlike a uniform quadratic estimate, the bound can retain a logarithmic divergence when a spin eigenvalue approaches zero. It is exact whenever the relevant normalized spin curvature has two spectral values. This supplies a determinant criterion without a fixed lower bound $C_B\ge-b\Lambda$ with $b<1$; it does not prove the unrestricted comparison.

The companion [gamma-channel remainder](core-gamma-channel-remainder.md) retains a full Stinespring resolvent and the source kernel. The present note uses only the first two compressed moments and a spectral upper bound. These are different sufficient estimates, and either can be used when its available information is stronger.

This is a seventy-seventh-batch derivation, pending independent review. The unit `ENTRY.md` was reread in full; the forum was closed and no partner unit was used. No conclusion about the original increasing-rank positive point spectrum follows.

## Normalized channel

Use the notation of [the determinant coupling gap](core-determinant-coupling-gap.md). At a fixed $u>0$, put

$$
\begin{gathered}
R=I+u\Lambda,\qquad F_{ij}=uR^{-1/2}[D_i,D_j]R^{-1/2},\qquad F_{ji}=-F_{ij},\\
X=\sum_{i<j}\gamma_i\gamma_j\otimes F_{ij},\qquad
Y=(F_{ij})_{i,j=1}^9,\qquad
\mathcal C=\sum_{i<j}\|F_{ij}\|_{\rm HS}^2.
\end{gathered}
\tag{1}
$$

Both $I+X$ and $I+Y$ are positive definite. The gamma compression $\mathcal Q$, amplified by the identity on color, satisfies

$$
\mathcal Q(I)=I,\qquad \mathcal Q(X)=Y,\qquad
\operatorname{Tr}\mathcal Q(Z)=\frac9{16}\operatorname{Tr}Z.
\tag{2}
$$

Define

$$
J_Q=\operatorname{Tr}\log(I+Y)-\frac9{16}\operatorname{Tr}\log(I+X),
\qquad E_Y=-\operatorname{Tr}\log(I+Y).
\tag{3}
$$

Both are nonnegative. The first is the unital compression Jensen inequality; the second follows from $\operatorname{Tr}Y=0$. The exact target deficit is

$$
\begin{aligned}
\Delta(u)&=\log\det(I+uM)-\frac12\log\det(I+uA^2)\\
&=G(u)-\frac19E_Y+\frac89J_Q.
\end{aligned}
\tag{4}
$$

This identity retains both the Gram gap and the intrinsic spin-channel remainder.

## Exact second moment

Let $\tau$ denote transposition of the spatial block indices alone, and set $S=\sum_{i<j}F_{ij}^*F_{ij}$. Clifford multiplication gives

$$
\mathcal Q(X^2)=I_9\otimes S+Y^2-(Y^2)^\tau.
\tag{5}
$$

Indeed, the scalar Clifford component of $X^2$ is $S$, its bivector component contributes $(Y^2)_{ij}-(Y^2)_{ji}$, and the grade-four component is killed by $\mathcal Q$. Thus the compression variance is the explicit positive matrix

$$
\boxed{\quad
V=\mathcal Q(X^2)-Y^2
=I_9\otimes S-(Y^2)^\tau\ge0,
\qquad \operatorname{Tr}V=7\mathcal C.
\quad}
\tag{6}
$$

Positivity follows from the Schwarz inequality for the unital completely positive compression. No commutation between $R$ and the original $D_i$ was used.

## Two-moment logarithmic bound

Assume $X\le aI$. For a unit eigenvector $e$ of $Y$ with eigenvalue $y$, let $v=\langle e,Ve\rangle$. If $v=0$, put $r_a(y,v)=0$. Otherwise $y<a$, and define

$$
\ell=y-\frac{v}{a-y},\qquad
p=\frac{v}{(a-y)^2+v},
\tag{7}
$$

$$
r_a(y,v)=\log(1+y)-p\log(1+a)-(1-p)\log(1+\ell).
\tag{8}
$$

All logarithms are well-defined. To see this, the positive functional $Z\mapsto\langle e,\mathcal Q(Z)e\rangle$ supplies a probability measure on the spectrum of $X$, with mean $y$ and variance $v$. If $m=\lambda_{\min}(X)>-1$, then the expectation of $(a-x)(x-m)$ is nonnegative, giving $v\le(a-y)(y-m)$ and hence $\ell\ge m>-1$. The two-point measure with mass $p$ at $a$ and mass $1-p$ at $\ell$ has the same mean and variance.

Let $q$ be the quadratic polynomial matching $\log(1+x)$ and its first derivative at $\ell$, and its value at $a$. The Hermite interpolation remainder has the sign of

$$
\frac{2}{(1+\xi)^3}(x-\ell)^2(x-a),
\tag{9}
$$

and is therefore nonpositive for $-1<x\le a$. Consequently $q(x)\ge\log(1+x)$ throughout the spectral interval. Since the expectation of $q$ depends only on the first two moments,

$$
\langle e,\mathcal Q(\log(I+X))e\rangle
\le p\log(1+a)+(1-p)\log(1+\ell).
\tag{10}
$$

Summing over any orthonormal eigenbasis $Ye_k=y_ke_k$, with $v_k=\langle e_k,Ve_k\rangle$, proves

$$
\boxed{\qquad J_Q\ge\mathcal R_a:=\sum_k r_a(y_k,v_k)\ge0.\qquad}
\tag{11}
$$

For a basis-independent prescription, diagonalize the compression of $V$ inside each eigenspace of $Y$. The inequality remains valid for every other choice of eigenbasis. If $X$ has only the two eigenvalues $\ell_0$ and $a$, every scalar spectral measure used above has that same two-point support, so (11) is equality. More generally, equality holds whenever each of those scalar measures has the corresponding two-point support. If an inferred $\ell$ approaches $-1$ with positive weight, the right side retains the associated logarithmic divergence.

An upper bound on the full spin matrix need not be computed. The elementary estimate $A^2\le9(I_{16}\otimes\Lambda)$ gives the universal choices

$$
a=8,
\qquad\text{or more sharply}\qquad
a=\frac{8u\|\Lambda\|}{1+u\|\Lambda\|}.
\tag{12}
$$

A sharper problem-specific spectral upper bound improves the moment information.

## Determinant criterion

Combining (4) and (11) gives

$$
\boxed{\quad
\Delta(u)\ge G(u)-\frac19E_Y+\frac89\mathcal R_a.
\quad}
\tag{13}
$$

If a bound $G(u)\ge g(u)\mathcal C$ is available, a sufficient condition at this $u$ is

$$
\boxed{\qquad 8\mathcal R_a+9g(u)\mathcal C\ge E_Y.\qquad}
\tag{14}
$$

One may always take $g=1/8$, or use the sharper finite-$u$, scalar-sector, or condition-number coefficient in the gap note. Keeping the exact Gram determinant in (13) is another option. Unlike the earlier extremal-curvature criterion, (14) does not require a fixed spectral margin above $-1$ for $Y$.

This is a finite-dimensional criterion, not an all-time conclusion from a finite sample. If it holds for every $u>0$, the positive $\cosh$ product yields the all-time averaged-pressure comparison. If $I+X$ approaches a singular limit, the moment interpolation remains valid at every finite $u$; the limiting divergence must be retained.

## A boundary example captured by the moment bound

The nine-arm Hermitian star $D_i=E_{0i}+E_{i0}$ illustrates why the moment remainder has a wider domain than a fixed bound $b<1$. Put $x=u/(1+u)$. On the central color line, $X=Y=0$. On the nine-dimensional leaf color space, the normalized spin curvature has exactly two eigenvalues,

$$
8x\quad(16\text{ times}),\qquad -x\quad(128\text{ times}),
\tag{15}
$$

because the Clifford row $(\gamma_1,\ldots,\gamma_9)$ has squared singular value $9$. The vector curvature has eigenvalues

$$
8x\quad(1\text{ time}),\qquad -x\quad(44\text{ times}),\qquad
x\quad(36\text{ times}).
\tag{16}
$$

These follow from the leaf operator $x(|\Omega\rangle\langle\Omega|-\mathrm{Flip})$. Therefore the moment bound with $a=8x$ recovers $J_Q$ exactly. Its contribution before the nonnegative Gram gap is

$$
\frac89J_Q-\frac19E_Y
=36\log(1+2u)-7\log(1+9u)-9\log(1+u)>0
\quad(u>0).
\tag{17}
$$

The inequality is elementary concavity: average the three arguments $1+9u$, $1+u$, and $1$ with weights $7/36$, $9/36$, and $20/36$; their mean is $1+2u$. Thus (14) holds at every $u$, even with $g=0$. Meanwhile $Y$ has eigenvalues tending to $-1$, so no fixed relative-vector-curvature margin $b<1$ is available. This example illustrates the criterion and its singular-limit mechanism; it is not asserted to be a new pressure family.

## Rank-one reduction-transpose bridge

A separate exact extreme-ray result supports the stronger proposed bridge. In spatial dimension $d\ge2$, define

$$
\mathscr R(Z)=I_d\otimes\operatorname{Tr}_{\rm spatial}Z-Z^{\tau},
\tag{18}
$$

where $\tau$ transposes the spatial blocks. For a rank-one positive matrix $Z=|\psi\rangle\langle\psi|$, let $\lambda_i\ge0$ be its Schmidt weights, padded with zeros to $d$, and let $t=\sum_i\lambda_i$. The nonzero spectrum of $\mathscr R(Z)$ consists of the positive values among $\lambda_i+\lambda_j$ for $i<j$. Hence

$$
\log\det(I+u\mathscr R(Z))
=\sum_{i<j}\log(1+u(\lambda_i+\lambda_j))
\ge(d-1)\log(1+ut).
\tag{19}
$$

The last inequality follows because the left side is a symmetric concave function of the Schmidt weights at fixed sum, and its value at every simplex vertex is the right side. The determinant lemma also gives

$$
\log\det(I+u(\mathscr R(Z)+Z))
-\log\det(I+u\mathscr R(Z))
\le\log(1+ut).
\tag{20}
$$

Combining (19) and (20) proves

$$
\boxed{\quad
\log\det(I+u\mathscr R(Z))
\ge\frac{d-1}{d}\log\det(I+u(\mathscr R(Z)+Z))
\quad(\operatorname{rank}Z=1).
\quad}
\tag{21}
$$

For a general positive $Z$, summing rank-one decompositions or taking a purification does not preserve this difference of logarithms. No such extension is claimed. The original operator $DD^*$ typically has larger rank, so (21) by itself does not settle the desired universal bridge.
