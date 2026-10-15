# Fixed-rank channel spectrum

Date: 2026-10-16. Batch: 046. Status: the full spectrum, Fredholm essential spectrum, and index geometry of every fixed finite-rank channel model on its actual physical coefficient space. No discrete child spectral window is imposed. The new deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full.

## Result

Fix a proper partition $\mathcal P=(n_1,\ldots,n_r)$ of $N$, with $r\ge2$, and choose a sufficiently small common nonzero angle $\theta$ for the finitely many actual child forms. Put

$$
A_a=H_{n_a}(i\theta),\qquad a_\theta=e^{-2i\theta},\qquad
\mathscr H_I=\left(\widehat\bigotimes_{a=1}^r\mathscr H_{n_a}^{\rm phys}\right)\widehat\otimes\mathcal F_C.
\tag{1}
$$

A singleton contributes $\mathscr H_1=\mathbb C$ and $A_1=0$. The hat denotes the fixed graded Clifford tensor convention. The finite center Clifford module is retained in $\mathscr H_I$. Let $B_{\mathcal P}$ be the operator associated with the sum of the complete actual child forms on this tensor space. In orthonormal Jacobi coordinates for the trace mass metric, set

$$
K_{\mathcal P}^{\rm ord}=B_{\mathcal P}\otimes I+a_\theta T_C,
\qquad T_C=-\tfrac12\Delta_C,\qquad C\in\mathbb R^{d_C},\quad d_C=9(r-1).
\tag{2}
$$

