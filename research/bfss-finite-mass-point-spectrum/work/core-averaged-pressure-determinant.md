# All-time averaged pressure from one-sided curvature bounds

Batch 78 continuation: [universal determinant and pressure comparison](core-universal-fractional-determinant.md) now holds for every Hermitian nine-tuple, with strict coefficient $7/9$ in the stated pressure bound. The special classes below retain their stronger family-specific information. [Actual local heat and localization cost](core-universal-pressure-heat-interface.md) identify the remaining global interface.

Batch 76 continuation: [the exact determinant coupling gap](core-determinant-coupling-gap.md) improves the sufficient criterion below by $1/8$ universally, or by $1/2$ on a common reducing scalar-Casimir sector, and covers arbitrary finite three-spin representations. The independent [Grassmann spatial channel](core-grassmann-curvature-channel.md) proves full concavity for another broad full-nine class. Neither supplies unrestricted comparison or actual source capture.

The seventy-fourth-batch [uniform-time stability theorem](core-uniform-time-pressure-stability.md) extends every strict class below to a common pressure neighborhood even when the color kernel changes. The separate [orthogonal-coset theorem](core-orthogonal-coset-pressure.md) supplies additional full-nine majorization classes outside the sufficient one-sided criterion. Neither continuation asserts the unrestricted comparison or actual source capture.

## Result

A new determinant criterion proves the true averaged oscillator-pressure comparison for all times on genuinely nine-direction, noncommuting BFSS configurations. It applies to three commuting $\mathfrak{su}(2)$ triples acting on a tensor product of spin representations, and to an explicit open neighborhood of each such tuple. These configurations have no commuting spatial direction. A separate block representation gives an exact example already at BFSS matrix rank $N=6$.

For arbitrary Hermitian color operators, define

$$
\begin{gathered}
A=\sum_{i=1}^9\gamma_i\otimes D_i,\qquad
\Lambda=\sum_iD_i^2,\qquad
D w=(D_iw)_i,\\
M_{ij}=\delta_{ij}\Lambda-D_jD_i,\qquad
H=M+DD^*,\\
C_A=A^2-I_{16}\otimes\Lambda
=\sum_{i<j}\gamma_i\gamma_j\otimes[D_i,D_j],\qquad
(C_B)_{ij}=[D_i,D_j],\qquad
H=I_9\otimes\Lambda+C_B.
\end{gathered}
\tag{1}
$$

Both $A^2$ and $H$ are positive. Put

$$
h(x)=\int_0^1\frac{t}{1+tx}\,dt
=\frac{x-\log(1+x)}{x^2},\qquad h(0)=\frac12,
\qquad x>-1.
\tag{2}
$$

Suppose there are $a\ge0$ and $0\le b<1$ such that

$$
C_A\le a(I_{16}\otimes\Lambda),\qquad
C_B\ge-b(I_9\otimes\Lambda),\qquad
\kappa(a,b):=8h(a)-2h(-b)\ge0.
\tag{3}
$$

Then, for every $u\ge0$,

$$
\boxed{\quad
\log\det(I+uM)-\frac12\log\det(I+uA^2)
\ge\kappa(a,b)\,\mathcal C_u\ge0,
\quad}
\tag{4}
$$

where

$$
R_u=I+u\Lambda,\qquad
\mathcal C_u=\sum_{i<j}
\left\|uR_u^{-1/2}[D_i,D_j]R_u^{-1/2}\right\|_{\rm HS}^2.
\tag{5}
$$

Consequently the original pressure obeys

$$
\boxed{\quad
\mathcal P_c
:=\frac12\operatorname{Tr}\log\cosh(c\sqrt{A^2})
-\operatorname{Tr}\log\cosh(c\sqrt M)
\le-\kappa(a,b)\sum_{j=0}^{\infty}\mathcal C_{u_j}\le0,
\qquad
u_j=\frac{4c^2}{\pi^2(2j+1)^2}.
\quad}
\tag{6}
$$

If $\kappa(a,b)>0$, the inequalities are strict for a noncommuting tuple and positive $u$ or $c$. No lower bound on a positive frequency, no invertibility of $\Lambda$, and no upper restriction on time are assumptions of this criterion.

This is a seventy-third-batch derivation, pending independent review. The exact unit `ENTRY.md` was reread in full. The forum was closed and no partner unit was used. The universal full-nine determinant conjecture remains open, and the original increasing-rank positive point-spectrum question is not settled. This theorem concerns the averaged $M$ directly; it is compatible with [the actual-adjoint pointwise concavity obstruction](core-skew-pressure-comparison.md).

## Determinant proof

For $u>0$, make the positive congruences

$$
\begin{aligned}
X_u&=u(I_{16}\otimes R_u^{-1/2})C_A
       (I_{16}\otimes R_u^{-1/2}),\\
Y_u&=u(I_9\otimes R_u^{-1/2})C_B
       (I_9\otimes R_u^{-1/2}).
\end{aligned}
\tag{7}
$$

They satisfy $I+X_u>0$, $I+Y_u>0$, and

$$
\operatorname{Tr}X_u=\operatorname{Tr}Y_u=0,
\qquad
\operatorname{Tr}X_u^2=16\mathcal C_u,
\qquad
\operatorname{Tr}Y_u^2=2\mathcal C_u.
\tag{8}
$$

The trace identities use only the orthogonality of the real Clifford bivectors and the zero diagonal of $C_B$. They do not require $R_u$ to commute with any $D_i$. Each normalized commutator remains skew adjoint, so the squared Hilbert–Schmidt identities have the displayed positive signs.

Since $0\le u\Lambda R_u^{-1}\le I$, (3) gives

$$
X_u\le aI,\qquad Y_u\ge-bI.
\tag{9}
$$

The scalar function $h$ is decreasing on $(-1,\infty)$, directly from its integral. For a Hermitian $Z$ with $I+Z>0$ and $\operatorname{Tr}Z=0$, spectral calculus gives the exact identity

$$
\operatorname{Tr}\log(I+Z)=-\operatorname{Tr}\bigl[Z^2h(Z)\bigr].
\tag{10}
$$

Applying (9)–(10) separately to the two normalized curvature operators yields

$$
\begin{aligned}
\operatorname{Tr}\log(I+X_u)&\le-16h(a)\mathcal C_u,\\
\operatorname{Tr}\log(I+Y_u)&\ge-2h(-b)\mathcal C_u.
\end{aligned}
\tag{11}
$$

Only an upper bound on the spin curvature and a lower bound on the vector curvature enter these estimates. An eigenvalue of $X_u$ close to $-1$ improves the first inequality.

The congruence determinants in (7) give

$$
\begin{aligned}
\log\det(I+uA^2)&=16\log\det R_u+\operatorname{Tr}\log(I+X_u),\\
\log\det(I+uH)&=9\log\det R_u+\operatorname{Tr}\log(I+Y_u).
\end{aligned}
\tag{12}
$$

For positive $M$ and $DD^*$, determinant subadditivity gives

$$
\log\det(I+uM)+\log\det(I+uDD^*)
\ge\log\det(I+uH).
\tag{13}
$$

For example, factor $I+uM$ from $I+uM+uDD^*$ and apply determinant monotonicity to $(I+uM)^{-1}\le I$. The nonzero spectra of $DD^*$ and $D^*D=\Lambda$ agree, so the second determinant in (13) equals $\det R_u$. Substituting (11)–(12) into (13) cancels all nine copies of $\log\det R_u$ and proves (4). The case $u=0$ is equality.