These expressions mean closed sectorial form sums. The physical model $K_{\mathcal P}$ is their restriction to the fixed subspace of the actual equal-size block permutation group $\Gamma_{\mathcal P}$. Its action includes the graded child permutation, the Jacobi-center transformation, and the center Clifford action. The [physical coefficient calculation](fixed-rank-vacuum-reduction.md#physical-coefficient-and-normalization) fixes this tensor and group action; the fast vacuum adds no scalar character.

The primary conclusion is independent of a tensor-spectrum theorem:

$$
\boxed{
\begin{aligned}
\sigma(K_{\mathcal P})
&=\sigma_{\mathrm{ess,F}}(K_{\mathcal P})
=\sigma(K_{\mathcal P}^{\rm ord})
=\sigma_{\mathrm{ess,F}}(K_{\mathcal P}^{\rm ord})\\
&=\Sigma_{\mathcal P}:=\sigma(B_{\mathcal P})+a_\theta[0,\infty).
\end{aligned}
}
\tag{3}
$$

The set is already closed and is invariant under addition of $a_\theta[0,\infty)$. Its complement is path connected. The same holds for the finite union over all proper partitions of a fixed $N$.

There is also a justified strengthening for these actual sectorial children:

$$
\boxed{
\sigma(B_{\mathcal P})=\sum_{a=1}^r\sigma(A_a),\qquad
\Sigma_{\mathcal P}=\sum_{a=1}^r\sigma(H_{n_a}(i\theta))+a_\theta[0,\infty).
}
\tag{4}
$$

The proof of (4) uses the specific holomorphic-semigroup tensor theorem described below. Formula (3), and therefore the Fredholm index argument, does not depend on (4). No statement that all spectral points of every child have right approximate eigenvectors is required.

## Common form and numerical bound

The [fixed-rank common-form theorem](fixed-rank-balanced-deformation-induction.md#result) gives, on the physical child form domain $\mathcal V_a$,

$$
|q_{a,i\theta}[u]-q_{a,0}[u]|
\le \delta_a\bigl(q_{a,0}[u]+c_a\|u\|^2\bigr),
\qquad \delta_a=O(|\theta|),\qquad q_{a,0}\ge0.
\tag{5}
$$

The estimate remains valid with arbitrary spectator factors. Choose the angle so all $\delta_a<1/4$ and $\operatorname{Re}a_\theta>0$. Increasing real scalar shifts $\beta_a$ gives

$$
\begin{aligned}
\operatorname{Re}\{q_{a,i\theta}[u]+\beta_a\|u\|^2\}
&\ge c\|u\|_{\mathcal V_a}^2,\\
|\operatorname{Im}q_{a,i\theta}[u]|
&\le M\operatorname{Re}\{q_{a,i\theta}[u]+\beta_a\|u\|^2\}.
\end{aligned}
\tag{6}
$$

All constants may depend on the fixed partition. The shifted forms are closed sectorial with angle strictly less than $\pi/2$. In particular,

$$
\sigma(A_a)\subset
\{z:\operatorname{Re}z\ge-\beta_a,\quad
|\operatorname{Im}z|\le M(\operatorname{Re}z+\beta_a)\}.
\tag{7}
$$

This is a shifted numerical-sector bound. An unshifted physical spectral wedge at arbitrary rank is not an input or a conclusion here.

Let $S_a=H_{n_a}(0)+c_a'$ with $c_a'$ large enough that $S_a\ge1$, and tensor it with the other identity factors. The internal product form domain is

$$
\mathcal V_I=\bigcap_{a:n_a\ge2}D(S_a^{1/2}),\qquad
\|u\|_{\mathcal V_I}^2=\|u\|^2+\sum_{a:n_a\ge2}\|S_a^{1/2}u\|^2.
\tag{8}
$$

If every block is a singleton, take $\mathcal V_I=\mathscr H_I$ and $B_{\mathcal P}=0$. The bounded extensions of the child forms to (8) have a coercive sum after the scalar shift $\beta=\sum_a\beta_a$. Thus $B_{\mathcal P}$ is the closed associated operator, and its spectrum lies in a shifted sector of the form (7), with $\beta$ in place of $\beta_a$. In particular $\operatorname{Re}\sigma(B_{\mathcal P})\ge-\beta$.

The ordered channel form is closed on

$$
\mathcal V_{\mathcal P}^{\rm ord}
=L_C^2(\mathcal V_I)\cap H_C^1(\mathscr H_I),
\qquad
k_{\mathcal P,i\theta}=q_{B_{\mathcal P}}+a_\theta t_C.
\tag{9}
$$

Its restriction to the invariant closed form space gives the actual physical model. No nonself-adjoint square-root-domain identity is used in (8)--(9).

## Fourier realization and full spectrum

Write $B=B_{\mathcal P}$ and $a=a_\theta$ in this section. Fourier transformation in $C$ identifies (9) with the form integral of $B+at$, where $t=|p|^2/2$. Equivalently, polar Fourier coordinates give

$$
\mathscr H_{\mathcal P}^{\rm ord}
\cong L^2\bigl((0,\infty),d\nu(t);\mathscr H_I\otimes L^2(S^{d_C-1})\bigr),
\qquad d\nu(t)=c_{d_C}t^{d_C/2-1}\,dt,
\tag{10}
$$

and the fiber operator is $(B+at)\otimes I$. Fubini's theorem applied to a coercive shifted form identifies this direct integral with the form realization in (9).

First, $S:=\sigma(B)+a[0,\infty)$ is closed. If $z_j=\mu_j+at_j$ converges, with $\mu_j\in\sigma(B)$ and $t_j\ge0$, then

$$
0\le t_j\le
\frac{\operatorname{Re}z_j+\beta}{\operatorname{Re}a}.
\tag{11}
$$

A subsequence of $t_j$ converges; consequently $\mu_j=z_j-at_j$ also converges in the closed spectrum of $B$. The limit remains in $S$.

If $z\notin S$, every $B+at-z$ is invertible. On any compact interval of $t$, its inverse is uniformly bounded by norm continuity of the actual Hilbert resolvent. At large $t$, (6) gives

$$
\operatorname{Re}\{q_B[u]+(at-z)\|u\|^2\}
\ge c\|u\|_{\mathcal V_I}^2+
(\operatorname{Re}a\,t-C-\operatorname{Re}z)\|u\|^2.
\tag{12}
$$

Hence, with $R_t(z)=(B+at-z)^{-1}$,

$$
\sup_{t\ge0}(1+t)\|R_t(z)\|<\infty,
\qquad
\sup_{t\ge0}\|BR_t(z)\|<\infty.
\tag{13}
$$

The second estimate follows from $BR_t=I+(z-at)R_t$. The bounds are locally uniform in $z\notin S$. They give the direct-integral inverse and prove $\sigma(K_{\mathcal P}^{\rm ord})\subset S$. They also show directly that the center sum has operator domain $D(B\otimes I)\cap D(I\otimes T_C)$: its resolvent maps into this intersection; conversely the intersection lies in (9) by the energy inequality and realizes the operator sum there. This domain assertion concerns the scalar center addition only, not a generic nonnormal child tensor sum.

For the reverse inclusion, fix $z=\mu+at_0$ with $\mu\in\sigma(B)$ and $t_0\ge0$. There are two exhaustive cases.

* If $B-\mu$ is not bounded below, choose $v_j\in D(B)$ with $\|v_j\|=1$ and $(B-\mu)v_j\to0$. Their $B$-graph norms are bounded.
* If $B-\mu$ is bounded below, its range is closed. Since $\mu$ is spectral, that range is proper, and there is a unit $w\in\ker(B^*-\bar\mu)$.

Choose normalized radial functions $f_j$ supported in intervals shrinking to $t_0$, using intervals inside $(0,\infty)$ when $t_0=0$. Their supports can be chosen disjoint. Tensor with any fixed unit angular function. In the first case,

$$
\|(K_{\mathcal P}^{\rm ord}-z)(f_j\otimes v_j\otimes h)\|
\le\|(B-\mu)v_j\|+
\sup_{t\in\operatorname{supp}f_j}|t-t_0|\longrightarrow0.
\tag{14}
$$

In the second case the same construction with $w$ gives a singular sequence for $(K_{\mathcal P}^{\rm ord})^*-\bar z$. Both sequences are weakly null, have unit Hilbert norm and bounded operator graph norm, and converge weakly to zero in that graph norm. A Fredholm operator, or its adjoint, is bounded below modulo a compact graph-domain error, contradicting these sequences. Thus every point of $S$ is in the Fredholm essential spectrum. This proves the ordered version of (3), including residual spectral points without replacing them by right approximate eigenvectors.

## Exact physical exchange reduction

Let $\Gamma=\Gamma_{\mathcal P}=\prod_m S_{r_m}$, where $r_m$ is the number of blocks of size $m$. After the residual continuous gauge quotient, its actual action is an honest finite unitary representation. In Fourier polar coordinates write it as

$$
(\mathscr U_\gamma\psi)(t,\omega)
=U_\gamma\psi(t,O_\gamma^{-1}\omega),
\tag{15}
$$

where $U_\gamma$ contains the graded child and finite center-Clifford actions, and $O_\gamma$ is orthogonal for the Jacobi metric. It commutes with $B$ and $B^*$ because identical blocks carry the identical actual child operator. The radial multiplier $at$ is unchanged.

The action $\gamma\mapsto O_\gamma$ on the weighted trace-zero center space is faithful. Indeed, a nonidentity permutation of equal-size blocks moves some collection of centers with weighted mean zero. Each nonidentity element therefore fixes a proper linear subspace. Choose a generic point of $S^{d_C-1}$ outside the finite union of these fixed subspaces and an open patch $D$ whose $\Gamma$ translates are disjoint. Fix $h\in L^2(S^{d_C-1})$ of norm one supported in $D$. The map

$$
Jv=|\Gamma|^{-1/2}\sum_{\gamma\in\Gamma}
U_\gamma v\,h(O_\gamma^{-1}\omega)
\tag{16}
$$

is an isometry $\mathscr H_I\to(\mathscr H_I\otimes L^2(S^{d_C-1}))^\Gamma$. Disjoint support proves its norm identity, and reindexing proves invariance. Moreover,

$$
(B\otimes I)J=JB,\qquad
(B^*\otimes I)J=JB^*.
\tag{17}
$$

The radial extension of $J$ is therefore a reducing copy of the entire radial direct integral $\int^\oplus(B+at)\,d\nu(t)$ inside the physical fixed space. The angular function in (16) constructs an intertwiner; it imposes no angular restriction on the physical channel. There is no angular derivative in the Fourier multiplier $|p|^2/2$.

The ordered resolvent commutes with $\Gamma$, so its restriction proves the spectral upper inclusion for the physical model. Applying the radial extension of $J$ to the right or adjoint sequences in (14) proves the physical Fredholm-essential lower inclusion. This proves all equalities in (3). Faithfulness is used explicitly: for an unrelated finite action with a nontrivial center kernel, (16) would only embed the internal kernel-invariant sector. That obstruction is absent for the actual block permutations.

## Finite tensor-spectrum strengthening

For completeness, the actual children satisfy a specific theorem that supplies (4). Reed and Simon's [*Tensor products of closed operators on Banach spaces*, Theorem 5, pp. 120--121](https://math.caltech.edu/SimonPapers/30.pdf) identifies the closure of the algebraic tensor sum of generators of bounded holomorphic semigroups with the tensor-semigroup generator and gives its spectrum as the sum of the factor spectra. The Hilbert tensor norm is a uniform cross norm. Their p. 124 explicitly includes the m-sectorial case. Apply the theorem to $A_a+\beta_a$ and subtract the scalar shifts afterward; omit singleton and finite identity factors. All of these hypotheses follow from (6).

The realization agrees with the form operator in (8). On an algebraic tensor of child operator-domain vectors, the product semigroup differentiates to the algebraic tensor sum and satisfies the product form's weak evolution equation. The coercive shifted form gives uniqueness of that evolution by its energy estimate. Since such initial tensors are Hilbert-dense, the product semigroup and the associated form semigroup coincide. Their generators agree. Iteration over the finite set of nonsingleton children proves the first identity in (4), and (3) proves the second. This argument avoids identifying a nonself-adjoint operator domain with an intersection of square-root domains.

The finite child sum is already closed. If $\sum_a\mu_{a,j}$ converges, the lower real bounds in (7) bound each $\operatorname{Re}\mu_{a,j}$ above as well as below. The sector bound then bounds every imaginary part. Extract a subsequence in each of the finitely many closed child spectra. The limit is again a sum. The same argument allows an additional term $a_\theta t_j$, since its nonnegative real part first bounds $t_j$. Thus no extra closure is hidden in (4).

This is an application of a holomorphic-semigroup tensor theorem to the actual product-form realization. It is not a general spectral rule for arbitrary nonnormal operator sums, and it makes no assertion about the size of their resolvents in terms of spectral distance.

## Ray geometry and index

Let $\mathfrak P_N$ be the finite set of proper partitions required by a fixed-rank assembly, and put

$$
\Sigma_N^{\rm model}=\bigcup_{\mathcal P\in\mathfrak P_N}\sigma(K_{\mathcal P}).
\tag{18}
$$

The set is closed and

$$
\Sigma_N^{\rm model}+a_\theta[0,\infty)=\Sigma_N^{\rm model},
\qquad
\Sigma_N^{\rm model}\subset\{z:\operatorname{Re}z\ge-\beta_N\}
\tag{19}
$$

for a finite $\beta_N$. If $z\notin\Sigma_N^{\rm model}$, the path $z-ta_\theta$, $t\ge0$, remains outside: otherwise adding $ta_\theta$ would put $z$ in the set. Because $\operatorname{Re}a_\theta>0$, the path reaches $\operatorname{Re}z<-\beta_N$. That half-plane is convex and disjoint from the set, so its complement is path connected. This argument needs only the lower real bound, not an unshifted child spectral wedge or the optional formula (4).

Consequently, if a separate actual global construction proves that $H_N(i\theta)-z$ is Fredholm for every $z\notin\Sigma_N^{\rm model}$, its index is zero there. Local constancy of the Fredholm index and the preceding path connect each such point to a sufficiently negative real resolvent point, supplied by the global common-form coercivity. This is exactly the spectral geometry needed by that upper Fredholm construction.

## Application boundary

The companion [full channel energy-resolvent argument](fixed-partition-channel-resolvent.md) extends the model Hilbert inverse to the entire actual channel form antidual, locally uniformly off the complete model spectrum. It uses the coercive shifted form and the Hilbert resolvent identity, with no discrete child spectral window. Equations (12)--(13) already provide the compact-fiber and large-fiber bounds for the ordered realization; finite exchange restriction preserves them.

This note supplies the full model spectral set and its index geometry. It does not establish an arbitrary-rank global Fredholm parametrix, equality with the actual global essential spectrum, an unshifted physical spectral wedge, or a positive-real threshold formula. The [low-potential scope of the actual Schur comparison](global-product-schur-obstruction.md) remains relevant to the separate global assembly. In particular, no local finiteness or discreteness of child spectra is substituted for their complete spectra in (3)--(4).