Equation (6) follows term by term from the convergent positive product for $\cosh$ already used in [the triality determinant argument](core-triality-oscillator-majorization.md#commuting-spatial-direction-at-every-time). Every zero mode contributes zero. If desired, the inequalities (3) can be tested on $\operatorname{supp}\Lambda$: its orthogonal complement is $\bigcap_i\ker D_i$, is annihilated by every commutator, and contributes only zero modes to (1).

A simpler scalar form of the strict deficit is available. With $\lambda=\|\Lambda\|>0$ and $\varphi_c(s)=\log\cosh(c\sqrt s)$,

$$
\mathcal C_u\ge\frac{u^2}{(1+u\lambda)^2}
\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2,
\tag{14}
$$

and hence

$$
\mathcal P_c\le
-\kappa(a,b)\bigl[-\varphi_c''(\lambda)\bigr]
\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2.
\tag{15}
$$

The identity $-\varphi_c''(\lambda)=\sum_j u_j^2/(1+u_j\lambda)^2$ follows by differentiating the uniformly convergent determinant product on a compact spectral interval. Dividing (15) by $c$ and sending $c$ to infinity gives the quantitative zero-point comparison

$$
\operatorname{Tr}\sqrt M-\frac12\operatorname{Tr}|A|
\ge\frac{\kappa(a,b)}{4\lambda^{3/2}}
\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2.
\tag{16}
$$

## Three spin factors

Let $V_{\ell_r}$ be an irreducible spin-$\ell_r$ representation of $\mathfrak{su}(2)$, with $\ell_r>0$, Hermitian generators satisfying $[J_a,J_b]=i\epsilon_{abc}J_c$, and $\sum_aJ_a^2=\ell_r(\ell_r+1)I$. On

$$
V=V_{\ell_1}\otimes V_{\ell_2}\otimes V_{\ell_3},
\qquad N=\prod_{r=1}^3(2\ell_r+1),
\tag{17}
$$

choose arbitrary scales $s_r>0$ and the nine actual BFSS matrices

$$
y_{3(r-1)+a}=s_rJ_a^{(r)},
\qquad r=1,2,3,\quad a=1,2,3.
\tag{18}
$$

Each matrix is traceless Hermitian. The superscript indicates the tensor factor on which it acts. Generators from different factors commute.

The color representation decomposes as

$$
\operatorname{End}(V)
\simeq\bigoplus_{j_1=0}^{2\ell_1}
       \bigoplus_{j_2=0}^{2\ell_2}
       \bigoplus_{j_3=0}^{2\ell_3}
       V_{j_1}\otimes V_{j_2}\otimes V_{j_3}.
\tag{19}
$$

All $j_r$ here are integers, including when $\ell_r$ is half integral. This is the elementary spin decomposition of $V_{\ell_r}\otimes V_{\ell_r}^*$; the highest weights are $0,1,\ldots,2\ell_r$, each once, and their dimensions sum to $(2\ell_r+1)^2$. Remove the single $(0,0,0)$ sector to obtain the traceless color space.

On a remaining sector, write $J_a^{(r)}$ for its spin-$j_r$ color generators. Then $D_{3(r-1)+a}=s_rJ_a^{(r)}$ and

$$
\Lambda=qI,\qquad q=\sum_rs_r^2j_r(j_r+1)>0.
\tag{20}
$$

The curvature bounds can be read from two elementary angular-momentum couplings. For a spatial triple, set

$$
S_1=-\frac i2\gamma_2\gamma_3,\qquad
S_2=-\frac i2\gamma_3\gamma_1,\qquad
S_3=-\frac i2\gamma_1\gamma_2,
\tag{21}
$$

with indices shifted for the other triples. They form spin $1/2$: $[S_a,S_b]=i\epsilon_{abc}S_c$ and $\sum_aS_a^2=3I/4$. The triple contribution to $C_A$ is

$$
-2s_r^2\,\mathbf S^{(r)}\cdot\mathbf J^{(r)}.
\tag{22}
$$

The Casimir identity $2\mathbf S\cdot\mathbf J=(\mathbf S+\mathbf J)^2-\mathbf S^2-\mathbf J^2$, on total spins $j\pm1/2$, gives its possible eigenvalues

$$
-s_r^2j_r,\qquad s_r^2(j_r+1).
\tag{23}
$$

For $j_r=0$ the contribution is zero; the second branch is absent. For active integer $j_r\ge1$, $j_r+1\le j_r(j_r+1)$. Summing the upper bounds proves $C_A\le qI$. The bivectors from distinct triples commute, although summing these upper bounds does not need their simultaneous diagonalization.

The vector curvature is spatially block diagonal in the three triples. On block $r$ it is $-s_r^2\mathbf T\cdot\mathbf J^{(r)}$, where $\mathbf T$ is spin one on the three spatial coordinates. The same Casimir identity, now on total spins $j+1,j,j-1$, gives

$$
-s_r^2j_r,\qquad s_r^2,\qquad s_r^2(j_r+1),
\tag{24}
$$

omitting absent branches. Again $j_r=0$ gives zero. Since $j_r\le j_r(j_r+1)/2$ for active integer spins, every block is bounded below by $-qI/2$. Therefore the actual adjoint tuple (18) satisfies

$$
C_A\le I_{16}\otimes\Lambda,
\qquad C_B\ge-\frac12I_9\otimes\Lambda.
\tag{25}
$$

The theorem applies with

$$
\boxed{\qquad a=1,\quad b=\frac12,\quad
\kappa=12-16\log2>0.\qquad}
\tag{26}
$$

Positivity follows, for example, from $\log2<3/4$, the strict trapezoid bound for the integral of $1/x$ on $[1,2]$.

These nine matrices are real-linearly independent: generators in different factors are Hilbert–Schmidt orthogonal, and the three generators within each nontrivial irreducible factor are independent. If a spatial combination commutes with all nine, its component in each factor commutes with all three generators of that factor, forcing every coefficient to vanish. Thus neither a spatial null direction nor a commuting spatial direction explains the comparison. The smallest tensor-product example has $N=8$, with three spin-$1/2$ factors.

## An explicit open neighborhood

The all-time conclusion persists under unrestricted sufficiently small perturbations of the actual tuple (18), with one radius valid for every time. Work on its fixed traceless color space and put

$$
\begin{gathered}
D_i=D_i^0+Z_i,\qquad
q_0^2=\sum_i\|D_i^0\|^2,\qquad
q_Z^2=\sum_i\|Z_i\|^2,\\
\eta=2q_0q_Z+q_Z^2,\qquad
\lambda_0=\lambda_{\min}(\Lambda_0)
=2\min_rs_r^2>0.
\end{gathered}
\tag{27}
$$

For an actual matrix perturbation $y_i=y_i^0+z_i$, use $Z_i=\operatorname{ad}_{z_i}$; in particular $q_Z\le2(\sum_i\|z_i\|^2)^{1/2}$.
For the base tuple (18), the other quantity is explicit as well: $q_0^2=12\sum_rs_r^2\ell_r^2$, since $\|\operatorname{ad}_{s_rJ_a^{(r)}}\|=2s_r\ell_r$.

Direct operator-norm estimates give

$$
\|\Lambda-\Lambda_0\|\le\eta,\qquad
\|C_A-C_A^0\|\le10\eta,\qquad
\|C_B-C_B^0\|\le2\eta.
\tag{28}
$$

For the spin bound, $\|A_0\|\le3q_0$ and $\|A-A_0\|\le3q_Z$, so $\|A^2-A_0^2\|\le9\eta$, followed by the first bound in (28). For the vector bound, each block-product matrix $(E_iF_j)_{ij}$ or $(E_jF_i)_{ij}$ has norm at most $(\sum_i\|E_i\|^2)^{1/2}(\sum_i\|F_i\|^2)^{1/2}$; expand the perturbed commutators.

Combining (25) and (28) gives

$$
C_A\le I_{16}\otimes\Lambda+11\eta I,
\qquad
C_B\ge-\frac12I_9\otimes\Lambda-\frac52\eta I,
\qquad
\Lambda\ge(\lambda_0-\eta)I.
\tag{29}
$$

Consequently the explicit condition

$$
\boxed{\qquad \eta\le\frac{\lambda_0}{23}\qquad}
\tag{30}
$$

implies (3) with $a=3/2$ and $b=2/3$. The resulting coefficient is

$$
\kappa_{\rm near}
=\frac{25}{3}-\frac{32}{9}\log\frac52-\frac92\log3>0.
\tag{31}
$$

One elementary positivity check uses $h(3/2)\ge1/4$, by the integral Cauchy–Schwarz inequality, and $h(-2/3)<1$, which is equivalent to $\log3<10/9$. The latter follows from the first five terms of the positive Taylor series for $e^{10/9}$, whose sum already exceeds 3. Thus (30) proves all-time pressure control on an actual open neighborhood, with no assumption that the perturbed matrices continue to form Lie-algebra triples. Spatial rank nine also persists in a sufficiently small neighborhood.

## A smaller block example

There is an exact full-nine example at $N=6$. Take three equal-scale Pauli triples, each acting in its own $2\times2$ diagonal block and vanishing in the other two blocks:

$$
y_{3(r-1)+a}=t\,\operatorname{diag}
(0,\ldots,\sigma_a,\ldots,0),\qquad t>0.
\tag{32}
$$

Diagonal color blocks decompose into spin zero and spin one. Their nonzero sectors have $a=1,b=1/2$ as above. Each off-diagonal color block between two different $2\times2$ blocks carries spin $1/2$ for each of the two corresponding factors. There $\Lambda=6t^2I$, the spin curvature is bounded above by $12t^2I$, and the vector curvature is bounded below by $-2t^2I$. Thus all sectors together satisfy $a=2,b=1/2$, giving

$$
\kappa=8-8\log2-2\log3>0.
\tag{33}
$$

For example, positivity is equivalent to $e^4>48$, already implied by the Taylor terms through degree six. The remaining block-scalar traceless color space is a common kernel and is retained exactly. The nine spatial matrices are independent, and no nonzero spatial combination commutes with the entire tuple. Unlike the tensor-product example, this tuple has a nontrivial centralizer, so the positive-gap perturbation statement (27) is not asserted around it.

## Why a symmetric small-curvature condition misses BFSS

The one-sided nature of (3) matters. A preliminary sufficient condition was small operator norm of the relative vector curvature, using the Clifford contraction $\|C_{A,\rm rel}\|\le(9/2)\|C_{B,\rm rel}\|$. That condition can prove abstract Hermitian inequalities but excludes every noncommuting full adjoint tuple if its norm threshold is below one.

Indeed, for $D_i=\operatorname{ad}_{y_i}$, the vector $w=(y_i)_i$ satisfies

$$
(C_Bw)_i
=\sum_j[[y_i,y_j],y_j]
=\Lambda y_i.
\tag{34}
$$

On $\operatorname{supp}\Lambda$, the nonzero vector $v=(\Lambda^{1/2}y_i)_i$ is therefore an exact $+1$ eigenvector of

$$
(I_9\otimes\Lambda^{-1/2})C_B
(I_9\otimes\Lambda^{-1/2}).
\tag{35}
$$

It is nonzero precisely when the tuple is noncommuting, since its squared norm is $\sum_{i,j}\|[y_i,y_j]\|_{\rm HS}^2$. The one-sided lower bound in (3) permits this unavoidable positive mode and yields the actual examples above.

## Scope and provenance

The determinant proof is an internal finite-dimensional derivation from exact normalized trace identities. The spin example follows from the displayed Casimir calculations and elementary tensor-product decomposition; no exploratory spectral value is a premise. A helper developed the angular-momentum construction, the smaller block example, and the perturbation estimate. The root of this algebra subtask supplied the normalized trace-log argument and its strict deficit. No unchanged earlier certificate was rechecked.

The result supplies noncommuting full-nine centers for which the actual local quantum heat comparison in [the triality note](core-triality-oscillator-majorization.md#bfss-normalization-and-actual-local-heat) has no positive curvature-pressure loss, at every time. It does not establish that a physical low-energy packet selects these centers, replace the global assembly interface, or resolve the increasing-rank positive point spectrum. Beyond the stated one-sided curvature range, the full-nine averaged determinant and pressure comparisons remain open.
